from datetime import datetime
from fastmcp import FastMCP
import requests

mcp = FastMCP("Weather Server")


@mcp.tool()
def get_city_weather(city):
    """Helps to return the live or current weather or any city."""
    url = f"https://wttr.in/{city}?format=3"
    response = requests.get(url, timeout=10)
    # This will raise HTTP Error if something goes well
    response.raise_for_status()
    return response.text

mcp.run(show_banner=False)
