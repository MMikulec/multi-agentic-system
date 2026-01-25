import os
import asyncio

from agents import Agent, Runner, set_default_openai_api
from agents.mcp import MCPServerStdio
from dotenv import load_dotenv


load_dotenv(override=True)
set_default_openai_api(os.getenv("OPENAI_API_KEY"))

async def main() -> None:

    async with MCPServerStdio(
        name="Codex CLI",
        params={
            "command": "codex",
            "args": ["mcp-server"],
        },
        # Generous timeout so you can watch it work locally (first npx run can be slow).
        client_session_timeout_seconds=3600,
    ) as codex_mcp_server:
        agent = Agent(
            name="codex-mcp-hello",
            instructions=(
                "You are a careful coding assistant. Follow the user's rules exactly.\n"
                "When creating files, call Codex MCP with {\"approval-policy\":\"never\",\"sandbox\":\"workspace-write\"}."
            ),
            model="gpt-5-mini",
            mcp_servers=[codex_mcp_server],
        )

        result = await Runner.run(agent, "Create a FastAPI application in the scratch folder that will stream the current time on the /time endpoint. After creating the files, just output DONE.")
        print(result.final_output)


if __name__ == "__main__":
    asyncio.run(main())