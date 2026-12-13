// port-registry:
//   collect: true
//   role: agent-code
//   linked_workflow: .github/workflows/collect-vercel-ai-sdk.yml
//   why: Imports ToolLoopAgent from the `ai` package (Vercel AI SDK).
// Shape-only mock. Confirmed package name: ai.

import { ToolLoopAgent } from "ai";

const task = process.env.COMMENT ?? "No comment body";

const agent = new ToolLoopAgent({
  model: "openai/gpt-4.1",
  instructions: "You are a coding agent in CI. Change files and open a pull request when asked.",
  maxSteps: 20,
});

const result = await agent.generate({ prompt: task });
console.log(result.text);
