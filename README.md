<div align="center">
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
    <a href="https://github.com/PapilioAPI/papilio-ts/tree/main/docs">Documentation</a> ·
    <a href="https://github.com/PapilioAPI/papilio-ts/releases">Releases</a> ·
    <a href="https://github.com/PapilioAPI/papilio-ts/blob/main/CHANGELOG.md">Changelog</a> ·
    <a href="https://github.com/PapilioAPI/papilio-ts/blob/main/CONTRIBUTING.md">Contributing</a> ·
    <a href="https://github.com/PapilioAPI/papilio-ts/issues">Issues</a> ·
    <a href="https://github.com/PapilioAPI/papilio-ts/blob/main/README.fa.md">فارسی</a>
  </p>
</div>

Declare fields and collections, import batches with per-document results and query normal or grouped hits.

Define a document and collection together. Generate the collection schema before importing records or issuing grouped queries.

## Installation

```sh
python -m pip install papilio-ts
```

## Quickstart

Declare a collection and inspect its generated schema offline. The author field is available for faceting.

```python
import papilio_ts as ts

class Book(ts.Document, closed=True):
    title: str
    author: ts.FacetText

class Books(ts.Repo[Book]):
    collection = "books"

assert ts.collections.schema(Books)["name"] == "books"
```

## Optional features

`dishka`

```sh
python -m pip install "papilio-ts[dishka]"
```

## Guides

- [Typesense](https://github.com/PapilioAPI/papilio-ts/blob/main/docs/typesense.md)

## Related packages

[`papilio-es`](https://github.com/PapilioAPI/papilio-es) · [`papilio-chroma`](https://github.com/PapilioAPI/papilio-chroma) · [All Papilio packages](https://github.com/PapilioAPI/papilio#explore-the-ecosystem)

## License

This project is distributed under the [MIT License](https://github.com/PapilioAPI/papilio-ts/blob/main/LICENSE).

---

[Architecture](https://github.com/PapilioAPI/papilio-ts/blob/main/ARCHITECTURE.md) · [Contributing](https://github.com/PapilioAPI/papilio-ts/blob/main/CONTRIBUTING.md) · [Security](https://github.com/PapilioAPI/papilio-ts/blob/main/SECURITY.md)
