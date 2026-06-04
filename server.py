"""main MCP server, uses TF-IDF search over local markdown."""

from __future__ import annotations
from pathlib import Path
from fastmcp import FastMCP
from rag import DocIndex, SearchHit

DOCS_DIR = Path(__file__).parent / "docs"
index = DocIndex(DOCS_DIR)

mcp = FastMCP(
    "docs-rag",
    instructions=(
        "Search and read markdown documentation in the local corpus. "
        "Use search_docs to find relevant passages, then get_doc to load a full file."
    ),
)

@mcp.tool()
def search_docs(query: str, k: int = 5) -> list[dict]:
    """Search the documentation corpus with TF-IDF retrieval.

    Args:
        query: Natural-language search query.
        k: Maximum number of chunks to return (default 5).
    """
    hits: list[SearchHit] = index.search(query, k=max(1, min(k, 20)))
    return [
        {
            "path": h.path,
            "chunk_index": h.chunk_index,
            "score": h.score,
            "excerpt": h.excerpt,
        }
        for h in hits
    ]

@mcp.resource("doc://{path}")
def get_doc(path: str) -> str:
    """Read the full text of a markdown document by relative path."""
    return index.read_doc(path)

if __name__ == "__main__":
    mcp.run()
