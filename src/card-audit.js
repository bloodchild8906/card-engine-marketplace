for(const card of cards){
  const type=types.get(card.type);
  if(!type)rows.push([title(card),card.id,"Missing type",card.type]);
  for(const field of type?.items||[]){
    if(!field.binding)continue;
    const value=card.values?.[field.binding];
    const blank=value==null||!String(value).trim();
    if(blank&&field.required)rows.push([title(card),card.id,"Required field empty",field.binding]);
    if(!blank&&field.kind==="Number"&&!Number.isFinite(Number(value)))rows.push([title(card),card.id,"Invalid number",field.binding]);
  }
}
for(const e of entries){
  if(!e.card)rows.push([e.deck.name,e.id,"Unknown card","Repair deck"]);
  if(!valid(e))rows.push([e.deck.name,e.id,"Invalid count",String(e.count)]);
}
