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
const sample=structuredClone(projects['clockwork-cup']);
const [motor,frame]=sample.data.play.decks;
motor.cards=[{...motor.cards[0],count:2},{...frame.cards[0],count:2}];
sample.data.play.decks=[motor];
const odds=reports['type-odds'](sample,2);
assert.deepEqual(odds[0].slice(4),['16.67%','66.67%','16.67%']);
assert.deepEqual(reports['type-odds'](sample,30)[0].slice(3),[4,'0.00%','0.00%','100.00%']);
const dealt=reports['hand-tester'](sample,30);
assert.equal(dealt.length,4);
assert.equal(dealt.filter(row=>row[3]===motor.cards[0].id).length,2);
motor.cards.push({...motor.cards[0],count:3});
assert.equal(reports['copy-limits'](sample,4)[0][4],1);
assert.equal(reports['stat-efficiency'](sample).length,8);
const saved=structuredClone(sample);
sample.data.cards.cards[1].values.name='  AXLE ';
assert.equal(reports['name-collisions'](sample).length,2);
assert.equal(reports['change-log'](sample,5,saved)[0][2],'values.name');

async function simulate(id){
  const elements=[];
  const app={replaceChildren(){elements.length=0},append(){}};
  const document={getElementById:()=>app,createElement(tag){
    const el={tag,append(){},setAttribute(){},replaceChildren(){},value:''};
    elements.push(el);
    return el;
  }};
  let current=saved,output='';
  const studio={project:async()=>structuredClone(current),saveFile:async({text})=>{output=text;return {ok:true}}};
  await new Function('studio','document',scripts[id].replace('void show();','return show();'))(studio,document);
  const button=text=>elements.find(e=>e.tag==='button'&&e.textContent.startsWith(text));
  const save=async()=>{await button('Save').onclick();return output.trim().split('\r\n')};
  if(id==='change-log'){
    assert.ok(button('Save').disabled);
    current=sample;
    await button('Refresh').onclick();
    assert.equal((await save()).length,2);
    button('Reset').onclick();
    assert.ok(button('Save').disabled);
  }else{
    const picker=elements.find(e=>e.tag==='select');
    picker.value='1';
    picker.onchange();
    assert.equal((await save()).length,id==='hand-tester'?2:3);
    const input=elements.find(e=>e.tag==='input');
    input.value='no-such-text';
    input.oninput();
    assert.ok(button('Save').disabled);
  }
}
Promise.all(['change-log','copy-limits','type-odds','hand-tester'].map(simulate))
  .then(()=>console.log('Interactive report simulations passed'));
const fixture=structuredClone(projects['beacon-fleet']);
const [alpha,beta]=fixture.data.play.decks;
const [x,y]=alpha.cards;
alpha.cards=[{...x,count:2},{...y,count:2}];
beta.cards=[{...x,count:1},{...y,count:3}];
assert.deepEqual(reports['deck-distance'](fixture)[0].slice(2),[3,5,'60.0%']);
assert.equal(reports['seat-crossover'](fixture).length,4);
assert.equal(new Set(reports['seat-crossover'](fixture).map(r=>r[2]+r[3])).size,4);
assert.deepEqual(reports['shared-collection'](fixture,1).map(r=>r[2]).sort(),[2,3]);
assert.equal(reports['shared-collection'](fixture,2).reduce((s,r)=>s+r[4],0),0);
assert.deepEqual(reports['match-sample-size'](fixture,5)[0].slice(3),[193,193,386]);
assert.deepEqual(reports['sleeve-budget'](fixture,10)[0].slice(1),[8,9,1,1,1]);
assert.deepEqual(reports['draw-diversity'](fixture,2)[0].slice(3),['1.67','0.33','83.3%']);
const [left,right]=fixture.data.cards.cards;
left.values.rules='Draw one card. Draw one card.';
right.values.rules='Then draw one card!';
assert.equal(reports['keyword-miner'](fixture,3).find(r=>r[0]==='draw one card')[1],2);
right.values.cost=left.values.cost;
assert.ok(reports['dominance-review'](fixture).some(r=>r[2]===left.id&&r[4]===right.id));
console.log('Eight additional plugin fixtures passed');
