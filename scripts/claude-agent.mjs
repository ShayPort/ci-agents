// port-registry:
//   collect: true
//   role: agent-code
//   linked_workflow: .github/workflows/collect-claude-sdk.yml
//   why: Entry script. Imports @anthropic-ai/claude-agent-sdk. Registry must follow the run: path.
// This file is a shape-only mock. It does not call the network in this repository.

import { query } from "@anthropic-ai/claude-agent-sdk";

const task = process.env.COMMENT ?? "No comment body";
const prNumber = process.env.PR_NUMBER ?? "unknown";

for await (const msg of query({
  prompt: `Do this on PR #${prNumber}: ${task}`,
  options: {
    allowedTools: ["Read", "Edit", "Bash", "Write"],
    maxTurns: 20,
    settingSources: ["project"],
    mcpServers: {
      github: {
        command: "npx",
        args: ["-y", "@modelcontextprotocol/server-github"],
      },
    },
  },
})) {
  if (msg.type === "result") {
    console.log(msg.result);
  }
}
