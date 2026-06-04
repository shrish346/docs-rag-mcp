# RAG Patterns for Doc Servers

Retrieval-augmented generation for documentation usually follows:

1. **Ingest** — load markdown/HTML from a folder or git repo.
2. **Chunk** — split on headings or paragraphs (~500–1000 chars).
3. **Embed or index** — embeddings + vector DB, or lightweight TF-IDF/BM25.
4. **Retrieve** — return top-k chunks for a user query.
5. **Read full doc** — expose a resource or tool to fetch entire files after search.

## Tradeoffs

| Approach | Pros | Cons |
|----------|------|------|
| TF-IDF | No model download, fast | Weaker semantic match |
| Embeddings | Better paraphrase | Heavier setup, GPU optional |

For a one-hour MCP demo, TF-IDF over a `docs/` folder is enough to show the loop:
search → cite path → read full document.
