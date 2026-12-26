from pathlib import Path
import hashlib,json,zipfile
from PIL import Image,ImageDraw,ImageFont

def encode(value):
    return json.dumps(value,separators=(',',':')).encode()
def digest(data):
    return hashlib.sha256(data).hexdigest()
def seed(path):
    with zipfile.ZipFile(path) as z:
        return json.loads(z.read('manifest.json'))['payload']
def slug(name):
    return name.lower().replace(' ','-')

catalog=Path('cengine-marketplace.json')
doc=json.loads(catalog.read_bytes())
items={i['id']:i for i in doc['items']}
def pack(kind,name,description,tags,payload):
    key=slug(name)
    suffix='project' if kind=='template' else kind
    path=Path(kind+'s',key+'.cengine-'+suffix)
    body=encode(dict(format='card-engine-portable-package-v1',kind=kind,payload=payload,assets=[]))
    with zipfile.ZipFile(path,'w') as z:
        for filename,data in [('manifest.json',body),('manifest.sha256',(digest(body)+'\n').encode())]:
            z.writestr(zipfile.ZipInfo(filename),data,compress_type=zipfile.ZIP_DEFLATED)
            # Studio requires zero external attributes in the central directory.
            z.getinfo(filename).external_attr=0
    row=dict(id=key,name=name,type=kind,version='1.0.0',author='Marketplace Toolkit',description=description,
             file=path.as_posix(),size=path.stat().st_size,sha256=digest(path.read_bytes()),tags=tags.split())
    if kind=='theme': row['preview']='previews/'+key+'.jpg'
    if kind=='plugin': row['permissions']=payload['permissions']
    items[key]=row

for name,desc,cols,empty in [
 ('Card Audit','Find missing types, required values, invalid numbers, broken deck links and counts.','Record|ID|Problem|Detail','No issues found in the checked fields.'),
 ('Print List','Total copies across all decks and find unused cards before printing.','Card|ID|Copies|Decks','Create a card first.'),
 ('Cost Curve','Compare copy-weighted cost distributions by deck. Missing costs appear as Unknown.','Deck|Cost|Copies|Share','Add cards to a deck first.'),
 ('Draw Odds','Chance of drawing at least one copy in a random hand without replacement.','Deck|Card|Copies|Total|3 cards|5 cards|7 cards','Add cards to a deck first.'),
 ('Deck Overlap','Identify cards shared between decks and see where else each is used.','Deck|Card|ID|Copies|Also in','No shared cards found.'),
 ('Translation Sheet','Export nonnumeric text values with stable card IDs and a blank translation column.','ID|Field|Source|Length|Translation','No text values found.')]:
    key=slug(name)
    script='const [nameOfTool,description,columns,empty]='+encode([name,desc,cols.split('|'),empty]).decode()+';\n'
    script+=Path('src/report.js').read_text().replace('// REPORT',Path('src',key+'.js').read_text())
    style="""body{background:#101b29;color:#ecf4ff;font:15px system-ui;padding:18px}
h1{margin:0;color:#77e3ca}p{color:#b5c8dc}button,input{font:inherit;padding:9px;margin:4px;border-radius:5px;border:1px solid #60819b}
button{background:#83e4cd;color:#112334;cursor:pointer}button:disabled{opacity:.5}
table{width:100%;border-collapse:collapse;margin-top:16px}td,th{text-align:left;padding:10px;white-space:pre-wrap;overflow-wrap:anywhere}
th{position:sticky;top:0;background:#30465c}tr:nth-child(even){background:#1b2b40}tr:hover{background:#264457}"""
    pack('plugin',name,desc,'csv '+key.replace('-',' '),dict(format='cengine-plugin-v1',id=key,name=name,version='1.0.0',
        author='Marketplace Toolkit',description=desc,permissions=['project:read','file:save'],script=script,style=style))

gallery=['# Studio palettes','','Illustrative swatches using the packaged colors. Layouts are schematic.','']
for name,bg,ink,accent,primary,font,size in [
 ('Tidal Glass','081825','edfaff','5fe2de','09686e','humanist',15),
 ('Orchid Night','181225','fff4ff','daa1ff','753fa1','serif',16),
 ('Pine Trail','0b1e19','f0fff4','9ee49c','206643','humanist',15),
 ('Signal Black','000000','ffffff','ffdf32','745600','system',18),
 ('Draft Paper','f6f4ed','192738','174f98','245da2','serif',16),
 ('Rose Quartz','fff5f8','351625','922452','982957','humanist',15),
 ('Polar Day','edf6ff','102541','005f82','00618a','system',14),
 ('Ember Code','191919','fff7ef','ff966a','993d19','mono',14)]:
    p=seed('themes/copper-table.cengine-theme')
    def mix(a,b,t):
        return '#'+''.join('%02x'%round(int(a[i:i+2],16)*(1-t)+int(b[i:i+2],16)*t) for i in (0,2,4))
    c=p['colors']
    for k,t in zip('background well surface raised control border edge dim muted secondary text'.split(),[0,.025,.055,.09,.13,.22,.36,.62,.73,.86,1]):
        c[k]=mix(bg,ink,t)
    c.update(accent='#'+accent,primary='#'+primary,selected=mix(bg,accent,.24),highlight=mix(accent,ink,.35),focus='#'+accent)
    p.update(name=name,fonts=dict(ui='humanist',heading=font,size=size))
    density=p['layout']['ribbon']='compact' if size<=14 else 'comfortable'
    mode='light' if bg.startswith(('f','e')) else 'dark'
    pack('theme',name,f'{mode.title()} workspace with {font} headings, size {size} text and a {density} ribbon.',mode+' '+density,p)
    im=Image.new('RGB',(800,400),c['background'])
    d=ImageDraw.Draw(im)
    def label(x,y,s,n,color):
        d.text((x,y),s,font=ImageFont.truetype('segoeui.ttf',n),fill=c[color])
    label(36,22,name,42,'text')
    label(600,42,mode.upper()+'  /  '+str(size),20,'accent')
    d.rounded_rectangle((32,108,767,367),14,c['surface'])
    d.rounded_rectangle((48,128,268,184),8,c['selected'])
    for i,s in enumerate(['Card library','Decks','Playtest']):
        label(67,139+64*i,s,22,'accent' if not i else 'secondary')
    for i,k in enumerate(['accent','primary','text','muted']):
        x=305+i*111
        d.rounded_rectangle((x,138,x+92,275),9,c[k])
        label(x,292,c[k],18,'text')
    file='previews/'+slug(name)+'.jpg'
    im.save(file,quality=94)
    gallery.extend(['## '+name,'',f'![{name}](../{file})',''])
Path('docs/themes.md').write_text('\n'.join(gallery),encoding='utf8',newline='\n')
guide=['# First playtests','','Each starter contains two card layouts and two 12-card decks. The lower left number is Cost. The lower right number is the stat named below. Use the exercises as tabletop rules. Boards, automation and win conditions are yours to implement.','']
for name,stat,groups,exercise in [
 ('Beacon Fleet','Hull',[('Scout','243951','Kite Swift Echo Wisp'),('Frigate','61324a','Atlas Nova Haven Lance')],'Give each player one fleet and six fuel. Draw four and buy ships from that hand. Compare total Hull. Swap fleets and repeat to check first-hand bias.'),
 ('Bramble Feast','Flavor',[('Fruit','57324d','Pear Fig Apple Plum'),('Spice','704420','Mint Clove Sage Ginger')],'Shuffle both decks together. Reveal six cards. Take turns buying one ingredient with a personal budget of eight. Score Flavor plus three for each fruit and spice pair.'),
 ('Summit Relay','Distance',[('Trail','204a43','Ridge Creek Pass Gorge'),('Climb','353a61','Spire Cliff Peak Crag')],'Reveal two trails and two climbs. Each player spends up to five stamina on one route per turn. Refill the display after each pick. Race to ten Distance.'),
 ('Lantern Watch','Light',[('Lamp','613823','Torch Flare Wick Beam'),('Spirit','254054','Mist Veil Shade Dusk')],'Play solo. Draw three lamps and reveal a spirit. Spend up to five oil to match or exceed its Light. Discard played cards and refill. Count wins across four encounters.'),
 ('Ink Exchange','Prestige',[('Print','433257','Map Scroll Seal Poem'),('Dye','245062','Indigo Soot Ochre Rose')],'Draft four cards each from a mixed display of eight. Publish one print with one dye for a combined Cost of six or less. Highest Prestige wins.')]:
    p=seed('templates/harvest-market.cengine-project')
    key=slug(name)
    desc=f'{groups[0][0]} and {groups[1][0]} decks with Cost and {stat}. Eight cards and two layouts. Manual playtest guide included in repository.'
    p['template']=dict(id=key,name=name,defaultName=name,description=desc)
    archive=p['archive']
    project=archive['payload']
    project['project'].update(id=key,name=name,template=name,seats=1 if name=='Lantern Watch' else 2)
    types,cards,decks=[],[],[]
    project['data']=dict(cards=dict(types=types,cards=cards),play=dict(decks=decks,matches=[]))
    guide.extend(['## '+name,'',exercise,'',f'| Card | Type | Cost | {stat} | Copies |','|---|---|---:|---:|---:|'])
    for j,(group,color,names) in enumerate(groups):
        t=seed('templates/harvest-market.cengine-project')['archive']['payload']['data']['cards']['types'][0]
        t.update(id=slug(group),name=group,background='#'+color)
        for field in t['items']:field['color']='#'+color
        t['items'][0]['size']=60
        t['items'][2].update(id=stat.lower(),binding=stat.lower(),name=stat)
        t['items'].append(dict(t['items'][0],id='category',binding='category',name='Category',y=40,size=44,textColor='#ffdc93'))
        types.append(t)
        deck=dict(id=slug(group)+'-deck',name=group+' deck',cards=[])
        decks.append(deck)
        profiles={
            'Beacon Fleet': [[(1,1,4),(2,3,4),(3,4,3),(4,6,1)],[(1,2,3),(3,3,4),(4,5,3),(5,8,2)]],
            'Bramble Feast': [[(1,1,3),(2,2,3),(3,4,3),(5,7,3)],[(1,0,5),(2,1,3),(3,3,2),(4,6,2)]],
            'Summit Relay': [[(1,1,5),(2,2,3),(3,3,3),(4,5,1)],[(2,2,2),(3,4,4),(4,5,4),(5,7,2)]],
            'Lantern Watch': [[(1,2,4),(2,3,3),(3,5,3),(5,9,2)],[(1,3,3),(2,4,4),(3,6,3),(4,8,2)]],
            'Ink Exchange': [[(2,3,4),(3,5,3),(4,7,3),(5,9,2)],[(1,1,2),(2,4,3),(3,6,3),(4,8,4)]],
        }
        for title,(cost,power,count) in zip(names.split(),profiles[name][j]):
            cards.append(dict(id=slug(title),type=t['id'],values={'name':title,'category':group,'cost':cost,stat.lower():power},abilities=[]))
            deck['cards'].append(dict(id=slug(title),name=title,count=count))
            guide.append(f'| {title} | {group} | {cost} | {power} | {count} |')
    guide.append('')
    archive['sha256']=digest(encode(project))
    pack('template',name,desc,'starter '+stat.lower(),p)
Path('docs/playtests.md').write_text('\n'.join(guide),encoding='utf8',newline='\n')
doc['items']=list(items.values())
catalog.write_bytes((json.dumps(doc,indent=2)+'\n').encode())
