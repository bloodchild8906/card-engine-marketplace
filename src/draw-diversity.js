for(const deck of decks){
  const pool=entries.filter(e=>e.deck===deck&&valid(e));
  const total=pool.reduce((sum,e)=>sum+e.count,0);
  if(!total)continue;
  const ids=new Map();
  for(const e of pool)ids.set(e.id,(ids.get(e.id)||0)+e.count);
  let expected=0;
  for(const copies of ids.values()){
    let miss=1;
    for(let i=0;i<Math.min(total,setting);i++)miss*=Math.max(0,total-copies-i)/(total-i);
    expected+=1-miss;
  }
  const seen=Math.min(total,setting);
  rows.push([deck.name,seen,ids.size,expected.toFixed(2),(seen-expected).toFixed(2),(100*expected/ids.size).toFixed(1)+"%"]);
}
