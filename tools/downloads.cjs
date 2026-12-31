'use strict';
// Writes docs/downloads.md, one download link for each listed item: node tools/downloads.cjs
const fs=require('node:fs'),path=require('node:path'),root=path.resolve(__dirname,'..'),{items}=JSON.parse(fs.readFileSync(path.join(root,'cengine-marketplace.json'),'utf8'));
const size=bytes=>bytes<1048576?Math.max(1,Math.round(bytes/1024))+' KB':(bytes/1048576).toFixed(1)+' MB',lines=['# Downloads','','Every item is its own file. In Studio, open **Marketplace** and choose **Install** next to the one you want. To download a file by hand, use the links below.',''];
for(const [type,title,after] of [['theme','Themes','Install it from **Global Settings > Themes**, or double-click the file on a computer with Studio.'],['template','Project types','Install it from **Global Settings > Templates**. It then appears under **New project**.'],['plugin','Plugins','Choose **Marketplace > Installed > Install plugin from file**, then open a project and choose **Run**. A plugin that adds screen controls or changes the welcome screen works as soon as it is installed.']]){
 const rows=items.filter(row=>row.type===type).sort((a,b)=>a.name.localeCompare(b.name));
 lines.push('## '+title,'',rows.length+' items. '+after,'','| Name | What it is | Version | Size |','| --- | --- | --- | --- |',...rows.map(row=>'| ['+row.name+'](https://raw.githubusercontent.com/bloodchild8906/card-engine-marketplace/main/'+row.file+') | '+row.description.replaceAll('|','\\|')+' | '+row.version+' | '+size(row.size)+' |'),'');
}
fs.writeFileSync(path.join(root,'docs/downloads.md'),lines.join('\n'));
