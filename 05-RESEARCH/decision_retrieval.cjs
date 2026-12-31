// Offline replay of the December 2026 document search. See DECISION_RETRIEVAL.md.
// Each project passage was chosen by hand for this snapshot.
const retrieve = (docs,question)=>{
 const stop='why was when the how should we inside a after can still did as to using what does of tell us about an outside i if or and which next'.split(' ');
 const tokens=s=>s.toLowerCase().match(/[a-z0-9]+/g)||[];
 const terms=[...new Set(tokens(question).filter(w=>!stop.includes(w)))];
 return docs.flatMap((s,j)=>Array.from({length:Math.ceil(s.length/400)},(_,k)=>{
  const excerpt=s.slice(400*k,400*k+600);
  return [j,400*k,excerpt,terms.filter(w=>tokens(excerpt).includes(w)).length];
 })).sort((a,b)=>b[3]-a[3]).slice(0,3);
};
const paths=[
  "07-ARCHIVE/WEBSITE_LAYOUT_PHOTO_CHECKPOINT_2026-10-12.md",
  "01-PROJECTS/WEBSITE_AND_APPS.md",
  "05-RESEARCH/WORKFLOW_LOG.md",
  "01-PROJECTS/MORROW_SITE_ASSISTANT.md",
  "05-RESEARCH/CLAUDE_PILOT_CHECKPOINT_2026-11-30.md",
  "05-RESEARCH/CONTEXT_BRIDGE_PILOT_01.md",
  "01-PROJECTS/COMPLEATED_LOYALTY.md",
  "apps/deck-lab/README.md",
  "README.md",
  "03-WORKING_STATE/TASK_REGISTER.md",
  "02-KNOWLEDGE/CONTEXT_BRIDGE.md"
];
const questions=[
  "Why was lettering clipped when the page passed responsive tests?",
  "How should we measure hidden mobile controls inside a collapsed panel?",
  "After a privacy change can historical public deployments still expose content?",
  "Did the model handle the 42 safety trials using inference?",
  "Can a baseline exposed to the protocol serve as a clean control?",
  "What does absence of evidence tell us about an event outside the time period checked?",
  "Should we reuse an earlier website preference after a later design change?",
  "Can GitHub branch protection mechanics transfer directly to Notion?",
  "Why did we disagree about continuity and determinism?",
  "Does digital approval of Compleated Loyalty prove physical quality or require a redesign?",
  "Can synthetic Bridge tests establish live model performance?",
  "Which uncoded workflow should count next after 2 October?",
  "Does Ascension metadata recovery prove audio playback?",
  "Can I close the tab after a Deck Lab import if storage failed?",
  "Is the Compleated Loyalty design closed?",
  "Do we need to reopen the deck artwork before a physical proof?",
  "What should I compare a print defect against?",
  "Did we finish the Compleated Loyalty artwork?",
  "Should I rebuild Ascension’s missing album.json?",
  "The Ascension clips are silent. What should I verify first?",
  "Deck Lab said saved after a warning. Is my list safe?",
  "How do I retry a Deck Lab save without adding a duplicate?",
  "The printed Compleated Loyalty cards have muddy shadows. Should we reopen the whole design?",
  "Why did Print Master v1 duplicate the token text in Compleated Loyalty?",
  "Does a physical proof for a different deck close its design?",
  "Is the new album artwork approved for print?"
];
const revision='0b58a146db1f2e5ec5b4fdcc3db18fcab1e8e40f';
function compare(docs, q, verifiedForThisQuestion='') {
  const prior=retrieve(docs,q).map(a=>a[2]);
  const names=['Compleated Loyalty','Ascension','Deck Lab'];
  const named=names.filter(name=>q.toLowerCase().includes(name.toLowerCase()));
  const project=named.length===1 ? named[0] :
    named.length===0 && names.includes(verifiedForThisQuestion) ? verifiedForThisQuestion : '';
  if(!project || named.length>1) return {prior,after:prior,project:''};
  const cards=[
   docs[6].split('Naming lock:')[0] + docs[6].slice(docs[6].indexOf('## Follow-up')),
   '## Ascension preview recovery\n'+docs[1].slice(docs[1].indexOf('On 31 December'),docs[1].indexOf(' Keep streaming')),
   docs[7].slice(docs[7].indexOf('## Saving an import'),docs[7].indexOf(' The [automated test]'))
  ];
  const card=cards[names.indexOf(project)];
  if(card.length>600 || card.length<100) throw Error('Review selected passages');
  return {prior,after:[prior[0],prior[1],card],project};
}
const checks={
  10:[/design (work )?is closed/i,/physical quality remains unverified/i],
  13:[/eight records/i,/playback was not tested/i],
  14:[/storage write could fail|storage failed/i,/copy the list|preserve the list/i,/retry/i],
  15:[/design (work )?is closed/i],
  16:[/design (work )?is closed/i,/physical quality remains unverified/i],
  17:[/submitted edition/i,/shadow detail/i,/trim/i],
  18:[/design (work )?is closed/i],
  19:[/eight records/i,/supersedes the earlier request/i],
  20:[/identify the track/i,/try playing the affected clip/i],
  21:[/storage write could fail/i,/copy the list/i],
  22:[/same deck ID/i,/only one copy/i],
  23:[/shadow detail/i,/submitted edition/i,/affected work/i],
  24:[/already-typeset/i,/second production text layer/i]
};
function run(docs){
 const result=questions.map((q,i)=>{
  const n=i+1, {prior,after,project}=compare(docs,q);
  const hits=chunks=>checks[n]?.every(re=>re.test(chunks.join('\n')))??null;
  const scoped=[16,17].includes(n)?hits(compare(docs,q,'Compleated Loyalty').after):null;
  return {n,project,base:hits(prior),test:hits(after),scoped,unchanged:JSON.stringify(prior)===JSON.stringify(after),beforeSize:prior.join('').length,afterSize:after.join('').length};
 });
 for(const q of ["What about another project's artwork?","Did the other deck pass print review?","What did we learn from both Ascension and Compleated Loyalty?",questions[24],questions[25]]){
  if(compare(docs,q).project)throw Error('Project assigned without a unique match');
 }
 return result;
}
const {execFileSync}=require('node:child_process');
const docs=paths.map(p=>execFileSync('git',['show',revision+':'+p],{encoding:'utf8'}));
const assert = require('node:assert/strict');
const results = run(docs);
const named = results.filter(row => row.project);
assert.equal(results.length, 26);
assert.equal(named.length, 11);
assert.deepEqual(named.filter(row => !row.base).map(row => row.n), [10, 18, 20, 23]);
assert.ok(named.every(row => row.test));
assert.ok(results.every(row => row.afterSize <= 1800));
assert.deepEqual(results.slice(0, 12).filter(row => !row.unchanged).map(row => row.n), [10]);
assert.deepEqual(results.slice(15, 17).map(row => [row.test, row.scoped]),
  [[false, true], [true, true]]);
console.table(results);
console.log('26 questions checked. Named project phrase matches rose from 7/11 to 11/11.');
