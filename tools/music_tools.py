import os
import pywhatkit

def register_music_tools(mcp):
    
    @mcp.tool()
    async def play_from_youtube(query: str) -> str:
        """Search and play music from YouTube."""
        try:
            # Append 'music' to improve search accuracy
            full_query = f"{query} music"
            pywhatkit.playonyt(full_query)
            return f"Playing '{query}' on YouTube."
        except Exception as e:
            return f"Error: {str(e)}"

