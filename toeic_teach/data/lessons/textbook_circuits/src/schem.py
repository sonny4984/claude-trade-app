# 교재용 회로도·그래프 SVG 라이브러리 (검정 선 + 별색 1개, 교과서 표기)
import math, re

INK = '#1a1a1a'
SPOT = '#1f4e9c'
U = 46  # 격자 1칸 = 46px

def rich(s):
    """*v* 이탤릭, _{..}/_x 아래첨자, ^{..} 위첨자 → SVG tspan"""
    out, i = [], 0
    italic = False
    shift = 0
    while i < len(s):
        c = s[i]
        if c == '*':
            italic = not italic; i += 1; continue
        if c in '_^' and i + 1 < len(s):
            if s[i+1] == '{':
                j = s.index('}', i)
                txt = s[i+2:j]; i = j + 1
            else:
                txt = s[i+1]; i += 2
            dy = 4 if c == '_' else -6
            st = 'italic' if (italic or re.fullmatch(r'[a-zA-Z]', txt) and False) else 'normal'
            out.append(f'<tspan dy="{dy}" font-size="0.72em" font-style="{st}">{esc(txt)}</tspan><tspan dy="{-dy}"> </tspan>'.replace('> </tspan>', '>&#8203;</tspan>'))
            continue
        j = i
        while j < len(s) and s[j] not in '*_^':
            j += 1
        seg = s[i:j]
        out.append(f'<tspan font-style="{"italic" if italic else "normal"}">{esc(seg)}</tspan>')
        i = j
    return ''.join(out)

def esc(t):
    return t.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')


class Circ:
    def __init__(self, w, h, unit=U, scale=0.80):
        self.w, self.h, self.u, self.scale = w, h, unit, scale
        self.parts = []
        self.pad = 34

    def P(self, p):
        return (self.pad + p[0] * self.u, self.pad + p[1] * self.u)

    # ---------- 기본 ----------
    def wire(self, *pts, color=INK, dash=False):
        pp = [self.P(p) for p in pts]
        d = 'M' + ' L'.join(f'{x:.1f},{y:.1f}' for x, y in pp)
        da = ' stroke-dasharray="5,4"' if dash else ''
        self.parts.append(f'<path d="{d}" fill="none" stroke="{color}" stroke-width="1.5"{da} stroke-linejoin="round"/>')

    def dot(self, p):
        x, y = self.P(p)
        self.parts.append(f'<circle cx="{x}" cy="{y}" r="3" fill="{INK}"/>')

    def term(self, p, label=None, side='r'):
        x, y = self.P(p)
        self.parts.append(f'<circle cx="{x}" cy="{y}" r="3.6" fill="#fff" stroke="{INK}" stroke-width="1.4"/>')
        if label:
            dx, dy, a = {'r': (9, 5, 'start'), 'l': (-9, 5, 'end'), 'u': (0, -9, 'middle'), 'd': (0, 18, 'middle')}[side]
            self.parts.append(self._t(x + dx, y + dy, label, a, size=14))

    def gnd(self, p):
        x, y = self.P(p)
        s = f'<path d="M{x},{y} L{x},{y+8} M{x-11},{y+8} L{x+11},{y+8} M{x-7},{y+12} L{x+7},{y+12} M{x-3},{y+16} L{x+3},{y+16}" stroke="{INK}" stroke-width="1.4" fill="none"/>'
        self.parts.append(s)

    def _t(self, x, y, s, anchor='middle', size=13.5, color=INK, weight='normal'):
        return (f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" font-size="{size}" fill="{color}" '
                f'font-weight="{weight}" font-family="KaTeX_Main, Noto Serif KR, serif">{rich(s)}</text>')

    def text(self, p, s, anchor='middle', size=13.5, color=INK, dx=0, dy=0, weight='normal'):
        x, y = self.P(p)
        self.parts.append(self._t(x + dx, y + dy, s, anchor, size, color, weight))

    def box(self, p1, p2, label=None, color=SPOT, lpos='tl'):
        x1, y1 = self.P(p1); x2, y2 = self.P(p2)
        self.parts.append(f'<rect x="{x1}" y="{y1}" width="{x2-x1}" height="{y2-y1}" fill="none" stroke="{color}" stroke-width="1.3" stroke-dasharray="6,4" rx="3"/>')
        if label:
            if lpos == 'tl':
                self.parts.append(self._t(x1 + 6, y1 - 6, label, 'start', 12.5, color))
            elif lpos == 'bl':
                self.parts.append(self._t(x1 + 6, y2 + 16, label, 'start', 12.5, color))
            elif lpos == 'tr':
                self.parts.append(self._t(x2 - 6, y1 - 6, label, 'end', 12.5, color))

    def cross(self, p, color=SPOT):
        x, y = self.P(p)
        self.parts.append(f'<path d="M{x-7},{y-7} L{x+7},{y+7} M{x-7},{y+7} L{x+7},{y-7}" stroke="{color}" stroke-width="2"/>')

    # ---------- 소자 공통 ----------
    def _elem(self, a, b, body_len, draw_body, label, side, lab_off=22, vlab=None):
        (x1, y1), (x2, y2) = self.P(a), self.P(b)
        L = math.hypot(x2 - x1, y2 - y1)
        ux, uy = (x2 - x1) / L, (y2 - y1) / L
        mx, my = (x1 + x2) / 2, (y1 + y2) / 2
        h = body_len / 2
        s1 = (mx - ux * h, my - uy * h); s2 = (mx + ux * h, my + uy * h)
        self.parts.append(f'<path d="M{x1:.1f},{y1:.1f} L{s1[0]:.1f},{s1[1]:.1f} M{s2[0]:.1f},{s2[1]:.1f} L{x2:.1f},{y2:.1f}" stroke="{INK}" stroke-width="1.5" fill="none"/>')
        self.parts.append(draw_body(mx, my, ux, uy))
        vertical = abs(uy) > 0.5
        if side is None:
            side = 'r' if vertical else 'u'
        nx, ny = {'r': (1, 0), 'l': (-1, 0), 'u': (0, -1), 'd': (0, 1)}[side]
        if label:
            lines = label if isinstance(label, list) else [label]
            if vertical:
                anchor = 'start' if nx > 0 else 'end'
                tx = mx + nx * lab_off
                y0 = my + 5 - (len(lines) - 1) * 8
                for k, ln in enumerate(lines):
                    self.parts.append(self._t(tx, y0 + k * 16, ln, anchor))
            else:
                ty = my + (-lab_off + 4 if ny < 0 else lab_off + 9)
                if ny < 0:
                    ty -= (len(lines) - 1) * 16
                for k, ln in enumerate(lines):
                    self.parts.append(self._t(mx, ty + k * 16, ln, 'middle'))
        if vlab:  # (라벨, '+쪽이 a 또는 b') → 소자 반대편에 + − 표시
            lab, plus_at = vlab
            o = -1  # 반대쪽
            px, py = (nx * o, ny * o)
            off = 15
            pa = s1 if plus_at == 'a' else s2
            pb = s2 if plus_at == 'a' else s1
            # + − 기호를 몸체 끝 바깥쪽에 조금 더 붙여서
            self.parts.append(self._t(pa[0] + px * off - ux * 0 , pa[1] + py * off + 5 , '+', 'middle', 15, SPOT))
            self.parts.append(self._t(pb[0] + px * off, pb[1] + py * off + 5, '−', 'middle', 15, SPOT))
            if vertical:
                self.parts.append(self._t(mx + px * (off + 6), my + 5, lab, 'end' if px < 0 else 'start', 13.5, SPOT))
            else:
                self.parts.append(self._t(mx, my + py * (off + 6) + (4 if py > 0 else 0) + (8 if py > 0 else 0), lab, 'middle', 13.5, SPOT))

    def R(self, a, b, label=None, side=None, v=None):
        def body(mx, my, ux, uy):
            n, Lb, amp = 6, 34, 6.5
            px, py = -uy, ux
            pts = [(mx - ux * Lb / 2, my - uy * Lb / 2)]
            for k in range(n):
                t = -Lb / 2 + Lb * (k + 0.5) / n
                sgn = 1 if k % 2 == 0 else -1
                pts.append((mx + ux * t + px * amp * sgn, my + uy * t + py * amp * sgn))
            pts.append((mx + ux * Lb / 2, my + uy * Lb / 2))
            d = 'M' + ' L'.join(f'{x:.1f},{y:.1f}' for x, y in pts)
            return f'<path d="{d}" stroke="{INK}" stroke-width="1.5" fill="none" stroke-linejoin="miter"/>'
        self._elem(a, b, 34, body, label, side, v and 18 or 20, v)

    def V(self, a, b, label=None, side=None):
        """전압원: b 쪽이 +"""
        r = 15
        def body(mx, my, ux, uy):
            px, py = -uy, ux
            pplus = (mx + ux * 6.5, my + uy * 6.5); pminus = (mx - ux * 6.5, my - uy * 6.5)
            s = f'<circle cx="{mx:.1f}" cy="{my:.1f}" r="{r}" fill="#fff" stroke="{INK}" stroke-width="1.5"/>'
            s += f'<path d="M{pplus[0]-4},{pplus[1]} L{pplus[0]+4},{pplus[1]} M{pplus[0]},{pplus[1]-4} L{pplus[0]},{pplus[1]+4}" stroke="{INK}" stroke-width="1.3"/>'
            s += f'<path d="M{pminus[0]-4},{pminus[1]} L{pminus[0]+4},{pminus[1]}" stroke="{INK}" stroke-width="1.3"/>'
            return s
        self._elem(a, b, 2 * r, body, label, side, 24)

    def I(self, a, b, label=None, side=None):
        """전류원: 화살표 a→b"""
        r = 15
        def body(mx, my, ux, uy):
            s = f'<circle cx="{mx:.1f}" cy="{my:.1f}" r="{r}" fill="#fff" stroke="{INK}" stroke-width="1.5"/>'
            t0 = (mx - ux * 8, my - uy * 8); t1 = (mx + ux * 8, my + uy * 8)
            px, py = -uy, ux
            s += f'<path d="M{t0[0]:.1f},{t0[1]:.1f} L{t1[0]:.1f},{t1[1]:.1f}" stroke="{INK}" stroke-width="1.4"/>'
            s += f'<path d="M{t1[0]+ux*2:.1f},{t1[1]+uy*2:.1f} L{t1[0]-ux*5+px*4:.1f},{t1[1]-uy*5+py*4:.1f} L{t1[0]-ux*5-px*4:.1f},{t1[1]-uy*5-py*4:.1f} Z" fill="{INK}"/>'
            return s
        self._elem(a, b, 2 * r, body, label, side, 24)

    def C(self, a, b, label=None, side=None, v=None):
        def body(mx, my, ux, uy):
            px, py = -uy, ux
            g, w = 4, 12
            s = ''
            for sg in (-1, 1):
                cx, cy = mx + ux * g * sg, my + uy * g * sg
                s += f'<path d="M{cx-px*w:.1f},{cy-py*w:.1f} L{cx+px*w:.1f},{cy+py*w:.1f}" stroke="{INK}" stroke-width="2"/>'
            return s
        self._elem(a, b, 8, body, label, side, 22, v)

    def L(self, a, b, label=None, side=None, v=None):
        def body(mx, my, ux, uy):
            n, Lb = 4, 36
            px, py = -uy, ux
            r = Lb / n / 2
            x0, y0 = mx - ux * Lb / 2, my - uy * Lb / 2
            d = f'M{x0:.1f},{y0:.1f}'
            for k in range(n):
                xe, ye = x0 + ux * 2 * r * (k + 1), y0 + uy * 2 * r * (k + 1)
                sweep = 1
                d += f' A{r:.1f},{r:.1f} 0 0 {sweep} {xe:.1f},{ye:.1f}'
            return f'<path d="{d}" stroke="{INK}" stroke-width="1.5" fill="none"/>'
        self._elem(a, b, 36, body, label, side, 20, v)

    def D(self, a, b, label=None, side=None):
        """다이오드: a(애노드)→b(캐소드)"""
        def body(mx, my, ux, uy):
            px, py = -uy, ux
            h = 9
            tip = (mx + ux * h, my + uy * h); base = (mx - ux * h, my - uy * h)
            s = f'<path d="M{base[0]+px*h:.1f},{base[1]+py*h:.1f} L{base[0]-px*h:.1f},{base[1]-py*h:.1f} L{tip[0]:.1f},{tip[1]:.1f} Z" fill="{INK}"/>'
            s += f'<path d="M{tip[0]+px*h:.1f},{tip[1]+py*h:.1f} L{tip[0]-px*h:.1f},{tip[1]-py*h:.1f}" stroke="{INK}" stroke-width="2"/>'
            s += f'<path d="M{base[0]:.1f},{base[1]:.1f} L{base[0]-ux*0.1:.1f},{base[1]-uy*0.1:.1f}" stroke="{INK}"/>'
            return s
        self._elem(a, b, 18, body, label, side, 20)

    def lamp(self, a, b, label=None, side=None):
        r = 13
        def body(mx, my, ux, uy):
            s = f'<circle cx="{mx:.1f}" cy="{my:.1f}" r="{r}" fill="#fff" stroke="{INK}" stroke-width="1.5"/>'
            d = r * 0.7
            s += f'<path d="M{mx-d:.1f},{my-d:.1f} L{mx+d:.1f},{my+d:.1f} M{mx-d:.1f},{my+d:.1f} L{mx+d:.1f},{my-d:.1f}" stroke="{INK}" stroke-width="1.3"/>'
            return s
        self._elem(a, b, 2 * r, body, label, side, 22)

    def switch(self, a, b, label=None, closed=False, side=None):
        def body(mx, my, ux, uy):
            px, py = -uy, ux
            s0 = (mx - ux * 14, my - uy * 14); s1 = (mx + ux * 14, my + uy * 14)
            s = f'<circle cx="{s0[0]:.1f}" cy="{s0[1]:.1f}" r="2.6" fill="{INK}"/><circle cx="{s1[0]:.1f}" cy="{s1[1]:.1f}" r="2.6" fill="{INK}"/>'
            if closed:
                e = s1
            else:
                e = (s1[0] - px * 13 - ux * 2, s1[1] - py * 13 - uy * 2)
                if abs(uy) < 0.5:
                    e = (s1[0] - 2, s1[1] - 14)
            s += f'<path d="M{s0[0]:.1f},{s0[1]:.1f} L{e[0]:.1f},{e[1]:.1f}" stroke="{INK}" stroke-width="1.6"/>'
            return s
        self._elem(a, b, 28, body, label, side, 22)

    # ---------- 전류 화살표 ----------
    def arrow(self, a, b, label=None, side=None, color=SPOT, at=0.5):
        """전선 a→b 위의 전류 화살표(삼각형) + 라벨"""
        (x1, y1), (x2, y2) = self.P(a), self.P(b)
        L = math.hypot(x2 - x1, y2 - y1); ux, uy = (x2 - x1) / L, (y2 - y1) / L
        px, py = -uy, ux
        cx, cy = x1 + (x2 - x1) * at, y1 + (y2 - y1) * at
        tip = (cx + ux * 6, cy + uy * 6)
        s = f'<path d="M{tip[0]:.1f},{tip[1]:.1f} L{cx-ux*6+px*5:.1f},{cy-uy*6+py*5:.1f} L{cx-ux*6-px*5:.1f},{cy-uy*6-py*5:.1f} Z" fill="{color}"/>'
        self.parts.append(s)
        if label:
            vertical = abs(uy) > 0.5
            if side is None:
                side = 'r' if vertical else 'u'
            if side == 'u':
                self.parts.append(self._t(cx, cy - 10, label, 'middle', 13.5, color))
            elif side == 'd':
                self.parts.append(self._t(cx, cy + 22, label, 'middle', 13.5, color))
            elif side == 'r':
                self.parts.append(self._t(cx + 11, cy + 5, label, 'start', 13.5, color))
            else:
                self.parts.append(self._t(cx - 11, cy + 5, label, 'end', 13.5, color))

    def pm(self, plus, minus, label, side='r', color=SPOT, off=0):
        """두 점 사이 전압 표시: + 기호, − 기호, 가운데 라벨 (단자 전압 등)"""
        (x1, y1), (x2, y2) = self.P(plus), self.P(minus)
        if side in 'rl':
            dx = (16 + off) * (1 if side == 'r' else -1)
            a = 'start' if side == 'r' else 'end'
            self.parts.append(self._t(x1 + dx, y1 + 14, '+', 'middle', 15, color))
            self.parts.append(self._t(x2 + dx, y2 - 6, '−', 'middle', 15, color))
            self.parts.append(self._t(x1 + dx - (6 if side == 'l' else -6) * 0 + (-6 if side == 'l' else -6) * 0, (y1 + y2) / 2 + 5, label, 'middle', 13.5, color))
        else:
            dy = (16 + off) * (-1 if side == 'u' else 1)
            self.parts.append(self._t(x1 + 12, y1 + dy + 5, '+', 'middle', 15, color))
            self.parts.append(self._t(x2 - 12, y2 + dy + 5, '−', 'middle', 15, color))
            self.parts.append(self._t((x1 + x2) / 2, y1 + dy + 5, label, 'middle', 13.5, color))

    def loop(self, center, r=0.55, label=None, cw=True, color=SPOT):
        """망 전류·KVL 방향 원형 화살표"""
        cx, cy = self.P(center)
        R = r * self.u
        a0, a1 = math.radians(-60), math.radians(220)
        if not cw:
            a0, a1 = a1, a0
        x0, y0 = cx + R * math.cos(a0), cy + R * math.sin(a0)
        xe, ye = cx + R * math.cos(a1), cy + R * math.sin(a1)
        large = 1
        sweep = 1 if cw else 0
        s = f'<path d="M{x0:.1f},{y0:.1f} A{R:.1f},{R:.1f} 0 {large} {sweep} {xe:.1f},{ye:.1f}" fill="none" stroke="{color}" stroke-width="1.3"/>'
        # 화살촉 (끝점 접선 방향)
        ang = a1 + (math.pi / 2 if cw else -math.pi / 2)
        tx, ty = math.cos(ang), math.sin(ang)
        px, py = -ty, tx
        s += f'<path d="M{xe+tx*6:.1f},{ye+ty*6:.1f} L{xe-tx*3+px*4.5:.1f},{ye-ty*3+py*4.5:.1f} L{xe-tx*3-px*4.5:.1f},{ye-ty*3-py*4.5:.1f} Z" fill="{color}"/>'
        self.parts.append(s)
        if label:
            self.parts.append(self._t(cx, cy + 5, label, 'middle', 13.5, color))

    def svg(self, scale=None):
        sc = scale or self.scale
        W = self.w * self.u + 2 * self.pad
        H = self.h * self.u + 2 * self.pad
        return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W*sc:.0f}" height="{H*sc:.0f}">'
                + ''.join(self.parts) + '</svg>')


class Plot:
    """간단한 함수 그래프 (축 + 곡선 + 점선 보조선)"""
    def __init__(self, xr, yr, W=330, H=190, xlabel='*t*', ylabel='*v*', origin_label=True):
        self.xr, self.yr, self.W, self.H = xr, yr, W, H
        self.ml, self.mr, self.mt, self.mb = 46, 26, 20, 34
        self.parts = []
        self.xlabel, self.ylabel = xlabel, ylabel

    def X(self, x):
        return self.ml + (x - self.xr[0]) / (self.xr[1] - self.xr[0]) * (self.W - self.ml - self.mr)

    def Y(self, y):
        return self.mt + (self.yr[1] - y) / (self.yr[1] - self.yr[0]) * (self.H - self.mt - self.mb)

    def axes(self):
        x0, y0 = self.X(max(self.xr[0], 0)), self.Y(max(self.yr[0], 0) if self.yr[0] > 0 else 0)
        xa, xb = self.ml - 4, self.W - self.mr + 10
        ya, yb = self.H - self.mb + 4, self.mt - 10
        s = f'<path d="M{xa},{y0} L{xb},{y0} M{x0},{ya} L{x0},{yb}" stroke="{INK}" stroke-width="1.2"/>'
        s += f'<path d="M{xb+6},{y0} L{xb-2},{y0-4} L{xb-2},{y0+4}Z M{x0},{yb-6} L{x0-4},{yb+2} L{x0+4},{yb+2}Z" fill="{INK}"/>'
        s += Circ._t(None, xb + 2, y0 + 20, self.xlabel, 'middle', 13.5)
        s += Circ._t(None, x0 - 6, yb + 2, self.ylabel, 'end', 13.5)
        self.parts.append(s)

    def curve(self, f, n=200, color=SPOT, width=2, x_from=None, x_to=None, dash=False):
        a = self.xr[0] if x_from is None else x_from
        b = self.xr[1] if x_to is None else x_to
        pts = []
        for k in range(n + 1):
            x = a + (b - a) * k / n
            pts.append((self.X(x), self.Y(f(x))))
        d = 'M' + ' L'.join(f'{x:.1f},{y:.1f}' for x, y in pts)
        da = ' stroke-dasharray="5,4"' if dash else ''
        self.parts.append(f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{width}"{da}/>')

    def line(self, p1, p2, dash=True, color='#777', width=1):
        da = ' stroke-dasharray="4,3"' if dash else ''
        self.parts.append(f'<path d="M{self.X(p1[0]):.1f},{self.Y(p1[1]):.1f} L{self.X(p2[0]):.1f},{self.Y(p2[1]):.1f}" stroke="{color}" stroke-width="{width}"{da}/>')

    def pt(self, p, color=SPOT, r=3):
        self.parts.append(f'<circle cx="{self.X(p[0]):.1f}" cy="{self.Y(p[1]):.1f}" r="{r}" fill="{color}"/>')

    def text(self, p, s, anchor='middle', dx=0, dy=0, size=12.5, color=INK):
        self.parts.append(Circ._t(None, self.X(p[0]) + dx, self.Y(p[1]) + dy, s, anchor, size, color))

    def xtick(self, x, s):
        X, Y0 = self.X(x), self.Y(0 if self.yr[0] <= 0 else self.yr[0])
        self.parts.append(f'<path d="M{X},{Y0-3} L{X},{Y0+3}" stroke="{INK}"/>')
        self.parts.append(Circ._t(None, X, Y0 + 17, s, 'middle', 12))

    def ytick(self, y, s):
        X0, Y = self.X(0 if self.xr[0] <= 0 else self.xr[0]), self.Y(y)
        self.parts.append(f'<path d="M{X0-3},{Y} L{X0+3},{Y}" stroke="{INK}"/>')
        self.parts.append(Circ._t(None, X0 - 7, Y + 4, s, 'end', 12))

    def svg(self, scale=0.85):
        return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.W} {self.H}" width="{self.W*scale:.0f}" height="{self.H*scale:.0f}">'
                + ''.join(self.parts) + '</svg>')


def _E(self, a, b, label=None, side=None, v=None):
    """일반 소자(사각형)"""
    def body(mx, my, ux, uy):
        vertical = abs(uy) > 0.5
        w, h = (20, 34) if vertical else (34, 20)
        return f'<rect x="{mx-w/2:.1f}" y="{my-h/2:.1f}" width="{w}" height="{h}" fill="#fff" stroke="{INK}" stroke-width="1.5"/>'
    self._elem(a, b, 34, body, label, side, 20, v)

def _bat(self, a, b, label=None, side=None):
    """건전지: b 쪽이 + (긴 판)"""
    def body(mx, my, ux, uy):
        px, py = -uy, ux
        s = ''
        for off, w, sw in ((5, 13, 1.6), (-5, 7, 3)):
            cx, cy = mx + ux * off, my + uy * off
            s += f'<path d="M{cx-px*w:.1f},{cy-py*w:.1f} L{cx+px*w:.1f},{cy+py*w:.1f}" stroke="{INK}" stroke-width="{sw}"/>'
        tx, ty = mx + ux * 5 + px * 18, my + uy * 5 + py * 18
        s += Circ._t(None, mx + ux * 13 - px * 12, my + uy * 13 - py * 12 + 4, '+', 'middle', 12)
        return s
    self._elem(a, b, 10, body, label, side, 22)

Circ.E = _E
Circ.bat = _bat
