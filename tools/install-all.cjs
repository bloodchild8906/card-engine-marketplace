'use strict';
// Installs, uses and removes every listed item with Studio's own marketplace code, from this folder: node tools/install-all.cjs <Studio checkout>
const assert=require('node:assert/strict'),fs=require('node:fs/promises'),os=require('node:os'),path=require('node:path');
const root=path.resolve(__dirname,'..'),studio=path.resolve(process.argv[2]||process.env.STUDIO||'../CardEngineStudio'),load=file=>require(path.join(studio,'src/core',file));
(async()=>{
 const format=load('marketplace-format.cjs'),templates=load('project-templates.cjs'),archive=load('project-archive.js'),{create}=load('marketplace-store.cjs'),{installer}=load('studio-file-install.cjs');
 const scratch=await fs.realpath(await fs.mkdtemp(path.join(os.tmpdir(),'ces-market-all-'))),profile=path.join(scratch,'profile'),folder=path.join(scratch,'Templates'),prefix='https://raw.githubusercontent.com/'+format.builtInSource+'/HEAD/',counts={};
 try{
  await fs.mkdir(profile);const requests=[];
  const studioFiles=installer({profile,templateFolder:async()=>folder,bundledTheme:path.join(studio,'src/bundled/themes/harbor-ink.cengine-theme')});
  const store=create({profile,studioFiles,studioVersion:JSON.parse(await fs.readFile(path.join(studio,'src/package.json'),'utf8')).version,defaults:[format.builtInSource],fetcher:async url=>{assert.ok(url.startsWith(prefix),url);requests.push(url.slice(prefix.length));return new Response(await fs.readFile(path.join(root,url.slice(prefix.length))));}});
  const view=await store.refresh();assert.deepEqual(view.sources[0].skipped,[]);
  for(const item of view.items){
   requests.length=0;const result=await store.install({source:item.source,id:item.id,sha256:item.sha256},async()=>true);
   assert.equal(result.ok,true,item.id);assert.deepEqual(requests,[item.file],item.id+' must be one download');
   if(item.preview)assert.match(await store.preview(item.source,item.id),/^data:image/);
   const key=item.source.toLowerCase()+'#'+item.id;
   if(item.type==='plugin')assert.equal((await store.openPlugin(key)).id,item.id);
   if(item.type==='theme')assert.ok((await studioFiles.listThemes()).some(row=>row.name===item.name),item.id);
   if(item.type==='template'){
    const parsed=await templates.parse(await fs.readFile(path.join(folder,(await fs.readdir(folder))[0])));assert.equal(parsed.metadata.name,item.name);
    const project=await archive.unpack(await templates.instantiate(parsed,{id:require('node:crypto').randomUUID(),name:'Test '+item.name,seats:parsed.metadata.seats.default,life:parsed.metadata.startingLife.default,updated:1}));
    assert.equal(project.project.name,'Test '+item.name);assert.ok(Object.keys(project.data).length);
   }
   assert.equal((await store.uninstall(key)).kept,false,item.id);counts[item.type]=(counts[item.type]||0)+1;
  }
  assert.deepEqual((await store.view()).installed,[]);assert.deepEqual(await fs.readdir(folder),[]);
  console.log('Installed, used and removed one by one:',counts);
 }finally{await fs.rm(scratch,{recursive:true,force:true});}
})().catch(error=>{console.error(error);process.exitCode=1;});
