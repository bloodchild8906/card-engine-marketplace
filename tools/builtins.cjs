'use strict';
// Adds the theme and project types that come with Studio as separate downloads, then draws the theme's previews: node tools/builtins.cjs <Studio checkout>
const fs=require('node:fs'),path=require('node:path'),root=path.resolve(__dirname,'..'),studio=path.resolve(process.argv[2]||process.env.STUDIO||'../CardEngineStudio'),load=file=>require(path.join(studio,'src',file));
const templates=load('core/project-templates.cjs'),archive=load('core/project-archive.js'),game=load('plugins/game/model.js'),boards=load('plugins/boards/model.js');
const out=file=>path.join(root,'templates',file),shipped=path.join(studio,'src/bundled/templates');
const empty={rules:[],flows:[],abilities:[],actions:[],triggers:[]},rules=game.defaults();
// Three project types are built into Studio's code, so they are written here as ordinary templates with the same starting records.
const coded=[
 ['blank-project','Blank project','Start with empty card, board and rule libraries.',{boards:{boards:[]},game:empty},0],
 ['trading-card-game','Trading card game','Start with a playmat, standard turn and resource example.',{boards:{boards:[{...boards.from('battle'),id:'playmat'}]},game:rules},20],
 ['shared-tabletop','Shared tabletop','Start with a shared pile without assuming life or mana.',{boards:{boards:[{...boards.from('shared'),id:'table'}]},game:empty},0]
];
(async()=>{
 for(const file of fs.readdirSync(shipped).filter(name=>name.endsWith(templates.suffix)).sort()){fs.copyFileSync(path.join(shipped,file),out(file));console.log('Copied '+file);}
 for(const [id,name,description,data,life] of coded){
  const linked=data.game.rules.map(row=>row.id),seats={default:2,min:1,max:8,rules:linked},startingLife={default:life,min:0,max:999,rules:linked};
  const fields=[{key:'seats',label:'Seats'},...(life?[{key:'startingLife',label:'Starting life'}]:[])];
  const payload={format:archive.FORMAT||'cengine-studio-project-v1',project:{id,name,template:name,seats:2,life},data};
  const document={format:templates.format,template:{id,name,description,defaultName:'My '+name.toLowerCase(),parameters:life?{seats,startingLife}:{seats},...(id==='blank-project'?{}:{menus:[{title:'Game setup',description:'Set the initial values.',fields}]})},archive:JSON.parse(await archive.pack(payload))};
  fs.writeFileSync(out(id+templates.suffix),await templates.pack(document));console.log('Built '+id+templates.suffix);
 }
 // Harbor Ink ships without login and splash screens. Give it the ones every theme here has.
 const themes=load('core/project-shell-theme.js'),bundle=load('core/portable-package.cjs'),ink=themes.parse(fs.readFileSync(path.join(studio,'src/bundled/themes/harbor-ink.cengine-theme'))),c=ink.colors;
 ink.login={panel:'inset',logoSize:76,logoAlign:'start',textAlign:'start'};
 ink.splash={logoSide:'left',logoSize:94,titleAlign:'start',radius:10,background:c.background,highlight:c.selected,text:c.text,muted:c.muted,progress:c.accent,border:c.border};
 ink.artwork=themes.parse(fs.readFileSync(path.join(root,'themes/tidal-glass.cengine-theme'))).artwork;
 fs.writeFileSync(path.join(root,'themes/harbor-ink.cengine-theme'),bundle.pack('theme',themes.theme(ink),themes.limit));console.log('Built harbor-ink.cengine-theme');
 const {chromium}=load('node_modules/playwright'),browser=await chromium.launch(process.platform==='win32'?{channel:'msedge'}:{});
 try{
  const page=await browser.newPage({viewport:{width:1200,height:940}});await page.goto(require('node:url').pathToFileURL(path.join(root,'src/screens.html')).href);
  await page.addStyleTag({content:'body,.tag{font-family:"Segoe UI",Inter,sans-serif}'});
  const bottom=await page.evaluate(theme=>{
   document.querySelector('#theme').textContent=theme.name;for(const [key,value] of Object.entries({...theme.colors,edge:theme.colors.border,well:theme.colors.background,control:theme.colors.raised,secondary:theme.colors.muted,heading:'Georgia,"Liberation Serif",serif'}))document.body.style.setProperty('--'+key,value);
   for(const {surface,asset} of theme.artwork)document.querySelector('.'+surface).style.setProperty('--art','url('+asset.data+')');
   const login=document.querySelector('.center');login.style.textAlign='start';login.querySelector('svg').style.marginInline='0';document.querySelector('.splash').style.borderRadius='10px';
   return Math.round(document.querySelector('main').getBoundingClientRect().bottom)+36;
  },ink);
  await page.screenshot({path:path.join(root,'previews/harbor-ink-screens.jpg'),type:'jpeg',quality:90,clip:{x:0,y:0,width:1200,height:bottom}});
  await page.setViewportSize({width:800,height:400});
  await page.setContent('<style>*{box-sizing:border-box}body{margin:0;background:'+c.background+';color:'+c.text+';font:22px "Segoe UI",Inter,sans-serif}h1{position:absolute;left:36px;top:26px;margin:0;font:42px Georgia,"Liberation Serif",serif}b{position:absolute;left:600px;top:42px;font-weight:400;font-size:20px;color:'+c.accent+'}main{position:absolute;inset:108px 32px 32px;border-radius:14px;background:'+c.surface+'}p{position:absolute;left:16px;width:220px;margin:0;padding:12px 19px;border-radius:8px}i{position:absolute;top:30px;width:93px;height:137px;border-radius:9px}span{position:absolute;top:184px;font-size:18px}</style><h1>Harbor Ink</h1><b>DARK&nbsp; /&nbsp; 15</b><main><p style="top:20px;background:'+c.selected+';color:'+c.accent+'">Card library</p><p style="top:84px">Decks</p><p style="top:148px">Playtest</p>'+['accent','primary','text','muted'].map((key,i)=>'<i style="left:'+(273+i*111)+'px;background:'+c[key]+'"></i><span style="left:'+(273+i*111)+'px">'+c[key]+'</span>').join('')+'</main>');
  await page.screenshot({path:path.join(root,'previews/harbor-ink.jpg'),type:'jpeg',quality:92});
 }finally{await browser.close();}
})().catch(error=>{console.error(error);process.exitCode=1;});
