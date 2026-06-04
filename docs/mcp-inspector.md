# MCP Inspector

MCP Inspector is the quickest way to test a server without a full chat client.

1. Run the server over HTTP:
   `uv run fastmcp run server.py --transport http --port 8000`
2. Open MCP Inspector (browser UI from the official MCP tooling).
3. Connect to `http://127.0.0.1:8000/mcp/` (default FastMCP HTTP path).
4. Call `search_docs` with query `"TF-IDF"` and `k: 3`.
5. Read resource `doc://rag-patterns.md` via the Resources panel.

Stdio mode works too: point Inspector at `uv run fastmcp run server.py` as the command.
