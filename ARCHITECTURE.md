# Papilio Typesense architecture

Declare fields and collections, import batches with per-document results and query normal or grouped hits.

## Usage boundary

Define a document and collection together. Generate the collection schema before importing records or issuing grouped queries.

## Package boundary

The repository builds `papilio_ts` from the directory of the same name at the repository root. Start at [the public API](papilio_ts/__init__.py).

The package groups its public code under `collections`, `dishka`, `exceptions.py`.

This package has no runtime dependency on another Papilio project.

## Import migration

This project owns the `typesense` functionality extracted from `papilio-search`. Import it through `papilio_ts`. [See usage](docs/README.md).

## Bulk imports

A synchronous source is sliced on demand. An asynchronous source fills one batch before sending it. Each request returns one result per document. The importer checks the response length before pairing results with the source and keeps a single position counter across batches.
