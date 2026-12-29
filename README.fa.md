<div align="center" dir="rtl">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
    <img src="assets/banner-light.svg" width="540" alt="Papilio Typesense">
  </picture>
  <h1>Papilio Typesense</h1>
  <p dir="ltr">
    <a href="https://github.com/PapilioAPI/papilio-ts/blob/main/CHANGELOG.md"><img alt="Repository version 0.0.1" src="https://img.shields.io/badge/version-0.0.1-2458B8"></a>
    <a href="https://pypi.org/project/papilio-ts/"><img alt="PyPI" src="https://img.shields.io/pypi/v/papilio-ts?color=2458B8"></a>
    <a href="https://t.me/papilio_framework"><img alt="Papilio Telegram channel" src="https://img.shields.io/badge/Telegram-Papilio-26A5E4?logo=telegram&amp;logoColor=white"></a>
    <a href="https://pypi.org/project/papilio-ts/"><img alt="Python 3.11+" src="https://img.shields.io/badge/Python-3.11%2B-3776AB?logo=python&amp;logoColor=white"></a>
    <a href="https://github.com/PapilioAPI/papilio-ts/blob/main/LICENSE"><img alt="MIT license" src="https://img.shields.io/badge/license-MIT-7C3AED"></a>
  </p>
  <p>
    <a href="https://github.com/PapilioAPI/papilio-ts/tree/main/docs">مستندات</a> ·
    <a href="https://github.com/PapilioAPI/papilio-ts/releases">انتشارها</a> ·
    <a href="https://github.com/PapilioAPI/papilio-ts/blob/main/CHANGELOG.md">تغییرات</a> ·
    <a href="https://github.com/PapilioAPI/papilio-ts/blob/main/CONTRIBUTING.md">مشارکت</a> ·
    <a href="https://github.com/PapilioAPI/papilio-ts/issues">گزارش مشکل</a> ·
    <a href="https://github.com/PapilioAPI/papilio-ts/blob/main/README.md">English</a>
  </p>
</div>

<div dir="rtl">

تعریف فیلد و کالکشن، ورود گروهی داده و جست‌وجوی ساده و گروهی Typesense.

سند و مجموعه را کنار هم تعریف کنید. پیش از ورود داده یا جست‌وجوی گروهی، ساختار مجموعه را بسازید.

## نصب

<div dir="ltr">

```sh
python -m pip install papilio-ts
```

</div>

## نمونهٔ استفاده

مجموعه را تعریف کنید و بدون اتصال به سرور، طرح ساخته‌شده را ببینید. فیلد نویسنده برای گروه‌بندی نتایج در دسترس است.

<div dir="ltr">

```python
import papilio_ts as ts

class Book(ts.Document, closed=True):
    title: str
    author: ts.FacetText

class Books(ts.Repo[Book]):
    collection = "books"

assert ts.collections.schema(Books)["name"] == "books"
```

</div>

## امکانات اختیاری

`dishka`

<div dir="ltr">

```sh
python -m pip install "papilio-ts[dishka]"
```

</div>

## راهنماهای کاربردی

- [Typesense](https://github.com/PapilioAPI/papilio-ts/blob/main/docs/typesense.md)

## بسته‌های مرتبط

[`papilio-es`](https://github.com/PapilioAPI/papilio-es) · [`papilio-chroma`](https://github.com/PapilioAPI/papilio-chroma) · [همهٔ بسته‌های Papilio](https://github.com/PapilioAPI/papilio/blob/main/README.fa.md#ابزارهای-اکوسیستم)

## مجوز

کد این پروژه با [مجوز MIT](https://github.com/PapilioAPI/papilio-ts/blob/main/LICENSE) منتشر می‌شود.

---

[معماری](https://github.com/PapilioAPI/papilio-ts/blob/main/ARCHITECTURE.md) · [مشارکت](https://github.com/PapilioAPI/papilio-ts/blob/main/CONTRIBUTING.md) · [امنیت](https://github.com/PapilioAPI/papilio-ts/blob/main/SECURITY.md)

</div>
