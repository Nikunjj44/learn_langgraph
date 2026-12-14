from mcp.server.fastmcp import FastMCP

mcp = FastMCP("Weather Server")

@mcp.tool()
async def get_weather(location: str)->str:
    """Get weather for a location"""
    return f"Weather in {location} is Sunny"

if __name__ == "__main__":
    mcp.run(transport="streamable-http")