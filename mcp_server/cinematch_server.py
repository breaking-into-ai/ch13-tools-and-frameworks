"""A minimal MCP server. Tool descriptions are the model's ONLY information
about what your tools do - write them like documentation for a new colleague."""
import asyncio
import json

import mcp.types as types
from mcp.server import Server
from mcp.server.stdio import stdio_server

server = Server("cinematch-tools")

MOVIES = [
    {"title": "Se7en", "year": 1995, "genre": "thriller", "rating": 8.6},
    {"title": "Inception", "year": 2010, "genre": "sci-fi", "rating": 8.8},
    {"title": "The Grand Budapest Hotel", "year": 2014, "genre": "comedy", "rating": 8.1},
]


@server.list_tools()
async def list_tools() -> list[types.Tool]:
    return [types.Tool(
        name="search_movies",
        description=("Search for movies by title, genre, or keyword. "
                     "Returns title, year, genre, and rating."),
        inputSchema={
            "type": "object",
            "properties": {
                "query": {"type": "string", "description": "Search terms"},
                "genre": {"type": "string", "description": "Optional genre filter"},
            },
            "required": ["query"],
        },
    )]


@server.call_tool()
async def call_tool(name: str, arguments: dict):
    if name == "search_movies":
        q = arguments["query"].lower()
        genre = arguments.get("genre", "").lower()
        hits = [m for m in MOVIES
                if (q in m["title"].lower() or q in m["genre"])
                and (not genre or m["genre"] == genre)]
        return [types.TextContent(type="text", text=json.dumps(hits))]
    raise ValueError(f"Unknown tool: {name}")


async def main():
    async with stdio_server() as (read, write):
        await server.run(read, write, server.create_initialization_options())


if __name__ == "__main__":
    asyncio.run(main())
