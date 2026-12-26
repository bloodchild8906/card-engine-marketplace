for(const card of cards){
  const uses=entries.filter(e=>e.card===card&&valid(e));
  rows.push([title(card),card.id,uses.reduce((sum,e)=>sum+e.count,0),
    [...new Set(uses.map(e=>e.deck.name))].join(", ")||"Unused"]);
}
rows.sort((a,b)=>a[2]-b[2]);
