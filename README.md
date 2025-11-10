# Calculator MCP Demo

A simple yet modern demonstration of an MCP server designed to perform basic arithmetic operations. This repository was primarily created for deployment on the FastMCP Cloud.

## 🚀 Overview

This project provides a straightforward example of building and deploying an MCP (Model-Controlled Program) server. It exposes a set of calculator tools that can be called by a client application.

## ✨ Features

*   **Addition:** Adds two numbers.
*   **Subtraction:** Subtracts one number from another.
*   **Multiplication:** Multiplies two numbers.
*   **Division:** Divides one number by another, with error handling for division by zero.

## 🛠️ Tech Stack

*   Python
*   FastMCP
*   httpx

## ⚙️ Getting Started

### Prerequisites

*   Python 3.10 or higher
*   `uv` (a fast Python package installer and resolver)

### Installation & Usage

1.  **Clone the repository:**
    ```sh
    git clone https://github.com/amugoodbad229/calculator_mcp_demo.git
    cd calculator_mcp_demo
    ```

2.  **Set up the virtual environment and install dependencies:**
    ```sh
    uv venv
    source .venv/bin/activate  # On Windows, use `.venv\Scripts\activate`
    uv add fastmcp httpx
    ```

3.  **Run the server:**
    ```sh
    uv run server_calculator.py
    ```

## ☁️ Deployment

This MCP server is intended for deployment on [FastMCP Cloud](https://fastmcp.com/). The `pyproject.toml` file is included to facilitate this process.

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.
