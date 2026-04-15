# BigQuery MCP Data Agent 🚀

A sophisticated Model Context Protocol (MCP) server that provides AI models with a secure, real-time bridge to **Google Cloud BigQuery**. 

## 🏗️ Architectural Implementation
This project moves beyond static local data, demonstrating enterprise-grade AI integration patterns:

* **Tools (Model-Controlled Agency):** Allows Claude to autonomously query BigQuery public datasets using parameterized SQL.
* **Resources (Contextual Awareness):** Exposes live BigQuery table schemas as read-only URIs (`bigquery://...`), enabling the model to understand data structures before querying.
* **Security:** Implements **Application Default Credentials (ADC)** for secure, keyless authentication.

## 🛠️ Technical Stack
* **Engine:** Python 3.10+ with [FastMCP](https://github.com/modelcontextprotocol/python-sdk)
* **Cloud:** Google Cloud Platform (BigQuery)
* **DevOps:** [uv](https://github.com/astral-sh/uv) for high-performance dependency management
* **Validation:** [Pydantic](https://docs.pydantic.dev/) for strict type-safety in tool execution

## 🚀 Getting Started

### Prerequisites
1.  **Google Cloud SDK** installed and authenticated via `gcloud auth application-default login`.
2.  **uv** installed for Python environment management.

### Installation
```bash
git clone [https://github.com/kirantraj/mcp-document-server.git](https://github.com/kirantraj/mcp-document-server.git)
cd mcp-document-server
uv sync