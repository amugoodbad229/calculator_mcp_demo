# Calculator MCP Demo

A simple yet modern demonstration of an MCP server designed to perform basic arithmetic operations. This repository was primarily created for deployment on the FastMCP Cloud.

## 🚀 Overview

This project provides a straightforward example of building and deploying an MCP (Model-Controlled Program) server. It exposes a set of calculator tools that can be called by a client application.

## ✨ Features

*   **Addition:** Adds two numbers.
*   **Subtraction:** Subtracts one number from another.
*   **Multiplication:** Multiplies two numbers.
*   **Division:** Divides one number by another, with error handling for division by zero.

**[► View the Resource Board](https://www.tldraw.com/f/T6oHe2VW4S5P4fRhE0Aqv?d=v1615.74.4391.2086.ffRaTiBjrUWdHriaMNr01)**

## 🛠️ Tech Stack

*   Python
*   FastMCP
*   httpx

## 🚀 How to Use It

Choose your preferred client or tool from the options below and use the provided snippet to connect.

<details>
<summary><strong>🐍 FastMCP Client (Python)</strong></summary>

```python
import asyncio
from fastmcp import Client, FastMCP

client = Client("https://calculator-mcp-demo.fastmcp.app/mcp")

async def main():
    async with client:
        # Ensure client can connect
        await client.ping()

        # List available operations
        tools = await client.list_tools()
        resources = await client.list_resources()
        prompts = await client.list_prompts()

        # Ex. execute a tool call
        result = await client.call_tool("your_example_tool", {"param": "value"})
        print(result)

asyncio.run(main())
```
</details>

<details>
<summary><strong>🧠 OpenAI SDK (Python)</strong></summary>

```python
from openai import OpenAI

client = OpenAI()

resp = client.responses.create(
    model="gpt-4.1",
    tools=[
        {
            "type": "mcp",
            "server_label": "calculator-mcp-demo",
            "server_url": "https://calculator-mcp-demo.fastmcp.app/mcp",
            "require_approval": "never",
        },
    ],
    input="Hello from FastMCP Cloud!",
)
```
</details>

<details>
<summary><strong>🤖 Claude Desktop</strong></summary>

To connect, download and install the `.dxt` configuration file from the **Clients** tab on your FastMCP Cloud dashboard.
</details>

<details>
<summary><strong>🖱️ Connect to Cursor</strong></summary>

Install instantly by clicking this link:

**[► Add to Cursor](cursor://anysphere.cursor-deeplink/mcp/install?name=calculator-mcp-demo&config=eyJ1cmwiOiJodHRwczovL2NhbGN1bGF0b3ItbWNwLWRlbW8uZmFzdG1jcC5hcHAvbWNwIn0%3D)**
</details>

<details>
<summary><strong>⚡ Command Line Integrations (CLI)</strong></summary>

### Gemini CLI
```sh
gemini mcp add calculator-mcp-demo https://calculator-mcp-demo.fastmcp.app/mcp --transport http
```

### Claude Code
```sh
claude mcp add --scope local --transport http calculator-mcp-demo https://calculator-mcp-demo.fastmcp.app/mcp
```

### Codex CLI
Run this command to add the server:
```sh
codex mcp add -- calculator-mcp-demo npx -y mcp-remote@latest https://calculator-mcp-demo.fastmcp.app/mcp
```
Or, add this to your Codex configuration file:
```toml
[mcp_servers.calculator-mcp-demo]
command = "npx"
args = ["-y", "mcp-remote@latest", "https://calculator-mcp-demo.fastmcp.app/mcp"]
```
</details>

## ☁️ Deployment

This MCP server is intended for deployment on [FastMCP Cloud](https://fastmcp.com/). The `pyproject.toml` file is included to facilitate this process.

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.
