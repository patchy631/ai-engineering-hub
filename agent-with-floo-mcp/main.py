"""Connect an agent to Floo's remote MCP server and manage a web app.

Floo runs agents' web apps in production (hosting, Postgres, auth,
scheduled jobs, storage, secrets, logs) and exposes it all through a
remote MCP server using Streamable HTTP transport:

    https://api.getfloo.com/mcp

Auth is an Authorization: Bearer header with your Floo API key
(the FLOO_KEY environment variable); OAuth is also supported.

Usage:
    python main.py                      # list tools, orgs and apps
    python main.py --create-app NAME    # also create an app and plan a deploy
"""

import argparse
import asyncio
import os

from dotenv import load_dotenv
from mcp import ClientSession
from mcp.client.streamable_http import streamablehttp_client

FLOO_MCP_URL = "https://api.getfloo.com/mcp"


async def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--create-app", metavar="NAME", help="create an app with this name")
    args = parser.parse_args()

    load_dotenv()
    floo_key = os.environ.get("FLOO_KEY")
    if not floo_key:
        raise SystemExit("Set FLOO_KEY in your environment or .env file first.")

    headers = {"Authorization": f"Bearer {floo_key}"}
    async with streamablehttp_client(FLOO_MCP_URL, headers=headers) as (read, write, _):
        async with ClientSession(read, write) as session:
            await session.initialize()

            tools = await session.list_tools()
            print(f"Floo exposes {len(tools.tools)} tools:")
            for tool in tools.tools:
                print(f"  - {tool.name}: {tool.description}")

            orgs = await session.call_tool("list_orgs", {})
            print("Orgs:", orgs.content)

            apps = await session.call_tool("list_apps", {})
            print("Apps:", apps.content)

            if args.create_app:
                app = await session.call_tool("create_app", {"name": args.create_app})
                print("Created app:", app.content)

                plan = await session.call_tool("plan_deploy", {"name": args.create_app})
                print("Deploy plan:", plan.content)

                deploys = await session.call_tool("list_deploys", {"name": args.create_app})
                print("Deploys:", deploys.content)


if __name__ == "__main__":
    asyncio.run(main())
