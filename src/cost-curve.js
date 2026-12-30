for(const deck of decks){
  const bins=new Map();
  let total=0;
  for(const e of entries.filter(x=>x.deck===deck&&valid(x))){
    const raw=e.card?.values?.cost;
    const cost=raw!=null&&String(raw).trim()&&Number.isFinite(Number(raw))?Number(raw):"Unknown";
    bins.set(cost,(bins.get(cost)||0)+e.count);
    total+=e.count;
  }
  for(const [cost,count] of [...bins].sort(([a],[b])=>a==="Unknown"?1:b==="Unknown"?-1:a-b))
    rows.push([deck.name,cost,count,(100*count/total).toFixed(1)+"%"]);
}
