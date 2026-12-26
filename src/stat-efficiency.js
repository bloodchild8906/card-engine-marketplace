for(const card of cards){
  const cost=Number(card.values?.cost);
  if(!Number.isFinite(cost)||cost<=0)continue;
  for(const field of types.get(card.type)?.items||[]){
    if(field.kind!=="Number"||!field.binding||field.binding==="cost")continue;
    const raw=card.values?.[field.binding];
    if(raw==null||!String(raw).trim()||!Number.isFinite(Number(raw)))continue;
    rows.push([types.get(card.type).name,field.binding,title(card),card.id,cost,Number(raw),Number(raw)/cost]);
  }
}
rows.sort((a,b)=>a[0].localeCompare(b[0])||a[1].localeCompare(b[1])||b[6]-a[6]);
for(const row of rows)row[6]=row[6].toFixed(3);
