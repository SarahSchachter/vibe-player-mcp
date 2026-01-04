from mcp.server.fastmcp import FastMCP
from tools.system_tools import register_system_tools
from tools.music_tools import register_music_tools
from prompts.music_prompts import register_prompts

# Initialize the FastMCP server
# The name "vibe-player" will appear in the Claude interface
mcp = FastMCP("vibe-player")

# Register system tools (ping, window management, chrome tabs)
register_system_tools(mcp)

# Register music-related tools (YouTube and local player)
register_music_tools(mcp)

# Register AI prompts (automated vibe analysis)
register_prompts(mcp)

# Entry point for the MCP server
if __name__ == "__main__":
    # Run using the stdio transport (standard for Claude Desktop)
    mcp.run()