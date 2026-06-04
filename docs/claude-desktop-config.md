# Claude Desktop Configuration

Add your MCP server to `~/Library/Application Support/Claude/claude_desktop_config.json`:

```json
{
  "mcpServers": {
    "docs-rag": {
      "command": "uv",
      "args": [
        "--directory",
        "/absolute/path/to/docs-rag-mcp",
        "run",
        "fastmcp",
        "run",
        "server.py"
      ]
    }
  }
}
```

Replace the directory path with your clone location. Restart Claude Desktop, then
check the hammer/tools icon — you should see `search_docs` and resources under `doc://`.

Ask: "Search my docs for how to configure Claude Desktop" and capture a screenshot
when Claude calls your tool.
