"""產生分享縮圖：先開 python3 -m http.server 8733，再跑 python3 tools/og.py（需要 Chrome 與 Pillow）。"""
import pathlib,subprocess,tempfile
from concurrent.futures import ThreadPoolExecutor
from PIL import Image
from build import OUT,E,BYN,L,info,slip,e
CH='/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'; H='http://localhost:8733/'
tmp=pathlib.Path(tempfile.mkdtemp()); (OUT/'og').mkdir(exist_ok=True)
def shot(name,url,h):
    subprocess.run([CH,'--headless=new','--disable-gpu','--hide-scrollbars','--no-first-run',f'--user-data-dir={tmp}/{name}',f'--window-size=1200,{h}','--virtual-time-budget=6000',f'--screenshot={tmp}/{name}.png',url],capture_output=True,timeout=90)
    return tmp/f'{name}.png'
CSS='''<style>body{width:1200px;margin:0;background:#5A130C}.f{position:relative;width:1200px;height:630px;overflow:hidden;background:radial-gradient(ellipse 60% 70% at 32% 50%,#9A2E19,#4B120C 75%)}
.f .eaves{position:absolute;inset:0 0 auto;zoom:1.5}.l{position:absolute;left:56px;top:104px;width:660px;color:#FFF1E4}.l code{display:grid;align-content:center;height:236px;background:#0B0706;border:7px solid #2B2523;border-radius:6px;padding:0 28px;font:500 40px/1.35 var(--mono);color:#FF5A3E;text-shadow:0 0 18px rgba(255,70,30,.55);overflow-wrap:anywhere}
.l code.s{font-size:30px}.l b{display:block;font:900 44px/1.3 var(--title);color:#FFD978;margin-top:30px}.l p{font:500 25px/1.5 var(--body);margin-top:10px}
.f .slip{position:absolute;right:44px;top:62px;width:380px;transform:rotate(2.2deg);box-shadow:0 0 0 5px var(--pink),0 24px 50px rgba(0,0,0,.5)}</style>'''
def sheet(k):
    z=k=='zh'; fr=''
    for n in E:
        i=info(BYN[n],k); f=(E[n][2] if z else E[n][3])[2]
        q=L[k]['fheal'].rstrip('?？')+('？' if z else '? '); heal='' if f[2] in ('不適用','Not applicable') else f'{q}{e(f[2])}<br>'
        fr+=f'<div class="f"><div class="eaves"></div><div class="l"><code class="{"s" if len(i["msg"])>62 else ""}">{e(i["msg"])}</code><b>{e(f[0])}</b><p>{heal}{L[k]["name"]}</p></div>{slip(BYN[n],k,h="p",plain=False)}</div>'
    head=(OUT/('index.html' if z else 'en/index.html')).read_text(); fonts=head[head.index('<link href="https://fonts'):head.index('<link rel="stylesheet"')]
    p=OUT/f'_og-{k}.html'; p.write_text(f'<!DOCTYPE html><html lang="{L[k]["lang"]}" data-theme="light"><meta charset="utf-8">{fonts}<link rel="stylesheet" href="style.css">{CSS}<body>{fr}')
    try: im=Image.open(shot(k,H+p.name,630*len(E))).convert('RGB')
    finally: p.unlink()
    for j,n in enumerate(E): im.crop((0,630*j,1200,630*j+630)).save(OUT/'og'/f'{E[n][0]}{"" if z else "-en"}.jpg',quality=82,optimize=True)
def home(): Image.open(shot('home',H,800)).convert('RGB').crop((0,56,1200,686)).save(OUT/'og.png',optimize=True)
with ThreadPoolExecutor(3) as ex:
    for r in [ex.submit(sheet,'zh'),ex.submit(sheet,'en'),ex.submit(home)]: r.result()
print(len(list((OUT/'og').glob('*.jpg'))),'images')
