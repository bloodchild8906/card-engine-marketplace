const sizes=new Map();
for(const [id,counts] of quantities){
  const type=types.get(byId.get(id)?.type);
  const key=type?.width&&type?.height?type.width+" x "+type.height:"Unknown";
  const total=[...counts.values()].reduce((a,b)=>a+b,0);
  sizes.set(key,(sizes.get(key)||0)+total);
}
for(const [size,count] of sizes){
  const need=Math.ceil(count*(100+setting)/100);
  rows.push([size,count,need,Math.ceil(need/50),Math.ceil(need/80),Math.ceil(need/100)]);
}
