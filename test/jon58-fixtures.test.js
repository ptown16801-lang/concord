import assert from "node:assert/strict";
import { spawnSync } from "node:child_process";
import { fileURLToPath } from "node:url";
import { test } from "node:test";

const validator = fileURLToPath(new URL("../qa/jon58/validate-fixtures.mjs", import.meta.url));

test("JON-58 fixture validator passes", () => {
  const result = spawnSync(process.execPath, [validator], { encoding: "utf8" });
  assert.equal(result.status, 0, `validator exited ${result.status}\n${result.stdout}\n${result.stderr}`);
  assert.match(result.stdout, /Validated 22 fixtures and 13 exact-threshold vectors/);
});
