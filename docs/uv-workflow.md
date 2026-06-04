# uv Workflow

`uv` is a fast Python package and project manager. Typical flow:

```bash
uv init my-project
uv add fastmcp
uv run python server.py
uv run fastmcp run server.py
```

`uv.lock` pins dependencies. `.venv` is created locally and should stay out of git.
Use `uv sync` on another machine to reproduce the environment.

## Project layout tip

Keep `server.py` as the MCP entrypoint with a top-level `mcp` object — FastMCP CLI
auto-discovers `mcp`, `server`, or `app` by name.
