for(const deck of decks){
  const counts=new Map();
  for(const e of entries.filter(e=>e.deck===deck&&valid(e)))counts.set(e.id,(counts.get(e.id)||0)+e.count);
  for(const [id,count] of counts)if(count>setting)
    rows.push([deck.name,title(byId.get(id)||{id}),id,count,count-setting]);
}
