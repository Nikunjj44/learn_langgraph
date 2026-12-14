from mcp.server.fastmcp import FastMCP

mcp = FastMCP("Math Server")

@mcp.tool()
def add(a: int, b:int)->int:
    """Add two numbers
    
    args:
        a: first integer
        b: second integer
    
    Returns
        an integer that is sum of two integers a and b
    """
    return a + b

@mcp.tool()
def multiply(a: int, b:int)->int:
    """ Multiply two numbers
    args:
        a: first integer
        b: second integer
    
    Returns
        an integer that is product of two integers a and b
    """
    return a * b

if __name__ == "__main__":
    mcp.run(transport="stdio")