for(const [id,counts] of quantities){
  const sorted=[...counts.values()].sort((a,b)=>b-a);
  const all=sorted.reduce((a,b)=>a+b,0);
  const minimum=sorted.slice(0,setting).reduce((a,b)=>a+b,0);
  rows.push([title(byId.get(id)||{id}),id,minimum,all,all-minimum]);
}
rows.sort((a,b)=>b[4]-a[4]);
