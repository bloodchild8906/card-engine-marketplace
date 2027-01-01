from pathlib import Path
import io,base64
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
    if kind=='theme':
        c=payload['colors']
        compact=payload['layout']['ribbon']=='compact'
        align='start' if compact else 'center'
        payload['login']=dict(panel='inset' if compact else 'full',logoSize=76 if compact else 100,logoAlign=align,textAlign=align)
        payload['splash']=dict(logoSide='left',logoSize=94,titleAlign='start',radius=10 if compact else 18,
            background=c['background'],highlight=c['selected'],text=c['text'],muted=c['muted'],progress=c['accent'],border=c['border'])
        payload['artwork']=[]
        for surface in ('login','splash'):
            canvas=Image.new('RGBA',(640,480),(0,0,0,0))
            pen=ImageDraw.Draw(canvas)
            for n in range(5):
                r=50+25*n
                for x,y in [(0,0),(640,480)]:
                    pen.ellipse((x-r,y-r,x+r,y+r),outline=c['accent'],width=3 if n==2 else 1)
            buf=io.BytesIO()
            canvas.save(buf,format='PNG')
            data=buf.getvalue()
            payload['artwork'].append(dict(id=surface+'-rings',surface=surface,kind='background',x=0,y=0,width=100,height=100,
                opacity=32,asset=dict(data='data:image/png;base64,'+base64.b64encode(data).decode(),sha256=digest(data))))
    body=encode(dict(format='card-engine-portable-package-v1',kind=kind,payload=payload,assets=[]))
    with zipfile.ZipFile(path,'w') as z:
        for filename,data in [('manifest.json',body),('manifest.sha256',(digest(body)+'\n').encode())]:
            z.writestr(zipfile.ZipInfo(filename),data,compress_type=zipfile.ZIP_DEFLATED)
            # Studio requires zero external attributes in the central directory.
            z.getinfo(filename).external_attr=0
    row=dict(id=key,name=name,type=kind,version='1.0.0',author='Marketplace Toolkit',description=description,
             file=path.as_posix(),size=path.stat().st_size,sha256=digest(path.read_bytes()),tags=tags.split())
    if kind=='theme':
        row['version']='1.1.0'
        row['description']=description+' Includes project login layout, splash screen and embedded artwork.'
        if key=='copper-table':row['author']='Card Engine Studio'
        row['preview']='previews/'+key+'-screens.jpg'
    if kind=='plugin': row['permissions']=payload['permissions']
    # Preserve approved catalogue presentation on rebuilds of the same version.
    prior=items.get(key,{})
    if prior.get('version')==row['version'] and prior.get('preview','').endswith('-cover.png'):
        row['preview']=prior['preview']
        row['description']=prior['description']
    items[key]=row

for name,desc,cols,empty in [
 ('Seat Crossover','Plan four games per deck pairing to separate seat and pilot effects. Record results in the CSV.','Pair|Game|First pilot|First deck|Second pilot|Second deck|Winner|Notes','Create two decks first.'),
 ('Shared Collection','Minimum inventory to build any chosen number of distinct decks simultaneously.','Card|ID|Required|All decks|Copies saved','Add cards to decks.'),
 ('Deck Distance','Rank deck pairs by copy-weighted Jaccard similarity. A higher percentage means more similar lists.','Deck A|Deck B|Shared copies|Union copies|Similarity','Add two decks with cards.'),
 ('Dominance Review','Find same-type alternatives with lower or equal cost and equal or higher numeric stats. Check abilities manually.','Type|Review|ID|Alternative|Other ID|Comparison','No dominated cards with comparable stats.'),
 ('Keyword Miner','Find repeated word sequences across distinct cards for possible rules keywords.','Phrase|Cards|Card IDs','No repeated phrases. Try shorter sequences.'),
 ('Match Sample Size','Estimate games per deck pairing for a 95% normal approximation near a 50% win rate. Assumes independent binary outcomes.','Deck A|Deck B|Margin (points)|A starts|B starts|Games','Create at least two decks.'),
 ('Sleeve Budget','Plan sleeve purchases by canvas size with spare stock. Confirm physical dimensions before ordering.','Canvas px|Cards|With spares|50-packs|80-packs|100-packs','Add cards to decks.'),
 ('Draw Diversity','Estimate unique card IDs and duplicate draws without replacement.','Deck|Draws|Distinct IDs|Expected unique|Expected repeats|Coverage','Add cards to decks.'),
 ('Change Log','Open before editing. Refresh to compare card values, types and abilities with the opening snapshot.','Card|ID|Change|Before|After','No card changes since opening.'),
 ('Hand Tester','Draw a random sample from each deck without replacement. Refresh to deal again.','Deck|Draw|Card|ID|Cost|Remaining','Add cards to a deck.'),
 ('Type Odds','Compare chances of zero, one or multiple cards of each type in a random hand.','Deck|Type|Copies|Hand|Zero|One|Two or more','Add cards to a deck.'),
 ('Copy Limits','Check total copies of each card ID against your chosen deck limit.','Deck|Card|ID|Copies|Excess','All valid counts are within the limit.'),
 ('Stat Efficiency','Rank numeric stats per cost within each card type. Only positive costs qualify.','Type|Stat|Card|ID|Cost|Value|Per cost','Add numeric fields and a positive cost.'),
 ('Name Collisions','Find repeated card names despite differences in case, spacing and Unicode forms.','Card|ID|Type|Group size','No duplicate names.'),
 ('Card Audit','Find missing types, required values, invalid numbers, broken deck links and counts.','Record|ID|Problem|Detail','No issues found in the checked fields.'),
 ('Print List','Total copies across all decks and find unused cards before printing.','Card|ID|Copies|Decks','Create a card first.'),
 ('Cost Curve','Compare copy-weighted cost distributions by deck. Missing costs appear as Unknown.','Deck|Cost|Copies|Share','Add cards to a deck first.'),
 ('Draw Odds','Chance of drawing at least one copy in a random hand without replacement.','Deck|Card|Copies|Total|3 cards|5 cards|7 cards','Add cards to a deck first.'),
 ('Deck Overlap','Identify cards shared between decks and see where else each is used.','Deck|Card|ID|Copies|Also in','No shared cards found.'),
 ('Translation Sheet','Export nonnumeric text values with stable card IDs and a blank translation column.','ID|Field|Source|Length|Translation','No text values found.')]:
    key=slug(name)
    script='const [nameOfTool,description,columns,empty]='+encode([name,desc,cols.split('|'),empty]).decode()+';\n'
    script+=Path('src/report.js').read_text().replace('// REPORT',Path('src',key+'.js').read_text())
    if key in ('deck-distance','shared-collection','sleeve-budget'):
        script=script.replace('  const rows=[];', '''  const rows=[];
  const quantities=new Map();
  for(const e of entries.filter(valid)){
    if(!quantities.has(e.id))quantities.set(e.id,new Map());
    const counts=quantities.get(e.id);
    counts.set(e.deck,(counts.get(e.deck)||0)+e.count);
  }''')
    settings={'copy-limits':('Copy limit',4),'type-odds':('Hand size',5),'hand-tester':('Hand size',5),
              'keyword-miner':('Words per phrase',3),'match-sample-size':('Margin in percentage points',5),
              'sleeve-budget':('Spare percent',10),'draw-diversity':('Cards drawn',7),'shared-collection':('Concurrent decks',2)}
    if key=='change-log' or key in settings:
        label,default=settings.get(key,('',5))
        script=script.replace('function report({data})','function report({data},setting=5,baseline)')
        if key not in ('copy-limits','type-odds','hand-tester','change-log'):
            script=script.replace('setting=5,baseline','setting='+str(default)+',baseline')
        script=script.replace('async function show(){','let baseline, setting='+str(default)+';\nasync function show(){')
        controls="""const project=await studio.project();
    if(!baseline||baseline.project?.id!==project.project?.id)baseline=project;
    let rows=report(project,setting,baseline);
    """
        if key=='change-log':
            controls+="""
    add(app,"button","Reset baseline to displayed snapshot").onclick=()=>{
      baseline=project;
      rows=[];
      search.oninput();
    };"""
        else:
            controls+="""
    const label=add(app,"label","SETTING ");
    const picker=add(label,"select");
    for(let i=1;i<=30;i++)add(picker,"option",String(i)).selected=i===setting;
    picker.onchange=()=>{
      setting=Number(picker.value);
      rows=report(project,setting);
      search.oninput();
    };""".replace("SETTING",label)
        script=script.replace('const project=await studio.project(), rows=report(project);',controls)
    style="""body{background:#101b29;color:#ecf4ff;font:15px system-ui;padding:18px}
h1{margin:0;color:#77e3ca}p{color:#b5c8dc}button,input{font:inherit;padding:9px;margin:4px;border-radius:5px;border:1px solid #60819b}
button{background:#83e4cd;color:#112334;cursor:pointer}button:disabled{opacity:.5}
table{width:100%;border-collapse:collapse;margin-top:16px}td,th{text-align:left;padding:10px;white-space:pre-wrap;overflow-wrap:anywhere}
th{position:sticky;top:0;background:#30465c}tr:nth-child(even){background:#1b2b40}tr:hover{background:#264457}"""
    pack('plugin',name,desc,'csv '+key.replace('-',' '),dict(format='cengine-plugin-v1',id=key,name=name,version='1.0.0',
        author='Marketplace Toolkit',description=desc,permissions=['project:read','file:save'],script=script,style=style))

pack('theme','Copper Table','A warm dark theme with copper accents and serif headings.','dark warm',seed('themes/copper-table.cengine-theme'))
for name,bg,ink,accent,primary,font,size in [
 ('Tidal Glass','081825','edfaff','5fe2de','09686e','humanist',15),
 ('Orchid Night','181225','fff4ff','daa1ff','753fa1','serif',16),
 ('Pine Trail','0b1e19','f0fff4','9ee49c','206643','humanist',15),
 ('Signal Black','000000','ffffff','ffdf32','745600','system',18),
 ('Draft Paper','f6f4ed','192738','174f98','245da2','serif',16),
 ('Rose Quartz','fff5f8','351625','922452','982957','humanist',15),
 ('Polar Day','edf6ff','102541','005f82','00618a','system',14),
 ('Midnight Plum','211326','fff2ff','ff92ca','8b2861','serif',16),
 ('Solar Sand','fff4d5','321e10','8a3904','8a3904','humanist',15),
 ('Deep Orbit','0c1026','edf2ff','99baff','374da1','mono',14),
 ('Jade Mist','edf9ef','132f26','006147','006147','system',16),
 ('Iron Forge','171c21','fafafa','ffbf61','7a4900','system',18),
 ('Violet Ledger','f7f3ff','251638','5c2897','5c2897','mono',14),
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
guide=['# First playtests','','Each starter contains two card layouts and two 12-card decks. The lower left number is Cost. The lower right number is the stat named below. Use the exercises as tabletop rules. Boards, automation and win conditions are yours to implement.','']
for name,stat,groups,exercise in [
 ('Beacon Fleet','Hull',[('Scout','243951','Kite Swift Echo Wisp'),('Frigate','61324a','Atlas Nova Haven Lance')],'Give each player one fleet and six fuel. Draw four and buy ships from that hand. Compare total Hull. Swap fleets and repeat to check first-hand bias.'),
 ('Bramble Feast','Flavor',[('Fruit','57324d','Pear Fig Apple Plum'),('Spice','704420','Mint Clove Sage Ginger')],'Shuffle both decks together. Reveal six cards. Take turns buying one ingredient with a personal budget of eight. Score Flavor plus three for each fruit and spice pair.'),
 ('Summit Relay','Distance',[('Trail','204a43','Ridge Creek Pass Gorge'),('Climb','353a61','Spire Cliff Peak Crag')],'Reveal two trails and two climbs. Each player spends up to five stamina on one route per turn. Refill the display after each pick. Race to ten Distance.'),
 ('Lantern Watch','Light',[('Lamp','613823','Torch Flare Wick Beam'),('Spirit','254054','Mist Veil Shade Dusk')],'Play solo. Draw three lamps and reveal a spirit. Spend up to five oil to match or exceed its Light. Discard played cards and refill. Count wins across four encounters.'),
 ('Reef Rescue','Shelter',[('Coral','165761','Fan Brain Stag Star'),('Reef','313f71','Cove Shoal Bank Shelf')],'Cooperate for four rounds. Reveal two of each type and spend six energy to plant one coral on one reef. Discard the display each round. Reach 32 Shelter together.'),
 ('Clockwork Cup','Speed',[('Motor','593136','Axle Coil Gear Rotor'),('Frame','254655','Buggy Trike Kart Coupe')],'Deal each racer three motors and three frames. Build one pair for at most seven credits. Compare Speed, discard the pair and race again with the remaining parts. An illegal build scores zero.'),
 ('Night Courier','Reward',[('Parcel','413054','Letter Crate Chest Vault'),('Route','204942','Lane Canal Rail Tunnel')],'Reveal three cards of each kind. Alternate claiming one parcel and one route. Spend up to six time per delivery. Refill after each trip. Compare Reward after four trips each.'),
 ('Sky Orchard','Yield',[('Seed','334822','Moss Vine Palm Cedar'),('Cloud','22466d','Dew Rain Fog Storm')],'Give each player five seeds and reveal four shared clouds. Alternate pairing a seed with one available cloud for at most six water. Score Yield from both. Pass if blocked. End after two turns each.'),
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
            'Reef Rescue': [[(1,1,4),(2,3,3),(3,5,3),(4,7,2)],[(1,2,3),(2,3,4),(3,4,3),(5,8,2)]],
            'Clockwork Cup': [[(1,1,2),(2,3,4),(3,5,4),(5,9,2)],[(1,2,3),(2,4,3),(4,7,4),(6,9,2)]],
            'Night Courier': [[(1,2,4),(2,4,3),(4,8,3),(5,9,2)],[(1,1,3),(2,3,3),(3,6,3),(4,8,3)]],
            'Sky Orchard': [[(1,1,5),(2,4,2),(3,6,3),(5,9,2)],[(1,2,4),(2,3,4),(3,5,2),(4,8,2)]],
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
