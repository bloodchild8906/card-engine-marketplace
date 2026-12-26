for(const deck of decks){
  const other=new Set(entries.filter(e=>e.deck!==deck&&valid(e)).map(e=>e.id));
  for(const e of entries.filter(e=>e.deck===deck&&valid(e)&&other.has(e.id))){
    const peers=entries.filter(x=>x.deck!==deck&&valid(x)&&x.id===e.id);
    rows.push([deck.name,title(e.card||e),e.id,e.count,[...new Set(peers.map(x=>x.deck.name))].join(", ")]);
  }
}
