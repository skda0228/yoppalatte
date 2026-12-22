"""아주 작은 HTML 나무. 표준 라이브러리만 사용. SVG와 template은 통째로 한 덩어리(Raw)로 다룸(대소문자 보존)."""
import re
from html.parser import HTMLParser

VOID = {'br', 'img', 'meta', 'link', 'hr', 'input', 'source', 'wbr', 'col'}


class El:
    def __init__(s, tag, attrs=None, kids=None):
        s.tag, s.a, s.kids = tag, dict(attrs or {}), kids if kids is not None else []

    @property
    def cls(s):
        return (s.a.get('class') or '').split()

    def has(s, *c):
        return any(x in s.cls for x in c)

    def els(s):
        return [k for k in s.kids if isinstance(k, El)]

    def walk(s):
        for k in s.kids:
            if isinstance(k, El):
                yield k
                yield from k.walk()

    def find(s, sel):
        """'.클래스' 또는 '태그' 하나만."""
        for e in s.walk():
            if (sel[0] == '.' and sel[1:] in e.cls) or e.tag == sel:
                return e

    def all(s, sel):
        return [e for e in s.walk() if (sel[0] == '.' and sel[1:] in e.cls) or e.tag == sel]

    def drop(s, node):
        s.kids = [k for k in s.kids if k is not node]
        for e in s.els():
            e.drop(node)

    def inner(s):
        return ''.join(ser(k) for k in s.kids)

    def text(s):
        return re.sub(r'\s+', ' ', ''.join(k.text() if isinstance(k, El) else ('' if isinstance(k, Raw) else k) for k in s.kids)).strip()

    def var(s, name):
        m = re.search(r'--' + name + r':\s*([^;]+)', s.a.get('style') or '')
        return m.group(1).strip() if m else None


class Raw(str):
    """svg 또는 template 한 덩어리."""
    def svg(s):
        return s.startswith('<svg')


def ser(k):
    if not isinstance(k, El):
        return k
    a = ''.join(f' {n}' if v is None else f' {n}="{v}"' for n, v in k.a.items())
    return f'<{k.tag}{a}>' if k.tag in VOID else f'<{k.tag}{a}>{k.inner()}</{k.tag}>'


def stash(html):
    """svg(겹친 것 포함)와 template을 빼내어 자리표로."""
    out, raws, i = [], [], 0
    pat = re.compile(r'<(svg|template)\b')
    while True:
        m = pat.search(html, i)
        if not m:
            out.append(html[i:])
            return ''.join(out), raws
        out.append(html[i:m.start()])
        t, d, j = m.group(1), 0, m.start()
        for n in re.finditer(r'<(/?)' + t + r'\b[^>]*>', html[m.start():]):
            d += -1 if n.group(1) else (0 if n.group(0).endswith('/>') else 1)
            if d == 0:
                j = m.start() + n.end()
                break
        raws.append(Raw(html[m.start():j]))
        out.append(f'<!--raw{len(raws) - 1}-->')
        i = j


class _P(HTMLParser):
    def __init__(s, raws):
        super().__init__(convert_charrefs=False)
        s.root = El('root')
        s.st, s.raws = [s.root], raws

    def add(s, k):
        s.st[-1].kids.append(k)

    def handle_starttag(s, t, a):
        e = El(t, a_fix(a))
        s.add(e)
        if t not in VOID:
            s.st.append(e)

    def handle_startendtag(s, t, a):
        s.add(El(t, a_fix(a)))

    def handle_endtag(s, t):
        for i in range(len(s.st) - 1, 0, -1):
            if s.st[i].tag == t:
                del s.st[i:]
                return

    def handle_data(s, d):
        s.add(d)

    def handle_entityref(s, n):
        s.add(f'&{n};')

    def handle_charref(s, n):
        s.add(f'&#{n};')

    def handle_comment(s, c):
        if c.startswith('raw'):
            s.add(s.raws[int(c[3:])])


def a_fix(a):
    return {n: (v.replace('&', '&amp;').replace('"', '&quot;').replace('<', '&lt;') if v is not None else None) for n, v in a}


def parse(html):
    h, raws = stash(html)
    p = _P(raws)
    p.feed(h)
    p.close()
    return p.root
