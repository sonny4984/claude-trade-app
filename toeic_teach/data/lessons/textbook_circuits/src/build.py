# 교재 조판기: chN.txt (간단 마크업) → book.html (Paged.js + KaTeX 사전 렌더)
import re, json, subprocess, sys, html, os
sys.path.insert(0, os.path.dirname(__file__))
from figs import FIGS

HERE = os.path.dirname(os.path.abspath(__file__))
MATH = []

def mathtok(tex, display=False):
    MATH.append({'tex': tex, 'display': display})
    return f'\x00M{len(MATH)-1}\x00'

CODES = []
INDEX = {}     # ko -> (id, en)
_ixn = [0]

def _term(ko, en=None):
    _ixn[0] += 1
    iid = f'ix{_ixn[0]}'
    key = re.sub(r'<[^>]+>', '', ko)
    if key not in INDEX and not key.startswith('\x00'):
        INDEX[key] = (iid, en)
    e = f'<span class="en">({en})</span>' if en else ''
    return f'<b class="term" id="{iid}">{ko}</b>{e}'

def inline(s):
    # 코드 → 수식 순서로 빼기
    def ctok(m):
        CODES.append(m.group(1)); return f'\x01C{len(CODES)-1}\x01'
    s = re.sub(r'`([^`]+)`', ctok, s)
    s = re.sub(r'\$([^$]+)\$', lambda m: mathtok(m.group(1)), s)
    s = html.escape(s, quote=False).replace('&lt;br&gt;', '<br>')
    s = re.sub(r'\[\[([^|\]]+)\|([^\]]+)\]\]', lambda m: _term(m.group(1), m.group(2)), s)
    s = re.sub(r'\[\[([^\]]+)\]\]', lambda m: _term(m.group(1)), s)
    s = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', s)
    s = re.sub(r'(?<![\w*])\*([^*\s][^*]*?)\*(?!\*)', r'<i>\1</i>', s)
    s = s.replace('→', '<span class="arr">→</span>')
    s = re.sub(r'\x01C(\d+)\x01', lambda m: f'<code>{html.escape(CODES[int(m.group(1))], quote=False)}</code>', s)
    return s

ANSWERS = []   # (chapter, number, text)
REVIEW_ANS = {}
TOC = []       # (level, num, title, id)

def figure(num, keys, caption, wide=False):
    keys = [k.strip() for k in keys.split(',')]
    inner = ''
    for k in keys:
        if k not in FIGS:
            raise KeyError(f'figure {k} 없음')
        inner += f'<div class="fig-item">{FIGS[k]()}</div>'
    cap = inline(caption)
    lab = f'<span class="flab">그림 {num}</span> ' if num else ''
    return f'<figure class="fig{" wide" if wide else ""}"><div class="fig-row">{inner}</div><figcaption>{lab}{cap}</figcaption></figure>'

def parse(text, chap):
    out = []
    lines = text.split('\n')
    i = 0
    para = []
    pending_mn = []
    mode_stack = []
    cur_problem = None

    def flush():
        nonlocal para, pending_mn
        if not para:
            return
        block = '\n'.join(para)
        para = []
        mn = ''.join(f'<span class="mn">{inline(m)}</span>' for m in pending_mn)
        pending_mn = []
        # 목록과 문단이 섞여 있으면 나눠서 처리
        lines_ = block.split('\n')
        runs = []
        for l in lines_:
            isl = bool(re.match(r'^(- |\d+\) )', l))
            if runs and runs[-1][0] == isl and isl:
                runs[-1][1].append(l)
            elif runs and runs[-1][0] == isl and not isl:
                runs[-1][1].append(l)
            else:
                runs.append([isl, [l]])
        for k, (isl, ls) in enumerate(runs):
            m_ = mn if k == 0 else ''
            if isl:
                ordered = ls[0][0].isdigit()
                tag = 'ol' if ordered else 'ul'
                lis = ''.join((f'<li value="{re.match(r"^(\d+)", it).group(1)}">' if ordered else '<li>') + f'{inline(re.sub(r"^(- |\d+\) )", "", it))}</li>' for it in ls)
                out.append(f'<{tag} class="blist">{m_}{lis}</{tag}>')
            else:
                out.append(f'<p>{m_}{inline(" ".join(ls))}</p>')

    def attach_mn(htmlblock):
        nonlocal pending_mn
        if pending_mn:
            mn = ''.join(f'<span class="mn">{inline(m)}</span>' for m in pending_mn)
            pending_mn = []
            # 첫 태그 안에 삽입
            return re.sub(r'^(<[^>]+>)', lambda m: m.group(1) + mn, htmlblock, count=1)
        return htmlblock

    while i < len(lines):
        ln = lines[i].rstrip()
        i += 1
        if ln.startswith('%'):
            continue
        if not ln.strip():
            flush(); continue
        if not ln.startswith('@') and not ln.startswith('$$'):
            para.append(ln); continue
        flush()
        if ln.startswith('$$'):
            tex = ln.strip()[2:-2].strip()
            out.append(attach_mn(f'<div class="eq">{mathtok(tex, True)}</div>'))
            continue
        cmd, _, arg = ln[1:].partition(' ')
        args = [a.strip() for a in arg.split('|')]
        if cmd == 'chapter':
            n, ko, en = args
            TOC.append((1, n, ko, f'ch{n}'))
            out.append(f'<section class="chapter" id="ch{n}"><div class="opener">'
                       f'<div class="chlabel">CHAPTER</div><div class="chnum">{n}</div>'
                       f'<h1 class="chtitle">{inline(ko)}</h1><div class="chen">{en}</div></div>')
        elif cmd == 'appendix':
            n, ko, en = args
            TOC.append((1, n, ko, f'ap{n}'))
            out.append(f'<section class="chapter appendix" id="ap{n}"><div class="opener">'
                       f'<div class="chlabel">APPENDIX</div><div class="chnum">{n}</div>'
                       f'<h1 class="chtitle">{inline(ko)}</h1><div class="chen">{en}</div></div>')
        elif cmd == 'endchapter':
            out.append('</section>')
        elif cmd in ('concepts', 'objectives', 'summary'):
            items = []
            while not lines[i].startswith('@end'):
                t = lines[i].strip()
                if t.startswith('- '):
                    items.append(t[2:])
                elif t and items:
                    items[-1] += ' ' + t
                i += 1
            i += 1
            lis = ''.join(f'<li>{inline(t)}</li>' for t in items)
            if cmd == 'concepts':
                out.append(f'<aside class="concepts"><div class="ch">주요 개념</div><ul>{lis}</ul></aside>')
            elif cmd == 'objectives':
                out.append(f'<div class="objectives"><div class="oh">학습 목표</div><ul>{lis}</ul></div>')
            else:
                out.append(f'<h2 class="endh" id="sum{chap}">요약 및 복습</h2><ul class="summary">{lis}</ul>')
        elif cmd == 'intro':
            out.append('<h2 class="introh">들어가며</h2>')
        elif cmd == 'section':
            n, ko = args[0], args[1]
            sid = 's' + n.replace('.', '_')
            TOC.append((2, n, ko, sid))
            out.append(attach_mn(f'<h2 class="sec" id="{sid}"><span class="sno">{n}</span> {inline(ko)}</h2>'))
        elif cmd == 'sub':
            out.append(attach_mn(f'<h3 class="sub">{inline(arg)}</h3>'))
        elif cmd in ('eq', 'keq'):
            n, tex = args[0], '|'.join(args[1:])
            cls = 'eq key' if cmd == 'keq' else 'eq'
            out.append(attach_mn(f'<div class="{cls}"><span class="em">{mathtok(tex, True)}</span><span class="eno">({n})</span></div>'))
        elif cmd == 'fig':
            out.append(attach_mn(figure(args[0], args[1], args[2] if len(args) > 2 else '')))
        elif cmd == 'mn':
            pending_mn.append(arg)
        elif cmd == 'example':
            out.append(f'<div class="example"><div class="exh"><span class="exl">예제</span> <span class="exn">{args[0]}</span></div><div class="exb">')
        elif cmd == 'sol':
            out.append('</div><div class="sol"><div class="solh">풀이</div>')
        elif cmd == 'endex':
            out.append('</div></div>')
        elif cmd == 'practice':
            out.append(f'<div class="practice"><div class="prh">연습 {args[0]}</div><div class="prb">')
        elif cmd == 'ans':
            out.append(f'</div><div class="pans"><b>답:</b> {inline(arg)}</div></div>')
        elif cmd == 'box':
            out.append(f'<div class="kbox"><div class="kbh">{inline(arg)}</div>')
        elif cmd == 'endbox':
            out.append('</div>')
        elif cmd == 'table':
            rows = []
            cap = arg
            while not lines[i].startswith('@endtable'):
                if lines[i].strip():
                    rows.append([c.strip() for c in lines[i].strip().strip('|').split('|')])
                i += 1
            i += 1
            th = ''.join(f'<th>{inline(c)}</th>' for c in rows[0])
            trs = ''.join('<tr>' + ''.join(f'<td>{inline(c)}</td>' for c in r) + '</tr>' for r in rows[1:])
            capt = f'<caption><span class="flab">표 {cap.split(" ",1)[0]}</span> {inline(cap.split(" ",1)[1])}</caption>' if cap else ''
            out.append(attach_mn(f'<table class="tbl">{capt}<thead><tr>{th}</tr></thead><tbody>{trs}</tbody></table>'))
        elif cmd == 'review':
            out.append(f'<h2 class="endh">복습 문제</h2><ol class="review">')
            qs = []
            while not lines[i].startswith('@answers'):
                t = lines[i].strip()
                if re.match(r'^\d+\.', t):
                    qs.append([re.sub(r'^\d+\.\s*', '', t), []])
                elif t.startswith('('):
                    qs[-1][1].append(t)
                elif t:
                    qs[-1][0] += ' ' + t
                i += 1
            ansline = lines[i][len('@answers'):].strip(); i += 1
            for q, opts in qs:
                o = ''.join(f'<span class="opt">{inline(x)}</span>' for x in opts)
                out.append(f'<li>{inline(q)}<div class="opts">{o}</div></li>')
            out.append(f'</ol><p class="rans">정답: {inline(ansline)}</p>')
        elif cmd == 'problems':
            out.append('<h2 class="endh">연습문제</h2><div class="problems">')
            pn = 0
            while not lines[i].startswith('@endproblems'):
                t = lines[i].rstrip()
                i += 1
                if not t.strip():
                    continue
                if t.startswith('@psec'):
                    out.append(f'<div class="psec">{inline(t[6:])}</div>')
                elif t.startswith('@pfig'):
                    a = [x.strip() for x in t[6:].split('|')]
                    out.append(figure(a[0], a[1], a[2] if len(a) > 2 else ''))
                elif re.match(r'^\d+\.', t):
                    pn += 1
                    body = re.sub(r'^\d+\.\s*', '', t)
                    # 다음 줄 이어붙이기
                    while i < len(lines) and lines[i].strip() and not lines[i].startswith('@') and not re.match(r'^\d+\.', lines[i]):
                        body += ' ' + lines[i].strip(); i += 1
                    m = re.search(r'\{\{ans:(.+?)\}\}\s*$', body)
                    if m:
                        ANSWERS.append((chap, pn, m.group(1).strip()))
                        body = body[:m.start()].rstrip()
                    out.append(f'<div class="prob"><span class="pno">{pn}.</span> {inline(body)}</div>')
            i += 1
            out.append('</div>')
        elif cmd == 'prereq':
            out.append(f'<div class="prereq"><span class="prh2">먼저 읽을 것</span> {inline(arg)}</div>')
        elif cmd == 'code':
            buf = []
            while not lines[i].startswith('@endcode'):
                buf.append(lines[i].rstrip()); i += 1
            i += 1
            cap = f'<figcaption><span class="flab">코드 {args[0]}</span> {inline(args[1]) if len(args) > 1 else ""}</figcaption>'
            out.append(attach_mn(f'<figure class="code">{cap}<pre>{html.escape(chr(10).join(buf), quote=False)}</pre></figure>'))
        elif cmd == 'pagebreak':
            out.append('<div class="pb"></div>')
        elif cmd == 'raw':
            buf = []
            while not lines[i].startswith('@endraw'):
                buf.append(lines[i]); i += 1
            i += 1
            out.append('\n'.join(buf))
        else:
            raise ValueError(f'모르는 명령 {cmd} (ch{chap})')
    flush()
    return '\n'.join(out)


def toc_html():
    rows = []
    for lv, n, t, sid in TOC:
        if lv == 1:
            pre = f'{n}장' if n.isdigit() else (f'부록 {n}' if n else '')
            rows.append(f'<li class="t1"><a href="#{sid}"><span class="tn">{pre}</span><span class="tt">{inline(t)}</span><span class="lead"></span></a></li>')
        else:
            rows.append(f'<li class="t2"><a href="#{sid}"><span class="tn">{n}</span><span class="tt">{inline(t)}</span><span class="lead"></span></a></li>')
    return '<section class="toc" id="toc"><h1 class="tochead">차례</h1><ul>' + ''.join(rows) + '</ul></section>'


def _key(c):
    return (0, int(c)) if c.isdigit() else (1, c)

def answers_html():
    from collections import defaultdict
    by = defaultdict(list)
    for c, n, t in ANSWERS:
        by[c].append((n, t))
    s = ''
    for c in sorted(by, key=_key):
        lab = f'{c}장' if c.isdigit() else f'부록 {c}'
        s += f'<div class="ansch">{lab}</div><div class="anslist">'
        s += ''.join(f'<div class="ai"><b>{c}.{n}</b> {inline(t)}</div>' for n, t in by[c])
        s += '</div>'
    return s


CHO = 'ㄱㄲㄴㄷㄸㄹㅁㅂㅃㅅㅆㅇㅈㅉㅊㅋㅌㅍㅎ'
BASE = {'ㄲ': 'ㄱ', 'ㄸ': 'ㄷ', 'ㅃ': 'ㅂ', 'ㅆ': 'ㅅ', 'ㅉ': 'ㅈ'}

def _group(k):
    ch = k[0]
    if '가' <= ch <= '힣':
        c = CHO[(ord(ch) - 0xAC00) // 588]
        return BASE.get(c, c)
    return 'A–Z'

def index_html():
    from collections import OrderedDict
    order = ['A–Z'] + [c for c in CHO if c not in BASE]
    groups = OrderedDict((g, []) for g in order)
    for k, (iid, en) in INDEX.items():
        groups[_group(k)].append((k, iid, en))
    s = ''
    for g, items in groups.items():
        if not items:
            continue
        items.sort(key=lambda x: x[0].lower())
        s += f'<div class="ixg"><div class="ixh">{g}</div>'
        for k, iid, en in items:
            e = f' <span class="ixen">{en}</span>' if en else ''
            s += f'<div class="ixe"><span class="ixk">{k}</span>{e}<a class="ixp" href="#{iid}"></a></div>'
        s += '</div>'
    return s


def _nat(f):
    return [int(t) if t.isdigit() else t for t in re.split(r'(\d+)', f)]

def main():
    files = sys.argv[1:] or sorted((f for f in os.listdir(HERE) if re.match(r'ch\d+\.txt', f)), key=_nat)
    body = []
    for f in files:
        chap = re.findall(r'\d+', f)[0]
        body.append(parse(open(os.path.join(HERE, f), encoding='utf-8').read(), chap))
    for L in 'AB':
        p = os.path.join(HERE, f'ap{L}.txt')
        if os.path.exists(p):
            body.append(parse(open(p, encoding='utf-8').read(), L))
    # 해답 부록
    TOC.append((1, 'C', '연습문제 해답', 'apC'))
    body.append('<section class="chapter appendix" id="apC"><div class="opener small"><div class="chlabel">APPENDIX</div><div class="chnum">C</div>'
                '<h1 class="chtitle">연습문제 해답</h1><div class="chen">Answers to Problems</div></div>' + answers_html() + '</section>')
    # 찾아보기 (해답 생성 뒤에 만들어야 용어가 모두 모인다)
    TOC.append((1, '', '찾아보기', 'index'))
    body.append('<section class="chapter appendix" id="index"><div class="opener small ixop"><div class="chlabel">INDEX</div>'
                '<h1 class="chtitle">찾아보기</h1><div class="chen">Index</div></div><div class="ixcols">' + index_html() + '</div></section>')
    cover = open(os.path.join(HERE, 'cover.html'), encoding='utf-8').read()
    cover = cover.replace('{{COVERSVG}}', FIGS['cover']())
    full = cover + toc_html() + '\n'.join(body)
    # 수식 렌더
    json.dump(MATH, open(os.path.join(HERE, 'math_in.json'), 'w'), ensure_ascii=False)
    subprocess.run(['node', os.path.join(HERE, 'katex_batch.js')], check=True, cwd=HERE)
    rendered = json.load(open(os.path.join(HERE, 'math_out.json')))
    full = re.sub(r'\x00M(\d+)\x00', lambda m: rendered[int(m.group(1))], full)
    head = open(os.path.join(HERE, 'head.html'), encoding='utf-8').read()
    open(os.path.join(HERE, 'book.html'), 'w', encoding='utf-8').write(head + full + '</body></html>')
    print('ok', len(MATH), 'math,', len(ANSWERS), 'answers,', len(INDEX), 'index terms')

if __name__ == '__main__':
    main()
