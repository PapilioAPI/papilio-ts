<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
    <img src="assets/banner-light.svg" width="1120" alt="Papilio Typesense">
  </picture>
  <h1>Papilio Typesense</h1>
</div>

[فارسی](README.fa.md) · [Guides](docs/README.md) · [Architecture](ARCHITECTURE.md) · [Contributing](CONTRIBUTING.md) · [Security](SECURITY.md) · [MIT](LICENSE)

Declare fields and collections, import batches with per-document results and query normal or grouped hits.

Define a document and collection together. Generate the collection schema before importing records or issuing grouped queries.

## Install from a checkout

Python >=3.11 · Run from the repository root in a virtual environment.

```sh
python -m pip install .
```

## Example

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

Example installation

```sh
python -m pip install ".[dishka]"
```

## Related packages

[`papilio-es`](https://github.com/PapilioAPI/papilio-es) · [`papilio-chroma`](https://github.com/PapilioAPI/papilio-chroma) · [All Papilio packages](https://github.com/PapilioAPI/papilio#explore-the-ecosystem)

[Usage and configuration](docs/README.md) · [GitHub Issues](https://github.com/PapilioAPI/papilio-ts/issues)
