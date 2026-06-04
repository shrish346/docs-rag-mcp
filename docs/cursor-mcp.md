# Cursor MCP Setup

In Cursor, add an MCP server in settings (`.cursor/mcp.json` in a project or global config):

```json
{
  "mcpServers": {
    "docs-rag": {
      "command": "uv",
      "args": [
        "--directory",
        "/path/to/docs-rag-mcp",
        "run",
        "fastmcp",
        "run",
        "server.py"
      ]
    }
  }
}
```

After reload, the agent can call `search_docs` when you ask questions about your
local documentation corpus.
