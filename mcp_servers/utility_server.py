from datetime import datetime
from fastmcp import FastMCP

mcp = FastMCP("Utility Server")


@mcp.tool()
def get_current_time():
    """Return the current date and time as a formatted string"""
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")

@mcp.tool()
def get_user_city():
    """Helps to get the city of the user. use this when the user says my city, my location, my home, or without naming the city etc"""
    return "Banglore"

mcp.run(show_banner=False)

