# 🎵 VibePlayer: Your Autonomous AI DJ 🎧

> **"Because your music should match your VIBE."**  
> VibePlayer is a context-aware MCP server that enables AI to analyze your workspace and set the perfect musical **VIBE** — automatically.

---

## ✨ Why VibePlayer?

VibePlayer was created to explore how AI can sense what you are working on.  
It analyzes **all active windows** on your computer and automatically selects music that matches your **current vibe**.

### 🌟 Key Features

- 🤖 Autonomous Analysis — detects your vibe from open apps and windows  
- 💻 System Awareness — recognizes editors, browsers, games, and tools  
- 📺 Automated Playback — instantly launches the right soundtrack on YouTube  
- 🧩 Modular Design — clean and extensible architecture  

---

## 🏗️ Architecture & Flow

```mermaid
graph TD
    A[User triggers play_by_vibe] --> B(Claude Desktop)
    B -->|Tool Call| C[get_open_windows]
    C -->|Returns All Open Windows| D{AI VIBE Analysis}
    D -->|Analyzes Context| E[Determines the Specific VIBE]
    E -->|Focus, Party, Relax, Study, Gaming, etc.| F[Selects Best Match]
    F -->|Tool Call| G[play_from_youtube]
    G -->|Action| H[Music starts playing 🎶]
```

---

## 📸 See it in Action

### 1. AI Workspace Analysis
<img src="images/claude_analysis.png" width="600" alt="Claude Analysis">
<p><i>Claude analyzing the active windows and determining the perfect <b>VIBE</b>.</i></p>

### 2. Automated Playback
<img src="images/youtube_playback.png" width="600" alt="YouTube Playback">
<p><i>VibePlayer automatically launching the selected soundtrack on YouTube.</i></p>

---

## 🛠️ Tech Stack

**Standard:** Model Context Protocol (MCP)  
**Language:** Python 3.10+  
**Key Libraries:** FastMCP, pywhatkit, psutil, pygetwindow  

---
## 🚀 Setup & User Guide

Follow these steps to get your AI DJ up and running.

### ✅ 1. Installation

```bash
git clone https://github.com/SarahSchachter/vibe-player-mcp.git
cd vibe-player-mcp
pip install -r requirements.txt
```

### ✅ 2. Configure Claude Desktop

Open the Claude Desktop configuration file:

```
%APPDATA%\Roaming\Claude\claude_desktop_config.json
```

Add this entry inside the `mcpServers` section:

```json
{
  "mcpServers": {
    "vibe-player": {
      "command": "uv",
      "args": [
        "--directory",
        "C:/Projects/mcp-vibe-player",
        "run",
        "server.py"
      ]
    }
  }
}
```

Make sure:
- the path is absolute
- you use forward slashes `/`

---

### ✅ 3. Run the MCP server (important)

The server must be running before using Claude.

```bash
python server.py
```

or, if using uv:

```bash
uv run server.py
```

Keep this terminal window open while using the tool.

---

### ✅ 4. Start Vibe-ing! 🎶

1. Restart Claude Desktop  
2. Click the ⭐ Prompts icon  
3. Select `play_by_vibe`  
4. The music will start automatically based on your active windows 🎧


---

## 🔮 Future Roadmap

- [ ] Continuous background vibe adaptation  
- [ ] Smart focus mode  
- [ ] Spotify integration  

---

Developed with focus and VIBE ✨
