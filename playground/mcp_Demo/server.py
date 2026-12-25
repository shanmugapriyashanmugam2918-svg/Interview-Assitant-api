from mcp.server.fastmcp import FastMCP

#  Creating MCP Server
mcp = FastMCP("InterviewAssistant")

# tool registering


@mcp.tool()
def get_courses() -> list[str]:
    """Return available learning courses."""
    return ["python", "FastApI", "Langchain", "MCP"]


if __name__ == "__main__":
    mcp.run()
