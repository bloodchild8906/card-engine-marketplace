for(let i=0;i<decks.length;i++)for(let j=i+1;j<decks.length;j++){
  let union=0,common=0;
  for(const counts of quantities.values()){
    const a=counts.get(decks[i])||0,b=counts.get(decks[j])||0;
    union+=Math.max(a,b);
    common+=Math.min(a,b);
  }
  if(union)rows.push([decks[i].name,decks[j].name,common,union,(100*common/union).toFixed(1)+"%"]);
}
rows.sort((a,b)=>parseFloat(b[4])-parseFloat(a[4]));
