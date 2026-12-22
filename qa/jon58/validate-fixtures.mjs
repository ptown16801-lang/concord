#!/usr/bin/env node

import assert from 'node:assert/strict';
import { createHash } from 'node:crypto';
import { readFile, readdir } from 'node:fs/promises';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';

const root = dirname(fileURLToPath(import.meta.url));
const fixtureRoot = join(root, 'fixtures');
const manifest = JSON.parse(await readFile(join(fixtureRoot, 'manifest.json'), 'utf8'));

assert.equal(manifest.fixturePack, 'jon58-adversarial');
assert.match(manifest.version, /^\d+\.\d+\.\d+$/);
assert.equal(typeof manifest.seed, 'string');
assert.ok(manifest.seed.length > 0);
assert.equal(manifest.integrationStatus, 'ADAPTER_PENDING');
assert.ok(Array.isArray(manifest.files) && manifest.files.length > 0);
assert.equal(new Set(manifest.files).size, manifest.files.length, 'manifest files must be unique');

const actualJson = (await readdir(fixtureRoot))
  .filter((name) => name.endsWith('.json') && name !== 'manifest.json')
  .sort();
assert.deepEqual([...manifest.files].sort(), actualJson, 'manifest must enumerate every fixture JSON file');

const cases = [];
const digest = createHash('sha256');
let thresholdCount = 0;

for (const file of manifest.files) {
  const raw = await readFile(join(fixtureRoot, file), 'utf8');
  const parsed = JSON.parse(raw);
  assert.ok(Array.isArray(parsed) && parsed.length > 0, `${file} must contain a non-empty array`);
  digest.update(file).update('\0').update(raw).update('\0');
  for (const fixture of parsed) cases.push({ file, fixture });
}

const permutationCases = ['BALLOT-DISPLAY-ORDER-INVARIANT', 'BALLOT-DISPLAY-ID-REMAP', 'BALLOT-DISPLAY-ELIGIBILITY-CHANGE'];
for (const id of permutationCases) {
  const entry = cases.find((candidate) => candidate.fixture.id === id);
  assert.ok(entry, `required permutation case ${id} is missing`);
  assert.equal(entry.file, 'display-permutations.json', `required permutation case ${id} must be in display-permutations.json`);
  assert.ok(isPlainObject(entry.fixture.permutation), `required permutation case ${id} must have permutation data`);
}
const remapCase = cases.find((candidate) => candidate.fixture.id === 'BALLOT-DISPLAY-ID-REMAP').fixture;
assert.ok(Array.isArray(remapCase.permutation.displayIds), 'required permutation case BALLOT-DISPLAY-ID-REMAP must keep its displayIds maps');

const ids = new Set();
for (const { file, fixture } of cases) {
  const label = `${file}:${fixture.id ?? '<missing-id>'}`;
  assert.match(fixture.id, /^[A-Z][A-Z0-9-]+$/, `${label} has an invalid ID`);
  assert.ok(!ids.has(fixture.id), `${label} duplicates a fixture ID`);
  ids.add(fixture.id);
  assert.equal(typeof fixture.sourceRule, 'string', `${label} needs an exact source rule`);
  assert.match(fixture.sourceRule, /JON-58/, `${label} must anchor its rule to JON-58`);
  assert.ok(isPlainObject(fixture.initialState), `${label} needs an initial state object`);
  assert.ok(Array.isArray(fixture.schedule) && fixture.schedule.length > 0, `${label} needs a schedule`);
  assert.ok(isPlainObject(fixture.expected), `${label} needs an expected result`);
  assert.ok(
    fixture.expected.status === 'DEFINED' || fixture.expected.status === 'ADAPTER_PENDING',
    `${label} expected status must be explicit`,
  );
  assert.ok(
    Array.isArray(fixture.adapterObserves) && fixture.adapterObserves.length > 0,
    `${label} needs adapter observations`,
  );

  let previousStep = 0;
  for (const item of fixture.schedule) {
    assert.ok(Number.isSafeInteger(item.step) && item.step > 0, `${label} schedule steps must be positive integers`);
    assert.ok(item.step >= previousStep, `${label} schedule must be ordered`);
    assert.ok(item.mode === 'ordered' || item.mode === 'concurrent', `${label} has an invalid schedule mode`);
    assert.equal(typeof item.operation, 'string', `${label} schedule item needs an operation`);
    if (item.mode === 'concurrent') assert.equal(typeof item.group, 'string', `${label} concurrent item needs a group`);
    previousStep = item.step;
  }

  if (fixture.expected.snapshot) validateSnapshot(fixture, label);
  if (fixture.permutation !== undefined) validatePermutation(fixture, label);
  for (const vector of fixture.expected.thresholdVectors ?? []) {
    validateThreshold(vector, label);
    thresholdCount += 1;
  }
}

assert.equal(cases.length, 22, 'fixture count changed; review coverage and update this assertion intentionally');
assert.equal(thresholdCount, 13, 'threshold vector count changed; review exact arithmetic coverage intentionally');

console.log(`PASS ${manifest.fixturePack}@${manifest.version}`);
console.log(`Validated ${cases.length} fixtures and ${thresholdCount} exact-threshold vectors.`);
console.log(`Seed: ${manifest.seed}`);
console.log(`Fixture SHA-256: ${digest.digest('hex')}`);
console.log('Integration status: ADAPTER_PENDING / PRODUCTION_INTEGRATION_NOT_RUN');

function validateSnapshot(fixture, label) {
  const { B, U, D } = fixture.expected.snapshot;
  assert.ok(Array.isArray(B) && Array.isArray(U), `${label} snapshot B and U must be arrays`);
  assert.equal(new Set(B).size, B.length, `${label} B identities must be unique`);
  assert.equal(new Set(U).size, U.length, `${label} U identities must be unique`);
  assert.deepEqual(B, [...B].sort(), `${label} B must be canonically sorted`);
  assert.deepEqual(U, [...U].sort(), `${label} U must be canonically sorted`);
  assert.ok(B.every((identity) => !U.includes(identity)), `${label} B and U must be disjoint`);
  assert.equal(D, B.length + U.length, `${label} must satisfy D = |B| + |U|`);
  assert.ok([...B, ...U].every((identity) => identity.startsWith('synthetic-')), `${label} must use synthetic identities`);
  if (Array.isArray(fixture.initialState.openingRoll)) {
    const openingRoll = new Set(fixture.initialState.openingRoll);
    assert.ok([...B, ...U].every((identity) => openingRoll.has(identity)), `${label} B and U must come from the opening roll`);
  }
}

function validateThreshold(vector, label) {
  assert.equal(typeof vector.name, 'string', `${label} threshold vector needs a name`);
  assert.ok(Number.isSafeInteger(vector.yesVotes) && vector.yesVotes >= 0, `${label}:${vector.name} invalid YES count`);
  assert.ok(Number.isSafeInteger(vector.D) && vector.D >= 0, `${label}:${vector.name} invalid D`);
  assert.ok(vector.yesVotes <= vector.D, `${label}:${vector.name} YES cannot exceed D`);
  assert.equal(typeof vector.passes, 'boolean', `${label}:${vector.name} needs an expected result`);

  let actual;
  if (vector.D === 0) {
    actual = false;
  } else if (vector.kind === 'fraction') {
    assert.ok(Number.isSafeInteger(vector.numerator) && vector.numerator > 0, `${label}:${vector.name} invalid numerator`);
    assert.ok(Number.isSafeInteger(vector.denominator) && vector.denominator > 0, `${label}:${vector.name} invalid denominator`);
    actual = BigInt(vector.yesVotes) * BigInt(vector.denominator) >= BigInt(vector.D) * BigInt(vector.numerator);
  } else if (vector.kind === 'strict-majority') {
    actual = BigInt(vector.yesVotes) * 2n > BigInt(vector.D);
  } else if (vector.kind === 'unanimity') {
    actual = vector.yesVotes === vector.D;
  } else {
    assert.fail(`${label}:${vector.name} has an unknown threshold kind`);
  }
  assert.equal(actual, vector.passes, `${label}:${vector.name} exact result differs`);
}

function validatePermutation(fixture, label) {
  const p = fixture.permutation;
  const choices = ['YES', 'NO', 'ABSTAIN'];
  assert.ok(isPlainObject(p), `${label} permutation must be an object`);
  assert.match(fixture.sourceRule, /JON-446/, `${label} permutation case must name JON-446`);
  const openingRoll = fixture.initialState.openingRoll;
  assert.ok(Array.isArray(openingRoll), `${label} permutation case needs an opening roll`);

  assert.ok(Array.isArray(p.displayOrders) && p.displayOrders.length === 6, `${label} needs exactly six display orders`);
  for (const order of p.displayOrders) {
    assert.ok(Array.isArray(order), `${label} display order must be an array`);
    assert.deepEqual([...order].sort(), [...choices].sort(), `${label} display order must be a permutation of YES, NO, ABSTAIN`);
  }
  assert.equal(new Set(p.displayOrders.map((order) => order.join(','))).size, 6, `${label} display orders must be distinct`);

  assert.ok(isPlainObject(p.votes) && Object.keys(p.votes).length > 0, `${label} needs typed votes`);
  for (const [identity, choice] of Object.entries(p.votes)) {
    assert.ok(openingRoll.includes(identity), `${label} voter ${identity} must be in the opening roll`);
    assert.ok(choices.includes(choice), `${label} voter ${identity} has an invalid choice`);
  }

  const hasDisplayIds = p.displayIds !== null && p.displayIds !== undefined;
  if (hasDisplayIds) {
    assert.ok(
      Array.isArray(p.displayIds) && p.displayIds.length === p.displayOrders.length,
      `${label} displayIds needs one map per display order`,
    );
    const displayed = new Set(p.displayIds.flatMap((map) => Object.keys(map)));
    const remapped = [...displayed].some(
      (id) => new Set(p.displayIds.map((map) => map[id]).filter((value) => value !== undefined)).size > 1,
    );
    assert.ok(remapped, `${label} at least two orders must map one displayed ID to different identities`);
    const { B, U } = fixture.expected.snapshot;
    assert.ok([...B, ...U].every((identity) => !displayed.has(identity)), `${label} displayed IDs must not appear in B or U`);
  }

  assert.ok(
    Array.isArray(p.positionBallots) && p.positionBallots.length === p.displayOrders.length,
    `${label} needs one position ballot map per display order`,
  );
  const rawCounts = new Set();
  p.displayOrders.forEach((order, index) => {
    const ballot = p.positionBallots[index];
    const orderLabel = `${label} order ${index}`;
    assert.ok(isPlainObject(ballot), `${orderLabel} position ballot must be an object`);
    const idMap = hasDisplayIds ? p.displayIds[index] : null;
    if (idMap) {
      assert.ok(isPlainObject(idMap), `${orderLabel} displayIds entry must be an object`);
      assert.deepEqual(Object.keys(idMap).sort(), Object.keys(ballot).sort(), `${orderLabel} every displayed ID needs a mapping`);
      assert.equal(new Set(Object.values(idMap)).size, Object.keys(idMap).length, `${orderLabel} displayed IDs must map to distinct identities`);
    }
    const counts = [0, 0, 0];
    const decoded = {};
    for (const [key, position] of Object.entries(ballot)) {
      assert.ok(Number.isInteger(position) && position >= 0 && position <= 2, `${orderLabel} position must be 0, 1 or 2`);
      counts[position] += 1;
      const identity = idMap ? idMap[key] : key;
      assert.ok(!(identity in decoded), `${orderLabel} ${identity} has more than one ballot`);
      decoded[identity] = order[position];
    }
    rawCounts.add(counts.join(','));
    assert.deepEqual(sortKeys(decoded), sortKeys(p.votes), `${orderLabel} decoded choices must equal typed votes`);
    const tally = { YES: 0, NO: 0, ABSTAIN: 0 };
    for (const choice of Object.values(decoded)) tally[choice] += 1;
    assert.deepEqual(tally, p.expectedTally, `${orderLabel} tally must equal expectedTally`);
    if (idMap) {
      assert.deepEqual(Object.keys(decoded).sort(), fixture.expected.snapshot.B, `${orderLabel} resolved B must equal expected B`);
    }
  });
  assert.ok(rawCounts.size > 1, `${label} raw position counts must differ between at least two orders`);

  assert.ok(Array.isArray(p.eligibleAtClose), `${label} needs eligibleAtClose`);
  const B = Object.keys(p.votes).sort();
  const U = p.eligibleAtClose.filter((identity) => openingRoll.includes(identity) && !B.includes(identity)).sort();
  assert.deepEqual(B, fixture.expected.snapshot.B, `${label} B must equal the sorted voters`);
  assert.deepEqual(U, fixture.expected.snapshot.U, `${label} U must equal eligible-at-close nonvoters`);
  assert.equal(fixture.expected.snapshot.D, B.length + U.length, `${label} must satisfy D = |B| + |U|`);
}

function sortKeys(object) {
  return Object.fromEntries(Object.entries(object).sort(([a], [b]) => (a < b ? -1 : a > b ? 1 : 0)));
}

function isPlainObject(value) {
  return value !== null && typeof value === 'object' && !Array.isArray(value);
}
