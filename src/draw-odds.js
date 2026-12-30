for(const deck of decks){
  const counts=new Map();
  let total=0;
  for(const e of entries.filter(x=>x.deck===deck&&valid(x))){
    counts.set(e.id,(counts.get(e.id)||0)+e.count);
    total+=e.count;
  }
  for(const [id,count] of counts){
    const odds=size=>{
      if(size>total)return "N/A";
      let miss=1;
      for(let i=0;i<size;i++)miss*=Math.max(0,total-count-i)/(total-i);
      return (100*(1-miss)).toFixed(2)+"%";
    };
    rows.push([deck.name,title(byId.get(id)||{id}),count,total,...[3,5,7].map(odds)]);
  }
}
