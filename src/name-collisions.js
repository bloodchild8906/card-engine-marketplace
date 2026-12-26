const groups=new Map();
for(const card of cards){
  const key=String(card.values?.name??"").normalize("NFKC").trim().replace(/\s+/g," ").toLowerCase();
  if(!key)continue;
  if(!groups.has(key))groups.set(key,[]);
  groups.get(key).push(card);
}
for(const group of groups.values())if(group.length>1){
  for(const card of group)rows.push([title(card),card.id,types.get(card.type)?.name||card.type,group.length]);
}
