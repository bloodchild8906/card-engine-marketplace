'use strict';
// Sets one license on every listed item: node tools/license.cjs <license> [--author <name>] [--dry-run]
// The license is a short name such as CC0-1.0, CC-BY-4.0 or MIT. Packages do not change, so their versions and checksums stay the same.
const fs=require('node:fs'),path=require('node:path'),file=path.resolve(__dirname,'../cengine-marketplace.json'),args=process.argv.slice(2),dry=args.includes('--dry-run'),at=args.indexOf('--author'),author=at<0?null:args[at+1],license=args[0];
if(!license||license.startsWith('--')||license.length>60||at>=0&&!author){console.error('Usage: node tools/license.cjs <license> [--author <name>] [--dry-run]');process.exit(1);}
const doc=JSON.parse(fs.readFileSync(file,'utf8')),rows=doc.items.filter(row=>!row.repository&&(!author||row.author===author)),changed=rows.filter(row=>row.license!==license),authors={};
for(const row of rows)authors[row.author]=(authors[row.author]||0)+1;
for(const row of changed)row.license=license;
if(!dry)fs.writeFileSync(file,JSON.stringify(doc,null,2)+'\n');
console.log((dry?'Would set ':'Set ')+license+' on '+changed.length+' of '+rows.length+' items.',authors);
