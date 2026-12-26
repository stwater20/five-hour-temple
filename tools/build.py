"""產生全部 HTML 與 sitemap.xml：python3 tools/build.py
籤詩在 fortunes.py，錯誤訊息說明在 errors.py，圖在 art.py。只用標準函式庫。"""
import json,html,pathlib,datetime
from fortunes import Q,T
from errors import E,ALIAS,RELATED,ICON
from art import roof,beam,window,halo,scene,burner
OUT=pathlib.Path(__file__).resolve().parent.parent
TODAY=datetime.date.today().isoformat()
e=lambda s:html.escape(s,quote=True)
D='〇一二三四五六七八九'
def zhn(n): return D[n] if n<10 else ('十' if n<20 else '二十')+(D[n%10] if n%10 else '')

STAR='<svg viewBox="0 0 16 16" aria-hidden="true"><path d="M8 .25l2.4 4.87 5.35.78-3.87 3.78.91 5.32L8 12.5l-4.79 2.5.91-5.32L.25 5.9l5.35-.78z"/></svg>'
CUP='<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 9h14v6a6 6 0 0 1-6 6H9a6 6 0 0 1-6-6ZM17 10h2a3 3 0 0 1 0 6h-2M6 5V3m4 2V2m4 3V3"/></svg>'
BASE='https://five-hour-temple.sectools.tw/'

L={'zh':dict(
 lang='zh-Hant',url=BASE,root='',og='zh_TW',og2='en_US',ld='#website',cur='TWD',name='五小時宮',
 title='Claude 用量上限與錯誤訊息查詢，附五小時重置計時｜五小時宮',ogt='五小時宮：抽一張 Claude Rate Limit 籤詩',
 desc='Claude 被擋住了？查 session limit、weekly limit、529、429、Prompt is too long 等訊息是什麼意思、何時重置、該怎麼辦，附五小時重置倒數。順便抽一支籤。',
 ogd='搖籤、擲筊，看今天 Claude 用哪一句話把你擋在門外。',
 skip='跳到求籤',theme='切換日夜模式',other='en/',otherlang='en',otherl='EN',otherfull='English',starl='在 GitHub 上給這個專案一顆星',
 ledl='暫停或繼續跑馬燈',h1='五小時宮',sub='THE FIVE-HOUR TEMPLE',scene='供桌上放著籤筒、水果和一包綠色乖乖，桌前有一對筊杯',
 say='心裡想著你的 prompt，誠心搖一支籤。',btn='求籤',couplet='',
 h_inc='點一炷香，等五小時',p_inc='五小時視窗從你送出第一則訊息開始算。點一炷香，香燒完，額度就回來了。這頁開著，分頁標題會幫你倒數。',
 lit='剛送出第一則訊息，點香',or_='已經被擋住了？訊息上寫幾點重置：',at='照這個時間點香',snuff='把香熄掉',idle='尚未點香',privacy='時間只存在你自己的瀏覽器裡。',
 h_cab='籤詩櫃',p_cab='二十四支籤，每支都附白話解釋。被擋住了就把訊息貼進來，直接找到那一格。',ph='貼上你看到的錯誤訊息',sl='搜尋籤詩',
 none='查無此籤，可能是新的死法。',report='回報這句訊息，讓本宮刻一支新籤',
 got='已求得',save='存成圖片',link='複製連結',again='再求一支',close='關閉',dl=('所求','行人','失物'),src='出處',plain='白話',
 h_faq='香客常問',
 faq=[('Claude 的用量上限多久重置一次？','五小時上限從你送出第一則訊息開始算，五小時後全額恢復。上面還有一層每週上限，在每週固定的時間重置，所以有時會看到重置時間落在好幾天後。'),
  ('為什麼在網頁聊天，Claude Code 也沒額度了？','claude.ai、Claude Code、Claude Desktop 共用同一份帳號額度，在哪裡用都算在一起。'),
  ('被擋住的時候，換模型有用嗎？','看訊息寫哪一種。session limit 和 weekly limit 是所有模型共用，換了也沒用。訊息點名 Opus 或 Sonnet 時，才能用 /model 換到別的系列繼續。'),
  ('除了等，還能做什麼？','可以開 usage credits，或改用 API 按量計費。平常換題目就開新對話，額度會燒得慢一點。抽籤沒有用，但比乾等有趣。')],
 offer='本宮由 <a href="https://sectools.tw/tools" rel="noopener">SecTools.tw</a> 供奉，收錄於<a href="https://sectools.tw/tools" rel="noopener">神奇無用工具集</a>。',
 fine='本宮與 Anthropic 無關，不具法律效力，也不會替你增加額度。<br>方案規則會變，請以官方文件為準。解籤內容核對於 2026 年 12 月。',
 more='這句的完整說明與解法',home='五小時宮',browse='依錯誤訊息查解法',fkind='類型',fsw='換模型有用嗎',fheal='會自己恢復嗎',hdo='該怎麼做',hvar='也可能長這樣',hrel='相關的訊息',hsrc='資料來源',cta='回廟裡求一支籤',drew='這句訊息在本宮是',checked='核對於 2026 年 12 月，訊息文字與規則可能更新，以官方文件為準。',
 srcl='原始碼',don='小額贊助',donu='https://sectools.tw/support',app='五小時宮：Rate Limit 籤詩',appd='以宮廟籤詩的形式，解釋 Claude 各介面出現過的用量上限與錯誤訊息。',req='需支援 JavaScript 的瀏覽器'),
'en':dict(
 lang='en',url=BASE+'en/',root='../',og='en_US',og2='zh_TW',ld='#website-en',cur='USD',name='The Five-Hour Temple',
 title='Claude Usage Limit Messages Explained, with a 5-Hour Reset Timer | The Five-Hour Temple',ogt='The Five-Hour Temple: Draw a Claude Rate Limit Oracle',
 desc='Blocked by Claude? Look up what session limit, weekly limit, 529, 429 and Prompt is too long mean, when they reset and what to do, with a five-hour reset timer. Then draw a fortune.',
 ogd='Shake the tube, toss the moon blocks, and see which message Claude blocks you with today.',
 skip='Skip to the tube',theme='Toggle day and night',other='../',otherlang='zh-Hant',otherl='中文',otherfull='中文',starl='Star this project on GitHub',
 ledl='Pause or resume the LED sign',h1='Five-Hour Temple',sub='五小時宮',scene='An altar with a tube of fortune sticks, fruit and a green bag of snacks, with a pair of moon blocks in front',
 say='Hold your prompt in mind and shake the tube.',btn='Shake',
 couplet='<p class="gloss">On the pillars: <q>Contexts grown too long must be cut</q> and <q>Quotas used up will return</q>.</p>',
 h_inc='Light one stick, wait five hours',p_inc='The five-hour window starts with your first message. Light a stick then; when it burns out, your allowance is back. Leave this page open and the tab title counts down for you.',
 lit='I just sent my first message',or_='Already blocked? The message says it resets at:',at='Light it for this time',snuff='Put it out',idle='Not lit',privacy='The time stays in your own browser.',
 h_cab='The fortune cabinet',p_cab='Twenty-four fortunes, each with a plain explanation. If you are blocked right now, paste the message and go straight to its drawer.',ph='Paste the error you are seeing',sl='Search the fortunes',
 none='No such fortune. You may have found a new way to be blocked.',report='Report the message and the temple will carve a new stick',
 got='Drawn',save='Save image',link='Copy link',again='Draw again',close='Close',dl=('What you seek','The traveller','Lost item'),src='Source',plain='In plain words',
 h_faq='What pilgrims ask',
 faq=[('How often does a Claude usage limit reset?','The five-hour limit starts with your first message and resets in full five hours later. A weekly limit sits on top and resets at a fixed time each week, which is why a reset can land several days away.'),
  ('Why did chatting on the web use up Claude Code?','claude.ai, Claude Code and Claude Desktop share one account allowance, so usage anywhere counts toward the same limit.'),
  ('Does switching models help when I am blocked?','It depends on the message. The session and weekly limits are shared by all models, so switching does nothing. If the message names Opus or Sonnet, use /model to pick one outside that family and carry on.'),
  ('What can I do besides wait?','Turn on usage credits, or use the API with pay-as-you-go billing. Starting a new chat for each new topic makes your allowance last longer. Shaking the tube does nothing, but it beats watching the clock.')],
 offer='Offered at <a href="https://sectools.tw/tools" rel="noopener">SecTools.tw</a>, filed under <a href="https://sectools.tw/tools" rel="noopener">gloriously useless tools</a>.',
 fine='Not affiliated with Anthropic, legally meaningless, and it will not raise your quota.<br>Plan rules change, so trust the official docs. Explanations checked in December 2026.',
 more='Full explanation and fixes',home='The Five-Hour Temple',browse='Find a fix by message',fkind='Type',fsw='Does switching models help?',fheal='Does it clear by itself?',hdo='What to do',hvar='It can also read',hrel='Related messages',hsrc='Sources',cta='Draw a fortune at the temple',drew='At the temple, this message is',checked='Checked in December 2026. Wording and rules change, so the official docs win.',
 srcl='Source',don='Donate',donu='https://sectools.tw/en/support',app='The Five-Hour Temple: Rate Limit Oracle',appd='A temple oracle that explains the usage-limit and error messages Claude shows across its interfaces.',req='Requires JavaScript')}

def icon(n,c=''): return f'<svg class="ico{c}" viewBox="0 0 48 48" aria-hidden="true"><path d="{ICON[n]}"/></svg>'
BYN={q[0]:q for q in Q}
def eurl(k,n): return (BASE if k=='zh' else BASE+'en/')+'errors/'+E[n][0]+'/'
def info(q,k):
    n,tier,msg,kw,src,zh,en=q; z=k=='zh'
    if src=='WRAP': src=("Claude Code 官方文件","Claude Code docs","https://code.claude.com/docs/en/interactive-mode#keep-working-briefly-past-a-usage-limit")
    return dict(n=n,poem=(zh if z else en)[0],plain=(zh if z else en)[1],cells=(zh if z else en)[2:],src=(src[0 if z else 1],src[2]),
      num=f'第{zhn(n)}籤' if z else f'No. {n}',tier=((tier if len(tier)==2 else tier+'籤') if z else T[tier][1]),
      msg=msg or ('（無訊息，額度尚存）' if z else '(no message, quota intact)'),good=T[tier][0],kw=kw)
def srclink(i): return f'<a href="{e(i["src"][1])}" target="_blank" rel="noopener">{e(i["src"][0])}</a>' if i['src'][1] else e(i['src'][0])
def slip(q,k,more='',h='h3',plain=True):
    t=L[k]; z=k=='zh'; i=info(q,k); sep='：' if z else ': '
    lines=''.join('<span>'+(e(l).replace(' Sonnet ','<em>Sonnet</em>') if z else e(l))+'</span>' for l in i['poem'].split('|'))
    tail=f'''
<p class="plain"><b>{t['plain']}</b>{e(i['plain'])}</p>{more}
<p class="src">{t['src']}{sep}{srclink(i)}</p>''' if plain else ''
    return f'''<article class="slip" data-tier="{i['good']}"><header>{icon(i['n'])}<div><span>{t['name']}</span><{h} class="num">{i['num']}</{h}></div><strong>{i['tier']}</strong></header>
<p class="poem">{lines}</p>
<code class="msg">{e(i['msg'])}</code>
<dl>{''.join(f'<div><dt>{x}</dt><dd>{e(y)}</dd></div>' for x,y in zip(t['dl'],i['cells']))}</dl>{tail}</article>'''
def drawer(q,k):
    t=L[k]; z=k=='zh'; i=info(q,k); n=i['n']; m=ALIAS.get(n,n)
    more=f'<p class="more"><a href="errors/{E[m][0]}/">{t["more"]}</a></p>' if n!=24 else ''
    return f'''<li class="drawer" id="q{n}" data-n="{n}" data-tier="{i['good']}" data-k="{e(i['kw'])}"{f' data-page="errors/{E[n][0]}/"' if n in E else ''}><details>
<summary><b>{zhn(n) if z else n}</b><code>{e(i['msg'])}</code>{icon(n)}<i>{i['tier']}</i></summary>
{slip(q,k,more)}</details></li>'''

def HEAD(k,title,desc,ogt,ogd,path,img,ld,r):
    t=L[k]; title,desc,ogt,ogd=map(e,(title,desc,ogt,ogd))
    return f'''<!DOCTYPE html>
<html lang="{t['lang']}">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">

<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{t['url']}{path}">
<link rel="alternate" hreflang="zh-Hant" href="{BASE}{path}">
<link rel="alternate" hreflang="en" href="{BASE}en/{path}">
<link rel="alternate" hreflang="x-default" href="{BASE}{path}">
<meta name="robots" content="index,follow,max-image-preview:large">
<meta name="author" content="SecTools.tw">

<meta property="og:type" content="{'article' if path else 'website'}">
<meta property="og:site_name" content="{t['name']}">
<meta property="og:locale" content="{t['og']}">
<meta property="og:locale:alternate" content="{t['og2']}">
<meta property="og:title" content="{ogt}">
<meta property="og:description" content="{ogd}">
<meta property="og:url" content="{t['url']}{path}">
<meta property="og:image" content="{img}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{ogt}">
<meta name="twitter:description" content="{ogd}">
<meta name="twitter:image" content="{img}">

<link rel="icon" href="data:image/svg+xml,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'><rect width='32' height='32' rx='6' fill='%23C4261D'/><path d='M16 4l11 12-11 12L5 16z' fill='%23F7CCC8'/><path d='M16 9v14M11 13h10M12 19h8' stroke='%238A1420' stroke-width='2.4'/></svg>">
<meta name="theme-color" content="#0B1917" media="(prefers-color-scheme: dark)">
<meta name="theme-color" content="#D7E1DA" media="(prefers-color-scheme: light)">
<script>
(function(){{
  var t;
  try{{ t = localStorage.getItem('temple-theme'); }}catch(e){{}}
  if(t !== 'light' && t !== 'dark'){{
    t = (window.matchMedia && window.matchMedia('(prefers-color-scheme: dark)').matches) ? 'dark' : 'light';
  }}
  document.documentElement.setAttribute('data-theme', t);
  document.documentElement.classList.add('js');
}})();
</script>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=LXGW+WenKai+TC:wght@400;700&family=Noto+Serif+TC:wght@{'900' if k=='zh' else '500;700;900'}&family=Noto+Sans+TC:wght@400;500;700&{'' if k=='zh' else 'family=IBM+Plex+Sans:wght@400;500;700&'}family=IBM+Plex+Mono:wght@400;500&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{r}style.css">

<script type="application/ld+json">
{json.dumps(ld,ensure_ascii=False,indent=1)}
</script>
</head>
'''

def page(k):
    t=L[k]; z=k=='zh'; r=t['root']
    ld={"@context":"https://schema.org","@graph":[
     {"@type":"WebSite","@id":BASE+t['ld'],"url":t['url'],"name":t['name'],"inLanguage":t['lang'],"publisher":{"@type":"Organization","name":"SecTools.tw","url":"https://sectools.tw/"}},
     {"@type":"WebApplication","name":t['app'],"url":t['url'],"applicationCategory":"EntertainmentApplication","operatingSystem":"Any","browserRequirements":t['req'],"description":t['appd'],"isPartOf":{"@id":BASE+t['ld']},"offers":{"@type":"Offer","price":"0","priceCurrency":t['cur']}},
     {"@type":"FAQPage","mainEntity":[{"@type":"Question","name":a,"acceptedAnswer":{"@type":"Answer","text":b}} for a,b in t['faq']]}]}
    return HEAD(k,t['title'],t['desc'],t['ogt'],t['ogd'],'',BASE+'og.png',ld,r)+f'''<body>
<a class="skip" href="#altar">{t['skip']}</a>

{NAV(k,'')}
<header class="temple" id="altar">
  <canvas id="sky" aria-hidden="true"></canvas>
  <div class="facade">
    {roof()}
    <button class="led" id="led" type="button" aria-label="{t['ledl']}" aria-pressed="false"><canvas aria-hidden="true"></canvas></button>
    <div class="front">
      <div class="bay" aria-hidden="true">{window()}</div>
      <p class="pillar" lang="zh-Hant"><span>額度用盡自會還</span></p>
      <div class="hall">
        {halo()}
        <div class="plaque"><h1>{t['h1']}</h1><p lang="{'en' if z else 'zh-Hant'}">{t['sub']}</p></div>
        {scene(e(t['scene']))}
        <p class="say" id="say" aria-live="polite">{t['say']}</p>
        <button class="btn" id="drawBtn" type="button">{t['btn']}</button>
      </div>
      <p class="pillar" lang="zh-Hant"><span>上文過長終須斷</span></p>
      <div class="bay" aria-hidden="true">{window(1)}</div>
    </div>
    <div class="stairs" aria-hidden="true"><i></i><i></i></div>
  </div>
  <canvas id="lanterns" aria-hidden="true"></canvas>
</header>

<main>
<section class="incense" id="incense"><div class="wrap">
  <div class="words">
    <h2>{t['h_inc']}</h2>
    <p>{t['p_inc']}</p>
    <button class="btn" id="lightBtn" type="button">{t['lit']}</button>
    <form id="resetForm">
      <label for="resetAt">{t['or_']}</label>
      <span class="row"><input type="time" id="resetAt" required><button class="btn ghost" type="submit">{t['at']}</button></span>
    </form>
    <p class="small">{t['privacy']}</p>
  </div>
  <div class="burner" id="burner">
    {burner(t['name'])}
    <p class="clock"><strong id="clock">0:00:00</strong><span id="clockNote">{t['idle']}</span></p>
    <button class="textbtn" id="snuffBtn" type="button" hidden>{t['snuff']}</button>
  </div>
  {t['couplet']}
</div></section>

<section class="cabinet" id="cabinet"><div class="wrap">
  <div class="cab-head">
    <div><h2>{t['h_cab']}</h2><p>{t['p_cab']}</p></div>
    <p class="got">{t['got']} <b id="got">0</b> / {len(Q)}</p>
  </div>
  <input type="search" id="find" placeholder="{t['ph']}" aria-label="{t['sl']}" autocomplete="off" spellcheck="false">
  <ol class="drawers" id="drawers">
{chr(10).join(drawer(q,k) for q in Q)}
  </ol>
  <p class="none" id="none" role="status" hidden>{t['none']} <a href="https://github.com/stwater20/five-hour-temple/issues/new" target="_blank" rel="noopener">{t['report']}</a></p>
</div></section>

<section class="faq"><div class="wrap">
  <h2>{t['h_faq']}</h2>
  <dl>
{chr(10).join(f'    <div><dt>{a}</dt><dd>{b}</dd></div>' for a,b in t['faq'])}
  </dl>
</div></section>
</main>

{FOOT(k,'')}
<dialog id="slipBox" aria-label="{t['h_cab']}">
  <div id="slipHere"></div>
  <div class="acts">
    <button class="btn" id="againBtn" type="button">{t['again']}</button>
    <button class="btn ghost" id="saveBtn" type="button">{t['save']}</button>
    <button class="btn ghost" id="linkBtn" type="button">{t['link']}</button>
    <button class="btn ghost" id="closeBtn" type="button">{t['close']}</button>
  </div>
</dialog>

<script src="{r}scene.js" defer></script>
<script src="{r}app.js" defer></script>
</body>
</html>
'''

def other(k,path): d=path.count('/'); return '../'*d+('en/'+path if k=='zh' else '../'+path)
def NAV(k,path):
    t=L[k]; home='../'*path.count('/') or './'
    brand=f'<a class="chip brand" href="{home}">{t["home"]}</a>' if path else '<a class="chip brand" href="https://sectools.tw/tools" rel="noopener">SecTools.tw</a>'
    return f'''<nav class="topbar">
  {brand}
  <div class="tools">
    <button class="chip" id="themeBtn" type="button" aria-label="{t['theme']}" title="{t['theme']}"><span class="night">夜</span><span class="day">日</span></button>
    <a class="chip" href="{other(k,path)}" hreflang="{t['otherlang']}">{t['otherl']}</a>
    <a class="chip star" href="https://github.com/stwater20/five-hour-temple" target="_blank" rel="noopener" aria-label="{t['starl']}">{STAR}<span>Star</span><b id="starCount"></b></a>
  </div>
</nav>
'''
def FOOT(k,path):
    t=L[k]
    return f'''<footer>
  <p>{t['offer']}</p>
  <p class="small">{t['fine']}</p>
  <p class="links"><a href="{other(k,path)}" hreflang="{t['otherlang']}">{t['otherfull']}</a><a href="https://github.com/stwater20/five-hour-temple" target="_blank" rel="noopener">{t['srcl']}</a><a href="/crash-museum/{'' if k=='zh' else 'en/'}">{'分館：國立當機博物館' if k=='zh' else 'Annex: National Museum of Crashes'}</a><a class="st-coffee" href="{t['donu']}" target="_blank" rel="noopener noreferrer">{CUP}<span>{t['don']}</span></a></p>
</footer>
'''

def errpage(n,k):
    t=L[k]; z=k=='zh'; slug,variants,zh,en=E[n]; title,ans,facts,steps=zh if z else en; i=info(BYN[n],k)
    path=f'errors/{slug}/'; up='../../'; r=up if z else up+'../'; url=eurl(k,n)
    ld={"@context":"https://schema.org","@graph":[
      {"@type":"TechArticle","headline":title,"description":ans,"inLanguage":t['lang'],"url":url,"mainEntityOfPage":url,"image":BASE+f"og/{slug}{'' if z else '-en'}.jpg","datePublished":"2026-12-25","dateModified":TODAY,"author":{"@type":"Organization","name":"SecTools.tw","url":"https://sectools.tw/"},"publisher":{"@type":"Organization","name":"SecTools.tw","url":"https://sectools.tw/"}},
      {"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":t['name'],"item":t['url']},{"@type":"ListItem","position":2,"name":title,"item":url}]}]}
    li=lambda s:e(s)
    rel=''.join(f'<li><a href="../{E[m][0]}/"><code>{e(info(BYN[m],k)["msg"])}</code><span>{e((E[m][2] if z else E[m][3])[0])}</span></a></li>' for m in RELATED[n])
    return HEAD(k,title+('｜五小時宮' if z else ' | Five-Hour Temple'),ans,title,ans,path,BASE+f"og/{slug}{'' if z else '-en'}.jpg",ld,r)+f'''<body class="doc">
{NAV(k,path)}
<div class="eaves" aria-hidden="true"></div>
<main class="errmain">
<article class="err">
  <h1>{e(title)}</h1>
  <code class="term">{e(i['msg'])}</code>
  <p class="ans">{e(ans)}</p>
  <dl class="facts"><div><dt>{t['fkind']}</dt><dd>{e(facts[0])}</dd></div><div><dt>{t['fsw']}</dt><dd>{e(facts[1])}</dd></div><div><dt>{t['fheal']}</dt><dd>{e(facts[2])}</dd></div></dl>
  <h2>{t['hdo']}</h2>
  <ol>{''.join(f'<li>{li(x)}</li>' for x in steps)}</ol>
  <h2>{t['hvar']}</h2>
  <ul class="vars">{''.join(f'<li><code>{e(v)}</code></li>' for v in variants)}</ul>
  <h2>{t['hsrc']}</h2>
  <p class="small">{srclink(i)}{'、' if z else ', '}<a href="https://code.claude.com/docs/en/errors" target="_blank" rel="noopener">{'Claude Code 官方錯誤文件' if z else 'Claude Code error reference'}</a>{'、' if z else ', '}<a href="https://support.claude.com/en/articles/11647753-how-do-usage-and-length-limits-work" target="_blank" rel="noopener">{'Claude 支援中心' if z else 'Claude Help Center'}</a><br>{t['checked']}</p>
</article>
<aside>
  <p class="small">{t['drew']}</p>
  {slip(BYN[n],k,h='p',plain=False)}
  <a class="btn" href="{up}#altar">{t['cta']}</a>
</aside>
<section class="rel"><h2>{t['hrel']}</h2><ul>{rel}</ul></section>
</main>
{FOOT(k,path)}
<script src="{r}app.js" defer></script>
</body>
</html>
'''

if __name__=='__main__':
    for k,d in (('zh',OUT),('en',OUT/'en')):
        d.mkdir(exist_ok=True); (d/'index.html').write_text(page(k))
        for n in E:
            p=d/'errors'/E[n][0]; p.mkdir(parents=True,exist_ok=True); (p/'index.html').write_text(errpage(n,k))
    X=[('',1.0)]+[(f'errors/{E[n][0]}/',.8) for n in E]
    urls=''.join(f'''  <url>
    <loc>{BASE}{pre}{p}</loc>
    <xhtml:link rel="alternate" hreflang="zh-Hant" href="{BASE}{p}"/>
    <xhtml:link rel="alternate" hreflang="en" href="{BASE}en/{p}"/>
    <xhtml:link rel="alternate" hreflang="x-default" href="{BASE}{p}"/>
    <lastmod>{TODAY}</lastmod>
  </url>
''' for p,_ in X for pre in ('','en/'))
    (OUT/'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"\n        xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'+urls+'</urlset>\n')
    print('pages',2+2*len(E))
