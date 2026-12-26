"""展品與建築的 SVG。展品畫布 360x300，底部貼齊 y=300。"""
import html
from math import sin, cos, pi
E = html.escape
def t(x, y, s, size=14, fill='#fff', font='m', anchor='start', extra=''):
    return f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}" class="f{font}" text-anchor="{anchor}" {extra}>{E(s)}</text>'
def r(x, y, w, h, fill, rx=0, extra=''):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" {extra}/>'
def p(d, fill='none', stroke='none', w=0, extra=''):
    return f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" {extra}/>'
def c(x, y, q, fill, extra=''):
    return f'<circle cx="{x}" cy="{y}" r="{q}" fill="{fill}" {extra}/>'

def crt(inner, bg, body=('#E3DBC3', '#C6BC9F', '#9C9277')):
    a, b, d = body
    return (p('M120 262h120l18 38H102z', b) + r(92, 290, 176, 10, d, 3) +
            p('M40 22h280a14 14 0 0 1 14 14v208a18 18 0 0 1-18 18H44a18 18 0 0 1-18-18V36a14 14 0 0 1 14-14z', a) +
            p('M26 226v18a18 18 0 0 0 18 18h272a18 18 0 0 0 18-18v-18z', b) + r(46, 40, 268, 184, d, 16) + r(54, 48, 252, 168, bg, 12) +
            f'<svg x="54" y="48" width="252" height="168" viewBox="0 0 252 168">{inner}</svg>' +
            p('M66 58c60-8 170-8 226 0l-60 44C170 92 100 98 66 116z', '#fff', extra='opacity=".07"') +
            c(296, 243, 5, '#4BD66B') + r(54, 238, 46, 9, d, 2))
def bev(x, y, w, h, title, body, bar='#000080'):
    return (r(x, y, w, h, '#C3C7CB') + p(f'M{x} {y+h}V{y}H{x+w}', stroke='#fff', w=2) + p(f'M{x} {y+h}H{x+w}V{y}', stroke='#3A3A3A', w=2) +
            r(x+4, y+4, w-8, 20, bar) + t(x+10, y+18, title, 12, '#fff', 's', extra='font-weight="700"') + r(x+w-22, y+7, 14, 14, '#C3C7CB') +
            p(f'M{x+w-19} {y+10}l8 8m0-8l-8 8', stroke='#000', w=1.8) + body)
def btn(x, y, w, s, fill='#C3C7CB'):
    return r(x, y, w, 24, fill) + p(f'M{x} {y+24}V{y}H{x+w}', stroke='#fff', w=1.6) + p(f'M{x} {y+24}H{x+w}V{y}', stroke='#3A3A3A', w=1.6) + t(x+w/2, y+16, s, 12, '#000', 's', 'middle')
def cross(x, y, q=15):
    return c(x, y, q, '#E0261B') + p(f'M{x-q*.4} {y-q*.4}l{q*.8} {q*.8}m0-{q*.8}l-{q*.8} {q*.8}', stroke='#fff', w=q/4)
def face(px, x, y, col='#fff'):
    inner = ['..........', '#.#....#.#', '.#......#.', '#.#....#.#', '.....#....', '....##....', '..........', '...####...', '..#....#..', '..........']
    m = ['.################.', '#................#', '#.##############.#'] + ['#.#.' + v + '.#.#' for v in inner] + ['#.##############.#', '#................#', '#..........####..#', '#................#', '.################.', '.#..............#.', '.################.']
    return ''.join(r(x+i*px, y+j*px, px+.3, px+.3, col) for j, row in enumerate(m) for i, k in enumerate(row) if k == '#')

def moth(s=1, x=0, y=0):
    return f'<g transform="translate({x} {y}) scale({s})">' + p('M0 0C-14-26-46-30-52-14c-4 14 22 24 52 18z', '#8C6A45', '#5B4027', 1.5, 'class="wl"') + p('M0 0C14-26 46-30 52-14c4 14-22 24-52 18z', '#8C6A45', '#5B4027', 1.5, 'class="wr"') + p('M0 6c-12 2-30 8-30 18s22 8 30-8c8 16 30 18 30 8S12 8 0 6z', '#A98559', '#5B4027', 1.5) + p('M-40-13q12 4 26 8M40-13q-12 4-26 8', stroke='#D9BE8F', w=2.5) + p('M0-8c5 0 6 12 4 26l-4 8-4-8C-6 4-5-8 0-8z', '#4A331F') + p('M-2-8q-6-12-14-14M2-8q6-12 14-14', stroke='#4A331F', w=1.5) + '</g>'

def a_moth():
    g = ''.join(p(f'M58 {y}h244', stroke='#9DB8A8', w=.8) for y in range(62, 262, 14)) + ''.join(p(f'M{x} 48v214', stroke='#9DB8A8', w=.8) for x in range(74, 302, 14))
    return p('M34 284l18-256h256l18 256z', '#3C2A1E') + p('M44 274l12-240h248l12 240z', '#EFE6CB') + g + p('M50 262l-4 8h270l-4-8z', '#D9CDA8') + t(66, 78, '9/9', 22, '#29324E', 'h') + t(66, 110, '1545  Relay #70 Panel F', 17, '#29324E', 'h') + t(118, 130, '(moth) in relay.', 17, '#29324E', 'h') + moth(.95, 170, 172) + r(118, 162, 106, 22, '#F6EBB4', 1, 'opacity=".55" transform="rotate(-4 170 172)"') + t(62, 226, 'First actual case of bug', 19, '#29324E', 'h') + t(62, 248, 'being found.', 19, '#29324E', 'h')
def flame(x, y, s=1):
    return f'<g class="flame" transform="translate({x} {y}) scale({s})">' + p('M0 0c-24 0-32-22-22-40 4 8 8 8 10 4-4-18 6-32 14-40 0 14 22 26 22 50C24-8 14 0 0 0z', '#F2541B') + p('M0 0c-14 0-18-12-12-24 6 6 8-2 8-14 10 8 16 16 16 26C12-4 8 0 0 0z', '#FFC43A') + '</g>'
def a_fire():
    holes = ''.join(c(88, y, 3, '#6F5E4A') + c(272, y, 3, '#6F5E4A') for y in range(18, 150, 13))
    bars = ''.join(r(98, y, 164, 13, '#CFE6D2') for y in range(14, 150, 26))
    return p('M78 6h204v152H78z', '#F7F4E8') + bars + holes + t(108, 50, 'lp0: printer status', 13, '#26302A') + t(108, 76, 'lp0 on fire', 23, '#26302A', extra='font-weight="700"') + t(108, 102, 'lp0 on fire', 13, '#26302A') + t(108, 126, 'lp0 on fire', 13, '#26302A') + flame(70, 156, 1.1) + flame(292, 152, .95) + flame(262, 150, .7) + p('M40 150h280l22 40v96a10 10 0 0 1-10 10H28a10 10 0 0 1-10-10v-96z', '#D9D2BE') + p('M40 150h280l22 40H18z', '#EFE9D8') + r(70, 160, 220, 12, '#2B2824', 4) + r(18, 236, 324, 12, '#B9B19A') + r(244, 206, 74, 16, '#3B3730', 3) + c(258, 214, 4, '#F2541B') + c(274, 214, 4, '#FFC43A') + r(30, 292, 40, 8, '#6B6452') + r(290, 292, 40, 8, '#6B6452')
def a_lcd():
    return p('M44 92h272l18 30v166H26V122z', '#DAD6C8') + p('M44 92h272l18 30H26z', '#EFECE2') + p('M108 62h150l10 40H98z', '#FBFAF4') + p('M100 98h166l6 12H94z', '#55524A') + r(26, 196, 308, 8, '#B4AF9E') + r(46, 214, 268, 62, '#C9C4B4', 4) + r(140, 238, 80, 9, '#8E8977', 4) + r(48, 134, 208, 48, '#2F332B', 5) + r(56, 141, 192, 34, '#A6C64A', 2) + t(152, 165, 'PC LOAD LETTER', 22, '#1D2A0B', 'p', 'middle') + ''.join(r(270 + 22 * (i % 2), 136 + 24 * (i // 2), 16, 16, k, 3) for i, k in enumerate(['#55A35A', '#8E8977', '#8E8977', '#D3A03B'])) + r(26, 288, 308, 12, '#8E8977')
def a_bios():
    keys = ''
    for j, n in enumerate([13, 13, 12, 11]):
        for i in range(n):
            keys += r(34 + i * 22.6 + j * 5, 200 + j * 20, 19, 16, '#F3EEDF' if (i + j) % 5 else '#CFC7B0', 3, 'stroke="#9C9277" stroke-width="1"')
    return p('M180 176C180 120 60 150 60 92S150 60 150 26', stroke='#4A453A', w=6) + r(136, 6, 28, 24, '#3B3730', 4) + r(142, 0, 16, 8, '#B9B19A') + p('M20 168h320l14 128H6z', '#DCD4BD') + p('M6 288h348l1 12H5z', '#A79E84') + r(34, 176, 26, 16, '#E0261B', 3) + t(47, 188, 'F1', 11, '#fff', 's', 'middle', 'font-weight="700"') + ''.join(r(72 + i * 24 + (i // 4) * 8, 176, 20, 16, '#CFC7B0', 3, 'stroke="#9C9277"') for i in range(10)) + keys + r(108, 280, 140, 8, '#F3EEDF', 3) + r(176, 38, 176, 82, '#0B0B0B', 4) + t(188, 62, 'Keyboard error or', 15, '#D8D8D8', 'p') + t(188, 80, 'no keyboard present', 15, '#D8D8D8', 'p') + t(188, 106, 'Press F1 to continue', 15, '#fff', 'p')
def a_dos():
    s = t(14, 34, 'A:\\>dir', 17, '#C8C8C8', 'p') + t(14, 66, 'Not ready reading drive A', 17, '#C8C8C8', 'p') + t(14, 86, 'Abort, Retry, Fail?r', 17, '#C8C8C8', 'p') + t(14, 116, 'Not ready reading drive A', 17, '#C8C8C8', 'p') + t(14, 136, 'Abort, Retry, Fail?', 17, '#C8C8C8', 'p') + r(150, 126, 9, 12, '#C8C8C8', extra='class="blink"')
    return crt(s, '#050505') + '<g transform="rotate(-9 300 250)">' + r(262, 214, 78, 80, '#22252B', 3) + r(276, 214, 50, 26, '#B8BCC2', 1) + r(308, 217, 9, 19, '#22252B') + r(272, 250, 58, 40, '#F5F1E2', 2) + t(301, 268, 'BACKUP', 11, '#29324E', 'h', 'middle') + t(301, 283, '(maybe)', 11, '#29324E', 'h', 'middle') + '</g>'
def a_mac():
    return p('M86 8h188a14 14 0 0 1 14 14v240H72V22A14 14 0 0 1 86 8z', '#DDD3B8') + r(72, 262, 216, 38, '#C3B898', 4) + r(94, 30, 172, 134, '#A79C7E', 10) + r(102, 38, 156, 118, '#0A0A0A', 8) + face(3.6, 147.6, 44) + t(180, 138, '0F0003', 16, '#fff', 'p', 'middle') + r(186, 200, 78, 7, '#6B624B', 3) + c(100, 236, 6, '#6B624B') + p('M100 176h40', stroke='#C3B898', w=5) + r(90, 292, 180, 8, '#8E8469')
def a_guru():
    s = r(8, 10, 236, 62, 'none', extra='stroke="#E0261B" stroke-width="5" class="slow"') + t(126, 36, 'Software Failure.  Press left mouse', 14, '#FF3B2E', 'p', 'middle') + t(126, 50, 'button to continue.', 14, '#FF3B2E', 'p', 'middle') + t(126, 65, 'Guru Meditation #00000004.0000AAC0', 14, '#FF3B2E', 'p', 'middle')
    return crt(s, '#000', ('#E8E4D8', '#CFCABB', '#A29D8C')) + p('M322 286c-20 0-26-14-24-26 2-14 12-22 24-22s22 8 24 22c2 12-4 26-24 26z', '#E8E4D8', '#A29D8C', 2) + p('M322 238v18M300 258h44', stroke='#A29D8C', w=2) + p('M322 238c0-20-24-10-30-30', stroke='#A29D8C', w=3)
def a_bsod():
    s = r(92, 24, 68, 14, '#C8C8C8') + t(126, 35, 'Windows', 14, '#0000AA', 'p', 'middle') + ''.join(t(14, 60 + i * 14, v, 13, '#fff', 'p') for i, v in enumerate(['A fatal exception 0E has occurred at', '0028:C0011E36 in VXD VMM(01) +', '00010E36. The current application', 'will be terminated.'])) + t(126, 146, 'Press any key to continue _', 14, '#fff', 'p', 'middle')
    return crt(s, '#0000AA')
def a_trail():
    o = ''
    for i in range(7):
        x, y = 8 + i * 17, 6 + i * 20
        b = (cross(x + 28, y + 56) + t(x + 52, y + 48, 'This program has performed', 12, '#000', 's') + t(x + 52, y + 64, 'an illegal operation and', 12, '#000', 's') + t(x + 52, y + 80, 'will be shut down.', 12, '#000', 's') + btn(x + 42, y + 104, 70, 'Close') + btn(x + 122, y + 104, 78, 'Details>>')) if i == 6 else ''
        o += bev(x, y, 236, 142, 'Program', b)
    return f'<g transform="translate(0 28)">{o}</g>'
def a_loop():
    o = p('M178 0v30M60 0v30M296 0v30', stroke='#8D949C', w=5) + r(14, 26, 332, 214, '#1B1E23', 6)
    for i in range(3):
        x = 24 + i * 106
        o += r(x, 36, 100, 194, '#0A64B4') + t(x + 10, 76, ':(', 34, '#fff', 's') + ''.join(r(x + 10, 92 + k * 9, w, 4, '#BBD7EE') for k, w in enumerate([78, 72, 80, 44])) + t(x + 10, 146, ['0%', '0%', '100%'][i], 13, '#fff', 's') + r(x + 10, 160, 34, 34, '#fff') + ''.join(r(x + 12 + 5 * (k % 6), 162 + 5 * (k // 6), 5, 5, '#0A64B4') for k in range(36) if (k * 7 + k // 5 + i) % 3 == 0) + t(x + 10, 216, 'csagent.sys', 11, '#fff', 'm')
    return o + r(120, 252, 116, 30, '#F2C230', 4) + t(178, 273, 'DELAYED', 17, '#1B1E23', 's', 'middle', 'font-weight="700"') + p('M178 240v12', stroke='#8D949C', w=6)
def a_dump():
    return p('M70 300V66C70 26 118 8 180 8s110 18 110 58v234z', '#8C8F88') + p('M82 300V70c0-34 44-50 98-50s98 16 98 50v230z', '#A6A99F') + ''.join(t(180, y, v, z, '#4D5049', 'm', 'middle', 'font-weight="700"') for y, v, z in [(84, 'SEGMENTATION', 20), (112, 'FAULT', 26), (150, '(core dumped)', 18)]) + ''.join(t(180, 184 + i * 16, v, 11, '#6E7169', 'm', 'middle') for i, v in enumerate(['7f 45 4c 46 02 01 01 00', '00 00 00 00 00 00 00 00', 'de ad be ef ca fe ba be', '03 00 3e 00 01 00 00 00'])) + p('M250 26l-26 44 20 34-38 52 24 36-20 44 16 64', stroke='#4D5049', w=3.5) + p('M224 70l-30 6M206 156l-34-8', stroke='#4D5049', w=2.5) + p('M282 300l-8-22 26 8 10 14zM60 300l8-12 14 12z', '#8C8F88')
def a_npe():
    return r(34, 10, 292, 236, '#B98A2C', 4) + r(42, 18, 276, 220, '#E5BE5C', 3) + r(56, 32, 248, 192, '#8C6416', 2) + r(62, 38, 236, 180, '#3A2A3C') + ''.join(c(x, y, 13, '#E5BE5C') + c(x, y, 6, '#8C6416') for x in (44, 316) for y in (20, 236)) + ''.join(c(x, y, 7, '#B98A2C') for x in (180,) for y in (17, 239)) + p('M96 78h52v32H96z', 'none', '#D9C7DB', 2.5) + t(122, 99, 'user', 15, '#D9C7DB', 'm', 'middle') + p('M150 94c50 0 60 60 96 62', stroke='#D9C7DB', w=2.5, extra='stroke-dasharray="7 7"') + p('M236 146l12 10-13 8', stroke='#D9C7DB', w=2.5) + t(262, 190, 'null', 18, '#8B6F8E', 'm', 'middle') + p('M140 300l24-54M220 300l-24-54', stroke='#6B4A12', w=7) + r(130, 256, 100, 22, '#E5BE5C', 2) + t(180, 271, 'Untitled, 1965', 12, '#3A2A3C', 's', 'middle')
def a_rtl():
    o = r(40, 284, 280, 16, '#2E2A2C', 2)
    for x in (120, 240):
        o += p(f'M{x} 284v-20M{x} 164v-40', stroke='#6B4A12', w=6)
        for y in (84, 214):
            o += c(x, y, 52, '#C6922B') + p(f'M{x-40} {y-12}a42 42 0 0 1 50-29', stroke='#FFE9A8', w=9) + p(f'M{x-30} {y+36}a48 48 0 0 0 78-30', stroke='#7F5711', w=6)
    return o
def tree(flip):
    s = -1 if flip else 1
    return f'<g transform="translate({246 if flip else 114} 0) scale({s} 1)">' + p('M0 286V150M0 210C0 170-46 176-46 128V84M0 170c0-40 34-36 34-80V56M-46 128c0-20-30-20-30-52', stroke='#3F5A4E', w=9) + ''.join(c(x, y, 12, '#7FA08C') + c(x - 3, y - 3, 4, '#BFD6C6') for x, y in [(0, 250), (0, 206), (0, 158), (-46, 122), (-46, 80), (34, 92), (34, 50), (-76, 72)]) + '</g>'
def a_split():
    return tree(False) + tree(True) + p('M180 20l-10 60 18 40-16 60 14 44-8 60', stroke='#E8D9D0', w=2.5, extra='stroke-dasharray="3 9"') + r(38, 284, 134, 16, '#2E2A2C', 2) + r(188, 284, 134, 16, '#2E2A2C', 2) + t(105, 296, 'origin/main', 11, '#D7C9C2', 'm', 'middle') + t(255, 296, 'main', 11, '#D7C9C2', 'm', 'middle')
def a_pad():
    o = ''; cols = ['#D9A35B', '#C98B43', '#E6B773']
    for j in range(10):
        y = 262 - j * 26
        if j % 2: o += r(98 + (j % 3) * 2, y, 164, 24, cols[j % 3], 3) + p(f'M{110 + (j%3)*2} {y+9}h60m20 6h50', stroke='#8F5D22', w=1.2)
        else:
            for i in range(3):
                if j == 2 and i == 0: continue
                o += r(98 + i * 56, y, 52, 24, cols[(i + j) % 3], 3) + c(124 + i * 56, y + 12, 6, '#B67A35')
    return f'<g transform="rotate(-2.4 262 286)">{o}</g>' + r(80, 286, 200, 14, '#3A2016', 2) + p('M98 210h52v24H98z', 'none', '#FFE3B8', 2, 'stroke-dasharray="5 5" transform="rotate(-2.4 262 286)"') + '<g transform="rotate(14 46 280)">' + r(16, 268, 56, 24, '#E0261B', 3) + t(44, 284, 'left-pad', 11, '#fff', 'm', 'middle') + '</g>' + p('M84 226q-30 6-38 34M40 250l5 12 11-7', stroke='#FFE3B8', w=2.5)
def a_nf():
    return r(60, 14, 240, 270, '#CFF1EF', 2, 'opacity=".13"') + p('M60 14h240v270H60zM60 14l22 16v254M300 14l-22 16v254M82 30h196', 'none', '#D7F5F2', 2.5, 'opacity=".7"') + p('M84 60l60-26M84 96l120-60', stroke='#fff', w=5, extra='opacity=".25"') + r(104, 118, 152, 128, 'none', 4, 'stroke="#D7F5F2" stroke-width="2.5" stroke-dasharray="8 9"') + t(180, 196, '404', 52, '#D7F5F2', 'm', 'middle', 'opacity=".75"') + r(52, 284, 256, 16, '#17393C', 2)
def a_tea():
    st = ''.join(p(f'M{x} 60q-14-16 0-30t0-28', stroke='#EAF3F0', w=5, extra=f'class="steam" style="animation-delay:-{i}s" opacity=".5"') for i, x in enumerate((150, 180, 210)))
    return st + p('M262 150c60-20 70 60 6 84', stroke='#F5F1E6', w=17) + p('M100 190C60 190 62 130 24 120l18-12c40 6 40 44 66 52z', '#F5F1E6', '#CFC7B3', 2) + p('M180 92c62 0 96 44 96 94s-28 96-48 104h-96c-20-8-48-54-48-104s34-94 96-94z', '#F5F1E6') + p('M228 290c20-8 48-54 48-104 0-30-12-58-36-76 14 60-6 140-60 180z', '#DDD5C1') + p('M132 100c4-22 24-26 48-26s44 4 48 26z', '#2456A6') + c(180, 66, 11, '#2456A6') + p('M92 160q88 26 176 0M94 238q86 22 172 0', stroke='#2456A6', w=4) + t(180, 222, '418', 46, '#2456A6', 's', 'middle', 'font-weight="900"') + r(126, 288, 108, 12, '#CFC7B3', 4)
def a_slash():
    rows = ''.join(p(f'M78 {y}h204', stroke='#7E9A86', w=1.4) for y in (72, 122, 172, 222))
    return p('M58 6h244l6 290H52z', '#EDF3E6') + r(74, 22, 212, 24, '#4F7A5C') + t(180, 40, '會員資料修改申請表', 15, '#fff', 't', 'middle') + rows + p('M136 46v176', stroke='#7E9A86', w=1.4) + t(107, 102, '姓名', 16, '#3E5A48', 't', 'middle') + t(107, 152, '第二次', 15, '#3E5A48', 't', 'middle') + t(107, 202, '第三次', 15, '#3E5A48', 't', 'middle') + t(146, 105, '許\\功\\蓋\\', 25, '#1E2C7A', 't') + t(146, 153, '許\\\\功\\\\蓋\\\\', 21, '#1E2C7A', 't') + t(146, 202, '許\\\\\\\\功\\\\\\\\蓋\\…', 17, '#1E2C7A', 't') + '<g transform="rotate(-12 236 254)">' + r(196, 234, 84, 40, 'none', 4, 'stroke="#D2342A" stroke-width="3"') + t(238, 261, '格式錯誤', 17, '#D2342A', 't', 'middle', 'font-weight="700"') + '</g>'
def a_tang():
    o = r(62, 4, 236, 288, '#EDE8DA') + r(76, 18, 208, 260, '#16140F')
    for i in range(4):
        for j in range(5): o += t(102 + i * 52, 60 + j * 50, '烫', 40, '#EDE8DA', 'k', 'middle', f'opacity="{.95 - ((i * 3 + j * 5) % 7) * .07:.2f}"')
    return o + r(258, 246, 26, 26, '#C8301F', 2) + t(271, 265, '0xCC', 9, '#fff', 'm', 'middle') + r(50, 0, 260, 9, '#5A3D22', 3) + r(50, 288, 260, 12, '#5A3D22', 4)
def a_some():
    return r(20, 28, 320, 226, '#4B1D8C') + r(20, 28, 320, 26, '#5E2BA8') + p('M318 36l10 10m0-10l-10 10', stroke='#fff', w=1.6) + t(48, 116, 'Something happened', 28, '#fff', 's') + t(48, 150, 'Something happened', 14, '#D9C8F2', 's') + r(236, 206, 84, 28, 'none', extra='stroke="#fff" stroke-width="2"') + t(278, 225, 'Close', 14, '#fff', 's', 'middle') + p('M120 300l30-46M240 300l-30-46', stroke='#3A3346', w=8)
def a_ok():
    return f'<g transform="translate(0 66)">' + bev(24, 0, 312, 172, 'Error', cross(64, 78, 22) + t(102, 74, 'The operation completed', 16, '#000', 's') + t(102, 95, 'successfully.', 16, '#000', 's') + btn(136, 128, 88, 'OK')) + '</g>' + p('M120 300l30-62M240 300l-30-62', stroke='#3A3346', w=8)
def a_fake():
    return p('M30 56h300a10 10 0 0 1 10 10v164H20V66a10 10 0 0 1 10-10z', '#0A53D6') + p('M22 88V68a10 10 0 0 1 10-10h296a10 10 0 0 1 10 10v20z', '#2F7BF2') + t(34, 79, 'Error', 14, '#fff', 's', extra='font-weight="700"') + r(310, 64, 20, 18, '#E2522B', 3) + p('M315 68l10 10m0-10l-10 10', stroke='#fff', w=2.2) + r(24, 88, 312, 138, '#ECE9D8') + cross(64, 138, 20) + t(100, 144, 'Task failed successfully.', 17, '#000', 's') + r(136, 184, 88, 26, '#F6F5EE', 3, 'stroke="#0A3A8C" stroke-width="1.5"') + t(180, 202, 'OK', 13, '#000', 's', 'middle') + p('M120 300l30-70M240 300l-30-70', stroke='#3A3346', w=8) + '<g transform="rotate(-16 262 130)">' + r(188, 98, 150, 62, 'none', 5, 'stroke="#D2342A" stroke-width="6"') + t(263, 143, '贗 品', 40, '#D2342A', 't', 'middle', 'font-weight="900"') + '</g>'

def obj(x, label=None):
    a = f'role="img" aria-label="{E(label)}"' if label else 'aria-hidden="true"'
    return f'<svg viewBox="0 0 360 300" {a}>{globals()["a_" + x["fx"]]()}</svg>'

def facade():
    """建築本體，畫布 900x620。獨立檔案，由 canvas 蓋章用。"""
    o = ''
    def col(x, broken=False):
        if broken:
            return ''.join(r(x + 12 + (i % 2) * 20, 310 + (i // 2) * 20, 20, 20, '#FF00DC' if (i + i // 2) % 2 else '#000') for i in range(20))
        return r(x, 296, 64, 14, '#F4F1E8') + r(x + 6, 310, 52, 200, '#E6E1D3') + ''.join(r(x + 10 + i * 10, 312, 4, 196, '#C5BEAC') for i in range(5)) + r(x + 6, 310, 9, 200, '#fff', extra='opacity=".45"') + r(x, 510, 64, 16, '#F4F1E8')
    # 圓頂
    o += r(444, 6, 5, 60, '#6E6957') + p('M449 8h54l-12 14 12 14h-54z', '#0000AA') + t(456, 27, ':(', 16, '#fff', 's') + p('M330 176C330 100 384 62 450 62s120 38 120 114z', '#5F8F86') + ''.join(p(f'M450 62C{450 + k * .6} 80 {450 + k} 120 {450 + k} 176', stroke='#47736B', w=3) for k in (-80, -40, 0, 40, 80)) + p('M352 160c6-46 40-78 74-86', stroke='#A8CFC4', w=7, extra='opacity=".7"') + r(316, 174, 268, 20, '#F4F1E8') + r(332, 194, 236, 26, '#D8D2C0') + ''.join(r(346 + i * 36, 198, 18, 22, '#5E6F78') for i in range(6))
    # 兩翼
    for x in (40, 640):
        o += r(x, 286, 220, 246, '#EFEADD') + r(x - 10, 272, 240, 18, '#FBF9F2') + r(x, 290, 220, 6, '#C5BEAC')
        for i in range(3):
            if x == 640 and i == 2:
                o += r(x + 20 + i * 66, 330, 46, 76, '#0000AA') + ''.join(r(x + 25 + i * 66, 340 + k * 9, [34, 28, 36, 20, 30][k], 3, '#fff') for k in range(5))
            else: o += r(x + 20 + i * 66, 330, 46, 76, '#48606E') + p(f'M{x + 43 + i * 66} 330v76M{x + 20 + i * 66} 366h46', stroke='#EFEADD', w=4)
            o += r(x + 14 + i * 66, 322, 58, 9, '#D8D2C0') + r(x + 20 + i * 66, 440, 46, 60, '#48606E') + r(x + 14 + i * 66, 500, 58, 8, '#D8D2C0')
    # 山牆
    o += r(250, 300, 400, 230, '#8E9C9A') + r(410, 366, 80, 160, '#2A3A44') + p('M450 366v160', stroke='#8E9C9A', w=3) + r(400, 354, 100, 14, '#D8D2C0') + r(236, 238, 428, 60, '#F4F1E8') + r(236, 292, 428, 6, '#C5BEAC') + p('M222 240L450 138l228 102z', '#FBF9F2') + p('M268 230L450 150l182 80z', '#D8D2C0') + p('M450 166l34 56h-68z', '#F2C230', '#3A3A3A', 3) + r(447, 184, 6, 20, '#3A3A3A', 2) + c(450, 212, 3.6, '#3A3A3A')
    for i, x in enumerate((252, 326, 510, 584)): o += col(x, i == 3)
    # 台階
    for i in range(4): o += r(214 - i * 16, 526 + i * 14, 472 + i * 32, 14, ['#FBF9F2', '#EFEADD', '#E2DCCB', '#D3CCB8'][i])
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="900" height="590" viewBox="0 0 900 590"><style>.fs{{font-family:Arial,sans-serif}}</style>{o}</svg>'
