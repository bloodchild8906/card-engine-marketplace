for(const card of cards){
  for(const [key,value] of Object.entries(card.values||{})){
    if(typeof value==="string"&&value.trim()&&!Number.isFinite(Number(value)))
      rows.push([card.id,key,value,value.length,""]);
  }
}
