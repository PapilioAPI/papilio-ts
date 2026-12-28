# Papilio Typesense guide

Declare fields and collections, import batches with per-document results and query normal or grouped hits.

```python
import papilio_ts as ts

class Book(ts.Document, closed=True):
    title: str
    author: ts.FacetText

class Books(ts.Repo[Book]):
    collection = "books"

assert ts.collections.schema(Books)["name"] == "books"
```

## Guides

- [Typesense](typesense.md)

## Optional dependencies

- `dishka` — `dishka>=1.8,<2`
