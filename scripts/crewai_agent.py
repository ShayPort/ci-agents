# port-registry:
#   collect: true
#   role: agent-code
#   linked_workflow: .github/workflows/collect-crewai.yml
#   why: Imports crewai.Agent and Crew.
# Shape-only mock.

import os
from crewai import Agent, Crew, Task


def main() -> None:
    planner = Agent(
        role="Planner",
        goal="List the top three repository tasks for today",
        backstory="You plan work for a software team.",
    )
    task = Task(
        description="Read recent issues and write a short plan.",
        expected_output="A Markdown list of three tasks.",
        agent=planner,
    )
    crew = Crew(agents=[planner], tasks=[task])
    print(crew.kickoff())
    print("token present:", bool(os.environ.get("OPENAI_API_KEY")))


if __name__ == "__main__":
    main()
