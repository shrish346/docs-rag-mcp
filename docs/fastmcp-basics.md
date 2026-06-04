# FastMCP Basics

FastMCP is a Python framework for building MCP (Model Context Protocol) servers.
You create a `FastMCP("name")` instance, decorate functions with `@mcp.tool()` or
`@mcp.resource("uri://{param}")`, and run with stdio or HTTP transport.

The standalone package (`from fastmcp import FastMCP`) is the current 3.x release
with improved ergonomics compared to the MCP SDK bundled variant.

## Running a server

```bash
uv run fastmcp run server.py --transport stdio
uv run fastmcp run server.py --transport http --port 8000
```

Clients like Claude Desktop, Cursor, or MCP Inspector connect to your server and
call tools or read resources on behalf of the model.
