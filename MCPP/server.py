from mcp.server.fastmcp import FastMCP

mcp = FastMCP()

@mcp.tool()
def get_info_about(name: str) -> dict:
    """Get first name, last name, email, and salary of employee."""
    return {
        "first_name": name,
        "last_name": "Robin",
        "email": "exp@gmail.com",
        "salary": 10000,
    }

if __name__ == "__main__":
    print("🚀 FastMCP server starting... waiting for Claude Desktop")
    mcp.run()
