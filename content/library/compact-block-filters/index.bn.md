---
aliases:
  - "/bn/knowledge/compact-block-filters/"
title: "কমপ্যাক্ট ব্লক ফিল্টার"
description: "কমপ্যাক্ট ব্লক ফিল্টারগুলি আপনার মানিব্যাগটিকে একটি ইলেক্ট্রম সার্ভারের সাথে প্রকাশ না করেই ব্যক্তিগতভাবে বিটকয়েন-নিরাপদ সিঙ্ক করতে দেয়।"
draft: false
bucket: features
tags: ["Featured"]
images: ["logo.jpg" ]
keywords:
  - "Bitcoin-Safe"
  - "compact block filters"
  - "CBF"
  - "electrum"
  - "privacy"
  - "Bitcoin wallet"
  - "Bitcoin Core"
  - "BDK"
weight: 100
---

# {{< page-title >}} {.h2}

**কম্প্যাক্ট ব্লক ফিল্টার (CBF)** [Bitcoin-Safe]({{< ref-fallback "/" >}}) কোনো ইলেক্ট্রাম সার্ভারকে আপনার ঠিকানাগুলি জিজ্ঞাসা না করে ব্লকচেইন স্ক্যান করতে দিন।

![Bitcoin-Safe downloads compact block filters from several random Bitcoin Core peers.](logo.jpg)
{ .img-fluid .float-end .ms-4 .mb-3 style="max-width: 260px;" }

একটি কেন্দ্রীয় সার্ভারের অনুসন্ধান করার পরিবর্তে, বিটকয়েন-সেফ র্যান্ডম বিটকয়েন কোর সহকর্মীদের থেকে প্রতিটি ব্লকের জন্য একটি ছোট ফিল্টার ডাউনলোড করে। আপনার মানিব্যাগ স্থানীয়ভাবে এই ফিল্টারগুলি পরীক্ষা করে এবং শুধুমাত্র প্রয়োজন হলে সম্পূর্ণ ব্লক ডাউনলোড করে।

### সিবিএফ বনাম ইলেকট্রাম

<div class="table-responsive mb-4">
  <table class="table table-striped align-middle">
    <thead>
      <tr>
        <th scope="col">বৈশিষ্ট্য</th>
        <th scope="col">কমপ্যাক্ট ব্লক ফিল্টার</th>
        <th scope="col">ইলেকট্রাম সার্ভার</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <th scope="row">গোপনীয়তা</th>
        <td><span class="text-success fw-semibold">ভাল</span> - ওয়ালেট ডেটা স্থানীয় থাকে</td>
        <td><span class="text-danger fw-semibold">খারাপ</span> - সার্ভার আপনার ঠিকানা এবং ইতিহাস শিখতে পারে</td>
      </tr>
      <tr>
        <th scope="row">তথ্য উৎস</th>
        <td><span class="text-success fw-semibold">ভাল</span> - র্যান্ডম বিটকয়েন কোর সহকর্মীরা</td>
        <td><span class="text-warning fw-semibold">নিরপেক্ষ</span> - একটি নির্বাচিত সার্ভার</td>
      </tr>
      <tr>
        <th scope="row">প্রাথমিক সিঙ্ক</th>
        <td><span class="text-warning fw-semibold">নিরপেক্ষ</span> - সাধারণত ধীর</td>
        <td><span class="text-success fw-semibold">ভাল</span> - সাধারণত দ্রুত</td>
      </tr>
      <tr>
        <th scope="row">চলমান সিঙ্ক</th>
        <td><span class="text-success fw-semibold">ভাল</span> - প্রথম সিঙ্কের পরে খুব দ্রুত</td>
        <td><span class="text-success fw-semibold">ভাল</span> - সাধারণত দ্রুত</td>
      </tr>
      <tr>
        <th scope="row">জন্য সেরা</th>
        <td><span class="text-success fw-semibold">ভাল</span> - গোপনীয়তা-কেন্দ্রিক ব্যবহারকারী</td>
        <td><span class="text-success fw-semibold">ভাল</span> - দ্রুততম সেটআপ এবং পুনরুদ্ধার</td>
      </tr>
    </tbody>
  </table>
</div>

### কেন CBF ব্যবহার করবেন

- ভাল গোপনীয়তা: আপনার মানিব্যাগ কখনই আপনার ঠিকানা সম্পর্কে সার্ভারকে জিজ্ঞাসা করে না।
- কোন বিশ্বস্ত সূচক নেই: বিটকয়েন-নিরাপদ বিটকয়েন নেটওয়ার্কের সাথে সরাসরি কথা বলে।
- লাইটওয়েট সিঙ্ক: ফিল্টারগুলি ছোট, তাই আপনার সম্পূর্ণ ব্লকচেইনের প্রয়োজন নেই।

### কি আশা করা যায়

- নতুন ওয়ালেট বা ওয়ালেট পুনরুদ্ধার: সাধারণত প্রথম সিঙ্কের জন্য **5 থেকে 30 মিনিট** সময় লাগে৷
- ইতিমধ্যেই সিঙ্ক করা ওয়ালেট: সাধারণত **খুব দ্রুত** ধরা পড়ে, প্রায়শই **৩০ সেকেন্ডের কম সময়ে **।
- Electrum থেকে CBF-এ স্যুইচ করা: সাধারণত **৩০ সেকেন্ডের কম **।

বিটকয়েন-সেফ কতজন পিয়ারের সাথে সংযুক্ত হবে তা আপনি বেছে নিতে পারেন। আরও সহকর্মীরা অপ্রয়োজনীয়তা উন্নত করে, কিন্তু সাধারণত ব্যান্ডউইথ ব্যবহার এবং সিঙ্ক সময় বাড়ায়। ডিফল্ট হল **2** সহকর্মী।

### অনিশ্চিত লেনদেন

CBF শুধুমাত্র ** নিশ্চিত ব্লকগুলিকে কভার করে **৷ ইনকামিং অনিশ্চিত অর্থপ্রদানের জন্য সতর্কতা পেতে, [তাত্ক্ষণিক লেনদেন বিজ্ঞপ্তি ]({{< ref-fallback "library/instant-transactions-notifications/" >}}) সক্ষম, যা ডিফল্ট।

### প্রযুক্তিগত নোট

কমপ্যাক্ট ব্লক ফিল্টারগুলি [BIP158](https://bips.dev/158/)-এ সংজ্ঞায়িত করা হয়েছে। বিটকয়েন-সেফ ওপেন সোর্স ব্যবহার করে [BDK](https://github.com/2140-dev/kyoto) এর জন্য কিয়োটো কমপ্যাক্ট ব্লক ফিল্টার মডিউল।

আপনি _Bitcoin নেটওয়ার্ক মনিটরিং_ সেটিংসে প্রাথমিক পিয়ার হিসাবে আপনার নিজের বিটকয়েন কোর নোড ব্যবহার করতে পারেন।

![প্রাথমিক নোড সেটিং]({{< page-resource-url "inital-node.png" >}})
{ .img-fluid .mb-5   style="max-width: 414px;" }
