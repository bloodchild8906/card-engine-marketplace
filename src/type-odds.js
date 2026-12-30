for(const deck of decks){
  const group=entries.filter(e=>e.deck===deck&&valid(e));
  const total=group.reduce((s,e)=>s+e.count,0);
  if(!total)continue;
  const size=Math.min(total,setting);
  for(const type of new Set(group.map(e=>e.card?.type))){
    const copies=group.filter(e=>e.card?.type===type).reduce((s,e)=>s+e.count,0);
    let zero=1,one=0;
    for(let i=0;i<size;i++){
      one=one*Math.max(0,total-copies-i+1)/(total-i)+zero*copies/(total-i);
      zero*=Math.max(0,total-copies-i)/(total-i);
    }
    const pct=x=>(100*Math.max(0,x)).toFixed(2)+"%";
    rows.push([deck.name,types.get(type)?.name||type||"Unknown",copies,size,pct(zero),pct(one),pct(1-zero-one)]);
  }
}
