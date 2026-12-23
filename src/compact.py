"""세로로 길게 쌓이는 것을 한눈에 읽히는 꼴로 바꾸는 층. skin.page()가 본문을 쪽에 앉히기 바로 전에 한 번 지나감. 글과 출처는 그대로 두고 자리만 바꿈.

  - 연표(ol.tl)      → 같은 크기의 칸. 칸에는 해와 제목만, 누르면 설명
  - 긴 글이 든 표     → 짧은 견줌 표(TAB에 적은 것) 또는 같은 크기의 칸. 누르면 그 줄 전체
  - 판정 목록(ul.vl)  → 같은 크기의 칸
  - 접힌 설명(.fold)  → 두 칸씩 놓인 단추. 누르면 창이 열려, 쪽이 아래로 늘어나지 않음
"""
import math, re
from dom import El, Raw, parse, ser
from compact_tables import GROUP, NAME, SUB, TAB

YES, NO = '○', '✕'


def _w(t):
    return sum(14 if ord(c) > 0x2E80 else 4 if c == ' ' else 8 for c in t)


def tall(rows, W=346):
    """폰 폭에서 이 표가 차지할 높이의 어림값."""
    n = max(len(r) for r in rows)
    mx = [max((_w(r[i]) for r in rows if i < len(r)), default=0) + 12 for i in range(n)]
    if sum(mx) > W:
        small = [m if m <= W / n else 0 for m in mx]
        left, big = W - sum(small), sum(math.sqrt(m) for m, k in zip(mx, small) if not k)
        mx = [k or max(56, left * math.sqrt(m) / big) for m, k in zip(mx, small)]
    return sum(20 + 22 * max(math.ceil(_w(c) / max(20, mx[i] - 12)) for i, c in enumerate(r)) for r in rows)


def gist(t, n=30):
    g = _gist(t, n)
    return g[:g.rindex('(')].rstrip() if g.count('(') > g.count(')') else g


def _gist(t, n):
    """긴 글의 첫머리: 문장이나 쉼표에서 끊고, 없으면 낱말 사이에서."""
    t = re.sub(r'\s+', ' ', t).strip()
    if len(t) <= n:
        return t.rstrip('.')
    b = [m.start() for m in re.finditer(r'\. |, | · |: |\(', t) if 5 <= m.start() <= n]
    if b:
        return t[:b[-1]]
    i = t.rfind(' ', 0, n)
    return t[:i if i > 8 else n].rstrip(',.(“「') + '…'


def head(title, sub='', small=''):
    return f'<div class="dlg-t">{f"<p class=pl>{small}</p>" if small else ""}<h3>{title}</h3>{f"<p class=ln>{sub}</p>" if sub else ""}</div>'


def nob(h):
    return re.sub(r'</?button[^>]*>', '', h)


class Compact:
    def __init__(s, p):
        s.p, s.n, s.log = p, 0, []

    def g(s):
        s.n += 1
        return f'cp{s.n}'

    def go(s, body):
        root = parse(body)
        root = root.find('root') or root
        s.walk(root, '')
        s.outer(root)
        return root.inner()

    def inpop(s, tpl):
        """이미 있는 창 하나: 긴 와인 목록과 낱말 풀이를 칸으로."""
        m = re.match(r'(<template[^>]*>)(.*)</template>$', tpl, re.S)
        if not m or not re.search('class="(wl|terms|rl|tl)"', m.group(2)):
            return tpl
        box = El('div', {'class': 'in'}, parse(m.group(2)).kids)
        was, s.infold = s.infold, True
        s.walk(box, '')
        s.infold = was
        out = box.inner()
        return tpl if out == m.group(2) else re.sub(r' data-w(?=>)', '', m.group(1))[:-1] + ' data-w>' + out + '</template>'

    # ── 안쪽부터: 연표, 표, 판정 목록 ──
    def walk(s, e, title):
        for i, k in enumerate(e.kids):
            if not isinstance(k, El):
                continue
            t = title
            if k.tag == 'details' and k.find('summary'):
                t = (k.find('summary').find('b') or k.find('summary')).text()
            elif k.tag == 'section' and k.find('h2'):
                t = k.find('h2').text()
            elif k.tag == 'figure' and k.find('figcaption'):
                t = k.find('figcaption').find('b').text()
            r, was = None, s.infold
            s.infold = was or k.tag == 'details'
            if k.has('tl'):
                r = s.years(k, title)
            elif k.has('tbl') and k.find('table'):
                r = s.table(k.find('table'), title)
            elif k.tag == 'table':
                r = s.table(k, title)
            elif k.has('vl'):
                r = s.verdicts(k)
            elif k.has('wl') and e.has('in') and len(k.els()) > 1:
                r = s.wines(k)
            elif k.has('terms', 'rl') and s.infold and len(k.els()) > 4 and len(k.text()) > 260:
                r = s.terms(k)
            if r:
                e.kids[i] = Raw(r)
            else:
                s.walk(k, t)
            s.infold = was

    def years(s, ol, title):
        g, o = s.g(), []
        for li in ol.els():
            b, p = li.find('b'), li.find('p')
            st = p.find('strong')
            y = b.inner()
            yc = re.search(r'color:([^;]+)', b.a.get('style') or '')          # 갈래마다 색이 있는 연표
            lc = f' style="--c:{yc.group(1)}"' if yc else ''
            if not st:
                return None
            rest = ''.join(ser(x) for x in p.kids if x is not st).strip()
            t = f'<b>{y}</b><span>{st.inner()}</span>'
            if rest:
                pid = s.p.pop(head(st.inner(), small=re.sub('<br ?/?>', ' · ', y)) + f'<p>{rest}</p>')
                o.append(f'<li{lc}><button type="button" data-pop="{pid}" data-g="{g}">{t}</button></li>')
            else:
                o.append(f'<li{lc}><div>{t}</div></li>')
        n = len(o)
        c = lambda n: f' style="--n:{n if n <= 6 else 6 if n > 12 else -(-n // 2)}{";" + ol.a["style"] if ol.a.get("style") else ""}"'
        cls = 'yr x3' if len(o) > 12 else 'yr'
        full = f'<ol class="{cls}"{c(n)}>{"".join(o)}</ol>'
        if len(o) > 9 and not s.infold:
            pid = s.p.pop(head('연표', f'{len(o)}장면') + full)
            return f'<ol class="yr"{c(6)}>{"".join(o[:6])}</ol><div class="fds"><button type="button" class="fd" data-pop="{pid}"><b>연표 모두 보기</b><small>{len(o)}장면</small></button></div>'
        return full + '<p class="memo">칸을 누르면 설명</p>'

    infold = False

    def table(s, t, title):
        th = t.find('thead')
        cols = [x.inner() for x in th.all('th')] if th else []
        rows = [r.els() for r in (t.find('tbody') or t).all('tr') if r not in (th.all('tr') if th else [])]
        txt = [[c.text() for c in r] for r in rows]
        if not cols or not rows or any('colspan' in c.a or 'rowspan' in c.a for r in rows for c in r):
            return None
        h = tall(txt)
        key = next((k for k in TAB if k[0] == s.p.path and title.startswith(k[1]) and (len(k) < 3 or k[2] in t.text())), None)
        if key:
            return s.matrix(TAB[key], cols, rows)
        if h <= 340 and not all(r[0].find('button') for r in rows):
            return None
        s.log.append(f'{s.p.path} {title[:24]} {len(rows)}x{len(cols)} {h}')
        return s.cells(title, cols, rows, txt, t)

    def rowpop(s, name, cols, cells):
        ks = [(a, c.inner()) for a, c in zip(cols, cells) if c.text()]
        if len(ks) == 1:
            body = f'<p>{ks[0][1]}</p>'
            body = re.sub(r'(?<!<p>)<b>(넣는 것)</b>', r'</p><p><b>\1</b>', body)
        else:
            body = '<dl class="kv">' + ''.join(f'<div><dt>{nob(a)}</dt><dd>{b}</dd></div>' for a, b in ks) + '</dl>'
        return s.p.pop(head(nob(name)) + body)

    def cells(s, title, cols, rows, txt, t):
        """같은 크기의 칸: 이름과 한 줄. 누르면 그 줄 전체."""
        g, o, at = s.g(), [], None
        grp = next((v for k, v in GROUP.items() if k[0] == s.p.path and title.startswith(k[1])), None)
        pick = next((v for k, v in SUB.items() if k[0] == s.p.path and title.startswith(k[1]) and (len(k) < 3 or any(x[0].endswith(k[2]) for x in txt))), None)
        own = all(r[0].find('button') for r in rows)
        for r, x in zip(rows, txt):
            if grp and x[grp] != at:                          # 묶음이 있는 표: 묶음마다 작은 이름표를 앞에
                at = x[grp]
                o.append(f'</ul><p class="gh">{r[grp].inner()}</p><ul class="gd">')
            if own:                                           # 이름마다 이미 창이 있는 표: 나머지 칸을 짧게 곁들임
                b = r[0].find('button')
                sub = pick(x) if callable(pick) else ''.join(f'<small>{nob(c.inner())}</small>' for c in r[1:] if c.text())
                o.append(f'<li><button type="button" data-pop="{b.a["data-pop"]}" data-g="{g}"><b>{b.inner()}</b>{sub}</button></li>')
                continue
            if isinstance(pick, dict):
                sub = pick.get(x[0]) or next((v for k, v in pick.items() if x[0].startswith(k)), None)
            else:
                sub = None
            if sub is None:
                i = pick if isinstance(pick, int) else next((i for i in range(1, len(x)) if x[i]), 1)
                sub = gist(re.sub(r'^(섞기|넣는 것) ', '', x[i])) if x[i] else ''
            name = r[0].inner()
            if pick == 'name1':                               # 첫 칸이 번호인 표
                name, sub = f'{x[0]} {r[1].inner()}', x[2]
            full = any(len(c) > 0 for c in x[1:]) and not (len([c for c in x[1:] if c]) == 1 and sub == x[-1].rstrip('.'))
            face = f'<b>{nob(name)}</b><small>{sub}</small>'
            if full:
                o.append(f'<li><button type="button" data-pop="{s.rowpop(name, cols[1:], r[1:])}" data-g="{g}">{face}</button></li>')
            else:
                o.append(f'<li><div>{face}</div></li>')
        plain = lambda h: re.sub('<[^>]+>', '', h)
        x3 = ' x3' if len(o) >= 6 and not grp and max(len(plain(x)) for x in o) <= 22 else ''
        more = ''
        if own and callable(pick):                            # 줄인 칸을 뺀 원래 표
            t.a['class'] = 'c5'
            more = f'<button type="button" class="nt" data-pop="{s.p.pop(head(title) + '<div class="tbl">' + ser(t) + '</div>')}">모든 칸이 있는 표</button>'
        return f'<ul class="gd{x3}">{"".join(o)}</ul>{more}'.replace('<ul class="gd"></ul>', '', 1)

    def matrix(s, m, cols, rows):
        """짧은 말로 견주는 표. 줄을 누르면 원래 글 전체."""
        g, o = s.g(), ''
        byrow = {r[0].text(): r for r in rows}
        for name, marks, *src in m['rows']:
            k = src[0] if src else name
            if m.get('t'):                                    # 원래 표의 세로 칸이 이 표의 한 줄
                j = next(i for i, c in enumerate(cols) if re.sub('<[^>]+>', '', c).startswith(k))
                body = '<dl class="kv">' + ''.join(f'<div><dt>{r[0].inner()}</dt><dd>{r[j].inner()}</dd></div>' for r in rows if r[j].text()) + '</dl>'
                pid = s.p.pop(head(cols[j]) + body)
            else:
                r = byrow.get(k) or next(v for q, v in byrow.items() if q.startswith(k))
                pid = s.rowpop(r[0].inner(), cols[1:], r[1:])
            td = ''.join(f'<td{" class=y" if x == YES else " class=no" if x in (NO, "") else ""}>{x or "–"}</td>' for x in marks)
            o += f'<tr data-pop="{pid}" data-g="{g}"><th scope="row"><button type="button" data-pop="{pid}" data-g="{g}">{name}</button></th>{td}</tr>'
        note = m['note'] + '. ' if m.get('note') else ''
        return (f'<table class="mx"><thead><tr><th></th>{"".join(f"<th>{c}</th>" for c in m["cols"])}</tr></thead><tbody>{o}</tbody></table>'
                f'<p class="memo">{note}줄을 누르면 자세한 조건{". –는 자료에 따로 적지 않았거나 확인하지 못한 칸" if any("" in r[1] for r in m["rows"]) else ""}</p>')

    def terms(s, ul):
        g, o = s.g(), ''
        for li in ul.els():
            b = li.find('b')
            if not b:
                return None
            rest = [x for x in li.kids if x is not b]
            pid = s.p.pop(head(nob(b.inner())) + '<p>' + ''.join(ser(x) for x in rest).strip() + '</p>')
            o += f'<li><button type="button" data-pop="{pid}" data-g="{g}"><b>{nob(b.inner())}</b><small>{gist(El("i", {}, rest).text(), 26)}</small></button></li>'
        return f'<ul class="gd">{o}</ul>'

    def wines(s, ul):
        g, o = s.g(), ''
        for li in ul.els():
            b, i, sp = li.find('b'), li.find('i'), li.find('span')
            if not b or not sp:
                return None
            pid = s.p.pop(f'<div class="dlg-t"><h3>{b.inner()}</h3>{f"<p class=en lang=und>{i.inner()}</p>" if i else ""}</div><p>{sp.inner()}</p>')
            o += f'<li><button type="button" data-pop="{pid}" data-g="{g}"><b>{b.inner()}</b><small>{gist(sp.text(), 26)}</small></button></li>'
        return f'<ul class="gd">{o}</ul>'

    def verdicts(s, ul):
        g, o = s.g(), ''
        for li in ul.els():
            a, tag, why = li.els()[:3]
            t = f'{ser(tag)}<b class="n">{nob(a.inner())}</b>'
            if why.text():
                pid = s.p.pop(f'<div class="dlg-t">{ser(tag)}<h3>{re.sub("</?b>", "", a.inner())}</h3></div><p>{why.inner()}</p>')
                o += f'<li><button type="button" data-pop="{pid}" data-g="{g}">{t}</button></li>'
            else:
                o += f'<li><div>{t}</div></li>'
        return f'<ul class="gd vd">{o}</ul>'

    # ── 바깥: 접힌 설명을 단추로 ──
    def outer(s, e):
        for i, k in enumerate(e.kids):
            if not isinstance(k, El):
                continue
            if k.has('folds'):
                k.a['class'] = 'fds'
                k.kids = [Raw(s.button(d)) if isinstance(d, El) and d.tag == 'details' else d for d in k.kids]
            elif k.tag == 'details' and k.has('fold'):                 # 줄에 들지 않고 홀로 놓인 것
                j = next((q for q in range(i - 1, -1, -1) if isinstance(e.kids[q], El)), None)
                if j is not None and e.kids[j].has('fds'):
                    e.kids[j].kids.append(Raw(s.button(k)))
                    e.kids[i] = ''
                else:
                    e.kids[i] = El('div', {'class': 'fds'}, [Raw(s.button(k))])
            elif k.tag == 'details' and k.has('note'):
                for ul in k.els():                                    # 이름마다 한 줄씩인 긴 설명은 같은 크기의 칸으로
                    if ul.tag == 'ul' and len(ul.els()) > 5 and all(x.find('b') for x in ul.els()):
                        ul.a['class'], g = 'gd', s.g()
                        for li in ul.els():
                            b = li.find('b')
                            rest = [x for x in li.kids if x is not b]
                            tx = El('i', {}, rest).text()
                            if len(tx) <= 22:
                                li.kids = [El('div', {}, [b, El('small', {}, rest)])]
                            else:
                                pid = s.p.pop(head(nob(b.inner())) + '<p>' + ''.join(ser(x) for x in rest).strip() + '</p>')
                                li.kids = [Raw(f'<button type="button" data-pop="{pid}" data-g="{g}"><b>{nob(b.inner())}</b><small>{gist(tx, 22)}</small></button>')]
                body = ''.join(ser(x) for x in k.kids if not (isinstance(x, El) and x.tag == 'summary'))
                t = k.find('summary').inner()
                e.kids[i] = Raw(f'<button type="button" class="nt" data-pop="{s.p.pop(head(t) + body)}">{t}</button>')
            else:
                s.outer(k)

    def button(s, d):
        sm = d.find('summary')
        b, sub = sm.find('b'), sm.find('span')
        cnt = b.find('small')
        body = d.find('.in')
        if b.text() == '표로 보기' and sub:
            nm = next((v for k, v in NAME.items() if k[0] == s.p.path and sub.text().startswith(k[1])), None)
            if nm:
                b.kids, sub = [nm], None
        t = b.inner() if not cnt else ''.join(ser(x) for x in b.kids if x is not cnt).strip()
        pid = s.p.pop(head(t, sub.inner() if sub and not cnt else '', cnt.inner() if cnt else '') + (f'<div class="in" style="{d.a["style"]}">' if d.a.get('style') else '<div class="in">') + body.inner() + '</div>', d.a.get('id', ''))
        at = f' data-at="{d.a["id"]}"' if d.a.get('id') else ''
        st = f' style="{d.a["style"]}"' if d.a.get('style') else ''
        side = cnt.inner() if cnt else sub.inner() if sub else ''
        return f'<button type="button" class="fd" data-pop="{pid}"{at}{st}><b>{nob(t)}</b>{f"<small>{nob(side)}</small>" if side else ""}</button>'
