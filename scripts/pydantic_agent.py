# port-registry:
#   collect: true
#   role: agent-code
#   linked_workflow: .github/workflows/collect-pydantic-ai.yml
#   why: Imports pydantic_ai.Agent.
# Shape-only mock.

import os
from pydantic_ai import Agent


def main() -> None:
    prompt = os.environ.get("PROMPT", "No prompt")
    agent = Agent(
        "openai:gpt-4o",
        system_prompt="You are a coding agent in CI.",
    )
    result = agent.run_sync(prompt)
    print(result.output)


if __name__ == "__main__":
    main()
