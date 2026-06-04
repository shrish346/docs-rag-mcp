# MCP Protocol Overview

The Model Context Protocol lets AI applications discover capabilities from servers:

- **Tools** — functions the model can invoke (with JSON-schema arguments).
- **Resources** — readable content, often addressable by URI templates.
- **Prompts** — reusable prompt templates (optional).

Transport options include stdio (subprocess pipes) and HTTP/SSE for local or remote
servers. The host application negotiates capabilities at session start.

## Why MCP matters

Instead of stuffing all context into the system prompt, the model pulls only what it
needs: search a doc index, fetch a file, query an API. Your server owns the data
and enforces access rules.
