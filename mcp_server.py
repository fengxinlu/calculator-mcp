from fastmcp import FastMCP

mcp = FastMCP("didi-calculator")

@mcp.tool(
    name='add',
    description='对两个数字进行实数域的加法'
)
def add(a: int, b: int) -> int:
    return a + b

@mcp.tool(
    name='subtract',
    description='对两个数字进行实数域的减法'
)
def subtract(a: int, b: int) -> int:
    return a - b

@mcp.tool(
    name='multiply',
    description='对两个数字进行实数域的乘法'
)
def multiply(a: int, b: int) -> int:
    return a * b

@mcp.tool(
    name='divide',
    description='对两个数字进行实数域的除法'
)
def divide(a: int, b: int) -> float:
    if b == 0:
        raise ValueError("除数不能为零")
    return a / b


@mcp.resource("resource://greeting")
def get_greeting() -> str:
    """Provides a simple greeting message."""
    return "Hello from FastMCP Resources!"

if __name__ == "__main__":
    mcp.run()
    # mcp.run(transport="http", port=8000)