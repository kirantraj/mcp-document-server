# MCP Document Manager Server 🚀

A specialized Model Context Protocol (MCP) server that empowers AI models to autonomously interact with and edit local document metadata. Developed as part of the [Anthropic MCP SDK Course](https://anthropic.skilljar.com/introduction-to-model-context-protocol).

## 🧠 Architectural Overview
This project demonstrates the **Model-Controlled Tool** primitive. Unlike traditional APIs, these tools are designed for an LLM to "decide" when to use them based on the conversation context.

- **`read_doc_contents`**: Allows the model to retrieve specific document strings.
- **`edit_document`**: Enables precise string replacement within documents, returning a confirmation to the model.

## 🛠️ Tech Stack
- **Language**: Python 3.10+
- **Framework**: [FastMCP](https://github.com/modelcontextprotocol/python-sdk)
- **Validation**: [Pydantic](https://docs.pydantic.dev/) (Strict type-safety for tool parameters)
- **Environment**: [uv](https://github.com/astral-sh/uv) (Next-gen Python package manager)

## 📦 Getting Started

### Prerequisites
- [uv](https://docs.astral.sh/uv/getting-started/installation/) installed.
- An Anthropic API Key.

### Installation & Setup
1. **Clone and Sync**:
   ```bash
   git clone [https://github.com/kirantraj/mcp-document-server.git](https://github.com/kirantraj/mcp-document-server.git)
   cd mcp-document-server
   uv sync