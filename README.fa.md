<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
    <img src="assets/banner-light.svg" width="1120" alt="Papilio Typesense">
  </picture>
  <h1>Papilio Typesense</h1>
</div>

[English](README.md) · [راهنما](docs/README.md) · [معماری](ARCHITECTURE.md) · [مشارکت](CONTRIBUTING.md) · [امنیت](SECURITY.md) · [MIT](LICENSE)

تعریف فیلد و کالکشن، ورود گروهی داده و جست‌وجوی ساده و گروهی Typesense.

سند و مجموعه را کنار هم تعریف کنید. پیش از ورود داده یا جست‌وجوی گروهی، ساختار مجموعه را بسازید.

## نصب از کد محلی

پایتون >=3.11 · دستور را از ریشهٔ مخزن در یک محیط مجازی اجرا کنید.

```sh
python -m pip install .
```

## نمونه

```python
import papilio_ts as ts

class Book(ts.Document, closed=True):
    title: str
    author: ts.FacetText

class Books(ts.Repo[Book]):
    collection = "books"

assert ts.collections.schema(Books)["name"] == "books"
```

## امکانات اختیاری

`dishka`

نمونهٔ نصب

```sh
python -m pip install ".[dishka]"
```

## بسته‌های مرتبط

[`papilio-es`](https://github.com/PapilioAPI/papilio-es) · [`papilio-chroma`](https://github.com/PapilioAPI/papilio-chroma) · [همهٔ بسته‌های Papilio](https://github.com/PapilioAPI/papilio/blob/main/README.fa.md#ابزارهای-اکوسیستم)

[راهنمای استفاده و تنظیمات](docs/README.md) · [GitHub Issues](https://github.com/PapilioAPI/papilio-ts/issues)
