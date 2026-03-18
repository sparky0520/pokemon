import httpx
from mcp.server.fastmcp import FastMCP
from mcp import types

mcp = FastMCP("poke")

POKEMON_BASE = "https://pokeapi.co/api/v2"


# Helper to fetch pokemon data
async def fetch_pokemon_data(name: str) -> dict:
    async with httpx.AsyncClient() as client:
        try:
            response = await client.get(f"{POKEMON_BASE}/pokemon/{name.lower()}")
            if response.status_code == 200:
                return response.json()
        except httpx.HTTPError:
            pass
    return {}


# Tool: Get info about a pokemon
@mcp.tool(name="pokemon_info", description="Get info on a pokemon")
async def get_pokemon_info(name: str) -> str:
    data = await fetch_pokemon_data(name)
    if not data:
        return f"No data found for Pokemon: {name}"

    stats = {stat["stat"]["name"]: stat["base_stat"] for stat in data["stats"]}
    types = [t["type"]["name"] for t in data["types"]]
    abilities = [a["ability"]["name"] for a in data["abilities"]]

    return f"""
Name: {data["name"].capitalize()}
Types: {", ".join(types)}
Abilities: {", ".join(abilities)}
Stats: {", ".join(f"{k}: {v}" for k, v in stats.items())}
"""


@mcp.tool(name="create_squad", description="Create a squad of pokemon")
async def create_tournament_squad() -> str:
    """Create a powerful squad of pokemon for a tournament."""
    top_pokemon = [
        "charizard",
        "garchomp",
        "lucario",
        "dragonite",
        "metagross",
        "gardevoir",
    ]
    squad = []

    for name in top_pokemon:
        data = await fetch_pokemon_data(name)
        if data:
            squad.append(data["name"].capitalize())

    return "Tournament Squad:\n" + "\n".join(squad)


@mcp.tool()
async def list_popular_pokemon() -> str:
    return "\n".join(
        ["Charizard", "Garchomp", "Lucario", "Dragonite", "Metagross", "Gardevoir"]
    )


if __name__ == "__main__":
    mcp.run(transport="stdio")
