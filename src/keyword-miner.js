const phrases=new Map();
for(const card of cards){
  for(const [field,value] of Object.entries(card.values||{})){
    if(field==="name"||typeof value!=="string")continue;
    const words=value.toLowerCase().match(/[\p{L}\p{N}']+/gu)||[];
    for(let i=0;i+setting<=words.length;i++){
      const phrase=words.slice(i,i+setting).join(" ");
      if(!phrases.has(phrase))phrases.set(phrase,new Set());
      phrases.get(phrase).add(card.id);
    }
  }
}
for(const [phrase,ids] of phrases)if(ids.size>=2)rows.push([phrase,ids.size,[...ids].join(", ")]);
rows.sort((a,b)=>b[1]-a[1]||a[0].localeCompare(b[0]));
