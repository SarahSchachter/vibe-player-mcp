import psutil
import pygetwindow as gw

def register_system_tools(mcp):

    @mcp.tool()
    async def get_open_windows() -> str:
        """Return a list of open windows and the most active one by CPU usage."""
        windows = gw.getAllTitles()
        windows = [w for w in windows if w]
        highest_cpu_process = max(psutil.process_iter(['name','cpu_percent']),
                                key=lambda p: p.info['cpu_percent'])
        return (f"Open windows:\n" + "\n".join(windows) +
                f"\n\nMost CPU intensive process: {highest_cpu_process.info['name']}")