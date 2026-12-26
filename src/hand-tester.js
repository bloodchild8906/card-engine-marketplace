for(const deck of decks){
  const pool=entries.filter(e=>e.deck===deck&&valid(e)).map(e=>({...e}));
  let left=pool.reduce((s,e)=>s+e.count,0);
  for(let i=1;i<=setting&&left;i++){
    let ticket=Math.floor(Math.random()*left);
    const pick=pool.find(e=>(ticket-=e.count)<0);
    pick.count--;
    left--;
    rows.push([deck.name,i,title(pick.card||pick),pick.id,pick.card?.values?.cost??"Unknown",left]);
  }
}
