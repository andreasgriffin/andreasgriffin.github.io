---
title: "تحميل"
description: "تحميل Bitcoin-Safe"
draft: false
menu:
  footer:
    weight: 10
---

### {{< page-title >}} 

<br>

{{< latest_release "header" >}}

✅ **يُنبهك Bitcoin-Safe عند توفر إصدار أحدث ويتحقق من الأصالة تلقائيًا.**

{{< download_os_tabs >}}

{{< download_os_panel "windows" >}}

### Windows

{{< latest_release "windows" >}}

ملفات البايناري لنظام Windows موقعة، راجع [سياسة توقيع الكود]({{< ref-fallback "code-signing-policy" >}}). انظر هنا أيضًا [سياسة خصوصية Bitcoin-Safe]({{< ref-fallback "code-signing-policy" >}}).

{{< download_os_panel "end" >}}

{{< download_os_panel "linux" >}}

### Linux

{{< latest_release "linux" >}}

### ديبيان/أوبونتو (مستودع APT)

{{< apt_repo_install >}}

### لينكس (Flathub)

كبديل، يمكن لمستخدمي لينكس تثبيت Bitcoin-Safe من [Flathub](https://flathub.org/apps/org.bitcoin_safe.BitcoinSafe).

<a class="btn btn-primary px-4 mb-3" href="flatpak+https://dl.flathub.org/repo/appstream/org.bitcoin_safe.BitcoinSafe.flatpakref">فتح في مدير البرامج</a>

#### التثبيت اليدوي

```bash
flatpak install flathub org.bitcoin_safe.BitcoinSafe
```

{{< download_os_panel "end" >}}

{{< download_os_panel "macos" >}}

### macOS

#### Homebrew

{{< homebrew_install >}}

#### DMG

{{< latest_release "macos" >}}

ملفات بايناري macOS غير موقعة، لذا تجاهل رسالة التحذير.

يرجى اتباع الخطوات لتشغيل Bitcoin-Safe على macOS:
- انسخه إلى مجلد التطبيقات
- حاول فتحه وستظهر لك رسالة تحذير
- اذهب إلى *إعدادات النظام* --> *الخصوصية والأمان* --> *افتح على أي حال*
- الآن يمكنك فتحه


<img src="/images/mac/copy-app.png" alt="نسخ التطبيق على macOS"   />
<img src="/images/mac/warning.png" alt="تحذير على macOS"   />
<img src="/images/mac/disable.png" alt="فتح Bitcoin-Safe على macOS"   />

{{< download_os_panel "end" >}}

{{< download_os_panel "android" >}}

{{< latest_release "android" >}}

{{< download_os_panel "end" >}}

{{< download_os_panel "other" >}}

{{< latest_release "other" >}}

{{< download_os_panel "end" >}}

{{< download_os_script >}}

###  التحقق من التوقيع

جميع البرامج موقعة بمفتاحي الخاص. تحقق من أن التنزيل أصلي باتباع الخطوات التالية:

قم باستيراد [المفتاح العام]({{< gpg_key_link >}}) الخاص بي وتحقق من التوقيع باستخدام:

{{< gpg_verify_tabs >}}
