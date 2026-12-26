for(const type of types.values()){
  const stats=[...new Set((type.items||[]).filter(f=>f.kind==="Number"&&f.binding&&f.binding!=="cost").map(f=>f.binding))];
  if(!stats.length)continue;
  const keys=["cost",...stats];
  const group=cards.filter(c=>c.type===type.id&&keys.every(k=>{
    const value=c.values?.[k];
    return value!=null&&String(value).trim()&&Number.isFinite(Number(value));
  }));
  for(const card of group){
    const stronger=group.find(other=>{
      const delta=keys.map((k,i)=>(i?1:-1)*(Number(other.values[k])-Number(card.values[k])));
      return delta.every(d=>d>=0)&&delta.some(d=>d>0);
    });
    if(stronger)rows.push([type.name,title(card),card.id,title(stronger),stronger.id,
      keys.map(k=>k+": "+card.values[k]+" -> "+stronger.values[k]).join("; ")]);
  }
}
