"""Render gallery concepts with the actual packaged shell palettes."""
import json
import zipfile
from pathlib import Path
from playwright.sync_api import sync_playwright

themes=[i for i in json.loads(Path('cengine-marketplace.json').read_bytes())['items'] if i['type']=='theme']
fonts={'system':'system-ui','humanist':'Segoe UI','mono':'Consolas','serif':'Georgia'}
lines=['# Theme gallery','','Each illustration shows a protected project login, startup splash and sample in-project Home screen. All themes include login layout, splash settings and artwork. These scaled illustrations use sample project content. Welcome stays fixed. Studio controls sign-in fields and login colors.','',' | '.join(f"[{i['name']}](#{i['id']})" for i in themes),'']
with sync_playwright() as pw:
    browser=pw.chromium.launch()
    page=browser.new_page(viewport={'width':1200,'height':940})
    page.goto(Path('src/screens.html').resolve().as_uri())
    for item in themes:
        with zipfile.ZipFile(item['file']) as archive:
            theme=json.loads(archive.read('manifest.json'))['payload']
        name=item['name']
        image='previews/'+item['id']+'-screens.jpg'
        page.evaluate("""([name,props])=>{
            document.querySelector('#theme').textContent=name;
            for(const [key,val] of Object.entries(props)) document.body.style.setProperty('--'+key,val);
        }""",[name,{**theme['colors'],'heading':fonts[theme['fonts']['heading']]}])
        page.evaluate("""theme=>{
            for(const {surface,asset} of theme.artwork)
                document.querySelector('.'+surface).style.setProperty('--art','url('+asset.data+')');
            const login=document.querySelector('.center'), logo=login.querySelector('svg');
            login.style.textAlign=theme.login.textAlign;
            logo.style.marginInline=theme.login.logoAlign==='center'?'auto':'0';
            logo.style.width=logo.style.height=theme.login.logoSize+'px';
            document.querySelector('.splash').style.borderRadius=theme.splash.radius+'px';
        }""",theme)
        height=page.locator('main').bounding_box()
        bottom=round(height['y']+height['height'])+36
        assert bottom<=940 and page.evaluate('document.body.scrollWidth<=1200')
        page.screenshot(path=image,quality=93,clip=dict(x=0,y=0,width=1200,height=bottom))
        lines.extend(['## '+name,'',f"![{name} login, splash and sample homepage](../{image})",'',f"![{name} palette](../previews/{item['id']}.jpg)",'',f"[Theme package](../{item['file']}) | [Back to gallery](#theme-gallery)",''])
    browser.close()
Path('docs/themes.md').write_bytes('\n'.join(lines).encode())
