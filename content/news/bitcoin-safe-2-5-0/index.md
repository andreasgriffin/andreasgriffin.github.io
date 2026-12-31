---
aliases:
  - "/news/bitcoin-safe-2-5-0/"
title: "Bitcoin-Safe 2.5.0: the Proof-of-Keys release"
date: "2026-12-30"
draft: false
description: "A clearer wallet dashboard, easier payments, new ways to look after your keys, and a vision for Bitcoin self-custody in 2027."
images: ["dashboard.jpg"]
previewimage: "dashboard.jpg"
---

<div class="card border-1 shadow-none my-4">
  <div class="card-body p-4 p-lg-5 text-start">
    <p class="text-uppercase text-muted fw-semibold mb-2">Release announcement</p>
    <h2 class="display-6 mb-3">A clearer view of your Bitcoin. A bigger vision for self-custody.</h2>
    <p class="lead mb-4">Bitcoin-Safe 2.5.0 makes everyday wallet tasks feel a little more natural. It also brings us closer to a place where individuals, families, and businesses can manage their cold storage with confidence.</p>
    <div class="d-flex justify-content-start gap-3 flex-wrap">
      <a class="btn btn-primary btn-lg px-4" href='{{< ref-fallback "download" >}}' role="button">Download Bitcoin-Safe</a>
      <a class="btn btn-outline-primary btn-lg px-4" href="#dashboard" role="button">Explore the release</a>
    </div>
  </div>
</div>

<div class="row row-cols-1 row-cols-md-3 g-4 my-4">
  <div class="col"><a class="text-decoration-none text-reset d-block h-100" href="#dashboard"><div class="card h-100 shadow-sm"><div class="card-body"><h2 class="h5">A fresh view of your wallet</h2><p class="mb-0">A redesigned dashboard and a simpler sending flow bring the things you need into focus.</p></div></div></a></div>
  <div class="col"><a class="text-decoration-none text-reset d-block h-100" href="#plugins"><div class="card h-100 shadow-sm"><div class="card-body"><h2 class="h5">Tools that grow with you</h2><p class="mb-0">Free self-custody plugins and paid business tools support different ways of using Bitcoin.</p></div></div></a></div>
  <div class="col"><a class="text-decoration-none text-reset d-block h-100" href="#vision"><div class="card h-100 shadow-sm"><div class="card-body"><h2 class="h5">Looking toward 2027</h2><p class="mb-0">A long-term home for cold storage, built in the open and sustained by its community.</p></div></div></a></div>
</div>

## A wallet that feels like home {#dashboard}

Cold storage is designed for the long term, but you should still feel at home whenever you open your wallet. The redesigned dashboard brings your balance, history, and receive addresses together in a clearer view. Categories help give those numbers context: a family savings goal and a business reserve can each have their own place in the picture.

![The redesigned Bitcoin-Safe wallet dashboard showing a balance chart, categories, receive addresses, and transaction history](dashboard.jpg)
{ .img-fluid .rounded .shadow-sm .my-4 }

Sending has become simpler, too. Choose spending categories directly on the Send screen and leave the inputs panel collapsed when you want a clean payment flow. When you want to choose individual coins, expand it for detailed UTXO selection. Wallet lists, address lookups, and category controls are faster as well.

## The little things add up

A smoother scan or a clearer backup may not sound dramatic, but these are the moments that make self-custody more comfortable in practice.

- **Better QR scanning:** detection improved from 25% to 46% in testing, while CPU usage fell by 44%.
- **More hardware choices:** [Goldfish]({{< ref-fallback "library/supported-hardware-signers/goldfish" >}}) and [Jade Core]({{< ref-fallback "library/supported-hardware-signers/jade-core" >}}) are now supported. You can also check signer firmware and available updates from the signer menu.
- **A redesigned [PDF backup sheet]({{< ref-fallback "library/pdf-export" >}}):** a refreshed sheet for information you may need when recovering a wallet. It complements the [inheritance export]({{< ref-fallback "library/inheritance-export" >}}), which helps heirs understand your wallets, and the [balance statement]({{< ref-fallback "library/balance-statement" >}}), which provides a PDF overview of your balance.
- **An easier way to install on macOS:** [Homebrew]({{< ref-fallback "download" >}}#macos) offers a seamless, one-command install of Bitcoin-Safe alongside the existing download options.

## A toolbox for the way you use Bitcoin {#plugins}

In [2.0]({{< ref-fallback "news/bitcoin-safe-2-0-0" >}}), we introduced the foundation for plugins. That foundation is becoming a toolbox: keep the features that help you and let Bitcoin-Safe adapt as your needs change.

For everyday self-custody, free plugins include [Key Health]({{< ref-fallback "plugins/key-health" >}}), which helps you keep track of signer activity and test that a device can sign, and [Sync & Chat]({{< ref-fallback "plugins/sync-chat" >}}), which helps trusted devices share labels, messages, and transactions for collaborative signing. [Wallet Graph]({{< ref-fallback "plugins/wallet-graph" >}}) offers another way to explore the history of your coins.

Businesses and people with more involved workflows can also choose paid plugins. [Schedule]({{< ref-fallback "plugins/schedule" >}}) helps organize one-time or recurring payments; when a payment is due, you review, sign, and broadcast it yourself. [Notifications]({{< ref-fallback "plugins/notifications" >}}) can send selected wallet and app alerts to channels such as email, calendars, Nostr, or webhooks. Together, they help make Bitcoin part of a working routine while keeping you in control.

## A human conversation when you need one

Self-custody can raise questions that deserve more than another browser tab. We have introduced [consulting]({{< ref-fallback "consulting" >}}) for personal, one-to-one guidance on Bitcoin, wallet security, and Bitcoin-Safe, whether you are starting out or thinking through a more advanced multisig setup.

## The road ahead: 2027 and beyond {#vision}

Our vision is for Bitcoin-Safe to become a central place to manage cold storage: a tool an individual can understand, a family can use together, and a business can fit into its own processes. It should help people see what they have, coordinate when they need to act, and care for the keys and backups that make self-custody possible.

In 2027, we want to keep moving toward that vision by making everyday tasks clearer, strengthening tools for long-term key care and collaboration, and developing practical workflows for organizations. We also want Bitcoin-Safe to reach more people in their own languages. These are directions for the journey, not promises of particular features or dates; your experience and feedback will help shape what comes next.

## Built in the open, supported together

Free and open-source software needs more than good intentions to last. It needs time for development, review, maintenance, translations, and the patient work of helping people. Paid plugins and consulting are part of our effort to make that work sustainable while keeping Bitcoin-Safe and its core self-custody tools accessible.

There are many ways to be part of that work: help someone get started, [tell us what could be better](https://signal.group/#CjQKIDPsmxN0ganTjU0_lvTxQHfz4-9MiQMbDY6B5wBb4nOHEhAHMbP9FlVtGIgwbbb4caem), [report a bug](https://github.com/andreasgriffin/bitcoin-safe/issues/new), [improve a translation](https://hosted.weblate.org/engage/bitcoin-safe/), or [support the project]({{< ref-fallback "donate" >}}). Each contribution helps make the next chapter possible.

Thank you to everyone who has tested, translated, contributed, donated, and shared Bitcoin-Safe. Here's to making self-custody a little more approachable, together.

<div class="alert alert-primary text-start my-5" role="alert">
  <h2 class="h4 mb-2">Ready to explore Bitcoin-Safe 2.5.0?</h2>
  <p class="mb-3">Take the new dashboard for a spin and discover the tools that fit your own cold-storage journey.</p>
  <a class="btn btn-primary btn-lg px-4" href='{{< ref-fallback "download" >}}' role="button">Download Bitcoin-Safe</a>
</div>
