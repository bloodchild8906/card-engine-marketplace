function report({data}) {
  const cards=data.cards?.cards||[], decks=data.play?.decks||[];
  const types=new Map((data.cards?.types||[]).map(t=>[t.id,t]));
  const byId=new Map(cards.map(c=>[c.id,c]));
  const title=c=>c?.values?.name||c?.id||"Unnamed";
  const entries=decks.flatMap(d=>(d.cards||[]).map(e=>({
    deck:d, card:byId.get(e.id), id:e.id, count:e.count
  })));
  const valid=e=>Number.isSafeInteger(e.count)&&e.count>0;
  const rows=[];
  // REPORT
  return rows;
}
// UI
const app=document.getElementById("app");
function add(parent,tag,text=""){
  const el=document.createElement(tag);
  el.textContent=text;
  parent.append(el);
  return el;
}
function csv(rows){
  return rows.map(row=>row.map(value=>'"'+String(value)
    .replace(/^(?=\s*[=+@-]|[\t\r\n])/,"'")
    .replaceAll('"','""')+'"').join(",")).join("\r\n")+"\r\n";
}
async function show(){
  app.replaceChildren();
  add(app,"h1",nameOfTool);
  add(app,"p",description);
  const status=add(app,"p");
  status.setAttribute("role","status");
  try{
    const project=await studio.project(), rows=report(project);
    const search=add(app,"input");
    search.placeholder="Filter any column";
    search.setAttribute("aria-label",search.placeholder);
    const save=add(app,"button","Save filtered CSV");
    const refresh=add(app,"button","Refresh");
    refresh.onclick=show;
    const table=add(app,"table"), head=add(add(table,"thead"),"tr"), body=add(table,"tbody");
    for(const label of columns)add(head,"th",label);
    let visible;
    search.oninput=()=>{
      visible=rows.filter(row=>row.join(" ").toLowerCase().includes(search.value.trim().toLowerCase()));
      status.textContent=(project.project?.name||"Project")+" / "+visible.length+" of "+rows.length+" rows";
      save.disabled=!visible.length;
      body.replaceChildren();
      for(const row of visible){
        const line=add(body,"tr");
        for(const value of row)add(line,"td",value);
      }
      if(!visible.length)add(body,"tr").append(Object.assign(document.createElement("td"),{colSpan:columns.length,textContent:rows.length?"No matches":empty}));
    };
    search.oninput();
    save.onclick=async()=>{
      try{
        const result=await studio.saveFile({name:nameOfTool+".csv",text:csv([columns,...visible])});
        status.textContent=result.ok?"Saved.":"Not saved.";
      }catch(error){status.textContent=error.message;}
    };
  }catch(error){
    status.textContent=error.message;
    add(app,"button","Retry").onclick=show;
  }
}
void show();
