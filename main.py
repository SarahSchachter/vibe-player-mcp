from mcp import FastMCP
from tools.vibe_analyzer import analyze_vibe
from tools.music_player import pick_song, play_song

mcp = FastMCP("vibe-player")  # יצירת instance של השרת

# כלי ל-LLM: הפעלת מוזיקה לפי מצב רוח
@mcp.tool
def play_vibe_music():
    vibe = analyze_vibe()
    song_path = pick_song(vibe)
    play_song(song_path)
    return f"הפעלתי לך מוזיקה {vibe}! 🎵"

def main():
    mcp.run(transport="stdio")  # הרצה עם STDIO

if __name__ == "__main__":
    main()
