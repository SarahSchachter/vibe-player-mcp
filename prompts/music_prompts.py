def register_prompts(mcp):
    @mcp.prompt()
    def play_by_vibe() -> str:
        """Automatically plays music based on current computer activity (No typing required)"""
        return """Your goal is to surprise the user with the most appropriate music for their current situation:
        
        1. Call the 'get_open_windows' tool to see what applications and tasks the user is currently focused on.
        2. Analyze the atmosphere based on the open windows (e.g., Coding/Development, Academic Writing, Casual Browsing, or Gaming).
        3. Select a matching musical genre or mood).
        4. Execute the music using the 'play_from_youtube' tool with your selected search query.
        5. Respond to the user with a brief, friendly message explaining your choice, such as: 'I noticed you're working in [App Name], so I've started some [Genre] music to help you focus!'
        """