const indexes=list=>new Map(list.map(c=>[c.id,c]));
const before=indexes(baseline?.data?.cards?.cards||cards);
for(const id of new Set([...before.keys(),...byId.keys()])){
  const a=before.get(id), b=byId.get(id);
  const emit=(field,oldValue,newValue)=>rows.push([title(b||a),id,field,oldValue,newValue]);
  if(!a||!b){emit(a?"Removed":"Added",a?title(a):"",b?title(b):"");continue;}
  const fields=c=>({type:c.type,abilities:c.abilities||[],...Object.fromEntries(
    Object.entries(c.values||{}).map(([k,v])=>["values."+k,v]))});
  const left=fields(a), right=fields(b);
  for(const k of new Set([...Object.keys(left),...Object.keys(right)])){
    const oldValue=JSON.stringify(left[k]), newValue=JSON.stringify(right[k]);
    if(oldValue!==newValue)emit(k,oldValue??"(absent)",newValue??"(absent)");
  }
}
