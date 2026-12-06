#!/usr/bin/env bash

# Generates the static APT repository metadata under static/apt from
# data/latest_release.json.
#
# This script is run automatically by the site build workflow in
# .github/workflows/hugo.yaml before Hugo builds the site, so it normally does
# not need to be called manually. The release-fetch workflow only refreshes the
# upstream release data; the subsequent Hugo workflow invocation is what runs
# this script and publishes the updated APT repository files.

set -euo pipefail

RELEASE_FILE="${RELEASE_FILE:-data/latest_release.json}"
APT_REPO_ROOT="${APT_REPO_ROOT:-static/apt}"
APT_REPO_URL="${APT_REPO_URL:-https://bitcoin-safe.org/apt}"
APT_SUITE="${APT_SUITE:-stable}"
APT_COMPONENT="${APT_COMPONENT:-main}"
APT_DATA_FILE="${APT_DATA_FILE:-data/apt_repo.json}"
APT_DOWNLOAD_MANIFEST="${APT_DOWNLOAD_MANIFEST:-static/data/apt-download-assets.json}"
APT_GPG_KEY_ID="${APT_GPG_KEY_ID:-}"
APT_KEYRING_PATH="${APT_KEYRING_PATH:-/usr/share/keyrings/bitcoin-safe-archive-keyring.gpg}"
APT_KEYRING_FILE="${APT_KEYRING_FILE:-bitcoin-safe-archive-keyring.gpg}"
UPSTREAM_SIGNATURE_KEY_FINGERPRINT="${UPSTREAM_SIGNATURE_KEY_FINGERPRINT:-2759AA7148568ECCB03B76301D82124B440F612D}"
UPSTREAM_SIGNATURE_KEY_URL="${UPSTREAM_SIGNATURE_KEY_URL:-https://keys.openpgp.org/vks/v1/by-fingerprint/${UPSTREAM_SIGNATURE_KEY_FINGERPRINT}}"

APT_REPO_URL="${APT_REPO_URL%/}"
APT_KEYRING_URL="${APT_REPO_URL}/${APT_KEYRING_FILE}"

write_by_hash_copy() {
  local file_path="$1"
  local hash_dir
  local sha256_value

  hash_dir="$(dirname "$file_path")/by-hash/SHA256"
  sha256_value="$(sha256sum "$file_path" | awk '{print $1}')"
  mkdir -p "$hash_dir"
  cp -f "$file_path" "$hash_dir/$sha256_value"
}

require_cmd() {
  local cmd="$1"
  if ! command -v "$cmd" >/dev/null 2>&1; then
    echo "Error: missing required command '$cmd'" >&2
    exit 1
  fi
}

for cmd in curl jq dpkg-deb dpkg-scanpackages gzip md5sum sha256sum stat sort base64 gpg; do
  require_cmd "$cmd"
done

if [[ ! -f "$RELEASE_FILE" ]]; then
  echo "Error: release file not found: $RELEASE_FILE" >&2
  exit 1
fi

verify_gnupg_home="$(mktemp -d)"
upstream_key_file="$(mktemp)"
trap 'rm -rf "$verify_gnupg_home" "$upstream_key_file"' EXIT
chmod 700 "$verify_gnupg_home"

echo "Downloading upstream release signing key"
curl -fsSL "$UPSTREAM_SIGNATURE_KEY_URL" -o "$upstream_key_file"
GNUPGHOME="$verify_gnupg_home" gpg --batch --import "$upstream_key_file"

expected_fpr="$(echo "$UPSTREAM_SIGNATURE_KEY_FINGERPRINT" | tr '[:lower:]' '[:upper:]')"
imported_fpr="$(
  GNUPGHOME="$verify_gnupg_home" gpg --batch --with-colons --fingerprint "$UPSTREAM_SIGNATURE_KEY_FINGERPRINT" 2>/dev/null \
    | awk -F: '$1 == "fpr" { print toupper($10); exit }'
)"
if [[ "$imported_fpr" != "$expected_fpr" ]]; then
  echo "Error: imported key fingerprint mismatch (expected $expected_fpr, got ${imported_fpr:-<none>})" >&2
  exit 1
fi

mapfile -t deb_assets < <(jq -r '.assets[] | select(.name | endswith(".deb")) | @base64' "$RELEASE_FILE")
if [[ ${#deb_assets[@]} -eq 0 ]]; then
  echo "Error: no .deb asset found in $RELEASE_FILE" >&2
  exit 1
fi

release_date="$(LC_ALL=C date -Ru)"
release_published_at="$(jq -r '.published_at // .created_at // empty' "$RELEASE_FILE")"
if [[ -n "$release_published_at" ]]; then
  parsed_release_date="$(LC_ALL=C date -Ru -d "$release_published_at" 2>/dev/null || true)"
  if [[ -n "$parsed_release_date" ]]; then
    release_date="$parsed_release_date"
  fi
fi

pool_dir="$APT_REPO_ROOT/pool/$APT_COMPONENT"
dist_component_dir="$APT_REPO_ROOT/dists/$APT_SUITE/$APT_COMPONENT"

rm -rf "$pool_dir" "$dist_component_dir"
mkdir -p "$pool_dir" "$dist_component_dir"

declare -A seen_arches=()
package_name=""

for asset_b64 in "${deb_assets[@]}"; do
  asset_json="$(echo "$asset_b64" | base64 --decode)"
  asset_name="$(echo "$asset_json" | jq -r '.name')"
  asset_url="$(echo "$asset_json" | jq -r '.browser_download_url')"

  target_deb="$pool_dir/$asset_name"
  echo "Downloading $asset_name"
  curl -fsSL "$asset_url" -o "$target_deb"

  current_arch="$(dpkg-deb -f "$target_deb" Architecture)"
  current_package="$(dpkg-deb -f "$target_deb" Package)"
  seen_arches["$current_arch"]=1

  if [[ -z "$package_name" ]]; then
    package_name="$current_package"
  fi

  sig_name="${asset_name}.sig"
  sig_url="$(jq -r --arg n "$sig_name" '.assets[] | select(.name == $n) | .browser_download_url' "$RELEASE_FILE")"
  if [[ -z "$sig_url" || "$sig_url" == "null" ]]; then
    sig_name="${asset_name}.asc"
    sig_url="$(jq -r --arg n "$sig_name" '.assets[] | select(.name == $n) | .browser_download_url' "$RELEASE_FILE")"
  fi

  if [[ -z "$sig_url" || "$sig_url" == "null" ]]; then
    echo "Error: no detached signature asset found for $asset_name (.sig or .asc)" >&2
    exit 1
  fi

  target_sig="$pool_dir/$sig_name"
  echo "Downloading $sig_name"
  curl -fsSL "$sig_url" -o "$target_sig"

  echo "Verifying signature for $asset_name"
  if ! GNUPGHOME="$verify_gnupg_home" gpg --batch --verify "$target_sig" "$target_deb"; then
    echo "Error: signature verification failed for $asset_name" >&2
    exit 1
  fi
done

mapfile -t arches < <(printf "%s\n" "${!seen_arches[@]}" | sort)
if [[ ${#arches[@]} -eq 0 ]]; then
  echo "Error: no package architectures discovered from .deb files" >&2
  exit 1
fi

for arch in "${arches[@]}"; do
  mkdir -p "$dist_component_dir/binary-$arch"
done

all_packages_file="$(mktemp)"
(
  cd "$APT_REPO_ROOT"
  dpkg-scanpackages "pool/$APT_COMPONENT" /dev/null > "$all_packages_file"
)

for arch in "${arches[@]}"; do
  # Keep only entries matching the target arch (plus architecture-independent "all").
  awk -v target_arch="$arch" '
    BEGIN { RS=""; ORS="\n\n" }
    {
      keep = 0
      n = split($0, lines, "\n")
      for (i = 1; i <= n; i++) {
        if (lines[i] ~ /^Architecture:[[:space:]]*/) {
          arch = lines[i]
          sub(/^Architecture:[[:space:]]*/, "", arch)
          if (arch == target_arch || arch == "all") {
            keep = 1
          }
          break
        }
      }
      if (keep) {
        print $0
      }
    }
  ' "$all_packages_file" > "$dist_component_dir/binary-$arch/Packages"
  gzip -n -9c "$dist_component_dir/binary-$arch/Packages" > "$dist_component_dir/binary-$arch/Packages.gz"
  write_by_hash_copy "$dist_component_dir/binary-$arch/Packages"
  write_by_hash_copy "$dist_component_dir/binary-$arch/Packages.gz"
done

rm -f "$all_packages_file"

release_dir="$APT_REPO_ROOT/dists/$APT_SUITE"
release_file="$release_dir/Release"
mapfile -t index_files < <(find "$release_dir/$APT_COMPONENT" -type f \( -name "Packages" -o -name "Packages.gz" \) | sort)

{
  echo "Origin: Bitcoin-Safe"
  echo "Label: Bitcoin-Safe"
  echo "Suite: $APT_SUITE"
  echo "Codename: $APT_SUITE"
  echo "Date: $release_date"
  echo "Acquire-By-Hash: yes"
  echo "Architectures: ${arches[*]}"
  echo "Components: $APT_COMPONENT"
  echo "Description: Bitcoin-Safe APT repository"
  echo "MD5Sum:"
  for abs_path in "${index_files[@]}"; do
    rel_path="${abs_path#"$release_dir"/}"
    md5_value="$(md5sum "$abs_path" | awk '{print $1}')"
    file_size="$(stat -c%s "$abs_path")"
    printf " %s %16s %s\n" "$md5_value" "$file_size" "$rel_path"
  done
  echo "SHA256:"
  for abs_path in "${index_files[@]}"; do
    rel_path="${abs_path#"$release_dir"/}"
    sha256_value="$(sha256sum "$abs_path" | awk '{print $1}')"
    file_size="$(stat -c%s "$abs_path")"
    printf " %s %16s %s\n" "$sha256_value" "$file_size" "$rel_path"
  done
} > "$release_file"

mkdir -p "$(dirname "$APT_DATA_FILE")"
signed_repo=false
source_line="deb [trusted=yes] $APT_REPO_URL $APT_SUITE $APT_COMPONENT"

if [[ -n "$APT_GPG_KEY_ID" ]]; then
  require_cmd gpg
  gpg --batch --yes --local-user "$APT_GPG_KEY_ID" --clearsign -o "$release_dir/InRelease" "$release_file"
  gpg --batch --yes --local-user "$APT_GPG_KEY_ID" --detach-sign -o "$release_dir/Release.gpg" "$release_file"
  gpg --batch --yes --output "$APT_REPO_ROOT/$APT_KEYRING_FILE" --export "$APT_GPG_KEY_ID"
  signed_repo=true
  source_line="deb [signed-by=$APT_KEYRING_PATH] $APT_REPO_URL $APT_SUITE $APT_COMPONENT"
else
  rm -f "$release_dir/InRelease" "$release_dir/Release.gpg"
fi

jq -n \
  --arg url "$APT_REPO_URL" \
  --arg suite "$APT_SUITE" \
  --arg component "$APT_COMPONENT" \
  --arg package "$package_name" \
  --arg source_line "$source_line" \
  --arg keyring_path "$APT_KEYRING_PATH" \
  --arg keyring_file "$APT_KEYRING_FILE" \
  --arg keyring_url "$APT_KEYRING_URL" \
  --argjson signed "$signed_repo" \
  '{
    url: $url,
    suite: $suite,
    component: $component,
    package: $package,
    signed: $signed,
    source_line: $source_line,
    keyring_path: $keyring_path,
    keyring_file: $keyring_file,
    keyring_url: $keyring_url
  }' > "$APT_DATA_FILE"

# Publish the Debian asset names and GitHub release URLs for the download Worker.
# Hugo copies this file from static/ into the published site.
mkdir -p "$(dirname "$APT_DOWNLOAD_MANIFEST")"
jq '{
  assets: [
    .assets[]
    | select((.name | ascii_downcase | endswith(".deb")) and (.browser_download_url | type == "string"))
    | {name, browser_download_url}
  ]
}' "$RELEASE_FILE" > "$APT_DOWNLOAD_MANIFEST"

echo "APT repository metadata written to $APT_REPO_ROOT"
