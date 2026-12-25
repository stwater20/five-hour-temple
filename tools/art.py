"""廟的 SVG：三川脊、龍、斗拱、竹節窗、藻井、供桌、天公爐。"""
import math
P=lambda pts:' '.join(f'{x:.1f},{y:.1f}' for x,y in pts)

def dragon(x0,y0,L,flip):
    """剪黏龍：沿正弦曲線的身體，背鰭與鱗片用小片拼。"""
    N=46; pts=[]
    for i in range(N+1):
        t=i/N; pts.append((t*L, -20-20*math.sin(t*math.pi*2.5+.5)*(1-.25*t)-10*(1-t), 11.5*(1-t)**.62+1.5))
    up=[];dn=[];o=[]
    for i,(x,y,w) in enumerate(pts):
        a=pts[max(0,i-1)];b=pts[min(N,i+1)];d=math.hypot(b[0]-a[0],b[1]-a[1]);nx,ny=(b[1]-a[1])/d,-(b[0]-a[0])/d
        up.append((x+nx*w,y+ny*w));dn.append((x-nx*w,y-ny*w))
        if i%2==0 and 1<i<N-2: o.append(f'<path class="c{1 if i%4 else 5}" d="M{x+nx*w-4:.1f} {y+ny*w+1:.1f}L{x+nx*(w+11)+4:.1f} {y+ny*(w+11):.1f}L{x+nx*w+5:.1f} {y+ny*w+1:.1f}z"/>')
    o.append(f'<polygon class="d-body" points="{P(up)} {P(dn[::-1])}"/>')
    for i,(x,y,w) in enumerate(pts[2:-4]):
        if w>4: o.append(f'<path class="d-scale" d="M{x-3:.1f} {y-w*.6:.1f}a4 {w*.6:.1f} 0 0 1 0 {w*1.2:.1f}"/>')
    for i in (12,28):
        x,y,w=pts[i]; o.append(f'<path class="d-leg" d="M{x:.0f} {y+w-2:.0f}l-7 13l-9 1m9-1l-4 7m4-7l5 6"/>')
    x,y,w=pts[-1]; o.append(f'<path class="c2" d="M{x-4:.0f} {y:.0f}c10-16 22-14 26-22c2 12-4 18-10 20c8 0 14 4 18 10c-12 2-26 2-34-8z"/>')
    x,y,_=pts[0]
    o.append(f'<g transform="translate({x:.0f} {y:.0f})"><path class="c5" d="M4-10C18-30 34-22 40-30C38-16 34-8 22-2zM6 8c12 12 24 8 32 14C30 24 12 22 2 14z"/><path class="d-body" d="M12-13C2-18-12-15-20-9l-9 1c-3 1-4 5-2 7l12 3l-9 5c-1 4 4 7 9 6C-6 17 10 14 14 8z"/><path class="c2" d="M-2-14c2-12 12-18 22-17c-8 5-11 11-12 18zM8-13c6-8 14-10 22-8c-8 3-12 6-15 11z"/><circle class="c4" cx="-8" cy="-7" r="4.200"/><circle cx="-9" cy="-7" r="2"/><path class="d-wh" d="M-28-5c-12-2-16-12-26-8M-26 9c-10 4-14 12-24 10"/></g>')
    return f'<g transform="translate({x0} {y0}) scale({-1 if flip else 1} 1)">'+''.join(o)+'</g>'

def tier(cx,hw,y,depth,out,orn,k):
    N=60; ri=lambda u:y+70-82*abs(u)**3.2; th=lambda u:20-13*abs(u)**4
    us=[i/N*2-1 for i in range(N+1)]
    top=[(cx+hw*u,ri(u)) for u in us]; bot=[(cx+(hw-14)*u,ri(u)+th(u)) for u in us][::-1]
    yt=lambda t:ri(t*.84)+th(t*.84)-2; yb=lambda t:y+70+depth-44*abs(t)**3
    M=round(hw/14); ts=[i/M*2-1 for i in range(M+1)]
    st=[(cx+hw*.84*t,yt(t)) for t in ts]; sb=[(cx+hw*out*t,yb(t)) for t in ts]
    o=[f'<polygon class="r-tile" points="{P(st)} {P(sb[::-1])}"/>']
    for f in (.34,.68): o.append(f'<polyline class="r-row" points="{P([(a[0]+(b[0]-a[0])*f,a[1]+(b[1]-a[1])*f) for a,b in zip(st,sb)])}"/>')
    d=''.join(f'M{a[0]:.0f} {a[1]:.0f}L{b[0]:.0f} {b[1]:.0f}' for a,b in zip(st,sb))
    o+= [f'<path class="r-rib" d="{d}"/><path class="r-hi" d="{d}" transform="translate(-1.500 0)"/>']
    o.append(f'<polygon class="r-eave" points="{P(sb)} {P([(a,b+10) for a,b in sb[::-1]])}"/>')
    o.append('<g class="r-drip">'+''.join(f'<path d="M{(a[0]+b[0])/2-6:.0f} {(a[1]+b[1])/2+5:.0f}h12l-6 11z"/>' for a,b in zip(sb,sb[1:]))+'</g>')
    o.append('<g class="r-cap">'+''.join(f'<circle cx="{a:.0f}" cy="{b+5:.0f}" r="6.500"/><circle class="in" cx="{a:.0f}" cy="{b+5:.0f}" r="2.500"/>' for a,b in sb)+'</g>')
    for s in (-1,1):
        q=lambda u,dy:f'{cx+s*hw*u:.0f} {ri(u)+dy:.0f}'
        o.append(f'<path class="r-ridge" d="M{q(.9,9)}Q{q(.95,13)} {q(.995,24)}Q{q(.93,27)} {q(.8,22)}z"/>')
        # 垂脊
        a=(cx+s*hw*.80,yt(.95)); b=(cx+s*hw*out*.93,yb(.93)+2)
        o.append(f'<path class="r-hip" d="M{a[0]:.0f} {a[1]:.0f}Q{(a[0]+b[0])/2:.0f} {(a[1]+b[1])/2+8:.0f} {b[0]:.0f} {b[1]:.0f}"/>')
    o.append(f'<polygon class="r-ridge" points="{P(top)} {P(bot)}"/><polyline class="r-gold" points="{P(top)}"/>')
    m=round(hw*.86/25)
    for j in range(-m,m+1):
        u=j*25/hw; x=cx+hw*u; yy=ri(u)+th(u)/2+1; c=(j*7+k)%4+1
        o.append(f'<path class="c{c}" d="M{x:.0f} {yy-6:.0f}l9 6l-9 6l-9-6z"/><circle class="c4" cx="{x+12.5:.0f}" cy="{yy:.0f}" r="1.800"/>')
    return ''.join(o)

def roof():
    o=['<svg class="roof" viewBox="0 0 1400 296" aria-hidden="true" focusable="false"><defs><linearGradient id="gt" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#145A4F"/><stop offset=".75" stop-color="#2E9C88"/><stop offset="1" stop-color="#4DBBA4"/></linearGradient><linearGradient id="gd" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5FD6BC"/><stop offset="1" stop-color="#1E8C78"/></linearGradient></defs>']
    o.append(tier(700,690,132,62,.985,0,0))
    # 上下檐之間的彩繪牆
    o.append('<path class="r-wall" d="M330 176h740v34H330z"/>')
    o.append('<g>'+''.join(f'<path class="c{(j%3)+1}" d="M{344+j*30} 193q7-13 15 0q7 13 15 0" fill="none"/>' for j in range(24))+'</g>')
    o.append(tier(700,430,62,66,.985,1,1))
    o.append('<path class="c5" d="M700 46c17 18 24 30 24 44a24 24 0 0 1-48 0c0-14 7-26 24-44z"/><path class="c2" d="M700 60c11 13 16 22 16 31a16 16 0 0 1-32 0c0-9 5-18 16-31z"/><circle class="c4" cx="700" cy="96" r="8"/>')
    o.append(dragon(766,132,196,False)+dragon(634,132,196,True))
    # 小脊飾：花
    for x in (150,250,1150,1250):
        y=132+70-82*abs((x-700)/690)**3.2
        o.append(f'<g transform="translate({x} {y:.0f})"><path class="c3" d="M-22 0c2-14 14-16 22-6c8-10 20-8 22 6z"/><circle class="c1" cy="-13" r="9"/><circle class="c2" cy="-13" r="4"/></g>')
    # 斗拱
    o.append('<path class="b-beam" d="M100 252h1200v44H100z"/>')
    for j in range(31):
        x=120+j*38.6
        o.append(f'<g transform="translate({x:.0f} 250)"><path class="b1" d="M-15 0h30l-5 9h-20z"/><path class="b2" d="M-11 9h22l-4 9h-14z"/><path class="b3" d="M-7 18h14l-3 9h-8z"/></g>')
    o.append('<path class="b-line" d="M100 282h1200v6H100z"/>')
    return ''.join(o)+'</svg>'
def beam(): return ''

def window(k=0):
    bars=''.join(f'<g transform="translate({x} 0)"><rect class="bam" x="-7" y="40" width="14" height="172" rx="5"/><path class="node" d="M-8 82h16M-8 126h16M-8 170h16"/></g>' for x in (56,82,108,134,160))
    rows=''.join(f'M0 {y}h216'+''.join(f'M{x+(18 if (y//18)%2 else 0)} {y}v18' for x in range(0,217,36)) for y in range(0,640,18))
    return f'<svg viewBox="0 0 216 640" preserveAspectRatio="xMidYMid slice"><path class="brick" d="M0 0h216v640H0z"/><path class="mortar" d="{rows}"/><g transform="translate(0 150)"><circle class="ring" cx="108" cy="126" r="98"/><clipPath id="wc{k}"><circle cx="108" cy="126" r="80"/></clipPath><g clip-path="url(#wc{k})"><path class="dark" d="M0 0h216v260H0z"/>{bars}</g><circle class="ring2" cx="108" cy="126" r="80"/></g><path class="dado" d="M0 540h216v100H0z"/><path class="dado2" d="M18 558h180v64H18z"/></svg>'

def halo():
    o=['<svg class="halo" viewBox="-300 -300 600 600" aria-hidden="true">']
    pt=lambda r,a:(r*math.cos(a),r*math.sin(a))
    for i,r in enumerate((62,104,150,200,254,298)):
        o.append(f'<polygon class="h{i%2}" points="{P([pt(r,math.pi/8+j*math.pi/4) for j in range(8)])}"/>')
        if i<5:
            r2=(62,104,150,200,254,298)[i+1]; n=16+8*i
            for j in range(n):
                a=2*math.pi*(j+(i%2)*.5)/n; A=pt(r+3,a);B=pt(r2-14,a+.10);C=pt(r2-14,a-.10)
                o.append(f'<path d="M{A[0]:.0f} {A[1]:.0f}L{B[0]:.0f} {B[1]:.0f}M{A[0]:.0f} {A[1]:.0f}L{C[0]:.0f} {C[1]:.0f}"/>')
    return ''.join(o)+'</svg>'

def scene(label):
    st=[(206,62,-9),(214,48,-6),(222,66,-3),(230,42,-1),(246,44,1),(254,58,4),(262,46,6),(270,64,9)]
    sticks=''.join(f'<g transform="rotate({a} 240 170)"><rect x="{x-3+ (240-x)*.35:.0f}" y="{y}" width="7" height="100" rx="2"/><rect class="tip" x="{x-3+(240-x)*.35:.0f}" y="{y}" width="7" height="13" rx="2"/></g>' for x,y,a in st)
    blk=lambda i,x:f'<g class="blk b{i}" transform="translate({x} 306)"><g class="toss"><g class="flat"><path class="bf" d="M-46 8C-40-32 40-32 46 8C24-6-24-6-46 8Z"/><path class="bl" d="M-34-3C-24-21 24-21 34-3"/><path class="bl" d="M-24-6C-16-15 16-15 24-6"/></g><g class="round"><path class="br" d="M-46 8C-40-36 40-36 46 8C24-4-24-4-46 8Z"/><path class="bh" d="M-28-11C-17-22 10-23 22-17"/></g></g></g>'
    can=lambda x:f'<g transform="translate({x} 0)"><path class="gold" d="M-15 196h30l-5-7h-20z"/><rect class="wax" x="-9" y="132" width="18" height="58" rx="3"/><path class="waxhi" d="M-4 136v48"/><g class="flame"><path class="f1" d="M0 96c12 14 14 20 14 27a14 14 0 0 1-28 0c0-7 2-13 14-27z"/><path class="f2" d="M0 110c6 8 7 11 7 15a7 7 0 0 1-14 0c0-4 1-7 7-15z"/></g></g>'
    orn=lambda x,y:f'<circle cx="{x}" cy="{y}" r="15"/><path class="ohi" d="M{x-8} {y-4}a9 9 0 0 1 7-7"/>'
    return f'''<svg class="scene" id="scene" viewBox="0 0 480 336" role="img" aria-label="{label}"><defs><linearGradient id="gl"><stop offset="0" stop-color="#6E0F0A"/><stop offset=".3" stop-color="#D8372B"/><stop offset=".48" stop-color="#F0665A"/><stop offset=".6" stop-color="#C4261D"/><stop offset="1" stop-color="#5F0D0A"/></linearGradient><linearGradient id="gg"><stop offset="0" stop-color="#9A6A12"/><stop offset=".45" stop-color="#FFE08A"/><stop offset="1" stop-color="#9A6A12"/></linearGradient><linearGradient id="gc" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#D8372B"/><stop offset="1" stop-color="#8E1610"/></linearGradient><radialGradient id="go" cx=".35" cy=".3" r=".8"><stop offset="0" stop-color="#FFB95A"/><stop offset="1" stop-color="#E0691A"/></radialGradient></defs>
<g>{can(76)}{can(404)}</g>
<g class="fruit"><path class="plate" d="M106 196h72l-12-9h-48z"/>{orn(126,175)}{orn(158,175)}{orn(142,150)}<path class="leaf" d="M142 135q4-10 14-9q-3 9-14 9z"/></g>
<g class="snack"><path class="bag" d="M308 128l5 6l5-6l5 6l5-6l5 6l5-6l5 6l5-6l5 6v62h-46c-3-20-3-42 1-68z"/><path class="bagd" d="M312 180h40v5h-40zM312 140h40v3h-40z"/><circle cx="332" cy="162" r="15"/><text x="332" y="169">乖</text></g>
<g class="tubeg" id="tube"><g class="sticks">{sticks}</g><g class="chosen"><rect x="236" y="48" width="9" height="104" rx="2"/><rect class="tip" x="236" y="48" width="9" height="16" rx="2"/></g><path class="tb" d="M198 104h84l-6 92h-72z"/><path class="tr" d="M195 100h90v10h-90zM201 184h78v12h-78z"/><path class="td" d="M240 118l29 29l-29 29l-29-29z"/><path class="tdl" d="M240 124l23 23l-23 23l-23-23z"/><text x="240" y="157">籤</text></g>
<path class="tabletop" d="M34 196h412v9H34z"/><path class="tableedge" d="M40 205h400v7H40z"/>
<path class="cloth" d="M54 212h372v46H54z"/><path class="embro" d="M54 219h372M54 251h372"/><g class="em">{''.join(f'<path d="M{x} 241c-10 0-12-14-2-14c8 0 8 10 1 9M{x} 241h26c10 0 12-14 2-14c-8 0-8 10-1 9M{x+4} 232c0-10 18-10 18 0"/>' for x in (92,142,310,360))}</g><circle class="gold" cx="240" cy="235" r="15"/><text class="emt" x="240" y="242">宮</text>
<path class="fringe" d="M54 258{''.join('q6.200 14 12.400 0' for _ in range(30))}z"/>
<ellipse class="mat" cx="240" cy="308" rx="168" ry="25"/><ellipse class="mat2" cx="240" cy="305" rx="150" ry="19"/>{blk(1,186)}{blk(2,294)}</svg>'''

def burner(name):
    return f'''<svg viewBox="0 0 320 330" aria-hidden="true"><defs><linearGradient id="gb"><stop offset="0" stop-color="#5E3A0B"/><stop offset=".28" stop-color="#C98E25"/><stop offset=".42" stop-color="#FFE39A"/><stop offset=".62" stop-color="#B87C1C"/><stop offset="1" stop-color="#4E2F08"/></linearGradient></defs>
<g class="smoke"><path d="M160 0c-14-16 12-26 0-44s10-24 2-40"/><path d="M160 0c12-14-10-28 2-42s-12-22-2-36"/></g>
<rect class="joss" id="joss" x="157" y="30" width="6" height="150"/><circle class="ember" id="ember" cx="160" cy="30" r="5.500"/><path class="foot" d="M160 180v36"/>
<ellipse class="ashbed" cx="160" cy="214" rx="104" ry="14"/>
<path class="ear" d="M58 232C18 226 18 168 46 172c14 3 10 22 0 20M262 232c40-6 40-64 12-60c-14 3-10 22 0 20"/>
<path class="pot" d="M54 214c-6 60 34 82 106 82s112-22 106-82c-30 16-182 16-212 0z"/><path class="rim" d="M46 206c0 26 228 26 228 0c0 8-2 14-8 18c-36 18-176 18-212 0c-6-4-8-10-8-18z"/>
<path class="leg" d="M88 284c-4 18-22 20-18 42h26c-2-16 14-16 16-36zM232 284c4 18 22 20 18 42h-26c2-16-14-16-16-36zM148 294h24l4 36h-32z"/>
<path class="relief" d="M78 262q10-16 20 0t20 0M202 262q10-16 20 0t20 0M70 246h180"/>
<text x="160" y="277">天公爐</text></svg>'''
