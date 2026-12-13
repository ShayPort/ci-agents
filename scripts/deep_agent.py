# port-registry:
#   collect: true
#   role: agent-code
#   linked_workflow: .github/workflows/collect-deep-agents.yml
#   why: Imports deepagents. Closest open-source match to the Claude Agent SDK.
# Shape-only mock. Confirmed package name: deepagents.

import os
from deepagents import create_deep_agent


def main() -> None:
    prompt = os.environ.get("PROMPT", "No prompt")
    agent = create_deep_agent(
        tools=[],
        instructions="You are a coding agent in CI. Use skills from SKILL.md when needed.",
    )
    result = agent.invoke({"messages": [{"role": "user", "content": prompt}]})
    print(result)


if __name__ == "__main__":
    main()
