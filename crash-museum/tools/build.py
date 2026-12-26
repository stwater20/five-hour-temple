"""產生整個網站：python3 tools/build.py（只需要 Python 3）。"""
import json, html, pathlib, re
from data import HALLS, X
import art
OUT = pathlib.Path(__file__).resolve().parent.parent
BASE = 'https://five-hour-temple.sectools.tw/crash-museum/'
REPO = 'https://github.com/stwater20/five-hour-temple'
e = lambda s: html.escape(s, quote=True)
def L(v, k): return v if isinstance(v, str) else v[k]
S = dict(
 name=('國立當機博物館', 'National Museum of Crashes'),
 title=('國立當機博物館：藍白畫面、404、lp0 on fire，22 句經典錯誤訊息', 'National Museum of Crashes: 22 famous error messages, explained'),
 desc=('收藏 22 句電腦史上的經典錯誤訊息，附來歷、白話翻譯和解法。請勿觸摸展品，摸了網站會當機。', 'A museum of 22 famous error messages, with their history, meaning and fixes. Please do not touch the exhibits. The site will crash.'),
 lead=('館藏 22 件錯誤訊息，21 件為真品。請勿觸摸展品。', 'Twenty-two error messages, twenty-one of them genuine. Please do not touch the exhibits.'),
 enter=('入館參觀', 'Enter'), rand=('隨便摸一件', 'Touch something'), drag=('建築物請勿拖曳。', 'Please do not drag the building.'),
 start=('導覽', 'Guide'), up=('已連續運作', 'Uptime'), inc=('事故', 'Incidents'), lang=('EN', '中文'), skip=('跳到展品', 'Skip to the exhibits'),
 no=('請勿觸摸', 'Do not touch'), touch=('觸摸展品：', 'Touch exhibit: '), more=('來歷與解法', 'History and fix'),
 year=('年代', 'Date'), site=('出土地', 'Found in'), medium=('材質', 'Medium'),
 mean=('這句話在說什麼', 'What it means'), story=('來歷', 'History'), fix=('現在遇到怎麼辦', 'If you see it today'), src=('資料來源', 'Sources'),
 rep=('毀損事故報告書', 'Incident report'), repd=('離館前請確認您造成的損害。紀錄只存在您的瀏覽器裡。', 'Please review the damage before you leave. This record stays in your browser.'),
 none=('目前沒有事故。太可疑了。', 'No incidents so far. Suspicious.'), save=('存成圖片', 'Save as image'), clear=('湮滅證據', 'Destroy evidence'),
 cols=(('編號', '展品', '時間'), ('No.', 'Exhibit', 'Time')), nosrc=('查無出處。這就是重點。', 'None found. That is the point.'),
 prev=('上一件', 'Previous'), next=('下一件', 'Next'), back=('回到展廳', 'Back to the hall'),
 real=('真品', 'Genuine'), fake=('贗品', 'Fake'),
 foot=('本館並非國立，也不是博物館。', 'This museum is neither national nor a museum.'),
 foot2=('各產品名稱與商標屬於原公司，本館與它們無關。畫面皆為重新繪製。', 'Product names and trademarks belong to their owners, with whom we have no connection. All artwork is redrawn.'),
 code=('原始碼', 'Source code'), donate=('建議票價：小額贊助', 'Suggested admission: a small donation'), temple=('本館：五小時宮', 'Main site: The Five-Hour Temple'), more_tools=('更多神奇無用工具', 'More useless tools'),
 sug=('捐贈一句錯誤訊息', 'Donate an error message'))
FONT = '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Chiron+Sung+HK:wght@700;900&family=IBM+Plex+Mono:wght@400;600&family=Noto+Sans+TC:wght@400;500;700;900&family=VT323&display=swap">'
def one(x): return x['msg'].replace('\n', ' ')
def nm(x, k): return L(x['name'], k) if 'name' in x else one(x)
def head(k, title, desc, path, img, ld):
    zh, en = BASE + path, BASE + 'en/' + path; me = (zh, en)[k]
    root = '../' * (len([q for q in path.split('/') if q]) + k) or './'
    return f'''<!DOCTYPE html>
<html lang="{('zh-Hant', 'en')[k]}">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{me}"><link rel="alternate" hreflang="zh-Hant" href="{zh}"><link rel="alternate" hreflang="en" href="{en}"><link rel="alternate" hreflang="x-default" href="{zh}">
<meta property="og:type" content="website"><meta property="og:site_name" content="{S['name'][k]}"><meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:url" content="{me}"><meta property="og:image" content="{BASE}{img}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:locale" content="{('zh_TW', 'en_US')[k]}"><meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#008080">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' fill='%230000AA'/%3E%3Ctext x='5' y='24' font-family='Arial' font-size='22' fill='%23fff'%3E:(%3C/text%3E%3C/svg%3E">
{FONT}
<link rel="stylesheet" href="{root}style.css">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
</head>''', root
def card(x, n, k, page=False):
    v = f'<span class="verdict {x["verdict"]}">{S[x["verdict"]][k]}</span>' if 'verdict' in x else ''
    h = f'<p class="no">No. {n:02d}{v}</p>'
    if not page:
        h += f'<h3><a href="exhibits/{x["slug"]}/">{e(nm(x, k))}</a></h3>' + (f'<code>{e(one(x))}</code>' if 'name' in x else '')
    h += f'<p class="line">{e(L(x["line"], k))}</p><dl><div><dt>{S["year"][k]}</dt><dd>{e(L(x["year"], k))}</dd></div><div><dt>{S["site"][k]}</dt><dd>{e(L(x["site"], k))}</dd></div><div><dt>{S["medium"][k]}</dt><dd>{e(L(x["medium"], k))}</dd></div></dl>'
    if not page: h += f'<a class="more" href="exhibits/{x["slug"]}/" tabindex="-1" aria-hidden="true">{S["more"][k]}</a>'
    return f'''<article class="ex" id="{x['slug']}">
<div class="stage"><button class="touch" type="button" data-fx="{x['fx']}" data-slug="{x['slug']}" data-n="{n}" data-name="{e(nm(x, k))}" aria-label="{S['touch'][k]}{e(nm(x, k))}">{art.obj(x)}</button><div class="plinth"><span>{S['no'][k]}</span></div></div>
<div class="label"><div class="plate">{h}</div></div>
</article>'''
def bar(k, root, path, home=''):
    halls = ''.join(f'<a href="{home}#{h[0]}"><small>{h[1][k]}</small>{h[2][k]}</a>' for h in HALLS)
    other = root + ('en/' if k == 0 else '') + path
    return f'''<nav class="bar" aria-label="{S['start'][k]}">
<div class="menu" id="menu" hidden><b>{S['name'][k]}</b><div>{halls}<a href="{home}#report">{S['rep'][k]}</a><a href="{REPO}/issues/new">{S['sug'][k]}</a></div></div>
<button class="start" id="start" type="button" aria-expanded="false" aria-controls="menu"><i aria-hidden="true">:(</i>{S['start'][k]}</button>
<span class="tray"><span class="up"><span class="w">{S['up'][k]} </span><b id="uptime">00:00:00</b></span><a href="{home}#report">{S['inc'][k]} <b id="count">0</b></a><a href="{other}" hreflang="{('en', 'zh-Hant')[k]}">{S['lang'][k]}</a></span>
</nav>
<dialog id="crash" aria-label="{('當機畫面', 'Crash screen')[k]}"><div id="fx"></div><button id="leave" type="button">{('離開（Esc）', 'Leave (Esc)')[k]}</button></dialog>
<div id="slip" role="status" hidden></div>'''
def foot(k):
    d = ('https://sectools.tw/support', 'https://sectools.tw/en/support')[k]; t = ('https://sectools.tw/tools', 'https://sectools.tw/en/tools')[k]
    return f'<footer><p>{S["foot"][k]}</p><p class="s">{S["foot2"][k]}</p><p class="ln"><a href="{t}">{S["more_tools"][k]}</a><a href="/{('', 'en/')[k]}">{S["temple"][k]}</a><a href="{REPO}">{S["code"][k]}</a><a href="{d}">{S["donate"][k]}</a></p></footer>'
def home(k):
    num = {x['slug']: i + 1 for i, x in enumerate(X)}
    ld = {'@context': 'https://schema.org', '@graph': [{'@type': 'WebSite', 'name': S['name'][k], 'url': BASE + ('', 'en/')[k], 'inLanguage': ('zh-Hant', 'en')[k], 'description': S['desc'][k], 'publisher': {'@type': 'Organization', 'name': 'SecTools.tw', 'url': 'https://sectools.tw/'}}, {'@type': 'ItemList', 'itemListElement': [{'@type': 'ListItem', 'position': i + 1, 'name': nm(x, k), 'url': f'{BASE}{("", "en/")[k]}exhibits/{x["slug"]}/'} for i, x in enumerate(X)]}]}
    hd, root = head(k, S['title'][k], S['desc'][k], '', f'og/home{("", "-en")[k]}.jpg', ld)
    halls = ''
    for h in HALLS:
        xs = [x for x in X if x['hall'] == h[0]]
        halls += f'''<section class="hall {h[0]}" id="{h[0]}">
<header><p>{h[1][k]}</p><h2>{h[2][k]}</h2><p class="intro">{h[3][k]}</p></header>
<div class="row n{len(xs)}">{''.join(card(x, num[x['slug']], k) for x in xs)}</div>
</section>
'''
    cols = ''.join(f'<th>{c}</th>' for c in S['cols'][k])
    return f'''{hd}
<body>
<a class="skip" href="#machine">{S['skip'][k]}</a>
<div class="hero" id="hero"><canvas id="desk" aria-hidden="true"></canvas>
<div class="intro"><h1>{('國立當機<br>博物館', 'National Museum of Crashes')[k]}</h1><p>{S['lead'][k]}</p><p class="cta"><a class="b95 pri" href="#machine">{S['enter'][k]}</a><button class="b95" id="rand" type="button">{S['rand'][k]}</button></p></div>
<p class="nodrag">{S['drag'][k]}</p></div>
<main>
{halls}<section class="report" id="report" tabindex="-1"><div class="form"><h2>{S['rep'][k]}</h2><p>{S['repd'][k]}</p><table><thead><tr>{cols}</tr></thead><tbody id="log"></tbody></table><p class="none" id="none">{S['none'][k]}</p><p class="cta"><button class="b95 pri" id="save" type="button" disabled>{S['save'][k]}</button><button class="b95" id="clear" type="button" disabled>{S['clear'][k]}</button></p></div></section>
</main>
{foot(k)}
{bar(k, root, '')}
<script src="{root}app.js" data-root="{root}"></script>
</body>
</html>
'''
def page(i, k):
    x = X[i]; n = i + 1; h = next(h for h in HALLS if h[0] == x['hall']); path = f'exhibits/{x["slug"]}/'
    msg = one(x); short = msg if len(msg) < 52 else msg[:50].rsplit(' ', 1)[0]
    en = nm(x, 0)[-1].isascii()
    if 'name' in x and nm(x, 1) == nm(x, 0): t = (f'{nm(x, 0)} 是什麼意思？由來與解法', f'{nm(x, 1)}: meaning, history and fix')[k]
    elif 'name' in x: t = (f'{nm(x, 0)}{" " if en else ""}是什麼？{short} 的意思與由來', f'{nm(x, 1)}: what “{short}” means and where it came from')[k]
    else: t = (f'{short} 是什麼意思？由來與解法', f'“{short}”: meaning, history and fix')[k]
    if x['fx'] == 'fake': t = ('Task failed successfully 是真的嗎？出處考證', 'Is “Task failed successfully” a real error message?')[k]
    desc = L(x['mean'], k); url = BASE + ('', 'en/')[k]
    ld = {'@context': 'https://schema.org', '@graph': [
        {'@type': 'Article', 'headline': t[:110], 'description': desc, 'inLanguage': ('zh-Hant', 'en')[k], 'image': f'{BASE}og/{x["slug"]}{("", "-en")[k]}.jpg', 'mainEntityOfPage': url + path, 'author': {'@type': 'Organization', 'name': 'SecTools.tw', 'url': 'https://sectools.tw/'}, 'publisher': {'@type': 'Organization', 'name': 'SecTools.tw', 'url': 'https://sectools.tw/'}},
        {'@type': 'BreadcrumbList', 'itemListElement': [{'@type': 'ListItem', 'position': 1, 'name': S['name'][k], 'item': url}, {'@type': 'ListItem', 'position': 2, 'name': nm(x, k), 'item': url + path}]}]}
    hd, root = head(k, f'{t}｜{S["name"][0]}' if k == 0 else t, desc, path, f'og/{x["slug"]}{("", "-en")[k]}.jpg', ld)
    src = ''.join(f'<li><a href="{e(u)}">{e(a)}</a></li>' for a, u in x['src']) or f'<li>{S["nosrc"][k]}</li>'
    q, w = X[i - 1], X[(i + 1) % len(X)]; hm = '../../'
    fix = re.sub(r'(git pull origin main --allow-unrelated-histories|-fsanitize=address|padStart\(\)|GetLastError\(\)|C-00000291)', r'<code>\1</code>', e(L(x['fix'], k)))
    return f'''{hd}
<body class="solo {x['hall']}">
<header class="top"><a href="{hm}">{S['name'][k]}</a><a href="{hm}#{x['hall']}">{h[1][k]}　{h[2][k]}</a></header>
<main class="hall {x['hall']}">
{card(x, n, k, True)}
<div class="text"><h1>{e(nm(x, k))}</h1>{f'<pre>{e(x["msg"])}</pre>' if 'name' in x or chr(10) in x['msg'] else ''}
<h2>{S['mean'][k]}</h2><p>{e(L(x['mean'], k))}</p>
<h2>{S['story'][k]}</h2><p>{e(L(x['story'], k))}</p>
<h2>{S['fix'][k]}</h2><p>{fix}</p>
<h2>{S['src'][k]}</h2><ul>{src}</ul></div>
</main>
<nav class="pn"><a href="../{q['slug']}/"><small>{S['prev'][k]}</small>{e(nm(q, k))}</a><a href="../{w['slug']}/"><small>{S['next'][k]}</small>{e(nm(w, k))}</a></nav>
{foot(k)}
{bar(k, root, path, hm)}
<script src="{root}app.js" data-root="{root}"></script>
</body>
</html>
'''
def put(p, s): p = OUT / p; p.parent.mkdir(parents=True, exist_ok=True); p.write_text(s)
if __name__ == '__main__':
    put('museum.svg', art.facade()); urls = ['']
    put('index.html', home(0)); put('en/index.html', home(1))
    for i, x in enumerate(X):
        urls.append(f'exhibits/{x["slug"]}/')
        for k in (0, 1): put(('', 'en/')[k] + urls[-1] + 'index.html', page(i, k))
    alt = lambda u: f'<xhtml:link rel="alternate" hreflang="zh-Hant" href="{BASE}{u}"/><xhtml:link rel="alternate" hreflang="en" href="{BASE}en/{u}"/>'
    put('sitemap.xml', '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n' + ''.join(f'<url><loc>{BASE}{q}{u}</loc>{alt(u)}</url>\n' for u in urls for q in ('', 'en/')) + '</urlset>\n')
    print('pages', 2 + 2 * len(X))
