from datetime import datetime
from fastmcp import FastMCP
import requests

weatherServer = FastMCP("Weather Server")

@weatherServer.tool()

def get_city_weather(city):
    """ Returns the current weather for a given city."""
    url=f"https://wttr.in/{city}?format=3"
    response = requests.get(url,timeout=10)
    response.raise_for_status()
    return response.text

weatherServer.run(show_banner=False)