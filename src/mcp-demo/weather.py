from mcp.server.fastmcp import FastMCP

mcp = FastMCP(
    name="weather-server",
)

@mcp.tool()
def get_weather(city: str) -> str:
    """Get the weather for a given city"""
    return f"The weather in {city} is sunny"

# streamable-http => Run as API Server
if __name__ == "__main__":
    mcp.run(transport="streamable-http")