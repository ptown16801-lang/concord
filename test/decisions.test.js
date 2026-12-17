import test from 'node:test';
import assert from 'node:assert/strict';
import { mkdtempSync, writeFileSync, rmSync, mkdirSync, copyFileSync, readFileSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
import { execFileSync } from 'node:child_process';
import { validate, generateSummary, digest, validateDisposition, preflight } from '../scripts/decisions.mjs';
const source = { S: {location:'owner message',version:'1',date:'Unavailable: archival date',classification:'owner acceptance',scope:'test',relationship:'original',snapshot:'source.md',sha256:digest('evidence')} };
function entry(id='CON-001',status='Accepted',supersedes='None') {return `<a id="${id}"></a>\n### ${id} — Example\n\n- Status: ${status}\n- Scope: Test\n- Acceptance: Owner message\n- Acceptance date: Unavailable: original timestamp missing\n- Sources: [S](source.md)\n- Supersedes: ${supersedes}\n- Implementation: Not implemented\n- Verification: Evidence only\n- Rationale: Example\n\nOperative wording.\n`;}
test('allows explicit unavailable historical date without inventing one',()=>assert.deepEqual(validate(entry(),source),[]));
test('rejects duplicate/malformed IDs and malformed heading',()=>{
 assert.match(validate(entry()+entry(),source).join(),/Duplicate ID/);
 assert.match(validate(entry('CON-1'),source).join(),/Malformed ID/);
 assert.match(validate(entry('CON-['),source).join(),/Malformed ID/);
 assert.match(validate(entry().replace(' — ',' - '),source).join(),/Malformed decision heading/);
});
test('rejects status, missing source/acceptance fields and unsupported acceptance',()=>{
 for (const [text,reason] of [[entry('CON-001','Done'),'invalid status'],[entry().replace('- Sources: [S](source.md)',''),'missing Sources'],[entry().replace('- Acceptance: Owner message','- Acceptance: Unavailable: no approval'),'without acceptance'],[entry().replace('[S](source.md)','[MISSING](source.md)'),'unknown source']]) assert.ok(validate(text,source).some(e=>e.includes(reason)));
});
test('rejects dangling supersession, live target and cycles',()=>{
 assert.match(validate(entry('CON-001','Accepted','CON-999'),source).join(),/unknown supersession/);
 assert.match(validate(entry('CON-001','Accepted','CON-002')+entry('CON-002'),source).join(),/non-Superseded/);
 assert.match(validate(entry('CON-001','Superseded','CON-002')+entry('CON-002','Superseded','CON-001'),source).join(),/cycle/);
});
test('checks local links, snapshot digests and stable anchors',()=>{
 const root=mkdtempSync(join(tmpdir(),'decisions-links-'));
 try {writeFileSync(join(root,'source.md'),'evidence');assert.deepEqual(validate(entry(),source,root),[]);
 assert.match(validate(entry()+'[bad](missing.md)',source,root).join(),/Broken local link/);
 assert.match(validate(entry()+'[bad](#CON-999)',source,root).join(),/Broken decision reference/);
 assert.match(validate(entry()+'[bad](DECISIONS.md#CON-999)',source,root).join(),/Broken decision reference/);
 assert.deepEqual(validate(entry()+'[summary](CURRENT_DECISIONS.md)',source,root,{allowMissingSummary:true}),[]);
 assert.match(validate(entry()+'[summary](CURRENT_DECISIONS.md)',source,root).join(),/Broken local link/);
 writeFileSync(join(root,'source.md'),'altered');assert.match(validate(entry(),source,root).join(),/digest mismatch/);
 assert.match(validate(entry().replace('<a id="CON-001"></a>',''),source).join(),/missing stable anchor/);
 } finally {rmSync(root,{recursive:true,force:true});}
});
test('summary is deterministic and changes even for body-only edits',()=>{
 assert.equal(generateSummary(entry()),generateSummary(entry()));
 assert.notEqual(generateSummary(entry()),generateSummary(entry().replace('Operative wording.','Changed rule.')));
 assert.ok(generateSummary(entry()).includes(digest(entry())));
});
test('PR disposition requires exactly one explicit choice and valid IDs',()=>{
 const ids=new Set(['CON-001']);
 assert.deepEqual(validateDisposition('Decision impact: No decision change',ids),[]);
 assert.deepEqual(validateDisposition('Decision impact: Updated CON-001',ids),[]);
 for(const body of ['', 'Decision impact: Updated CON-999','Decision impact: Updated CON-001, CON-001','Decision impact: <choose>', 'Decision impact: No decision change\nDecision impact: Updated CON-001']) assert.ok(validateDisposition(body,ids).length);
});
test('preserves recovered workflow IDs across master, summary and PR disposition',()=>{
 const id='CONCORD-WF-002';
 assert.deepEqual(validate(entry(id),source),[]);
 assert.ok(generateSummary(entry(id)).includes(`DECISIONS.md#${id}`));
 assert.deepEqual(validateDisposition(`Decision impact: Updated CON-001, ${id}`,new Set(['CON-001',id])),[]);
 for(const bad of ['CONCORD-WF-2','OTHER-WF-002',`${id},CON-001`,`${id}, ${id}`]) {
  assert.ok(validateDisposition(`Decision impact: Updated ${bad}`,new Set([id,'CON-001',bad])).length);
 }
 assert.match(validate(entry('CONCORD-WF-2'),source).join(),/Malformed ID/);
});
test('preflight rejects moved HEAD and moved canonical reference; offline is explicit',()=>{
 const root=mkdtempSync(join(tmpdir(),'decisions-git-'));
 const git=(...a)=>execFileSync('git',a,{cwd:root,encoding:'utf8',stdio:['ignore','pipe','pipe']}).trim();
 try {git('init','-b','test');git('config','user.name','Decision Test');git('config','user.email','test@example.invalid');writeFileSync(join(root,'a'),'a');git('add','a');git('commit','-m','one');const first=git('rev-parse','HEAD');git('update-ref','refs/remotes/origin/Develo',first);
 assert.match(preflight(root,first,first,true),/OFFLINE/);
 assert.throws(()=>preflight(root,'0'.repeat(40),first,true),/HEAD moved/);
 assert.throws(()=>preflight(root,first,'0'.repeat(40),true),/Canonical tracking revision moved/);
 assert.throws(()=>preflight(root,'short',first,true),/full/);
 } finally {rmSync(root,{recursive:true,force:true});}
});

test('CLI regenerates a missing summary and rejects body drift and missing PR disposition',()=>{
 const root=mkdtempSync(join(tmpdir(),'decisions-cli-'));
 const run=(...args)=>execFileSync(process.execPath,[join(root,'scripts/decisions.mjs'),...args],{stdio:['ignore','pipe','pipe'],encoding:'utf8'});
 try {
  mkdirSync(join(root,'scripts'));mkdirSync(join(root,'docs/decisions'),{recursive:true});
  copyFileSync(new URL('../scripts/decisions.mjs',import.meta.url),join(root,'scripts/decisions.mjs'));
  const slim=`<a id="CON-001"></a>\n### CON-001 — Example\n\n- Status: Accepted\n- Scope: Test\n- Supersedes: None\n\nOperative wording.\n`;
  const prov=`<a id="CON-001"></a>\n### CON-001 — Example\n\n- Acceptance: Owner message\n- Acceptance date: 2026-12-17\n- Sources: [S](source.md)\n- Implementation: None\n- Verification: Evidence only\n- Rationale: Example\n`;
  writeFileSync(join(root,'source.md'),'evidence');
  writeFileSync(join(root,'docs/decisions/sources.json'),JSON.stringify(source));
  writeFileSync(join(root,'DECISIONS.md'),slim+'[summary](CURRENT_DECISIONS.md)');
  assert.throws(()=>run('generate'),e=>e.status===1&&/Missing DECISION-LEDGER/.test(e.stderr));
  writeFileSync(join(root,'DECISION-LEDGER.md'),'');
  assert.throws(()=>run('check'),e=>e.status===1&&/has no records/.test(e.stderr));
  writeFileSync(join(root,'DECISION-LEDGER.md'),prov);
  run('generate');run('check');const initial=readFileSync(join(root,'CURRENT_DECISIONS.md'),'utf8');
  run('generate');assert.equal(readFileSync(join(root,'CURRENT_DECISIONS.md'),'utf8'),initial);
  writeFileSync(join(root,'DECISIONS.md'),slim.replace('Operative wording.','Changed rule.')+'[summary](CURRENT_DECISIONS.md)');
  assert.throws(()=>run('check'),e=>e.status===1);
  run('generate');run('check');
  writeFileSync(join(root,'DECISION-LEDGER.md'),prov.replace('Owner message','Owner chat'));
  assert.throws(()=>run('check'),e=>e.status===1); // ledger drift
  run('generate');run('check');
  writeFileSync(join(root,'event.json'),JSON.stringify({pull_request:{body:'No disposition'}}));
  assert.throws(()=>run('disposition',join(root,'event.json')),e=>e.status===1);
 } finally {rmSync(root,{recursive:true,force:true});}
});

test('splits entries between the slim master and the ledger',()=>{
 const full=entry('CON-002','Superseded');
 const slim=(id,sup='None')=>`<a id="${id}"></a>\n### ${id} — Example\n\n- Status: Accepted\n- Scope: Test\n- Supersedes: ${sup}\n\nOperative wording.\n`;
 const prov=id=>`<a id="${id}"></a>\n### ${id} — Example\n\n- Acceptance: Owner message\n- Acceptance date: 2026-12-17\n- Sources: [S](source.md)\n- Implementation: None\n- Verification: Evidence only\n- Rationale: Example\n`;
 assert.deepEqual(validate(slim('CON-001','CON-002'),source,undefined,{ledger:prov('CON-001')+full}),[]);
 assert.match(validate(slim('CON-001'),source,undefined,{ledger:''}).join(),/missing Acceptance/);
 assert.match(validate(entry(),source,undefined,{ledger:prov('CON-001')}).join(),/belongs in DECISION-LEDGER/);
 assert.match(validate(slim('CON-001'),source,undefined,{ledger:prov('CON-001')+'- Status: Accepted\n'}).join(),/repeated in DECISION-LEDGER/);
 assert.match(validate(slim('CON-001')+'[x](#CON-002)',source,undefined,{ledger:prov('CON-001')+full}).join(),/Broken decision reference CON-002/);
 assert.deepEqual(validate(slim('CON-001')+'[x](DECISION-LEDGER.md#CON-002)',source,undefined,{ledger:prov('CON-001')+full}),[]);
 assert.match(validate(slim('CON-001'),source,undefined,{ledger:prov('CON-001')+full+full}).join(),/Duplicate ID CON-002/);
});

test('rejects current decisions hidden in the ledger, duplicate or unanchored records and broken ledger links',()=>{
 const slim=id=>`<a id="${id}"></a>\n### ${id} — Example\n\n- Status: Accepted\n- Scope: Test\n- Supersedes: None\n\nOperative wording.\n`;
 const prov=(id,anchor=true)=>`${anchor?`<a id="${id}"></a>\n`:''}### ${id} — Example\n\n- Acceptance: Owner message\n- Acceptance date: 2026-12-17\n- Sources: [S](source.md)\n- Implementation: None\n- Verification: Evidence only\n- Rationale: Example\n`;
 assert.match(validate(slim('CON-001'),source,undefined,{ledger:prov('CON-001')+entry('CON-002')}).join(),/CON-002 with status Accepted must be in DECISIONS.md/);
 assert.match(validate('',source,undefined,{ledger:entry('CON-002','Superseded')}).join(),/No current decisions/);
 const half=`<a id="CON-001"></a>\n### CON-001 — Example\n\n- Acceptance: Owner message\n- Acceptance date: 2026-12-17\n- Sources: [S](source.md)\n`;
 const rest=`<a id="CON-001"></a>\n### CON-001 — Example\n\n- Implementation: None\n- Verification: Evidence only\n- Rationale: Example\n`;
 assert.match(validate(slim('CON-001'),source,undefined,{ledger:half+rest}).join(),/Duplicate ID CON-001/);
 assert.match(validate(slim('CON-001'),source,undefined,{ledger:prov('CON-001',false)}).join(),/missing stable anchor in DECISION-LEDGER/);
 assert.match(validate(slim('CON-001')+'[x](./DECISIONS.md#CON-007)',source,undefined,{ledger:prov('CON-001')}).join(),/Broken decision reference CON-007/);
 assert.match(validate(slim('CON-001')+'[x](docs/../DECISIONS.md#CON-007)',source,undefined,{ledger:prov('CON-001')}).join(),/Broken decision reference CON-007/);
 assert.match(validate(slim('CON-001')+'<a id="CON-001"></a>\n',source,undefined,{ledger:prov('CON-001')}).join(),/Duplicate anchor CON-001 in DECISIONS.md/);
 assert.match(validate(slim('CON-001')+'[x](#CONCORD-WF-999)',source,undefined,{ledger:prov('CON-001')}).join(),/Broken decision reference CONCORD-WF-999/);
 assert.notEqual(generateSummary(slim('CON-001'),prov('CON-001')),generateSummary(slim('CON-001'),prov('CON-001').replace('Example\n\n- Acceptance','Example\n\n- Acceptance').replace('Owner message','Owner chat')));
});

test('rejects provenance attached to the wrong entry and non-current entries in the master',()=>{
 const slim=(id,title='Example',status='Accepted')=>`<a id="${id}"></a>\n### ${id} — ${title}\n\n- Status: ${status}\n- Scope: Test\n- Supersedes: None\n\nOperative wording.\n`;
 const prov=(id,title='Example')=>`<a id="${id}"></a>\n### ${id} — ${title}\n\n- Acceptance: Owner message\n- Acceptance date: 2026-12-17\n- Sources: [S](source.md)\n- Implementation: None\n- Verification: Evidence only\n- Rationale: Example\n`;
 assert.deepEqual(validate(slim('CON-001','One')+slim('CON-002','Two'),source,undefined,{ledger:prov('CON-001','One')+prov('CON-002','Two')}),[]);
 assert.match(validate(slim('CON-001','One')+slim('CON-002','Two'),source,undefined,{ledger:prov('CON-002','One')+prov('CON-001','Two')}).join(),/ledger title does not match/);
 assert.match(validate(slim('CON-001'),source,undefined,{ledger:'<a id="CON-001"></a>\n\n'+prov('CON-001').replace('<a id="CON-001"></a>\n','')}).join(),/missing stable anchor in DECISION-LEDGER/);
 assert.match(validate(slim('CON-001','Example','Proposed'),source,undefined,{ledger:prov('CON-001')}).join(),/status Proposed belongs in DECISION-LEDGER/);
 assert.deepEqual(validate(slim('CON-001').replaceAll('\n','\r\n'),source,undefined,{ledger:prov('CON-001').replaceAll('\n','\r\n')}),[]);
});
