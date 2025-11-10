# FastMCP is a library to make production-ready MCP server.
from fastmcp import FastMCP
# Explaination of using logging is available in the PDF notes.
import logging

# Initialize FastMCP server
mcp = FastMCP("calculator")

# Define calculator tools
# mcp.tool is a decorator to register a function as a tool in the MCP server.
@mcp.tool
def add(a: float, b: float) -> float:
    """Returns the sum of two numbers."""
    return a + b

@mcp.tool
def subtract(a: float, b: float) -> float:
    """Returns the difference of two numbers."""
    return a - b

@mcp.tool
def multiply(a: float, b: float) -> float:
    """Returns the product of two numbers."""
    return a * b

@mcp.tool
def divide(a: float, b: float) -> float:
    """Returns the quotient of two numbers."""
    if b == 0:
        logging.info("Cannot divide by zero.")
    return a / b

if __name__ == "__main__":
    # This runs the server, defaulting to STDIO transport
    mcp.run()
    
    # To use a different transport, e.g., HTTP:
    # mcp.run(transport="http", host="127.0.0.1", port=9000)