import assert from "node:assert/strict";
import { spawnSync } from "node:child_process";
import { cpSync, mkdtempSync, readFileSync, rmSync, writeFileSync } from "node:fs";
import { tmpdir } from "node:os";
import { join } from "node:path";
import { fileURLToPath } from "node:url";
import { test } from "node:test";

const validator = fileURLToPath(new URL("../qa/jon58/validate-fixtures.mjs", import.meta.url));

test("JON-58 fixture validator passes", () => {
  const result = spawnSync(process.execPath, [validator], { encoding: "utf8" });
  assert.equal(result.status, 0, `validator exited ${result.status}\n${result.stdout}\n${result.stderr}`);
  assert.match(result.stdout, /Validated 22 fixtures and 13 exact-threshold vectors/);
});

const qaRoot = fileURLToPath(new URL("../qa/jon58/", import.meta.url));
const permutationIds = ["BALLOT-DISPLAY-ORDER-INVARIANT", "BALLOT-DISPLAY-ID-REMAP", "BALLOT-DISPLAY-ELIGIBILITY-CHANGE"];

// Runs the validator against a throwaway copy of the pack so the real fixtures are never touched.
function validateMutated(mutate) {
  const dir = mkdtempSync(join(tmpdir(), "jon58-"));
  try {
    cpSync(qaRoot, dir, { recursive: true });
    const fixtures = join(dir, "fixtures");
    const read = (name) => JSON.parse(readFileSync(join(fixtures, name), "utf8"));
    const files = { "display-permutations.json": read("display-permutations.json"), "ballots.json": read("ballots.json") };
    mutate(files);
    for (const [name, data] of Object.entries(files)) writeFileSync(join(fixtures, name), JSON.stringify(data, null, 2));
    return spawnSync(process.execPath, [join(dir, "validate-fixtures.mjs")], { encoding: "utf8" });
  } finally {
    rmSync(dir, { recursive: true, force: true });
  }
}

const find = (files, id) => files["display-permutations.json"].find((fixture) => fixture.id === id);

function assertRejected(mutate, pattern) {
  const result = validateMutated(mutate);
  assert.notEqual(result.status, 0, "validator must reject the mutated pack");
  assert.match(result.stderr, pattern);
}

test("JON-58 fixture copy with no mutation passes", () => {
  const result = validateMutated(() => {});
  assert.equal(result.status, 0, `${result.stdout}\n${result.stderr}`);
  assert.match(result.stdout, /Validated 22 fixtures and 13 exact-threshold vectors/);
});

for (const id of permutationIds) {
  test(`JON-58 validator rejects ${id} without permutation data`, () => {
    assertRejected((files) => delete find(files, id).permutation, new RegExp(`${id} must have permutation data`));
  });

  test(`JON-58 validator rejects ${id} with null permutation data`, () => {
    assertRejected((files) => { find(files, id).permutation = null; }, new RegExp(`${id} must have permutation data`));
  });

  test(`JON-58 validator rejects a missing ${id}`, () => {
    assertRejected((files) => {
      files["display-permutations.json"] = files["display-permutations.json"].filter((fixture) => fixture.id !== id);
    }, new RegExp(`${id} is missing`));
  });

  test(`JON-58 validator rejects ${id} moved out of display-permutations.json`, () => {
    assertRejected((files) => {
      const moved = find(files, id);
      files["display-permutations.json"] = files["display-permutations.json"].filter((fixture) => fixture !== moved);
      files["ballots.json"].push(moved);
    }, new RegExp(`${id} must be in display-permutations.json`));
  });
}

test("JON-58 validator rejects all three cases without permutation data", () => {
  assertRejected((files) => {
    for (const id of permutationIds) delete find(files, id).permutation;
  }, /must have permutation data/);
});

test("JON-58 validator rejects the ID-remap case without its displayIds maps", () => {
  for (const lose of [(p) => { p.displayIds = null; }, (p) => { delete p.displayIds; }]) {
    assertRejected((files) => lose(find(files, "BALLOT-DISPLAY-ID-REMAP").permutation), /must keep its displayIds maps/);
  }
});
