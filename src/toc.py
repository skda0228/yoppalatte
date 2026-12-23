"""오른쪽에서 따라다니는 목차. 다 만들어진 쪽을 읽어 구역마다의 세부 목차를 뽑음(손으로 적는 목록이 아님).
세부 목차에 오르는 것은 쪽에 실제로 보이는 자리뿐: 작은 제목, 그림 제목, 누르면 설명이 뜨는 카드. 자리에 id가 없으면 붙임.
좁은 화면에서는 지금까지의 얇은 줄(.toc)을 쓰고, 그 끝의 「목차」 단추가 같은 목록을 아래에서 여는 창으로 보여 줌(skin.js)."""
import re
from dom import El, Raw, parse, ser

SKIP = re.compile(r'^(덧붙임|자세한 설명|근거 자료|출처|연표 모두 보기)')
MANY = 14                       # 한 묶음에 카드가 이보다 많으면 묶음의 제목만


def name_of(e):
    """이름만. 작은 글씨(small, span)로 덧붙인 풀이는 뺌."""
    def tx(k):
        if isinstance(k, Raw): return ''
        if isinstance(k, El): return '' if k.tag == 'small' or k.has('sr', 'sh') else ' ' if k.tag == 'br' else ''.join(tx(x) for x in k.kids)
        return k
    return re.sub(r'\s+', ' ', tx(e)).strip()


def title(e):
    """목차에 오를 것이면 그 이름."""
    if e.tag in ('h3', 'h4'):
        return name_of(e)
    if e.tag == 'figcaption':
        b = e.find('b')
        return name_of(b) if b else ''
    if e.tag in ('button', 'a') and e.has('card', 'land', 'fd', 'door'):
        b = e.find('h3') or e.find('strong') or e.find('b')
        return name_of(b) if b else ''
    return None


def entries(sec):
    """[이름, 한 단 안쪽인가, 자리]"""
    out = []
    seen = lambda t: any(t == n for n, _c, _e in out)
    under = lambda: bool(out) and out[-1][2].tag in ('h3', 'h4')

    def go(p, inner=False):
        cards = [k for k in p.els() if k.tag in ('button', 'a') and k.has('card', 'land')]
        deep = inner or len(cards) > 1 and under()                             # 안쪽에 두는 것은 작은 제목 바로 아래에 나란히 놓인 카드 묶음뿐
        for k in p.els():
            if k.tag == 'h2' or k.a.get('role') == 'tablist' or (k in cards and len(cards) > MANY):
                continue
            if k.a.get('role') == 'tabpanel':                                  # 1차, 2차처럼 바꿔 보는 칸: 칸 이름 아래에 그 안의 것
                t = next(x for x in sec.walk() if x.a.get('id') == k.a['aria-labelledby'])
                out.append((name_of(t), False, k))
                go(k, True)
                continue
            t = title(k)
            if t is not None:
                if t and not SKIP.match(t) and not seen(t):
                    out.append((t, deep if k in cards else inner, k))
                continue
            go(k, inner)
    go(sec)
    if len(out) < 2:                                                           # 병만 놓인 구역은 병 이름
        b = [x for x in sec.walk() if x.tag == 'button' and x.has('bt') and x.find('b')]
        out += [(name_of(x.find('b')), False, x) for x in b if 2 <= len(b) <= MANY]
    return out


def build(body, toc, go=''):
    """(id를 붙인 본문, 목차). go: 목차 위의 바로 가기(skin.roads)."""
    root = parse(body)
    ids = {e.a['id'] for e in root.walk() if e.a.get('id')}
    at = {e.a['id']: e for e in root.walk() if e.a.get('id')}
    li = []
    for h, name in toc:
        sec, sub = at.get(h[1:]), ''
        E = entries(sec) if sec and h != '#sources' else []
        if len(E) > 1:
            for t, deep, e in E:
                if not e.a.get('id'):                                          # 주소는 이름 그대로. 차례가 바뀌어도 같은 자리를 가리킴
                    k = w = re.sub(r'[^0-9A-Za-z가-힣一-龥ぁ-ヶ]+', '-', re.sub(r'&\w+;', '-', t)).strip('-') or 'at'
                    n = 1
                    while k in ids:
                        n += 1
                        k = f'{w}-{n}'
                    ids.add(k)
                    e.a['id'] = k
                sub += f'<li{" class=c" if deep else ""}><a href="#{e.a["id"]}">{t}</a></li>'
            sub = f'<ol>{sub}</ol>'
        li.append(f'<li><a href="{h}">{name}</a>{sub}</li>')
    return root.inner(), f'<div class="idx-w"><nav class="idx" aria-label="목차">{go}<p>목차</p><div class="ib"><ol>{"".join(li)}</ol></div></nav></div>'
