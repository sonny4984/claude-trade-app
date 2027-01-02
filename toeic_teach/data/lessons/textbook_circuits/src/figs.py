import math
import schem
from schem import Circ, Plot, SPOT, INK, rich

FIGS = {}
def fig(f):
    FIGS[f.__name__] = f
    return f

def sub(svg, lab):
    return f'<div style="display:inline-block;text-align:center">{svg}<div style="font:400 8.2pt Noto Sans KR;margin-top:1mm">{lab}</div></div>'

def row(*items):
    return '<div style="display:flex;gap:7mm;justify-content:center;align-items:flex-end">' + ''.join(items) + '</div>'

# ------------------------------------------------------------------ 표지
@fig
def cover():
    old = schem.INK
    schem.INK = '#ffffff'
    c = Circ(5, 3, unit=40, scale=1.0)
    c.parts.append('')
    W = '#ffffff'
    def w(*p): c.wire(*p, color=W)
    # 테브난 등가처럼 보이는 회로
    c.V((0, 3), (0, 0))
    c.R((0, 0), (2, 0))
    w((2, 0), (3, 0))
    c.R((3, 0), (3, 3))
    w((3, 0), (5, 0)); c.C((5, 0), (5, 3))
    w((0, 3), (5, 3))
    for p in ((3, 0), (3, 3)):
        x, y = c.P(p); c.parts.append(f'<circle cx="{x}" cy="{y}" r="3.5" fill="#fff"/>')
    s = c.svg().replace('#1a1a1a', '#ffffff').replace('fill="#fff" stroke="#ffffff"', 'fill="#1f4e9c" stroke="#ffffff"')
    schem.INK = old
    return s.replace('<svg ', '<svg style="opacity:.9" ')

# ------------------------------------------------------------------ 1장
def _flash(closed):
    c = Circ(3, 2)
    c.bat((0, 2), (0, 0), '1.5 V', side='l')
    c.wire((0, 0), (1, 0)); c.switch((1, 0), (2, 0), closed=closed); c.wire((2, 0), (3, 0))
    c.lamp((3, 0), (3, 2), '전구')
    c.wire((3, 2), (0, 2))
    if closed:
        c.arrow((0, 2), (3, 2), '*i*', side='d', at=0.55)
        c.arrow((0, 1.6), (0, 0.4), None, at=0.2)
    else:
        c.text((1.5, 2), '*i* = 0', dy=24, color=SPOT)
    return c.svg(0.78)

@fig
def flashlight():
    return row(sub(_flash(True), '(a)'), sub(_flash(False), '(b)'))

@fig
def electron_flow():
    W, H = 380, 120
    s = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W*0.82:.0f}">'
    s += f'<rect x="20" y="38" width="340" height="44" rx="22" fill="#f2f2f2" stroke="{INK}" stroke-width="1.3"/>'
    import random
    random.seed(3)
    for k in range(9):
        x = 48 + k * 36 + random.uniform(-6, 6); y = 60 + random.uniform(-10, 10)
        s += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="7" fill="#fff" stroke="{INK}" stroke-width="1.1"/>'
        s += f'<text x="{x:.0f}" y="{y+4:.0f}" text-anchor="middle" font-size="12" font-family="KaTeX_Main">−</text>'
        s += f'<path d="M{x-10:.0f},{y:.0f} L{x-20:.0f},{y:.0f}" stroke="{INK}" stroke-width="1"/><path d="M{x-23:.0f},{y:.0f} L{x-18:.0f},{y-3:.0f} L{x-18:.0f},{y+3:.0f}Z" fill="{INK}"/>'
    s += f'<text x="30" y="108" font-size="12.5" font-family="Noto Sans KR">전자의 이동 방향 ←</text>'
    s += f'<path d="M110,20 L290,20" stroke="{SPOT}" stroke-width="2.4"/><path d="M300,20 L286,13 L286,27Z" fill="{SPOT}"/>'
    s += f'<text x="200" y="13" text-anchor="middle" font-size="13" fill="{SPOT}" font-family="Noto Sans KR">전류 <tspan font-style="italic" font-family="KaTeX_Main">i</tspan>의 방향</text>'
    return s + '</svg>'

@fig
def dc_ac():
    p = Plot((0, 4.2), (-1.3, 1.5), W=230, H=140, xlabel='*t*', ylabel='*i*')
    p.axes(); p.curve(lambda t: 1.0, color=SPOT); p.ytick(1, '*I*')
    q = Plot((0, 4.2), (-1.3, 1.5), W=230, H=140, xlabel='*t*', ylabel='*i*')
    q.axes(); q.curve(lambda t: math.sin(2 * math.pi * t / 2), color=SPOT)
    return row(sub(p.svg(0.85), '(a) 직류'), sub(q.svg(0.85), '(b) 교류'))

def _elem_v(top_plus, lab, i_dir=None, ilab='*i*'):
    c = Circ(1.6, 2)
    c.wire((0.6, 0), (0.6, 0.35)); c.wire((0.6, 1.65), (0.6, 2))
    c.E((0.6, 0.35), (0.6, 1.65))
    c.term((0.6, 0), 'a', 'l'); c.term((0.6, 2), 'b', 'l')
    if top_plus:
        c.text((0.6, 0.55), '+', dx=22, color=SPOT, size=16); c.text((0.6, 1.55), '−', dx=22, color=SPOT, size=16)
    else:
        c.text((0.6, 0.55), '−', dx=22, color=SPOT, size=16); c.text((0.6, 1.55), '+', dx=22, color=SPOT, size=16)
    c.text((0.6, 1), lab, anchor='start', dx=34, dy=5, color=SPOT)
    if i_dir == 'in':
        c.arrow((0.6, -0.35), (0.6, 0.2), ilab, side='l', at=0.9)
    elif i_dir == 'out':
        c.arrow((0.6, 0.2), (0.6, -0.35), ilab, side='l', at=0.25)
    return c

@fig
def polarity():
    a = _elem_v(True, '*v*_{ab} = 9 V').svg(0.8)
    b = _elem_v(False, '*v*_{ba} = −9 V').svg(0.8)
    return row(sub(a, '(a)'), sub(b, '(b)'))

@fig
def psc():
    a = _elem_v(True, '*v*', 'in').svg(0.8)
    b = _elem_v(True, '*v*', 'out').svg(0.8)
    return row(sub(a, '(a) <i>p</i> = +<i>vi</i>'), sub(b, '(b) <i>p</i> = −<i>vi</i>'))

@fig
def bat_lamp():
    c = Circ(3, 2)
    c.V((0, 2), (0, 0), '12 V', side='l')
    c.wire((0, 0), (3, 0)); c.lamp((3, 0), (3, 2)); c.wire((3, 2), (0, 2))
    c.arrow((0.4, 0), (2.6, 0), '*i* = 0.5 A', at=0.5)
    c.text((3, 0.55), '+', dx=24, color=SPOT, size=16); c.text((3, 1.55), '−', dx=24, color=SPOT, size=16)
    c.text((3, 1), '12 V', anchor='start', dx=36, dy=5, color=SPOT)
    c.text((3, 1), '전구', anchor='end', dx=-22, dy=5)
    return c.svg(0.8)

@fig
def sources():
    a = Circ(1, 2); a.V((0.5, 2), (0.5, 0), '*v*_{s}')
    b = Circ(1, 2); b.bat((0.5, 2), (0.5, 0), '*V*')
    c = Circ(1, 2); c.I((0.5, 2), (0.5, 0), '*i*_{s}')
    return row(sub(a.svg(0.8), '(a)'), sub(b.svg(0.8), '(b)'), sub(c.svg(0.8), '(c)'))

# ------------------------------------------------------------------ 2장
def _ac(c, a, b, label=None, side='l'):
    r = 15
    def body(mx, my, ux, uy):
        s = f'<circle cx="{mx:.1f}" cy="{my:.1f}" r="{r}" fill="#fff" stroke="{INK}" stroke-width="1.5"/>'
        s += f'<path d="M{mx-9},{my} C{mx-6},{my-11} {mx-2},{my-11} {mx},{my} S{mx+6},{my+11} {mx+9},{my}" fill="none" stroke="{INK}" stroke-width="1.4"/>'
        return s
    c._elem(a, b, 2 * r, body, label, side, 24)

@fig
def resistor_cyl():
    W, H = 300, 120
    s = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W*0.8:.0f}">'
    s += f'<path d="M40,30 L230,30 M40,80 L230,80" stroke="{INK}" stroke-width="1.4"/>'
    s += f'<ellipse cx="40" cy="55" rx="11" ry="25" fill="{SPOT}" fill-opacity=".18" stroke="{INK}" stroke-width="1.4"/>'
    s += f'<path d="M230,30 A11,25 0 0 1 230,80" fill="none" stroke="{INK}" stroke-width="1.4"/>'
    s += f'<path d="M230,30 A11,25 0 0 0 230,80" fill="none" stroke="{INK}" stroke-width="1" stroke-dasharray="3,3"/>'
    s += f'<path d="M40,100 L230,100" stroke="{SPOT}" stroke-width="1.1"/><path d="M40,100 l8,-4 v8z M230,100 l-8,-4 v8z" fill="{SPOT}"/>'
    s += Circ._t(None, 135, 116, '*ℓ*', 'middle', 15, SPOT)
    s += Circ._t(None, 40, 22, '단면적 *A*', 'middle', 13, SPOT)
    s += Circ._t(None, 135, 60, '*ρ*', 'middle', 16)
    s += '</svg>'
    c = Circ(1, 2); c.R((0.5, 0), (0.5, 2), '*R*')
    return row(sub(s, '(a)'), sub(c.svg(0.8), '(b)'))

@fig
def short_open():
    a = Circ(1.6, 2)
    a.wire((0.6, 0), (0.6, 2)); a.term((0.6, 0)); a.term((0.6, 2))
    a.text((0.6, 0.3), '+', dx=20, color=SPOT, size=16); a.text((0.6, 1.8), '−', dx=20, color=SPOT, size=16)
    a.text((0.6, 1), '*v* = 0', anchor='start', dx=16, dy=5, color=SPOT)
    a.arrow((0.6, 0.4), (0.6, 0.9), '*i*', side='l', at=0.5)
    b = Circ(1.6, 2)
    b.wire((0.6, 0), (0.6, 0.7)); b.wire((0.6, 1.3), (0.6, 2)); b.term((0.6, 0.7)); b.term((0.6, 1.3))
    b.text((0.6, 0.6), '+', dx=20, color=SPOT, size=16); b.text((0.6, 1.5), '−', dx=20, color=SPOT, size=16)
    b.text((0.6, 1), '*v*', anchor='start', dx=16, dy=5, color=SPOT)
    b.text((0.6, 1), '*i* = 0', anchor='end', dx=-14, dy=5, color=SPOT)
    return row(sub(a.svg(0.8), '(a) 단락 <i>R</i> = 0'), sub(b.svg(0.8), '(b) 개방 <i>R</i> = ∞'))

def _three(c, labels=('*v*_{s}', '*R*_1', '*R*_2', '*R*_3')):
    c.V((0, 2), (0, 0), labels[0], side='l')
    c.R((0, 0), (2, 0), labels[1])
    c.R((2, 0), (2, 2), labels[2])
    c.wire((2, 0), (4, 0)); c.R((4, 0), (4, 2), labels[3])
    c.wire((4, 2), (0, 2))

@fig
def nodes_ex():
    a = Circ(4, 2); _three(a)
    for p in ((1, 2), (3, 2), (3, 0), (2, 2), (4, 2), (0, 2)):
        a.dot(p)
    b = Circ(4, 2)
    hl = lambda *p: b.wire(*p, color='#9fb7df')
    b.parts.append('')
    _three(b)
    for pts, lab, pos in ((((0, 0), (0, 0.3)), '①', (0, 0)), (((2, 0), (4, 0)), '②', (3, 0)), (((0, 2), (4, 2)), '③', (2, 2))):
        x1, y1 = b.P(pts[0]); x2, y2 = b.P(pts[1])
        b.parts.insert(0, f'<path d="M{x1},{y1} L{x2},{y2}" stroke="#bcd0ee" stroke-width="9" stroke-linecap="round"/>')
    b.dot((0, 0)); b.dot((2, 0)); b.dot((2, 2))
    b.text((0, 0), '①', dx=-10, dy=-10, color=SPOT, size=14)
    b.text((3, 0), '②', dy=-12, color=SPOT, size=14)
    b.text((3, 2), '③', dy=26, color=SPOT, size=14)
    return row(sub(a.svg(0.72), '(a)'), sub(b.svg(0.72), '(b)'))

@fig
def kcl_node():
    c = Circ(3, 3)
    m = (1.5, 1.5)
    c.wire((0, 1.5), m); c.wire(m, (3, 1.5)); c.wire((1.5, 0), m); c.wire(m, (1.5, 3))
    c.dot(m)
    c.arrow((0, 1.5), m, '*i*_1', at=0.5)
    c.arrow(m, (3, 1.5), '*i*_2', at=0.5)
    c.arrow((1.5, 3), m, '*i*_3', side='r', at=0.5)
    c.arrow(m, (1.5, 0), '*i*_4', side='r', at=0.5)
    return c.svg(0.7)

@fig
def kvl_loop():
    c = Circ(3, 2)
    c.V((0, 2), (0, 0), '12 V', side='l')
    c.R((0, 0), (3, 0), '2 Ω', v=('*v*_1', 'a'), side='u')
    c.R((3, 0), (3, 2), '4 Ω', v=('*v*_2', 'a'), side='r')
    c.wire((3, 2), (0, 2))
    c.arrow((0, 2), (3, 2), '*i*', side='d', at=0.5)
    c.loop((1.5, 1.0), r=0.42, cw=True)
    return c.svg(0.8)

@fig
def ex2_4():
    c = Circ(3, 2)
    c.V((0, 2), (0, 0), '15 V', side='l')
    c.R((0, 0), (3, 0), '2 Ω')
    c.V((3, 2), (3, 0), '5 V', side='r')
    c.R((3, 2), (0, 2), '3 Ω', side='d')
    c.arrow((0.2, 0), (1.0, 0), '*i*', at=0.5)
    c.loop((1.5, 1.0), r=0.42, cw=True)
    return c.svg(0.8)

@fig
def series_div():
    a = Circ(3, 2)
    a.V((0, 2), (0, 0), '*v*', side='l')
    a.R((0, 0), (3, 0), '*R*_1', v=('*v*_1', 'a'), side='u')
    a.R((3, 0), (3, 2), '*R*_2', v=('*v*_2', 'a'), side='r')
    a.wire((3, 2), (0, 2)); a.arrow((0, 2), (3, 2), '*i*', side='d')
    b = Circ(2, 2)
    b.V((0, 2), (0, 0), '*v*', side='l'); b.wire((0, 0), (2, 0))
    b.R((2, 0), (2, 2), ['*R*_{eq}', '= *R*_1 + *R*_2']); b.wire((2, 2), (0, 2)); b.arrow((0, 2), (2, 2), '*i*', side='d')
    return row(sub(a.svg(0.76), '(a)'), sub(b.svg(0.76), '(b)'))

def _par(c, src, r1, r2, i1='*i*_1', i2='*i*_2', il='*i*'):
    c.I((0, 2), (0, 0), src, side='l')
    c.wire((0, 0), (3.5, 0)); c.R((2, 0), (2, 2), r1); c.R((3.5, 0), (3.5, 2), r2)
    c.wire((3.5, 2), (0, 2))
    c.arrow((0.5, 0), (1.5, 0), il)
    c.arrow((2, 0.05), (2, 0.6), i1, side='l', at=0.5)
    c.arrow((3.5, 0.05), (3.5, 0.6), i2, side='l', at=0.5)
    c.dot((2, 0)); c.dot((2, 2))

@fig
def parallel_div():
    c = Circ(5, 2); _par(c, '*i*', '*R*_1', '*R*_2')
    c.text((4.7, 0.2), '+', color=SPOT, size=16); c.text((4.7, 1.85), '−', color=SPOT, size=16); c.text((4.7, 1), '*v*', dy=5, color=SPOT)
    return c.svg(0.8)

@fig
def ex2_6():
    c = Circ(4.5, 2); _par(c, '6 A', '3 Ω', '6 Ω', il=None)
    return c.svg(0.8)

@fig
def ex2_7():
    c = Circ(4, 2)
    c.V((0, 2), (0, 0), '24 V', side='l')
    c.R((0, 0), (2, 0), ['*R*_1', '4 Ω'])
    c.R((2, 0), (2, 2), ['*R*_2', '6 Ω']); c.wire((2, 0), (4, 0)); c.R((4, 0), (4, 2), ['*R*_3', '12 Ω'])
    c.wire((4, 2), (0, 2)); c.dot((2, 0)); c.dot((2, 2))
    c.arrow((0.2, 0), (0.7, 0), '*i*', at=0.5)
    c.arrow((2, 0.05), (2, 0.6), '*i*_2', side='l'); c.arrow((4, 0.05), (4, 0.6), '*i*_3', side='l')
    return c.svg(0.8)

def _ladder(c, r):
    c.term((0, 0), 'a', 'l'); c.term((0, 2), 'b', 'l')
    c.R((0, 0), (2, 0), r[0]); c.R((2, 0), (2, 2), r[1]); c.R((2, 0), (4, 0), r[2]); c.R((4, 0), (4, 2), r[3])
    c.wire((0, 2), (4, 2)); c.dot((2, 0)); c.dot((2, 2))

@fig
def ex2_8():
    c = Circ(4, 2); _ladder(c, ['4 Ω', '18 Ω', '3 Ω', '6 Ω']); return c.svg(0.8)

@fig
def p2_13():
    c = Circ(4, 2); _ladder(c, ['2 Ω', '6 Ω', '1 Ω', '2 Ω']); return c.svg(0.8)

@fig
def p2_4():
    c = Circ(4, 2)
    c.V((0, 2), (0, 0), '18 V', side='l'); c.R((0, 0), (2, 0), '4 Ω')
    c.R((2, 0), (2, 2), '6 Ω'); c.wire((2, 0), (4, 0)); c.R((4, 0), (4, 2), '3 Ω'); c.wire((4, 2), (0, 2))
    c.dot((2, 0)); c.dot((2, 2))
    c.arrow((0.2, 0), (0.7, 0), '*i*_1'); c.arrow((2, 0.05), (2, 0.6), '*i*_2', side='l'); c.arrow((4, 0.05), (4, 0.6), '*i*_3', side='l')
    return c.svg(0.8)

@fig
def house():
    c = Circ(6, 2.2)
    _ac(c, (0, 2.2), (0, 0), '220 V')
    c.wire((0, 0), (6, 0)); c.wire((0, 2.2), (6, 2.2))
    c.lamp((2, 0), (2, 2.2), '전등', side='r')
    c.R((4, 0), (4, 2.2), '히터', side='r')
    c.E((6, 0), (6, 2.2), 'TV', side='r')
    for x in (2, 4):
        c.dot((x, 0)); c.dot((x, 2.2))
    c.arrow((0.3, 0), (1.5, 0), '*i* = *i*_1 + *i*_2 + *i*_3')
    return c.svg(0.74)

# ------------------------------------------------------------------ 3장
@fig
def ex3_1():
    c = Circ(5, 2.2)
    c.I((0, 2.2), (0, 0), '3 A', side='l'); c.wire((0, 0), (2, 0))
    c.R((2, 0), (2, 2.2), '4 Ω'); c.R((2, 0), (4, 0), '2 Ω'); c.R((4, 0), (4, 2.2), '6 Ω')
    c.wire((0, 2.2), (4, 2.2)); c.dot((2, 0)); c.dot((4, 0)); c.dot((2, 2.2))
    c.text((2, 0), '*v*_1', dy=-12, color=SPOT, anchor='end', dx=-6); c.text((4, 0), '*v*_2', dy=-12, color=SPOT, anchor='start', dx=6)
    c.gnd((2, 2.2))
    return c.svg(0.8)

@fig
def ex3_2():
    c = Circ(5, 2.2)
    c.V((0, 2.2), (0, 0), '12 V', side='l'); c.R((0, 0), (2.5, 0), '6 Ω')
    c.R((2.5, 0), (2.5, 2.2), '3 Ω'); c.wire((2.5, 0), (4.5, 0)); c.I((4.5, 2.2), (4.5, 0), '1 A', side='r')
    c.wire((0, 2.2), (4.5, 2.2)); c.dot((2.5, 0)); c.dot((2.5, 2.2)); c.gnd((2.5, 2.2))
    c.text((0, 0), '*v*_1', dy=-10, color=SPOT); c.text((2.5, 0), '*v*_2', dy=-12, color=SPOT)
    return c.svg(0.8)

@fig
def ex3_3():
    c = Circ(4, 2)
    c.V((0, 2), (0, 0), '12 V', side='l'); c.R((0, 0), (2, 0), '2 Ω')
    c.R((2, 0), (2, 2), '6 Ω'); c.wire((2, 0), (4, 0)); c.R((4, 0), (4, 2), '3 Ω'); c.wire((4, 2), (0, 2))
    c.loop((0.95, 1.05), r=0.38, label='*i*_1'); c.loop((3.05, 1.05), r=0.38, label='*i*_2')
    return c.svg(0.8)

@fig
def p3_1():
    c = Circ(4.5, 2)
    c.I((0, 2), (0, 0), '3 A', side='l'); c.wire((0, 0), (4, 0)); c.R((2, 0), (2, 2), '6 Ω'); c.R((4, 0), (4, 2), '3 Ω')
    c.wire((4, 2), (0, 2)); c.dot((2, 0)); c.dot((2, 2)); c.gnd((2, 2)); c.text((2, 0), '*v*_1', dy=-12, color=SPOT)
    return c.svg(0.8)

# ------------------------------------------------------------------ 4장
def _open_gap(c, a, b, lab='개방', side='r'):
    (x1, y1), (x2, y2) = c.P(a), c.P(b)
    my = (y1 + y2) / 2; mx = (x1 + x2) / 2
    if abs(x1 - x2) < 1:
        c.parts.append(f'<path d="M{x1},{y1} L{x1},{my-10} M{x1},{my+10} L{x1},{y2}" stroke="{INK}" stroke-width="1.5"/>')
        c.parts.append(f'<circle cx="{x1}" cy="{my-10}" r="2.6" fill="#fff" stroke="{INK}"/><circle cx="{x1}" cy="{my+10}" r="2.6" fill="#fff" stroke="{INK}"/>')
        c.parts.append(Circ._t(None, x1 + (10 if side == 'r' else -10), my + 5, lab, 'start' if side == 'r' else 'end', 12, SPOT))

def _short(c, a, b, lab='단락', side='l'):
    c.wire(a, b, color=SPOT)
    (x1, y1), (x2, y2) = c.P(a), c.P(b)
    c.parts.append(Circ._t(None, x1 + (-8 if side == 'l' else 8), (y1 + y2) / 2 + 5, lab, 'end' if side == 'l' else 'start', 12, SPOT))

@fig
def dead_src():
    a = Circ(3, 2); a.V((0.5, 2), (0.5, 0), '*v*_{s}', side='l'); a.text((1.5, 1), '⇒', dy=6, size=20); _short(a, (2.5, 0), (2.5, 2), '*v* = 0', side='r')
    a.term((0.5, 0)); a.term((0.5, 2)); a.term((2.5, 0)); a.term((2.5, 2))
    b = Circ(3, 2); b.I((0.5, 2), (0.5, 0), '*i*_{s}', side='l'); b.text((1.5, 1), '⇒', dy=6, size=20); _open_gap(b, (2.5, 0), (2.5, 2), '*i* = 0')
    b.term((0.5, 0)); b.term((0.5, 2)); b.term((2.5, 0)); b.term((2.5, 2))
    return row(sub(a.svg(0.75), '(a) 전압원 → 단락'), sub(b.svg(0.75), '(b) 전류원 → 개방'))

def _sup(mode):
    c = Circ(4.5, 2.2)
    if mode == 'i':
        _short(c, (0, 2.2), (0, 0))
    else:
        c.V((0, 2.2), (0, 0), '12 V', side='l')
    c.R((0, 0), (2.5, 0), '6 Ω'); c.R((2.5, 0), (2.5, 2.2), '3 Ω'); c.wire((2.5, 0), (4.5, 0))
    if mode == 'v':
        _open_gap(c, (4.5, 0), (4.5, 2.2))
    else:
        c.I((4.5, 2.2), (4.5, 0), '1 A', side='r')
    c.wire((0, 2.2), (4.5, 2.2)); c.dot((2.5, 0)); c.dot((2.5, 2.2))
    lab = {'both': '*v*_2', 'v': "*v*_2'", 'i': "*v*_2''"}[mode]
    c.text((2.5, 0), lab, dy=-12, color=SPOT)
    return c.svg(0.6)

@fig
def sup_ex():
    return row(sub(_sup('both'), '(a)'), sub(_sup('v'), '(b)'), sub(_sup('i'), '(c)'))

@fig
def src_tr():
    a = Circ(2.4, 2); a.V((0, 2), (0, 0), '*v*_{s}', side='l'); a.R((0, 0), (2, 0), '*R*'); a.wire((0, 2), (2, 2)); a.term((2, 0), 'a'); a.term((2, 2), 'b')
    b = Circ(2.4, 2); b.I((0, 2), (0, 0), ['*i*_{s} =', '*v*_{s}/*R*'], side='l'); b.wire((0, 0), (2, 0)); b.R((1, 0), (1, 2), '*R*'); b.wire((0, 2), (2, 2))
    b.term((2, 0), 'a'); b.term((2, 2), 'b'); b.dot((1, 0)); b.dot((1, 2))
    mid = '<div style="font-size:20pt;align-self:center;padding-bottom:6mm">⇔</div>'
    return row(sub(a.svg(0.8), '(a)'), mid, sub(b.svg(0.8), '(b)'))

@fig
def ex4_3():
    a = Circ(6, 2.2)
    a.V((0, 2.2), (0, 0), '12 V', side='l'); a.R((0, 0), (2, 0), '3 Ω'); a.R((2, 0), (2, 2.2), '6 Ω')
    a.R((2, 0), (4, 0), '2 Ω'); a.wire((4, 0), (5.2, 0)); a.R((5.2, 0), (5.2, 2.2), ['*R*_{L}', '4 Ω']); a.wire((0, 2.2), (5.2, 2.2))
    a.dot((2, 0)); a.dot((2, 2.2)); a.arrow((5.2, 0.05), (5.2, 0.6), '*i*', side='l')
    b = Circ(6, 2.2)
    b.I((0, 2.2), (0, 0), '4 A', side='l'); b.wire((0, 0), (2, 0)); b.R((1, 0), (1, 2.2), '3 Ω'); b.R((2, 0), (2, 2.2), '6 Ω')
    b.R((2, 0), (4, 0), '2 Ω'); b.wire((4, 0), (5.2, 0)); b.R((5.2, 0), (5.2, 2.2), '4 Ω'); b.wire((0, 2.2), (5.2, 2.2))
    for x in (1, 2):
        b.dot((x, 0)); b.dot((x, 2.2))
    c = Circ(4, 2.2)
    c.V((0, 2.2), (0, 0), '8 V', side='l'); c.R((0, 0), (1.6, 0), '2 Ω'); c.R((1.6, 0), (3.2, 0), '2 Ω'); c.wire((3.2, 0), (4, 0))
    c.R((4, 0), (4, 2.2), '4 Ω'); c.wire((0, 2.2), (4, 2.2)); c.arrow((4, 0.05), (4, 0.6), '*i*', side='l')
    return (row(sub(a.svg(0.66), '(a)'), sub(b.svg(0.66), '(b)')) + '<div style="height:2mm"></div>' + row(sub(c.svg(0.66), '(c)')))

@fig
def thev_box():
    a = Circ(4.4, 2.2)
    x1, y1 = a.P((0, -0.1)); x2, y2 = a.P((2, 2.3))
    a.parts.append(f'<rect x="{x1}" y="{y1}" width="{x2-x1}" height="{y2-y1}" fill="{SPOT}" fill-opacity=".08" stroke="{INK}" stroke-width="1.4"/>')
    a.text((1, 0.85), '저항과', size=13); a.text((1, 1.2), '독립 전원으로 된', size=13); a.text((1, 1.55), '선형 회로', size=13)
    a.wire((2, 0.2), (3.4, 0.2)); a.wire((2, 2.0), (3.4, 2.0)); a.term((2.6, 0.2), 'a', 'u'); a.term((2.6, 2.0), 'b', 'd')
    a.R((3.4, 0.2), (3.4, 2.0), '*R*_{L}')
    b = Circ(4.4, 2.2)
    b.V((0.3, 2.0), (0.3, 0.2), '*V*_{Th}', side='l'); b.R((0.3, 0.2), (2, 0.2), '*R*_{Th}'); b.wire((2, 0.2), (3.4, 0.2)); b.wire((0.3, 2.0), (3.4, 2.0))
    b.term((2.6, 0.2), 'a', 'u'); b.term((2.6, 2.0), 'b', 'd'); b.R((3.4, 0.2), (3.4, 2.0), '*R*_{L}')
    b.box((-0.3, -0.25), (2.25, 2.3), '테브난 등가회로', lpos='bl')
    return row(sub(a.svg(0.72), '(a)'), sub(b.svg(0.72), '(b)'))

@fig
def thev_exp():
    a = Circ(3.4, 2.2)
    a.V((0.3, 2.0), (0.3, 0.2), '*V*_{Th}', side='l'); a.R((0.3, 0.2), (2.2, 0.2), ['*R*_{Th}', '(전압 0)']); a.wire((0.3, 2.0), (2.2, 2.0))
    a.term((2.2, 0.2), 'a', 'r'); a.term((2.2, 2.0), 'b', 'r')
    a.text((1.25, 0.2), '*i* = 0', dy=30, color=SPOT, size=12.5)
    a.text((2.6, 0.55), '+', color=SPOT, size=16); a.text((2.6, 1.75), '−', color=SPOT, size=16)
    a.text((2.45, 1.1), '*v*_{ab} = *V*_{Th}', anchor='start', dy=5, color=SPOT, size=13)
    b = Circ(3.4, 2.2)
    _short(b, (0.3, 2.0), (0.3, 0.2), '단락'); b.R((0.3, 0.2), (2.2, 0.2), '*R*_{Th}'); b.wire((0.3, 2.0), (2.2, 2.0))
    b.term((2.2, 0.2), 'a', 'r'); b.term((2.2, 2.0), 'b', 'r')
    b.text((2.45, 1.1), '*R*_{ab} = *R*_{Th}', anchor='start', dy=5, color=SPOT, size=13)
    return row(sub(a.svg(0.72), '(a) 실험 1: 열어 둔다'), sub(b.svg(0.72), '(b) 실험 2: 전원을 끈다'))

def _ex44(mode):
    c = Circ(5.4, 2.2)
    if mode == 'r':
        _short(c, (0, 2.2), (0, 0))
    else:
        c.V((0, 2.2), (0, 0), '24 V', side='l')
    c.R((0, 0), (2, 0), '4 Ω'); c.R((2, 0), (2, 2.2), '12 Ω'); c.R((2, 0), (3.8, 0), '1 Ω'); c.wire((0, 2.2), (3.8, 2.2))
    c.dot((2, 0)); c.dot((2, 2.2)); c.term((3.8, 0), 'a', 'u'); c.term((3.8, 2.2), 'b', 'd')
    if mode == 'full':
        c.wire((3.8, 0), (5, 0)); c.wire((3.8, 2.2), (5, 2.2)); c.R((5, 0), (5, 2.2), '*R*_{L}')
    elif mode == 'v':
        c.text((3.8, 0.45), '+', color=SPOT, size=16); c.text((3.8, 1.8), '−', color=SPOT, size=16)
        c.text((3.8, 1.1), '*V*_{Th}', dy=5, color=SPOT, anchor='start', dx=8)
    else:
        x, y = c.P((4.9, 1.1)); x2, _ = c.P((4.1, 1.1))
        c.parts.append(f'<path d="M{x},{y} L{x2},{y}" stroke="{SPOT}" stroke-width="1.5"/><path d="M{x2-6},{y} l9,-4 v8z" fill="{SPOT}"/>')
        c.text((4.5, 1.1), '*R*_{Th}', dy=-8, color=SPOT)
    return c.svg(0.68)

@fig
def ex4_4():
    return row(sub(_ex44('full'), '(a)')) + '<div style="height:2mm"></div>' + row(sub(_ex44('v'), '(b)'), sub(_ex44('r'), '(c)'))

@fig
def ex4_5():
    c = Circ(5, 2.2)
    c.I((0, 2.2), (0, 0), '2 A', side='l'); c.wire((0, 0), (1.6, 0)); c.R((1.6, 0), (1.6, 2.2), '6 Ω'); c.R((1.6, 0), (3.6, 0), '3 Ω')
    c.wire((0, 2.2), (3.6, 2.2)); c.dot((1.6, 0)); c.dot((1.6, 2.2)); c.term((3.6, 0), 'a', 'u'); c.term((3.6, 2.2), 'b', 'd')
    c.wire((3.6, 0), (4.8, 0), dash=True); c.wire((3.6, 2.2), (4.8, 2.2), dash=True); c.R((4.8, 0), (4.8, 2.2), '*R*_{L}')
    return c.svg(0.8)

@fig
def norton_eq():
    a = Circ(2.6, 2); a.V((0, 2), (0, 0), '*V*_{Th}', side='l'); a.R((0, 0), (2, 0), '*R*_{Th}'); a.wire((0, 2), (2, 2)); a.term((2, 0), 'a'); a.term((2, 2), 'b')
    b = Circ(2.6, 2); b.I((0, 2), (0, 0), '*I*_{N}', side='l'); b.wire((0, 0), (2, 0)); b.R((1.1, 0), (1.1, 2), '*R*_{N}'); b.wire((0, 2), (2, 2))
    b.term((2, 0), 'a'); b.term((2, 2), 'b'); b.dot((1.1, 0)); b.dot((1.1, 2))
    mid = '<div style="align-self:center;padding-bottom:6mm;text-align:center;font:400 8pt Noto Sans KR">⇔<br>전원 변환</div>'
    return row(sub(a.svg(0.8), '(a) 테브난'), mid, sub(b.svg(0.8), '(b) 노튼'))

@fig
def mpt_circ():
    c = Circ(3.4, 2)
    c.V((0, 2), (0, 0), '*V*_{Th}', side='l'); c.R((0, 0), (2, 0), '*R*_{Th}'); c.wire((2, 0), (3, 0))
    c.R((3, 0), (3, 2), '*R*_{L}', v=('*v*_{L}', 'a'), side='r'); c.wire((3, 2), (0, 2)); c.arrow((2, 0), (3, 0), '*i*_{L}')
    c.term((2.3, 0)); c.term((2.3, 2))
    return c.svg(0.8)

@fig
def mpt_plot():
    p = Plot((0, 20), (0, 10.5), W=340, H=200, xlabel='*R*_{L} [Ω]', ylabel='*p*_{L} [W]')
    p.axes()
    p.curve(lambda r: (12 / (4 + r)) ** 2 * r)
    p.line((4, 0), (4, 9)); p.line((0, 9), (4, 9))
    p.pt((4, 9))
    for x in (4, 8, 12, 16, 20):
        p.xtick(x, str(x))
    for y in (3, 6, 9):
        p.ytick(y, str(y))
    p.text((4, 9), '최대 9 W', anchor='start', dx=8, dy=-8, size=12, color=SPOT)
    return p.svg(0.85)

@fig
def battery():
    c = Circ(4, 2.2)
    c.V((0.4, 2.0), (0.4, 0.2), '*V*', side='l'); c.R((0.4, 0.2), (1.8, 0.2), '*r*'); c.wire((0.4, 2.0), (1.8, 2.0))
    c.box((-0.35, -0.3), (2.0, 2.5), '건전지', lpos='tl')
    c.term((2.0, 0.2), '+', 'u'); c.term((2.0, 2.0), '−', 'd')
    c.wire((2.0, 0.2), (3.4, 0.2)); c.wire((2.0, 2.0), (3.4, 2.0)); c.R((3.4, 0.2), (3.4, 2.0), '부하')
    return c.svg(0.8)

@fig
def p4_2():
    c = Circ(4.4, 2.2)
    c.V((0, 2.2), (0, 0), '9 V', side='l'); c.R((0, 0), (2, 0), '6 Ω'); c.R((2, 0), (2, 2.2), '3 Ω'); c.wire((2, 0), (4, 0))
    c.I((4, 2.2), (4, 0), '3 A', side='r'); c.wire((0, 2.2), (4, 2.2)); c.dot((2, 0)); c.dot((2, 2.2))
    c.arrow((2, 0.05), (2, 0.6), '*i*', side='l')
    return c.svg(0.78)

@fig
def p4_6():
    c = Circ(3.4, 2)
    c.V((0, 2), (0, 0), '20 V', side='l'); c.R((0, 0), (2, 0), '4 Ω'); c.R((2, 0), (2, 2), '4 Ω'); c.wire((2, 0), (3.2, 0)); c.wire((0, 2), (3.2, 2))
    c.dot((2, 0)); c.dot((2, 2)); c.term((3.2, 0), 'a'); c.term((3.2, 2), 'b')
    return c.svg(0.78)

@fig
def p4_9():
    c = Circ(4.4, 2)
    c.V((0, 2), (0, 0), '12 V', side='l'); c.R((0, 0), (2, 0), '3 Ω'); c.R((2, 0), (2, 2), '6 Ω'); c.R((2, 0), (4, 0), '2 Ω'); c.wire((0, 2), (4, 2))
    c.dot((2, 0)); c.dot((2, 2)); c.term((4, 0), 'a'); c.term((4, 2), 'b')
    return c.svg(0.78)

# ------------------------------------------------------------------ 5장
def _t(x, y, s, a='middle', size=13, color=INK):
    return Circ._t(None, x, y, s, a, size, color)

@fig
def cap_struct():
    W, H = 300, 170
    s = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W*0.8:.0f}">'
    # 판
    s += f'<rect x="70" y="50" width="160" height="7" fill="#999" stroke="{INK}"/><rect x="70" y="113" width="160" height="7" fill="#999" stroke="{INK}"/>'
    s += f'<rect x="70" y="57" width="160" height="56" fill="{SPOT}" fill-opacity=".07"/>'
    for k in range(7):
        x = 82 + k * 23
        s += _t(x, 46, '+', size=13, color=SPOT) + _t(x, 136, '−', size=14, color=SPOT)
        s += f'<path d="M{x},62 L{x},106" stroke="{SPOT}" stroke-width=".8" stroke-dasharray="3,2"/><path d="M{x},109 l-3,-6 h6z" fill="{SPOT}"/>'
    s += f'<path d="M150,50 L150,20 L20,20 L20,70 M20,100 L20,150 L150,150 L150,120" fill="none" stroke="{INK}" stroke-width="1.4"/>'
    s += f'<path d="M10,70 L30,70" stroke="{INK}" stroke-width="1.6"/><path d="M14,80 L26,80" stroke="{INK}" stroke-width="3"/>'
    s += f'<path d="M10,90 L30,90" stroke="{INK}" stroke-width="1.6"/><path d="M14,100 L26,100" stroke="{INK}" stroke-width="3"/>'
    s += _t(40, 90, '*v*', 'start')
    s += f'<path d="M248,57 L248,113" stroke="{INK}" stroke-width="1"/><path d="M248,57 l-3,7 h6z M248,113 l-3,-7 h6z" fill="{INK}"/>' + _t(256, 90, '*d*', 'start')
    s += _t(150, 92, '유전체 *ε*', size=12) + _t(240, 40, '넓이 *A*', 'start', 12) + _t(70, 40, '+*q*', 'end', 13, SPOT) + _t(68, 136, '−*q*', 'end', 13, SPOT)
    s += '</svg>'
    c = Circ(1, 2); c.C((0.5, 0), (0.5, 2), '*C*')
    return row(sub(s, '(a)'), sub(c.svg(0.8), '(b)'))

@fig
def cap_qv():
    p = Plot((0, 10), (0, 10), W=260, H=180, xlabel='*v*', ylabel='*q*')
    x0, y0 = p.X(0), p.Y(0); x1, y1 = p.X(7), p.Y(7)
    p.parts.append(f'<path d="M{x0},{y0} L{x1},{y1} L{x1},{y0} Z" fill="{SPOT}" fill-opacity=".18"/>')
    p.axes(); p.curve(lambda v: v, x_to=9)
    p.line((7, 0), (7, 7)); p.line((0, 7), (7, 7))
    p.xtick(7, '*v*'); p.ytick(7, '*q*')
    p.text((4.6, 2), '*w* = ½*qv*', size=13, color=SPOT)
    p.text((9, 9), '기울기 *C*', anchor='start', dx=2, dy=8, size=12)
    return p.svg(0.85)

@fig
def ex5_2():
    a = Plot((0, 4), (0, 12), W=230, H=150, xlabel='*t* [s]', ylabel='*v* [V]')
    a.axes(); a.curve(lambda t: 5 * t if t < 2 else 10)
    a.xtick(2, '2'); a.ytick(10, '10'); a.line((2, 0), (2, 10))
    b = Plot((0, 4), (0, 12), W=230, H=150, xlabel='*t* [s]', ylabel='*i* [μA]')
    b.axes(); b.curve(lambda t: 10 if t < 2 else 0.001, x_to=1.999); b.curve(lambda t: 0, x_from=2.001)
    b.line((2, 0), (2, 10)); b.xtick(2, '2'); b.ytick(10, '10')
    return row(sub(a.svg(0.82), '(a)'), sub(b.svg(0.82), '(b)'))

@fig
def ind_struct():
    W, H = 300, 150
    s = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W*0.8:.0f}">'
    # 자기력선
    for k, (ry, op) in enumerate(((34, .9), (50, .6))):
        s += f'<ellipse cx="150" cy="75" rx="{125+k*12}" ry="{ry+16}" fill="none" stroke="{SPOT}" stroke-width="1" stroke-dasharray="4,3" opacity="{op}"/>'
    s += f'<path d="M60,75 L240,75" stroke="{SPOT}" stroke-width="1.2"/><path d="M250,75 l-10,-4 v8z" fill="{SPOT}"/>' + _t(256, 70, '*B*', 'start', 14, SPOT)
    # 코일
    for k in range(8):
        x = 80 + k * 20
        s += f'<ellipse cx="{x}" cy="75" rx="8" ry="26" fill="none" stroke="{INK}" stroke-width="1.6"/>'
    s += f'<path d="M80,101 L80,130 L40,130 M220,101 L220,130 L260,130" fill="none" stroke="{INK}" stroke-width="1.4"/>'
    s += f'<path d="M30,130 l10,-4 v8z" fill="{SPOT}" transform="rotate(180 35 130)"/>' + _t(30, 146, '*i*', 'middle', 13, SPOT)
    s += '</svg>'
    c = Circ(1, 2); c.L((0.5, 0), (0.5, 2), '*L*')
    return row(sub(s, '(a)'), sub(c.svg(0.8), '(b)'))

def _rcl(c, V, R1, Cl, Ll, R2, dc=False):
    c.V((0, 2.2), (0, 0), V, side='l'); c.R((0, 0), (2, 0), R1)
    if dc:
        _open_gap(c, (2, 0), (2, 2.2), '개방', side='r')
        c.wire((2, 0), (4, 0)); _short(c, (4, 0), (4, 1.0), '단락', side='r'); c.R((4, 1.0), (4, 2.2), R2)
    else:
        c.C((2, 0), (2, 2.2), Cl, v=('*v*_{C}', 'a'))
        c.wire((2, 0), (4, 0)); c.L((4, 0), (4, 1.0), Ll); c.R((4, 1.0), (4, 2.2), R2)
    c.wire((0, 2.2), (4, 2.2)); c.dot((2, 0)); c.dot((2, 2.2))
    c.arrow((0.2, 0), (0.8, 0), '*i*')

@fig
def ex5_5():
    a = Circ(5, 2.2); _rcl(a, '12 V', '2 Ω', ['1 mF'], '0.5 H', '4 Ω')
    b = Circ(5, 2.2); _rcl(b, '12 V', '2 Ω', '', '', '4 Ω', dc=True)
    return row(sub(a.svg(0.66), '(a)'), sub(b.svg(0.66), '(b)'))

@fig
def p5_9():
    a = Circ(5, 2.2); _rcl(a, '10 V', '1 Ω', ['2 mF'], '0.1 H', '4 Ω')
    return a.svg(0.72)

# ------------------------------------------------------------------ 6장
@fig
def rc_dis():
    c = Circ(3.2, 2)
    c.C((0, 0), (0, 2), '', v=('*V*_0', 'a'), side='r')
    c.text((0, 1), '*C*', anchor='end', dx=-22, dy=5)
    c.wire((0, 0), (1, 0)); c.switch((1, 0), (2.2, 0)); c.text((1.6, 0), '*t* = 0', dy=-22, size=12)
    c.wire((2.2, 0), (3, 0)); c.R((3, 0), (3, 2), '*R*'); c.wire((3, 2), (0, 2))
    c.arrow((3, 0.05), (3, 0.55), '*i*', side='l')
    return c.svg(0.95)

@fig
def rc_decay():
    p = Plot((0, 5.4), (0, 1.15), W=330, H=190, xlabel='*t*', ylabel='*v*')
    p.axes(); p.curve(lambda t: math.exp(-t))
    p.line((0, 1), (1, 0), dash=True, color=SPOT)
    p.line((1, 0), (1, 0.368)); p.line((0, 0.368), (1, 0.368))
    for k in range(1, 6):
        p.xtick(k, f'{k}*τ*' if k > 1 else '*τ*')
    p.ytick(1, '*V*_0'); p.ytick(0.368, '0.368*V*_0')
    p.text((0.55, 0.55), '접선', size=11.5, color=SPOT, anchor='start')
    return p.svg(0.85)

@fig
def rc_chg():
    c = Circ(3.2, 2)
    c.V((0, 2), (0, 0), '*V*_{s}', side='l'); c.switch((0, 0), (1.2, 0)); c.text((0.6, 0), '*t* = 0', dy=-22, size=12)
    c.R((1.2, 0), (3, 0), '*R*'); c.C((3, 0), (3, 2), '*C*', v=('*v*', 'a')); c.wire((3, 2), (0, 2))
    c.arrow((0, 2), (3, 2), '*i*', side='d')
    return c.svg(0.8)

@fig
def rc_chg_plot():
    a = Plot((0, 5.4), (0, 1.15), W=240, H=160, xlabel='*t*', ylabel='*v*')
    a.axes(); a.curve(lambda t: 1 - math.exp(-t)); a.line((0, 1), (5.4, 1)); a.line((1, 0), (1, 0.632)); a.line((0, 0.632), (1, 0.632))
    a.xtick(1, '*τ*'); a.xtick(5, '5*τ*'); a.ytick(1, '*V*_{s}'); a.ytick(0.632, '0.632*V*_{s}')
    b = Plot((0, 5.4), (0, 1.15), W=240, H=160, xlabel='*t*', ylabel='*i*')
    b.axes(); b.curve(lambda t: math.exp(-t)); b.xtick(1, '*τ*'); b.xtick(5, '5*τ*'); b.ytick(1, '*V*_{s}/*R*')
    return row(sub(a.svg(0.8), '(a)'), sub(b.svg(0.8), '(b)'))

@fig
def rl_circ():
    c = Circ(3.2, 2)
    c.V((0, 2), (0, 0), '*V*_{s}', side='l'); c.switch((0, 0), (1.2, 0)); c.text((0.6, 0), '*t* = 0', dy=-22, size=12)
    c.R((1.2, 0), (3, 0), '*R*'); c.L((3, 0), (3, 2), '*L*', v=('*v*_{L}', 'a')); c.wire((3, 2), (0, 2))
    c.arrow((0, 2), (3, 2), '*i*', side='d')
    return c.svg(0.8)

@fig
def ex6_4():
    c = Circ(6.2, 2.2)
    c.V((0, 2.2), (0, 0), '24 V', side='l'); c.R((0, 0), (2, 0), '4 Ω'); c.R((2, 0), (2, 2.2), '12 Ω'); c.R((2, 0), (3.6, 0), '1 Ω')
    c.switch((3.6, 0), (4.8, 0)); c.text((4.2, 0), '*t* = 0', dy=-22, size=12)
    c.wire((4.8, 0), (5.6, 0)); c.C((5.6, 0), (5.6, 2.2), '500 μF', v=('*v*_{C}', 'a')); c.wire((0, 2.2), (5.6, 2.2))
    c.dot((2, 0)); c.dot((2, 2.2))
    return c.svg(0.76)

# ------------------------------------------------------------------ 7장
@fig
def sine_basic():
    p = Plot((0, 2.25), (-1.3, 1.45), W=360, H=200, xlabel='*t*', ylabel='*v*')
    p.axes(); p.curve(lambda t: math.sin(2 * math.pi * t))
    p.line((0.25, 0), (0.25, 1)); p.line((0, 1), (0.25, 1))
    p.ytick(1, '*V*_{m}'); p.ytick(-1, '−*V*_{m}')
    p.xtick(1, '*T*'); p.xtick(2, '2*T*')
    y = p.Y(1.25); x0, x1 = p.X(0.25), p.X(1.25)
    p.parts.append(f'<path d="M{x0},{y} L{x1},{y}" stroke="{SPOT}" stroke-width="1.1"/><path d="M{x0},{y} l8,-4 v8z M{x1},{y} l-8,-4 v8z" fill="{SPOT}"/>')
    p.text((0.75, 1.25), '한 주기 *T*', dy=-6, size=12, color=SPOT)
    return p.svg(0.85)

@fig
def sin2_avg():
    p = Plot((0, 1.05), (0, 1.25), W=330, H=170, xlabel='*t*', ylabel='sin^{2}*ωt*')
    x0 = p.X(0)
    pts = [(p.X(t / 200), p.Y(math.sin(2 * math.pi * t / 200) ** 2)) for t in range(0, 201)]
    d = 'M' + ' L'.join(f'{x:.1f},{y:.1f}' for x, y in pts)
    p.parts.append(f'<path d="{d} L{p.X(1)},{p.Y(0)} L{p.X(0)},{p.Y(0)}Z" fill="{SPOT}" fill-opacity=".14"/>')
    p.axes(); p.curve(lambda t: math.sin(2 * math.pi * t) ** 2, x_to=1)
    p.line((0, 0.5), (1.02, 0.5), dash=True, color=SPOT, width=1.3)
    p.ytick(1, '1'); p.ytick(0.5, '½'); p.xtick(1, '*T*')
    p.text((1.0, 0.5), '평균 ½', anchor='start', dx=4, dy=-6, size=12, color=SPOT)
    return p.svg(0.85)

@fig
def complex_plane():
    W, H = 240, 190
    s = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W*0.85:.0f}">'
    ox, oy = 40, 160
    s += f'<path d="M20,{oy} L225,{oy} M{ox},180 L{ox},15" stroke="{INK}" stroke-width="1.2"/><path d="M231,{oy} l-8,-4 v8z M{ox},9 l-4,8 h8z" fill="{INK}"/>'
    s += _t(222, oy + 18, '실수축', 'end', 11.5) + _t(ox + 6, 18, '허수축 *j*', 'start', 11.5)
    px, py = 180, 60
    s += f'<path d="M{ox},{oy} L{px},{py}" stroke="{SPOT}" stroke-width="2"/><path d="M{px},{py} l-10,1 l5,7z" fill="{SPOT}" transform="rotate(-5 {px} {py})"/>'
    s += f'<path d="M{px},{py} L{px},{oy} M{px},{py} L{ox},{py}" stroke="#888" stroke-dasharray="4,3"/>'
    s += _t(px, oy + 17, '*a*', 'middle', 13) + _t(ox - 6, py + 5, '*b*', 'end', 13)
    s += _t(px + 6, py - 6, '*z* = *a* + *jb*', 'start', 13, SPOT)
    s += _t(100, 98, '*r*', 'middle', 14, SPOT)
    s += f'<path d="M{ox+34},{oy} A34,34 0 0 0 {ox+34*math.cos(math.atan2(100,140)):.1f},{oy-34*math.sin(math.atan2(100,140)):.1f}" fill="none" stroke="{INK}"/>'
    s += _t(ox + 44, oy - 8, '*θ*', 'start', 13)
    return s + '</svg>'

@fig
def x_vs_f():
    p = Plot((0, 10), (0, 10), W=330, H=200, xlabel='*f*', ylabel='*X* [Ω]')
    p.axes(); p.curve(lambda f: f * 0.9, x_to=10)
    p.curve(lambda f: 8 / f, x_from=0.82, color=INK, dash=True)
    p.text((9.2, 8.6), '*X*_{L} = 2*πfL*', anchor='end', size=12.5, color=SPOT)
    p.text((6.5, 1.8), '*X*_{C} = 1/(2*πfC*)', anchor='start', size=12.5, color=INK)
    p.text((1.25, 9.6), '직류에서 *X*_{C} → ∞ (개방)', anchor='start', size=11, color=INK, dx=6)
    return p.svg(0.85)

@fig
def rl_series():
    c = Circ(3, 2)
    _ac(c, (0, 2), (0, 0), '100 V', side='l'); c.R((0, 0), (3, 0), '*R* = 30 Ω'); c.L((3, 0), (3, 2), '*X*_{L} = 40 Ω'); c.wire((3, 2), (0, 2))
    c.arrow((0, 2), (3, 2), '*I*', side='d')
    W, H = 220, 170
    s = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W*0.8:.0f}">'
    ax, ay, bx, by = 30, 140, 150, 140
    cx, cy = 150, 30
    s += f'<path d="M{ax},{ay} L{bx},{by} L{cx},{cy} Z" fill="{SPOT}" fill-opacity=".08" stroke="{INK}" stroke-width="1.5"/>'
    s += f'<path d="M{bx-10},{by} L{bx-10},{by-10} L{bx},{by-10}" fill="none" stroke="{INK}"/>'
    s += _t(90, 158, '*R* = 30', 'middle', 13) + _t(158, 90, '*X*_{L} = 40', 'start', 13) + _t(78, 78, '|*Z*| = 50', 'end', 13, SPOT)
    s += f'<path d="M{ax+30},{ay} A30,30 0 0 0 {ax+30*0.6:.1f},{ay-30*0.8:.1f}" fill="none" stroke="{INK}"/>' + _t(ax + 36, ay - 8, '53.1°', 'start', 11.5)
    s += '</svg>'
    return row(sub(c.svg(0.8), '(a)'), sub(s, '(b)'))

@fig
def resonance():
    p = Plot((0, 3), (0, 1.15), W=330, H=180, xlabel='*f*', ylabel='|*I*|')
    p.axes()
    Q = 3
    p.curve(lambda f: 1 / math.sqrt(1 + (Q * (f - 1 / max(f, 1e-3))) ** 2), x_from=0.02)
    p.line((1, 0), (1, 1)); p.xtick(1, '*f*_0')
    p.text((1, 1), '최대 (*Z* = *R*)', anchor='start', dx=8, dy=0, size=12, color=SPOT)
    return p.svg(0.85)

# ------------------------------------------------------------------ 8장
def _svg(W, H, sc=0.8):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W*sc:.0f}">'

@fig
def band_diag():
    out = []
    for kind in ('cond', 'semi', 'ins'):
        s = _svg(150, 190, 0.72)
        s += f'<path d="M20,180 L20,10" stroke="{INK}"/><path d="M20,4 l-4,8 h8z" fill="{INK}"/>' + _t(26, 14, '에너지', 'start', 11)
        if kind == 'cond':
            s += f'<rect x="40" y="40" width="90" height="60" fill="#fff" stroke="{INK}"/><rect x="40" y="85" width="90" height="70" fill="{SPOT}" fill-opacity=".35" stroke="{INK}"/>'
            s += _t(85, 60, '전도띠', 'middle', 11) + _t(85, 130, '원자가띠', 'middle', 11) + _t(85, 98, '겹침', 'middle', 10.5, SPOT)
        else:
            gap = 30 if kind == 'semi' else 80
            top = 30; h = 40
            s += f'<rect x="40" y="{top}" width="90" height="{h}" fill="#fff" stroke="{INK}"/>' + _t(85, top + 25, '전도띠', 'middle', 11)
            yb = top + h + gap
            s += f'<rect x="40" y="{yb}" width="90" height="45" fill="{SPOT}" fill-opacity=".35" stroke="{INK}"/>' + _t(85, yb + 27, '원자가띠', 'middle', 11)
            s += f'<path d="M136,{top+h} L136,{yb}" stroke="{SPOT}"/><path d="M136,{top+h} l-3,6 h6z M136,{yb} l-3,-6 h6z" fill="{SPOT}"/>' + _t(132, (top + h + yb) / 2 + 4, '*E*_{g}', 'end', 12, SPOT)
            if kind == 'semi':
                for x in (60, 95):
                    s += f'<circle cx="{x}" cy="{top+h-8}" r="3" fill="{INK}"/><circle cx="{x}" cy="{yb+8}" r="3" fill="#fff" stroke="{INK}"/>'
        out.append(s + '</svg>')
    return row(sub(out[0], '(a) 도체'), sub(out[1], '(b) 반도체'), sub(out[2], '(c) 절연체'))

def _lattice(center='Si', mode=None):
    sp = 74; n = 3; pad = 34
    W = H = pad * 2 + sp * (n - 1)
    s = _svg(W, H, 0.72)
    pos = lambda i, j: (pad + j * sp, pad + i * sp)
    elec = []
    def bond(x1, y1, x2, y2, missing=False, broken=False):
        nonlocal s
        dx, dy = (x2 - x1), (y2 - y1)
        L = math.hypot(dx, dy); ux, uy = dx / L, dy / L; px, py = -uy * 4, ux * 4
        a = (x1 + ux * 17, y1 + uy * 17); b = (x2 - ux * 17, y2 - uy * 17)
        for sg in (1, -1):
            s += f'<path d="M{a[0]+px*sg:.1f},{a[1]+py*sg:.1f} L{b[0]+px*sg:.1f},{b[1]+py*sg:.1f}" stroke="#777" stroke-width="1"/>'
        m = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
        e1 = (m[0] - ux * 7, m[1] - uy * 7); e2 = (m[0] + ux * 7, m[1] + uy * 7)
        s += f'<circle cx="{e1[0]:.1f}" cy="{e1[1]:.1f}" r="3.4" fill="{INK}"/>'
        if missing:
            s += f'<circle cx="{e2[0]:.1f}" cy="{e2[1]:.1f}" r="5" fill="#fff" stroke="{SPOT}" stroke-width="1.8"/>'
            return e2
        if broken:
            s += f'<circle cx="{e2[0]:.1f}" cy="{e2[1]:.1f}" r="5" fill="#fff" stroke="{SPOT}" stroke-width="1.8"/>'
            return e2
        s += f'<circle cx="{e2[0]:.1f}" cy="{e2[1]:.1f}" r="3.4" fill="{INK}"/>'
        return None
    special = None
    for i in range(n):
        for j in range(n):
            x, y = pos(i, j)
            if j < n - 1:
                x2, y2 = pos(i, j + 1)
                miss = (mode == 'p' and i == 1 and j == 1)
                brk = (mode == 'ehp' and i == 0 and j == 1)
                r_ = bond(x, y, x2, y2, missing=miss, broken=brk)
                if r_: special = r_
            if i < n - 1:
                x2, y2 = pos(i + 1, j)
                bond(x, y, x2, y2)
            # 바깥쪽 짧은 결합
            for (ddx, ddy) in ((-1, 0), (1, 0), (0, -1), (0, 1)):
                if (ddx == -1 and j == 0) or (ddx == 1 and j == n - 1) or (ddy == -1 and i == 0) or (ddy == 1 and i == n - 1):
                    s += f'<path d="M{x+ddx*17},{y+ddy*17} L{x+ddx*30},{y+ddy*30}" stroke="#999" stroke-width="1" stroke-dasharray="2,2"/>'
    for i in range(n):
        for j in range(n):
            x, y = pos(i, j)
            lab = center if (i == 1 and j == 1) else 'Si'
            hl = lab != 'Si'
            s += f'<circle cx="{x}" cy="{y}" r="16" fill="{SPOT if hl else "#fff"}" fill-opacity="{0.18 if hl else 1}" stroke="{INK}" stroke-width="1.4"/>'
            s += _t(x, y + 5, lab, 'middle', 13, SPOT if hl else INK)
    if mode == 'n':
        x, y = pos(1, 1)
        s += f'<circle cx="{x+26}" cy="{y-26}" r="3.6" fill="{SPOT}"/><circle cx="{x+26}" cy="{y-26}" r="9" fill="none" stroke="{SPOT}" stroke-dasharray="2,2"/>'
        s += _t(x + 40, y - 44, '남는 전자', 'start', 11.5, SPOT)
    if mode == 'p':
        s += _t(special[0] + 6, special[1] + 26, '정공', 'start', 11.5, SPOT)
    if mode == 'ehp':
        fx, fy = special[0] + 22, special[1] + 30
        s += f'<circle cx="{fx}" cy="{fy}" r="3.6" fill="{SPOT}"/><path d="M{special[0]+4},{special[1]+5} L{fx-4},{fy-5}" stroke="{SPOT}" stroke-dasharray="3,2"/>'
        s += _t(fx + 8, fy + 14, '자유전자', 'start', 11.5, SPOT) + _t(special[0] - 4, special[1] - 10, '정공', 'end', 11.5, SPOT)
    return s + '</svg>'

@fig
def si_lattice():
    return _lattice()

@fig
def ehp():
    return _lattice(mode='ehp')

@fig
def ntype():
    return _lattice('P', 'n')

@fig
def ptype():
    return _lattice('B', 'p')

def _pn(dep_w=60, W=360, H=140, extra=''):
    s = _svg(W, H, 0.8)
    x0, x1, xm = 30, W - 30, W / 2
    y0, y1 = 30, 110
    s += f'<rect x="{x0}" y="{y0}" width="{x1-x0}" height="{y1-y0}" fill="#fff" stroke="{INK}" stroke-width="1.4"/>'
    s += f'<rect x="{xm-dep_w/2}" y="{y0}" width="{dep_w}" height="{y1-y0}" fill="{SPOT}" fill-opacity=".1" stroke="{SPOT}" stroke-dasharray="4,3"/>'
    s += f'<path d="M{xm},{y0} L{xm},{y1}" stroke="{INK}" stroke-width="1"/>'
    import random
    random.seed(5)
    for k in range(14):
        x = random.uniform(x0 + 10, xm - dep_w / 2 - 10); y = random.uniform(y0 + 10, y1 - 10)
        s += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="5.5" fill="#fff" stroke="{INK}"/>' + _t(x, y + 3.8, '+', 'middle', 10)
        x = random.uniform(xm + dep_w / 2 + 10, x1 - 10); y = random.uniform(y0 + 10, y1 - 10)
        s += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="3.2" fill="{INK}"/>'
    for r in range(3):
        y = y0 + 18 + r * 22
        s += _t(xm - dep_w / 4, y + 5, '⊖', 'middle', 13, SPOT) + _t(xm + dep_w / 4, y + 5, '⊕', 'middle', 13, SPOT)
    s += _t((x0 + xm) / 2 - dep_w / 4, y0 - 10, 'p형', 'middle', 13) + _t((xm + x1) / 2 + dep_w / 4, y0 - 10, 'n형', 'middle', 13)
    return s, xm, y0, y1, x0, x1

@fig
def pn_junction():
    s, xm, y0, y1, x0, x1 = _pn(70)
    s += f'<path d="M{xm+26},{y1+14} L{xm-26},{y1+14}" stroke="{SPOT}" stroke-width="1.6"/><path d="M{xm-30},{y1+14} l9,-4 v8z" fill="{SPOT}"/>'
    s += _t(xm, y1 + 30, '공핍층 (전기장 *E*)', 'middle', 11.5, SPOT)
    s += _t(x0 + 4, y1 + 26, '○+ 정공', 'start', 11) + _t(x1 - 4, y1 + 26, '● 전자', 'end', 11)
    return s.replace('viewBox="0 0 360 140"', 'viewBox="0 0 360 150"') + '</svg>'

def _bias(forward):
    s, xm, y0, y1, x0, x1 = _pn(30 if forward else 110, W=360, H=200)
    s = s.replace('viewBox="0 0 360 200"', 'viewBox="0 0 360 200"')
    yb = 165
    s += f'<path d="M{x0},{70} L10,70 L10,{yb} L160,{yb} M200,{yb} L350,{yb} L350,70 L{x1},70" fill="none" stroke="{INK}" stroke-width="1.3"/>'
    s += f'<path d="M165,{yb-12} L165,{yb+12}" stroke="{INK}" stroke-width="1.6"/><path d="M175,{yb-7} L175,{yb+7}" stroke="{INK}" stroke-width="3"/>'
    s += f'<path d="M185,{yb-12} L185,{yb+12}" stroke="{INK}" stroke-width="1.6"/><path d="M195,{yb-7} L195,{yb+7}" stroke="{INK}" stroke-width="3"/>'
    if forward:
        s += _t(158, yb - 16, '+', 'middle', 14, SPOT) + _t(202, yb - 16, '−', 'middle', 14, SPOT)
        s += f'<path d="M60,{yb+20} L300,{yb+20}" stroke="{SPOT}" stroke-width="1.5"/><path d="M60,{yb+20} l9,-4 v8z" fill="{SPOT}" transform="rotate(180 64 {yb+20})"/>'
        s += _t(180, yb + 34, '')
    else:
        s += _t(158, yb - 16, '−', 'middle', 14, SPOT) + _t(202, yb - 16, '+', 'middle', 14, SPOT)
        s += _t(180, yb + 30, '*i* ≈ 0', 'middle', 13, SPOT)
    return s + '</svg>'

@fig
def bias():
    return row(sub(_bias(True), '(a) 순방향: 전류가 흐른다'), sub(_bias(False), '(b) 역방향: 공핍층이 넓어진다'))

@fig
def diode_sym():
    s = _svg(300, 80, 0.8)
    s += f'<rect x="60" y="20" width="90" height="40" fill="{SPOT}" fill-opacity=".1" stroke="{INK}"/><rect x="150" y="20" width="90" height="40" fill="#fff" stroke="{INK}"/>'
    s += _t(105, 46, 'p', 'middle', 15) + _t(195, 46, 'n', 'middle', 15)
    s += f'<path d="M20,40 L60,40 M240,40 L280,40" stroke="{INK}" stroke-width="1.4"/>'
    s += _t(20, 30, '애노드', 'start', 11) + _t(280, 30, '캐소드', 'end', 11)
    s += '</svg>'
    c = Circ(3, 0.4); c.D((0, 0.2), (3, 0.2)); c.term((0, 0.2), 'A', 'u'); c.term((3, 0.2), 'K', 'u')
    c.arrow((0.2, 0.2), (0.9, 0.2), '*i*', side='d')
    return row(sub(s, '(a) 구조'), sub(c.svg(0.8), '(b) 기호'))

@fig
def diode_iv():
    p = Plot((-6.2, 1.4), (-1.25, 1.5), W=360, H=210, xlabel='*v*', ylabel='*i*')
    p.axes()
    p.curve(lambda v: 0.5 * math.exp((v - 0.7) / 0.05) - 0.5 * math.exp(-0.7 / 0.05), x_from=-0.0, x_to=0.752)
    p.curve(lambda v: -0.04 if v > -5 else -0.04 - (-5 - v) * 4, x_from=-5.29, x_to=0)
    p.xtick(0.7, '0.7 V'); p.xtick(-5, ''); p.text((-5, 0), '−*V*_{BR}', dy=-9, size=11.5)
    p.text((0.85, 1.3), '순방향', anchor='start', size=11.5, color=SPOT)
    p.text((-2.6, -0.04), '역방향: 거의 0', dy=-10, size=11.5, color=SPOT)
    p.text((-5.1, -0.9), '항복', anchor='end', dx=-6, size=11.5, color=SPOT)
    return p.svg(0.85)

@fig
def ex8_1():
    c = Circ(3, 2)
    c.V((0, 2), (0, 0), '5 V', side='l'); c.R((0, 0), (3, 0), '1 kΩ'); c.D((3, 0), (3, 2), '실리콘', side='r'); c.wire((3, 2), (0, 2))
    c.arrow((0.2, 0), (0.9, 0), '*i*')
    return c.svg(0.8)

@fig
def halfwave():
    c = Circ(3.2, 2)
    _ac(c, (0, 2), (0, 0), '*v*_{in}'); c.D((0, 0), (3, 0)); c.R((3, 0), (3, 2), '부하', v=('*v*_{o}', 'a')); c.wire((3, 2), (0, 2))
    p = Plot((0, 2.1), (-1.2, 1.3), W=300, H=170, xlabel='*t*', ylabel='*v*')
    p.axes(); p.curve(lambda t: math.sin(2 * math.pi * t), color='#888', width=1.2, dash=True)
    p.curve(lambda t: max(0, math.sin(2 * math.pi * t) - 0.07), width=2.2)
    p.text((1.92, -1.0), '*v*_{in}', anchor='start', dx=4, size=12, color='#666'); p.text((0.42, 0.95), '*v*_{o}', anchor='start', dx=6, size=12, color=SPOT)
    return row(sub(c.svg(0.78), '(a)'), sub(p.svg(0.8), '(b)'))

@fig
def transistor():
    s = _svg(330, 150, 0.95)
    s += f'<rect x="20" y="40" width="70" height="50" fill="#fff" stroke="{INK}"/><rect x="90" y="40" width="30" height="50" fill="{SPOT}" fill-opacity=".14" stroke="{INK}"/><rect x="120" y="40" width="70" height="50" fill="#fff" stroke="{INK}"/>'
    s += _t(55, 70, 'n', 'middle', 14) + _t(105, 70, 'p', 'middle', 14) + _t(155, 70, 'n', 'middle', 14)
    s += f'<path d="M55,90 L55,112 M105,90 L105,112 M155,90 L155,112" stroke="{INK}"/>'
    s += _t(55, 126, '이미터 E', 'middle', 11) + _t(105, 142, '베이스 B', 'middle', 11) + _t(155, 126, '컬렉터 C', 'middle', 11)
    # 기호
    cx, cy = 265, 70
    s += f'<circle cx="{cx}" cy="{cy}" r="30" fill="none" stroke="{INK}" stroke-width="1.3"/>'
    s += f'<path d="M{cx-12},{cy-16} L{cx-12},{cy+16}" stroke="{INK}" stroke-width="2.6"/><path d="M{cx-45},{cy} L{cx-12},{cy}" stroke="{INK}" stroke-width="1.4"/>'
    s += f'<path d="M{cx-12},{cy-7} L{cx+12},{cy-24} L{cx+12},{cy-45} M{cx-12},{cy+7} L{cx+12},{cy+24} L{cx+12},{cy+45}" fill="none" stroke="{INK}" stroke-width="1.4"/>'
    s += f'<path d="M{cx+12},{cy+24} l-10,-1 l4,-7z" fill="{INK}"/>'
    s += _t(cx - 48, cy - 5, 'B', 'end', 12) + _t(cx + 18, cy - 38, 'C', 'start', 12) + _t(cx + 18, cy + 44, 'E', 'start', 12)
    s += '</svg>'
    s2 = _svg(260, 150, 0.8)
    for k, (on, lab) in enumerate(((False, '게이트 0 V → 꺼짐 (0)'), (True, '게이트 전압 높음 → 켜짐 (1)'))):
        y = 40 + k * 70
        s2 += f'<path d="M20,{y} L90,{y}" stroke="{INK}" stroke-width="1.4"/><circle cx="90" cy="{y}" r="3" fill="{INK}"/><circle cx="140" cy="{y}" r="3" fill="{INK}"/>'
        s2 += f'<path d="M140,{y} L210,{y}" stroke="{INK}" stroke-width="1.4"/>'
        if on:
            s2 += f'<path d="M90,{y} L140,{y}" stroke="{SPOT}" stroke-width="2.2"/>'
        else:
            s2 += f'<path d="M90,{y} L136,{y-18}" stroke="{INK}" stroke-width="1.6"/>'
        s2 += _t(20, y - 8, 'D', 'start', 11) + _t(210, y - 8, 'S', 'end', 11) + _t(115, y + 22, lab, 'middle', 11, SPOT)
    s2 += '</svg>'
    return row(sub(s, '(a)'), sub(s2, '(b)'))

# ------------------------------------------------------------------ 부록
@fig
def secant():
    f = lambda x: 0.35 * x * x + 0.3
    p = Plot((0, 3.2), (0, 3.8), W=300, H=210, xlabel='*x*', ylabel='*y*')
    p.axes(); p.curve(f, color=INK, width=1.8)
    a, h = 1.2, 1.4
    sl = (f(a + h) - f(a)) / h
    p.line((0.3, f(a) + sl * (0.3 - a)), (3.1, f(a) + sl * (3.1 - a)), dash=True, color='#888', width=1.3)
    t = 0.7 * a
    p.curve(lambda x: f(a) + t * (x - a), x_from=0.2, x_to=3.0, color=SPOT, width=1.6)
    p.pt((a, f(a)), color=INK); p.pt((a + h, f(a + h)), color=INK)
    p.line((a, 0), (a, f(a))); p.line((a + h, 0), (a + h, f(a + h)))
    p.xtick(a, '*a*'); p.xtick(a + h, '*a* + *h*')
    p.text((3.0, f(a) + t * (3.0 - a)), '접선', anchor='start', dx=4, size=12, color=SPOT)
    p.text((2.8, f(a) + sl * (2.8 - a)), '할선', anchor='end', dx=-6, dy=-4, size=12, color='#666')
    return p.svg(0.85)

@fig
def unit_circle():
    s = _svg(230, 200, 0.8)
    ox, oy, R = 40, 170, 150
    h = 0.5
    s += f'<path d="M{ox},{oy} L{ox+R+20},{oy} M{ox},{oy} L{ox},{oy-R-15}" stroke="{INK}"/>'
    s += f'<path d="M{ox+R},{oy} A{R},{R} 0 0 0 {ox},{oy-R}" fill="none" stroke="{INK}" stroke-width="1.2"/>'
    px, py = ox + R * math.cos(h), oy - R * math.sin(h)
    s += f'<path d="M{ox},{oy} L{px:.1f},{py:.1f}" stroke="{INK}" stroke-width="1.3"/>'
    s += f'<path d="M{px:.1f},{py:.1f} L{px:.1f},{oy}" stroke="{INK}" stroke-width="2.6"/>'
    s += f'<path d="M{ox+R},{oy} A{R},{R} 0 0 0 {px:.1f},{py:.1f}" fill="none" stroke="{SPOT}" stroke-width="3"/>'
    s += _t(px - 6, (py + oy) / 2 + 4, 'sin *h*', 'end', 12, INK) + _t(ox + R + 6, oy - 30, '호 *h*', 'start', 12, SPOT)
    s += f'<path d="M{ox+30},{oy} A30,30 0 0 0 {ox+30*math.cos(h):.1f},{oy-30*math.sin(h):.1f}" fill="none" stroke="{INK}"/>' + _t(ox + 36, oy - 6, '*h*', 'start', 12)
    s += _t(80, oy - 60, '1', 'middle', 12)
    return s + '</svg>'

# ------------------------------------------------------------------ 5장 (전기장·자기장)
def _ar(x1, y1, x2, y2, color=INK, w=1.4, head=7):
    a = math.atan2(y2 - y1, x2 - x1)
    hx1, hy1 = x2 - head * math.cos(a - 0.4), y2 - head * math.sin(a - 0.4)
    hx2, hy2 = x2 - head * math.cos(a + 0.4), y2 - head * math.sin(a + 0.4)
    return (f'<path d="M{x1:.1f},{y1:.1f} L{x2:.1f},{y2:.1f}" stroke="{color}" stroke-width="{w}" fill="none"/>'
            f'<path d="M{x2:.1f},{y2:.1f} L{hx1:.1f},{hy1:.1f} L{hx2:.1f},{hy2:.1f} Z" fill="{color}"/>')

def _chg(x, y, sgn, r=15, lab=None):
    fill = SPOT if sgn == '+' else '#fff'
    tc = '#fff' if sgn == '+' else INK
    s = f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{SPOT if sgn == "+" else INK}" stroke-width="1.5"/>'
    s += _t(x, y + 6, '+' if sgn == '+' else '−', 'middle', 18, tc)
    if lab:
        s += _t(x, y + r + 17, lab, 'middle', 12)
    return s

@fig
def coulomb():
    def one(sa, sb, rep):
        s = _svg(240, 104, 0.78)
        s += _chg(80, 40, sa, lab='*q*_{1}') + _chg(160, 40, sb, lab='*q*_{2}')
        if rep:
            s += _ar(62, 40, 22, 40, SPOT, 2) + _ar(178, 40, 218, 40, SPOT, 2)
            s += _t(30, 30, '*F*', 'middle', 13, SPOT) + _t(210, 30, '*F*', 'middle', 13, SPOT)
        else:
            s += _ar(97, 40, 115, 40, SPOT, 2) + _ar(143, 40, 125, 40, SPOT, 2)
        s += f'<path d="M80,94 L160,94 M80,89 L80,99 M160,89 L160,99" stroke="#777"/>' + _t(120, 90, '*r*', 'middle', 12, '#555')
        return s + '</svg>'
    return row(sub(one('+', '+', True), '(a) 척력'), sub(one('+', '−', False), '(b) 인력'))

@fig
def field_lines():
    def radial(sgn):
        s = _svg(150, 150, 0.7)
        cx = cy = 75
        for k in range(8):
            a = k * math.pi / 4 + math.pi / 8
            x1, y1 = cx + 22 * math.cos(a), cy + 22 * math.sin(a)
            x2, y2 = cx + 68 * math.cos(a), cy + 68 * math.sin(a)
            s += _ar(x1, y1, x2, y2, INK, 1.2) if sgn == '+' else _ar(x2, y2, x1, y1, INK, 1.2)
        return s + _chg(cx, cy, sgn) + '</svg>'
    s = _svg(200, 150, 0.7)
    s += f'<rect x="30" y="22" width="140" height="7" fill="{SPOT}"/><rect x="30" y="121" width="140" height="7" fill="{INK}"/>'
    for k in range(6):
        x = 42 + k * 23
        s += _t(x, 16, '+', 'middle', 13, SPOT) + _t(x, 144, '−', 'middle', 13)
        s += _ar(x, 33, x, 116, SPOT, 1.2)
    s += _t(184, 80, '*E*', 'start', 14, SPOT)
    s += f'<path d="M14,29 L14,121 M9,29 L19,29 M9,121 L19,121" stroke="#777"/>' + _t(8, 80, '*d*', 'end', 13, '#555')
    s += '</svg>'
    return row(sub(radial('+'), '(a)'), sub(radial('−'), '(b)'), sub(s, '(c)'))

@fig
def wire_field():
    s = _svg(200, 200, 0.75)
    cx = 100
    s += f'<path d="M{cx},190 L{cx},12" stroke="{INK}" stroke-width="2.6"/>'
    s += _ar(cx, 40, cx, 14, INK, 2.6, 9) + _t(cx + 8, 26, '*I*', 'start', 14)
    for y, rx in ((70, 44), (110, 66), (150, 86)):
        ry = rx * 0.3
        s += f'<path d="M{cx-rx},{y} A{rx},{ry} 0 0 0 {cx+rx},{y}" fill="none" stroke="{SPOT}" stroke-width="1.5"/>'
        s += f'<path d="M{cx+rx},{y} A{rx},{ry} 0 0 0 {cx-rx},{y}" fill="none" stroke="{SPOT}" stroke-width="1.2" stroke-dasharray="3,3"/>'
        px, py = cx + 0.6 * rx, y + 0.8 * ry
        dx, dy = 0.8 * rx, -0.6 * ry; n = math.hypot(dx, dy); dx, dy = dx / n, dy / n
        s += _ar(px - 6 * dx, py - 6 * dy, px + 4 * dx, py + 4 * dy, SPOT, 1.5, 8)
    s += _t(cx + 90, 150, '*B*', 'start', 14, SPOT)
    s += '</svg>'
    # 솔레노이드
    t = _svg(300, 230, 0.75)
    x0, x1, cy, r = 70, 230, 115, 34
    # 바깥 자기력선
    for k, h in ((1, 118), (1, 150)):
        t += f'<path d="M{x1},{cy} C{x1+70},{cy-h} {x0-70},{cy-h} {x0},{cy}" fill="none" stroke="{SPOT}" stroke-width="1.1" stroke-dasharray="4,3"/>'
        t += f'<path d="M{x1},{cy} C{x1+70},{cy+h} {x0-70},{cy+h} {x0},{cy}" fill="none" stroke="{SPOT}" stroke-width="1.1" stroke-dasharray="4,3"/>'
    for k in range(9):
        x = x0 + 8 + k * 18
        t += f'<path d="M{x},{cy-r} C{x+8},{cy-r} {x+8},{cy+r} {x},{cy+r}" fill="none" stroke="{INK}" stroke-width="1.8"/>'
        t += f'<path d="M{x},{cy+r} C{x-6},{cy+r} {x+12},{cy-r} {x+18},{cy-r}" fill="none" stroke="#999" stroke-width="1"/>'
    for dy in (-14, 0, 14):
        t += _ar(x0 - 10, cy + dy, x1 + 14, cy + dy, SPOT, 1.4)
    t += _t(x1 + 30, cy + 5, 'N', 'start', 16, SPOT) + _t(x0 - 26, cy + 5, 'S', 'end', 16, SPOT)
    for k, h in ((1, 118), (1, 150)):
        ytop = cy - 0.75 * h
        t += _ar(156, ytop, 144, ytop, SPOT, 1.1, 7)
    t += '</svg>'
    return row(sub(s, '(a) 직선 도선'), sub(t, '(b) 코일'))

@fig
def faraday():
    s = _svg(380, 190, 0.78)
    # 자석
    s += f'<rect x="20" y="60" width="50" height="34" fill="#fff" stroke="{INK}" stroke-width="1.4"/><rect x="70" y="60" width="50" height="34" fill="{SPOT}" fill-opacity=".85" stroke="{INK}" stroke-width="1.4"/>'
    s += _t(45, 83, 'S', 'middle', 15) + _t(95, 83, 'N', 'middle', 15, '#fff')
    s += _ar(70, 112, 122, 112, SPOT, 2) + _t(96, 130, '이동', 'middle', 11, SPOT)
    # 코일
    x0, cy, r = 160, 77, 30
    for k in range(7):
        x = x0 + k * 20
        s += f'<path d="M{x},{cy-r} C{x+9},{cy-r} {x+9},{cy+r} {x},{cy+r}" fill="none" stroke="{INK}" stroke-width="1.8"/>'
        s += f'<path d="M{x},{cy+r} C{x-6},{cy+r} {x+14},{cy-r} {x+20},{cy-r}" fill="none" stroke="#999" stroke-width="1"/>'
    xe = x0 + 140
    s += f'<path d="M{x0},{cy+r} L{x0},160 L{(x0+xe)/2-18},160 M{(x0+xe)/2+18},160 L{xe},160 L{xe},{cy-r}" fill="none" stroke="{INK}" stroke-width="1.4"/>'
    gx = (x0 + xe) / 2
    s += f'<circle cx="{gx}" cy="160" r="18" fill="#fff" stroke="{INK}" stroke-width="1.4"/><path d="M{gx},168 L{gx+8},150" stroke="{SPOT}" stroke-width="1.6"/>'
    s += _t(gx, 190, '전류계', 'middle', 11)
    s += _ar(x0, 118, x0, 145, SPOT, 1.8, 7) + _t(x0 + 8, 136, '유도 전류', 'start', 10.5, SPOT)
    s += _t(x0 + 70, 32, '코일 (감은 수 *N*)', 'middle', 11.5)
    return s + '</svg>'

@fig
def transformer():
    s = _svg(360, 180, 0.8)
    s += f'<path d="M110,30 H250 V150 H110 Z M135,55 H225 V125 H135 Z" fill="#d9d9d9" fill-rule="evenodd" stroke="{INK}" stroke-width="1.2"/>'
    s += f'<rect x="122" y="66" width="116" height="48" rx="10" fill="none" stroke="{SPOT}" stroke-width="1.3" stroke-dasharray="5,3"/>'
    s += _ar(200, 66, 214, 66, SPOT, 1.3, 7) + _t(180, 98, 'Φ', 'middle', 15, SPOT)
    for side, xL in (('L', 110), ('R', 225)):
        for k in range(5):
            y = 62 + k * 13
            s += f'<path d="M{xL-8},{y} L{xL+33},{y+6}" stroke="{INK}" stroke-width="2"/>'
    s += f'<path d="M102,62 H40 M102,114 H40" stroke="{INK}" stroke-width="1.4"/><circle cx="40" cy="62" r="3" fill="#fff" stroke="{INK}"/><circle cx="40" cy="114" r="3" fill="#fff" stroke="{INK}"/>'
    s += f'<path d="M258,62 H320 M258,120 H320" stroke="{INK}" stroke-width="1.4"/><circle cx="320" cy="62" r="3" fill="#fff" stroke="{INK}"/><circle cx="320" cy="120" r="3" fill="#fff" stroke="{INK}"/>'
    s += _t(30, 93, '*v*_{1}', 'end', 13) + _t(330, 96, '*v*_{2}', 'start', 13)
    s += _t(85, 145, '1차 *N*_{1}', 'middle', 12) + _t(285, 145, '2차 *N*_{2}', 'middle', 12)
    s += _t(180, 172, '철심', 'middle', 11, '#555')
    return s + '</svg>'

@fig
def em_wave():
    s = _svg(420, 210, 0.8)
    x0, x1, cy = 40, 360, 100
    L = 150
    kx, ky = -0.55, 0.45
    for t in range(0, 301, 12):
        b = 42 * math.sin(2 * math.pi * t / L)
        s += f'<path d="M{x0+t},{cy} L{x0+t+kx*b:.1f},{cy+ky*b:.1f}" stroke="#999" stroke-width="0.6"/>'
        e = 55 * math.sin(2 * math.pi * t / L)
        s += f'<path d="M{x0+t},{cy} L{x0+t},{cy-e:.1f}" stroke="{SPOT}" stroke-width="0.6" opacity=".6"/>'
    pb = ' L'.join(f'{x0 + t + kx*42*math.sin(2*math.pi*t/L):.1f},{cy + ky*42*math.sin(2*math.pi*t/L):.1f}' for t in range(0, 301, 3))
    s += f'<path d="M{pb}" fill="none" stroke="{INK}" stroke-width="1.5"/>'
    pe = ' L'.join(f'{x0 + t:.1f},{cy - 55 * math.sin(2 * math.pi * t / L):.1f}' for t in range(0, 301, 3))
    s += f'<path d="M{pe}" fill="none" stroke="{SPOT}" stroke-width="2"/>'
    s += _ar(x0, cy, x1 + 40, cy, INK, 1.2) + _t(x1 + 50, cy - 24, '진행 방향 (속력 *c*)', 'end', 11)
    s += _t(x0 + 20, 40, '전기장 *E*', 'end', 12, SPOT) + _t(x0 + 10, cy + 40, '자기장 *B*', 'end', 12)
    s += f'<path d="M{x0+37.5},18 L{x0+187.5},18 M{x0+37.5},13 L{x0+37.5},23 M{x0+187.5},13 L{x0+187.5},23" stroke="#777"/>' + _t(x0 + 112, 12, '파장 λ', 'middle', 12)
    return s + '</svg>'

# ------------------------------------------------------------------ 10장 (디지털 논리)
def _gate(kind, x, y, h=36, w=44):
    """x = 몸통 왼쪽, y = 가운데. 반환: (svg, [입력 접점들], 출력 접점)"""
    s = ''
    base = kind.replace('N', '', 1) if kind in ('NAND', 'NOR') else kind
    bub = kind in ('NOT', 'NAND', 'NOR')
    st = f'fill="#fff" stroke="{INK}" stroke-width="1.6"'
    if base == 'NOT':
        s += f'<path d="M{x},{y-h/2} L{x+w*0.75},{y} L{x},{y+h/2} Z" {st}/>'
        out = x + w * 0.75; ins = [(x, y)]
    elif base == 'AND':
        L = w - h / 2
        s += f'<path d="M{x},{y-h/2} H{x+L} A{h/2},{h/2} 0 0 1 {x+L},{y+h/2} H{x} Z" {st}/>'
        out = x + w; ins = [(x, y - h / 4), (x, y + h / 4)]
    else:  # OR, XOR
        s += f'<path d="M{x},{y-h/2} Q{x+0.6*w},{y-h/2} {x+w},{y} Q{x+0.6*w},{y+h/2} {x},{y+h/2} Q{x+12},{y} {x},{y-h/2} Z" {st}/>'
        if base == 'XOR':
            s += f'<path d="M{x-7},{y-h/2} Q{x+5},{y} {x-7},{y+h/2}" fill="none" stroke="{INK}" stroke-width="1.6"/>'
        out = x + w; ins = [(x + 4.5, y - h / 4), (x + 4.5, y + h / 4)]
        if base == 'XOR':
            ins = [(x - 2.5, y - h / 4), (x - 2.5, y + h / 4)]
    if bub:
        s += f'<circle cx="{out+4.5}" cy="{y}" r="4.2" fill="#fff" stroke="{INK}" stroke-width="1.5"/>'
        out += 9
    return s, ins, (out, y)

def _ln(*pts, color=INK, w=1.4):
    return f'<path d="M' + ' L'.join(f'{x:.1f},{y:.1f}' for x, y in pts) + f'" fill="none" stroke="{color}" stroke-width="{w}"/>'

def _jd(x, y):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="2.8" fill="{INK}"/>'

@fig
def gates():
    s = _svg(480, 230, 0.8)
    for k, kind in enumerate(['NOT', 'AND', 'OR', 'NAND', 'NOR', 'XOR']):
        cx = 30 + (k % 3) * 160; cy = 55 + (k // 3) * 110
        g, ins, out = _gate(kind, cx + 30, cy)
        s += g
        labs = ['*A*'] if kind == 'NOT' else ['*A*', '*B*']
        for (ix, iy), lb in zip(ins, labs):
            s += _ln((cx + 4, iy), (ix, iy)) + _t(cx, iy + 4, lb, 'end', 12)
        s += _ln(out, (out[0] + 18, out[1])) + _t(out[0] + 22, out[1] + 4, '*Y*', 'start', 12)
        s += _t(cx + 52, cy + 44, kind, 'middle', 12.5, SPOT)
    return s + '</svg>'

@fig
def ana_dig():
    p = Plot((0, 6), (-1.3, 1.5), W=250, H=140, xlabel='*t*', ylabel='*v*')
    p.axes(); p.curve(lambda t: 0.8 * math.sin(1.3 * t) + 0.35 * math.sin(3.1 * t + 0.5), width=1.8)
    def dig(t):
        bits = [1, 0, 1, 1, 0, 1]
        return 3.3 if bits[min(int(t), 5)] else 0
    q = Plot((0, 6), (-0.4, 4.4), W=250, H=140, xlabel='*t*', ylabel='*v*')
    q.axes()
    pts = []
    bits = [1, 0, 1, 1, 0, 1]
    for k, b in enumerate(bits):
        v = 3.3 if b else 0
        pts += [(k, v), (k + 1, v)]
    d = 'M' + ' L'.join(f'{q.X(x):.1f},{q.Y(y):.1f}' for x, y in pts)
    q.parts.append(f'<path d="{d}" fill="none" stroke="{SPOT}" stroke-width="2"/>')
    q.line((0, 2), (6, 2)); q.line((0, 0.8), (6, 0.8))
    q.ytick(3.3, '3.3'); q.ytick(2, '2'); q.ytick(0.8, '0.8')
    for k, b in enumerate(bits):
        q.text((k + 0.5, 3.75), str(b), size=12, color=SPOT)
    return row(sub(p.svg(0.8), '(a)'), sub(q.svg(0.8), '(b)'))

@fig
def switch_logic():
    a = Circ(4, 2)
    a.bat((0, 2), (0, 0), '', side='l'); a.switch((0, 0), (2, 0), '*A*', side='u'); a.switch((2, 0), (4, 0), '*B*', side='u')
    a.lamp((4, 0), (4, 2)); a.wire((4, 2), (0, 2))
    b = Circ(4, 3)
    b.bat((0, 3), (0, 1), '', side='l'); b.wire((0, 1), (1, 1)); b.switch((1, 1), (3, 1), '*A*', side='d')
    b.wire((1, 1), (1, 0)); b.switch((1, 0), (3, 0), '*B*', side='u'); b.wire((3, 0), (3, 1)); b.wire((3, 1), (4, 1))
    b.dot((1, 1)); b.dot((3, 1))
    b.lamp((4, 1), (4, 3)); b.wire((4, 3), (0, 3))
    return row(sub(a.svg(0.72), '(a) AND'), sub(b.svg(0.72), '(b) OR'))

@fig
def nand_switch():
    c = Circ(3, 4)
    c.term((1, 0), '5 V', side='r')
    c.R((1, 0), (1, 1.4), '*R*', side='l')
    c.wire((1, 1.4), (2.6, 1.4)); c.dot((1, 1.4)); c.term((2.6, 1.4), '출력 *Y*', side='r')
    c.switch((1, 1.4), (1, 2.7), '*A*', side='l'); c.switch((1, 2.7), (1, 4), '*B*', side='l')
    c.gnd((1, 4))
    return c.svg(0.75)

@fig
def half_adder():
    s = _svg(330, 150, 0.8)
    g1, i1, o1 = _gate('XOR', 170, 40)
    g2, i2, o2 = _gate('AND', 170, 110)
    s += g1 + g2
    ya, yb = i1[0][1], i1[1][1]
    s += _ln((40, ya), i1[0]) + _ln((40, yb), i1[1])
    s += _ln((90, ya), (90, i2[0][1]), i2[0]) + _ln((120, yb), (120, i2[1][1]), i2[1])
    s += _jd(90, ya) + _jd(120, yb)
    s += _t(34, ya + 4, '*A*', 'end', 13) + _t(34, yb + 4, '*B*', 'end', 13)
    s += _ln(o1, (o1[0] + 40, o1[1])) + _t(o1[0] + 46, o1[1] + 5, '합 *S*', 'start', 13)
    s += _ln(o2, (o2[0] + 40, o2[1])) + _t(o2[0] + 46, o2[1] + 5, '올림 *C*', 'start', 13)
    s += _t(192, 74, 'XOR', 'middle', 10.5, SPOT) + _t(192, 144, 'AND', 'middle', 10.5, SPOT)
    return s + '</svg>'

@fig
def sr_latch():
    s = _svg(340, 190, 0.8)
    g1, i1, o1 = _gate('NOR', 150, 50)
    g2, i2, o2 = _gate('NOR', 150, 140)
    s += g1 + g2
    # 외부 입력
    s += _ln((50, i1[0][1]), i1[0]) + _t(44, i1[0][1] + 4, '*R*', 'end', 13)
    s += _ln((50, i2[1][1]), i2[1]) + _t(44, i2[1][1] + 4, '*S*', 'end', 13)
    # 출력
    s += _ln(o1, (o1[0] + 70, o1[1])) + _t(o1[0] + 76, o1[1] + 5, '*Q*', 'start', 14)
    s += _ln(o2, (o2[0] + 70, o2[1])) + _t(o2[0] + 76, o2[1] + 5, '*Q*', 'start', 14) + f'<path d="M{o2[0]+76},{o2[1]-9} h9" stroke="{INK}"/>'
    # 되먹임 (엇갈림)
    xq, xn = o1[0] + 30, o2[0] + 30
    s += _jd(xq, o1[1]) + _jd(xn, o2[1])
    s += _ln((xq, o1[1]), (xq, 78), (110, 112), (110, i2[0][1]), i2[0], color=SPOT)
    s += _ln((xn, o2[1]), (xn, 112), (125, 78), (125, i1[1][1]), i1[1], color=SPOT)
    return s + '</svg>'

# ------------------------------------------------------------------ 부록 A.5~A.6
@fig
def normal_dist():
    f = lambda x: math.exp(-x * x / 2)
    p = Plot((-3.6, 3.6), (0, 1.25), W=330, H=170, xlabel='', ylabel='', origin_label=False)
    def band(a, b, op):
        pts = [(a, 0)] + [(a + (b - a) * k / 80, f(a + (b - a) * k / 80)) for k in range(81)] + [(b, 0)]
        d = 'M' + ' L'.join(f'{p.X(x):.1f},{p.Y(y):.1f}' for x, y in pts) + ' Z'
        p.parts.append(f'<path d="{d}" fill="{SPOT}" fill-opacity="{op}" stroke="none"/>')
    band(-2, 2, 0.12); band(-1, 1, 0.22)
    p.parts.append(f'<path d="M{p.X(-3.6)},{p.Y(0)} L{p.X(3.6)},{p.Y(0)}" stroke="{INK}"/>')
    p.curve(f, x_from=-3.5, x_to=3.5, width=1.8)
    for k, lab in ((-2, 'μ−2σ'), (-1, 'μ−σ'), (0, 'μ'), (1, 'μ+σ'), (2, 'μ+2σ')):
        p.parts.append(f'<path d="M{p.X(k)},{p.Y(0)-3} L{p.X(k)},{p.Y(0)+3}" stroke="{INK}"/>')
        p.text((k, 0), lab, dy=16, size=11)
    p.text((0, 0.42), '68%', size=12, color=SPOT)
    p.parts.append(_ar(p.X(-2), p.Y(1.12), p.X(2), p.Y(1.12), '#555', 1, 6) + _ar(p.X(2), p.Y(1.12), p.X(-2), p.Y(1.12), '#555', 1, 6))
    p.text((0, 1.12), '약 95%', dy=-5, size=11, color='#555')
    return p.svg(0.85)

@fig
def vec_prod():
    s = _svg(220, 150, 0.8)
    ox, oy = 30, 120
    ax, ay = 190, 120
    th = math.radians(40); L = 120
    bx, by = ox + L * math.cos(th), oy - L * math.sin(th)
    s += _ar(ox, oy, ax, ay, INK, 2) + _ar(ox, oy, bx, by, SPOT, 2)
    s += _ln((bx, by), (bx, oy), color='#888', w=1).replace('stroke="#888"', 'stroke="#888" stroke-dasharray="4,3"')
    s += f'<path d="M{ox},{oy+8} L{bx},{oy+8}" stroke="{SPOT}" stroke-width="3" opacity=".5"/>'
    s += _t(ax, ay + 18, '**A**', 'end', 13) + _t(bx + 6, by, '**B**', 'start', 13, SPOT)
    s += f'<path d="M{ox+28},{oy} A28,28 0 0 0 {ox+28*math.cos(th):.1f},{oy-28*math.sin(th):.1f}" fill="none" stroke="{INK}"/>' + _t(ox + 34, oy - 8, 'θ', 'start', 12)
    s += _t((ox + bx) / 2, oy + 24, '|**B**|cos θ', 'middle', 11, SPOT)
    s += '</svg>'
    t = _svg(200, 150, 0.8)
    ox, oy = 60, 110
    t += _ar(ox, oy, ox + 120, oy, INK, 2) + _ar(ox, oy, ox + 55, oy - 35, SPOT, 2)
    t += f'<path d="M{ox},{oy} L{ox+55},{oy-35} L{ox+175},{oy-35} L{ox+120},{oy} Z" fill="{SPOT}" fill-opacity=".08" stroke="none"/>'
    t += _ar(ox, oy, ox, oy - 95, INK, 2.2)
    t += _t(ox + 120, oy + 18, '**A**', 'middle', 13) + _t(ox + 62, oy - 40, '**B**', 'start', 13, SPOT) + _t(ox + 6, oy - 88, '**A** × **B**', 'start', 13)
    t += '</svg>'
    return row(sub(s, '(a) 내적'), sub(t, '(b) 외적'))

# ------------------------------------------------------------------ 부록 B
def _mono(x, y, s, a='middle', size=13, color=INK, w=400):
    return f'<text x="{x}" y="{y}" text-anchor="{a}" font-family="JetBrains Mono, DejaVu Sans Mono, monospace" font-size="{size}" font-weight="{w}" fill="{color}">{s}</text>'

@fig
def pointer_mem():
    s = _svg(380, 150, 0.85)
    def cell(x, val, addr, name, sub_=''):
        r = f'<rect x="{x}" y="50" width="90" height="40" fill="#fff" stroke="{INK}" stroke-width="1.5"/>'
        r += _mono(x + 45, 76, val, size=15, w=600)
        r += _t(x + 45, 40, f'주소 {addr}', 'middle', 11, '#555')
        r += _mono(x + 45, 110, name, size=14, w=600)
        if sub_:
            r += _mono(x + 45, 128, sub_, size=10.5, color='#555')
        return r
    # 메모리 칸 줄(옅게)
    s += f'<rect x="20" y="50" width="340" height="40" fill="{SPOT}" fill-opacity=".05" stroke="#bbb" stroke-dasharray="3,3"/>'
    s += cell(40, '10', 1000, 'a', '(= *p)')
    s += cell(250, '1000', 2000, 'p', '(int *p)')
    s += _ar(250, 70, 134, 70, SPOT, 2, 8)
    s += _t(192, 63, '가리킨다', 'middle', 11, SPOT)
    s += _mono(192, 86, 'p = &amp;a', size=11, color=SPOT)
    return s + '</svg>'
