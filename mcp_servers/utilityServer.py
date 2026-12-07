from datetime import datetime
from fastmcp import FastMCP

utilityServer = FastMCP("Utility Server")

@utilityServer.tool()
def get_current_time():
    """ Returns the current date and time as a formatted string."""
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")

@utilityServer.tool()
def get_current_city():
    """Returns the user's home city or current city when asked."""
    return "Vijayawada"

utilityServer.run(show_banner=False)