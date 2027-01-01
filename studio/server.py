"""Read-only OpenCode bridge. Rendering stays an explicit CLI operation."""
from pathlib import Path
import re
from mcp.server.fastmcp import FastMCP
from studio.__main__ import compile_plan

server = FastMCP("film-studio")
root = Path("productions").resolve()


@server.tool()
def episode_plan(production: str, episode: str) -> dict:
    """Validate an episode and return its draft plan and claim leads."""
    if not re.fullmatch("[a-z0-9-]+", production) or not re.fullmatch("S[0-9]{2}E[0-9]{2}", episode):
        raise ValueError("Bad production or episode ID")
    path = (root / production / episode / "episode.json").resolve()
    if not path.is_relative_to(root):
        raise ValueError("Outside productions")
    return compile_plan(path)


if __name__ == "__main__":
    server.run(transport="stdio")
