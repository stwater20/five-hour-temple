"""產生分享縮圖：先在專案根目錄開 8733 埠的伺服器，再跑 python3 crash-museum/tools/og.py（需要 Chrome 與 Pillow）。"""
import pathlib, subprocess, tempfile
from concurrent.futures import ThreadPoolExecutor
from PIL import Image
from build import OUT, X, HALLS, S, FONT, nm, one, L, e
import art
CH = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'; H = 'http://localhost:8733/crash-museum/'
tmp = pathlib.Path(tempfile.mkdtemp()); (OUT / 'og').mkdir(exist_ok=True)
def shot(name, url, w, h):
    subprocess.run([CH, '--headless=new', '--disable-gpu', '--hide-scrollbars', '--no-first-run', f'--user-data-dir={tmp}/{name}', f'--window-size={w},{h}', '--virtual-time-budget=7000', f'--screenshot={tmp}/{name}.png', url], capture_output=True, timeout=90)
    return Image.open(tmp / f'{name}.png').convert('RGB')
CSS = '''<style>body{padding:0;width:1200px}.o{position:relative;width:1200px;height:630px;overflow:hidden;background:var(--wall);padding:0;color:#fff}.o .stage{position:absolute;left:20px;top:0;width:520px;height:630px;overflow:visible}.o .stage::after{left:-20px;width:1200px;right:auto;height:70px}.o .plinth{margin-bottom:38px;width:370px}.o .touch{width:430px;margin-bottom:0}
.o .tx{position:absolute;left:580px;top:92px;width:570px}.o h2{font-size:54px;line-height:1.2;overflow-wrap:anywhere}.o h2.s{font-size:40px}.o .tx p{font-size:29px;line-height:1.55;margin-top:22px}.o .nm{position:absolute;left:580px;bottom:84px;font:700 24px var(--serif)}</style>'''
def sheet(k):
    b = ''.join(f'<div class="o hall {x["hall"]}"><div class="stage"><div class="touch">{art.obj(x)}</div><div class="plinth"><span>{S["no"][k]}</span></div></div><div class="tx"><h2 class="{"s" if len(nm(x, k)) > 24 else ""}">{e(nm(x, k))}</h2><p>{e(L(x["line"], k))}</p></div><div class="nm">{S["name"][k]}</div></div>' for x in X)
    f = OUT / f'_og{k}.html'; f.write_text(f'<!DOCTYPE html><html lang="{("zh-Hant", "en")[k]}"><meta charset="utf-8">{FONT}<link rel="stylesheet" href="style.css">{CSS}<body>{b}')
    try: im = shot(f's{k}', H + f.name, 1200, 630 * len(X))
    finally: f.unlink()
    for j, x in enumerate(X): im.crop((0, 630 * j, 1200, 630 * j + 630)).save(OUT / 'og' / f'{x["slug"]}{("", "-en")[k]}.jpg', quality=84, optimize=True)
def home(k): shot(f'h{k}', H + ('', 'en/')[k], 1200, 676).crop((0, 0, 1200, 630)).save(OUT / 'og' / f'home{("", "-en")[k]}.jpg', quality=88, optimize=True)
with ThreadPoolExecutor(4) as ex:
    for r in [ex.submit(sheet, 0), ex.submit(sheet, 1), ex.submit(home, 0), ex.submit(home, 1)]: r.result()
print(len(list((OUT / 'og').glob('*.jpg'))), 'images')
