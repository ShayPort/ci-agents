# port-registry:
#   collect: true
#   role: agent-code
#   linked_workflow: .github/workflows/collect-python-claude-sdk.yml
#   why: Python entry script. Imports claude_agent_sdk.
# Shape-only mock. Confirmed package name: claude-agent-sdk.

from claude_agent_sdk import query
import os


async def main() -> None:
    prompt = os.environ.get("PROMPT", "No prompt")
    async for message in query(
        prompt=prompt,
        options={
            "allowed_tools": ["Read", "Edit", "Bash"],
            "max_turns": 20,
            "setting_sources": ["project"],
        },
    ):
        print(message)


if __name__ == "__main__":
    import asyncio

    asyncio.run(main())
