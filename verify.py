"""Check shipped bytes and run the packaged reports with Node."""
from pathlib import Path
import json,hashlib,zipfile,subprocess
catalog=json.loads(Path('cengine-marketplace.json').read_bytes())
scripts={}
projects={}
ids=set()
for item in catalog['items']:
    key=item['id']
    assert key not in ids
    ids.add(key)
    file=Path(item['file'])
    assert file.stat().st_size==item['size']
    assert hashlib.sha256(file.read_bytes()).hexdigest()==item['sha256']
    if 'preview' in item: assert Path(item['preview']).exists()
    details=Path('details',key+'.json')
    assert details.is_file(), f'{key} missing Studio detail page'
    product=json.loads(details.read_bytes())
    assert product['format']=='cengine-item-details-v1' and product['about'].strip()
    assert Path('details',key+'.md').is_file()
    assert item['preview']==f'previews/{key}-cover.png'
    assert {item['preview'],f'icons/{key}.png'} <= {shot['file'] for shot in product['screenshots']}
    for shot in product['screenshots']:
        image=Path(shot['file'])
        assert image.is_file() and 0<image.stat().st_size<=1024*1024
    assert Path(item['preview']).stat().st_size<=512*1024
    with zipfile.ZipFile(file) as z:
        raw=z.read('manifest.json')
        assert hashlib.sha256(raw).hexdigest()==z.read('manifest.sha256').decode().strip()
        p=json.loads(raw)['payload']
        if item['type']=='theme':
            import base64
            assert p['login']['panel'] in ('full','inset')
            assert p['splash']['progress']==p['colors']['accent']
            assert {a['surface'] for a in p['artwork']}=={'login','splash'}
            for a in p['artwork']:
                asset=a['asset']
                if isinstance(asset['data'],dict): continue  # Studio's own packer keeps the picture as a separate, checked file.
                assert hashlib.sha256(base64.b64decode(asset['data'].split(',')[1])).hexdigest()==asset['sha256']
        if item['type']=='plugin' and key!='deck-report':
            scripts[key]=p['script']
        # tools/install-all.cjs checks the project types that Studio itself packs.
        if item['type']=='template' and (item['author']!='Card Engine Studio' or key=='harvest-market'):
            a=p['archive']
            assert hashlib.sha256(json.dumps(a['payload'],separators=(',',':')).encode()).hexdigest()==a['sha256']
            projects[key]=a['payload']
subprocess.run(['node','src/test.cjs'],input=json.dumps([scripts,projects]).encode(),check=True)
print(len(ids),'packages verified')
