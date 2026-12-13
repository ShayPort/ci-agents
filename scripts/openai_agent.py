# port-registry:
#   collect: true
#   role: agent-code
#   linked_workflow: .github/workflows/collect-openai-agents-sdk.yml
#   why: Imports Agent and Runner from openai-agents.
# Shape-only mock.

import os
from agents import Agent, Runner


async def main() -> None:
    prompt = os.environ.get("PROMPT", "No prompt")
    agent = Agent(
        name="CI coding agent",
        instructions="You work in GitHub Actions. Change the repository and open a pull request.",
    )
    result = await Runner.run(agent, prompt)
    print(result.final_output)


if __name__ == "__main__":
    import asyncio

    asyncio.run(main())
