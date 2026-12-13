import assert from "node:assert/strict";
import { readdir, readFile } from "node:fs/promises";
import { describe, it } from "node:test";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const root = join(dirname(fileURLToPath(import.meta.url)), "..");
const workflowsDir = join(root, ".github", "workflows");

async function workflowFiles() {
  const names = await readdir(workflowsDir);
  return names.filter((name) => name.endsWith(".yml") || name.endsWith(".yaml"));
}

describe("port-registry comments", () => {
  it("marks collect workflows as collect: true", async () => {
    const files = await workflowFiles();
    const collect = files.filter(
      (name) => name.startsWith("collect-") || name === "copilot-setup-steps.yml",
    );
    assert.ok(collect.length >= 10, "expected many collect workflows");
    for (const name of collect) {
      const text = await readFile(join(workflowsDir, name), "utf8");
      assert.match(text, /collect:\s*true/, `${name} must say collect: true`);
    }
  });

  it("marks ignore workflows as collect: false", async () => {
    const files = await workflowFiles();
    const ignore = files.filter((name) => name.startsWith("ignore-"));
    assert.ok(ignore.length >= 10, "expected many ignore workflows");
    for (const name of ignore) {
      const text = await readFile(join(workflowsDir, name), "utf8");
      assert.match(text, /collect:\s*false/, `${name} must say collect: false`);
      assert.doesNotMatch(
        text,
        /anthropics\/claude-code-action|openai\/codex-action|Factory-AI\/droid-action|run-gemini-cli|jules-invoke/,
        `${name} must not use an agent action`,
      );
    }
  });
});
