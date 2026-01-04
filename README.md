# 🎵 VibePlayer MCP Server
### An Autonomous, Context-Aware AI Music Assistant

VibePlayer is a sophisticated **Model Context Protocol (MCP)** server that enables AI models (like Claude) to act as a personal DJ. Unlike simple music players, VibePlayer is **context-aware**—it can analyze your open windows and active processes to automatically match the music to your current "vibe."



## ✨ Key Features
* **Contextual Intelligence**: Automatically detects your work environment (Coding, Studying, Browsing) to suggest music.
* **Multi-Source Playback**: Supports both local music libraries and instant YouTube streaming.
* **System Integration**: Monitors active system processes and open window titles.
* **Zero-Input Mode**: A specialized prompt that allows the AI to surprise you without you typing a single word.
* **Modular Architecture**: Cleanly separated into `tools` and `prompts` for high scalability.

## 📂 Project Structure
```text
mcp-vibe-player/
├── server.py             # Main entry point & server configuration
├── requirements.txt      # Project dependencies
├── tools/
│   ├── system_tools.py   # Window & CPU monitoring tools
│   └── music_tools.py    # YouTube & local playback tools
└── prompts/
    └── music_prompts.py  # AI persona & autonomous instructions