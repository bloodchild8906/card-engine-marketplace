const assert=require('node:assert/strict');
const [scripts,projects]=JSON.parse(require('fs').readFileSync(0,'utf8'));
const reports={};
for(const [id,script] of Object.entries(scripts)){
  new Function(script);
  reports[id]=new Function(script.split('// UI')[0]+';return report')();
  assert.deepEqual(reports[id]({data:{}}),[]);
}
for(const [id,p] of Object.entries(projects)){
  assert.deepEqual(reports['card-audit'](p),[]);
  if(id==='harvest-market')continue;
  assert.equal(reports['print-list'](p).reduce((n,r)=>n+r[2],0),24);
  assert.equal(reports['translation-sheet'](p).length,16);
  assert.equal(reports['cost-curve'](p).length,8);
  assert.equal(reports['draw-odds'](p).length,8);
  if(id==='beacon-fleet')assert.equal(reports['draw-odds'](p).find(r=>r[2]===1)[4],'25.00%');
  assert.deepEqual(reports['deck-overlap'](p),[]);
}
const p=projects['beacon-fleet'], [first,second]=p.data.play.decks;
second.cards.push(first.cards[0]);
assert.equal(reports['deck-overlap'](p).length,2);
first.cards.push({id:'missing',count:0});
p.data.cards.cards[0].values.name='';
assert.equal(reports['card-audit'](p).length,3);
const csv=new Function(scripts['print-list'].split('function csv')[1].split('async function show')[0].replace(/^/,'return function csv'))();
assert.equal(csv([['=1','a"b']]),'"\'=1","a""b"\r\n');
console.log('Report checks passed');
