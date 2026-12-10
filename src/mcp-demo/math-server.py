from mcp.server.fastmcp import FastMCP


mcp = FastMCP(
    name="math-server",
    instructions="A simple math server that can add two numbers",
)

@mcp.tool()
def add(a: int, b: int) -> int:
    """Add two numbers"""
    return a + b

@mcp.tool()
def subtract(a: int, b: int) -> int:
    """Subtract two numbers"""
    return a - b

@mcp.tool()
def multiply(a: int, b: int) -> int:
    """Multiply two numbers"""
    return a * b


# stdio => For I/P directly from standard input
if __name__ == "__main__":
    mcp.run(transport="stdio")