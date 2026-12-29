"""디자인 층. 내용 모듈이 만든 페이지를 읽어 새 틀에 다시 앉힘. 글과 출처는 건드리지 않고 자리만 옮김.

  - 머리: 풍경 그림(scenes.py), 제목, 한 줄
  - 구역마다 그림이나 도표 하나는 바로 보이고, 나머지 도표·표·설명은 접힘(<details class="fold">)
  - 병, 산지, 갈래 카드는 이름만 보이고 누르면 창(<dialog>)
  - 글자 크기 여섯 단계, 굵기 두 단계(skin.css)

접고 펴는 기본 규칙을 바꾸려면 아래 OPEN(펴 둘 것), FOLD(접을 것)에 도표 제목의 앞부분을 적음."""
import hashlib
import os, re, zlib
from dom import El, Raw, parse, ser
import art, scenes
from compact import Compact
from art import dk, lt, mix
from gather import Gather

HERE = os.path.dirname(os.path.abspath(__file__))
CSS = open(os.path.join(HERE, 'skin.css'), encoding='utf-8').read()
JS = open(os.path.join(HERE, 'skin.js'), encoding='utf-8').read()
V = '?v=' + hashlib.md5((CSS + JS).encode()).hexdigest()[:8]             # 스타일이 바뀌면 주소도 바뀌어, 브라우저에 남은 옛 스타일이 쓰이지 않음
FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         '<link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans+KR:wght@400;600&family=IBM+Plex+Sans:wght@400;600&display=swap" rel="stylesheet">')
JFONTS = FONTS.replace('&family=IBM+Plex+Sans:', '&family=IBM+Plex+Sans+JP:wght@400;600&family=IBM+Plex+Sans:')      # 일본어를 나란히 적는 쪽만
STAMP = '2026.12.23'
COPY = '<span class="copy"></span>'               # 창을 열 때 누른 카드의 그림을 옮겨 그림(skin.js)
YO = '<span class="yo">욧</span>빠라테'

CHAPS = [('sul', '술이란 무엇인가', 'sul/index.html', 'sul'), ('beer', '맥주저장창고', 'beer/index.html', 'beer'), ('wine', '와인의 세계', 'wine/index.html', 'wine'),
         ('whisky', '위스키의 풍미', 'whisky/index.html', 'whisky'), ('nihonshu', '니혼슈와 본격소주', 'nihonshu/index.html', 'nihonshu'), ('baijiu', '바이주?백주?빼갈?', 'baijiu/index.html', 'baijiu'),
         ('rum', '열대의 술', 'rum/index.html', 'rum'), ('jeontongju', '한국 전통주', 'jeontongju/index.html', 'jeontongju'), ('vodka', '보드카 전쟁', 'vodka/index.html', 'vodka'),
         ('brandy', '브랜디와 코냑', 'brandy/index.html', 'brandy'), ('gin', '진과 리큐르', 'gin/index.html', 'gin')]
WINE = [('france', '프랑스'), ('italy', '이탈리아'), ('spain', '스페인'), ('usa', '미국'), ('chile', '칠레'), ('argentina', '아르헨티나'), ('oceania', '호주·뉴질랜드'), ('others', '그 외')]
WHISKY = [('scotland', '스코틀랜드'), ('ireland', '아일랜드'), ('usa', '미국'), ('japan', '일본'), ('taiwan', '대만'), ('india', '인도'), ('korea', '한국'), ('others', '그 외')]
BEER = [('index', '맥주의 세계'), ('genealogy', '한일 맥주 계보도'), ('origin', '수입맥주 원산지')]
INSIDE = {'whisky/speyside.html': ('scotland.html', '스코틀랜드'),        # 딸린 쪽: 길잡이와 따라다니는 차례에 돌아가는 단추
          'beer/genealogy.html': ('index.html', '맥주의 세계'), 'beer/origin.html': ('index.html', '맥주의 세계')}
SHORT = {'고체 발효': '발효', '시루 증류': '증류', '도기 저장': '저장', '기후와 시간': '시간', '술의 재료': '재료', '알코올의 탄생': '발효', '도수 올리기': '증류', '풍미와 부드러움': '숙성',
         '1차 증류': '첫 증류', '2차 증류': '재증류', '참나무통': '통', '짜기·발효': '발효', '두 번 증류': '증류', '연속식 증류': '증류'}   # 폰의 한 줄 순서 그림에 쓰는 짧은 이름
UP_CSS = '''
.toc .up{padding:8px 14px 8px 11px;border:0;border-radius:99px;background:var(--tint2);color:var(--ink);font-weight:600;font-size:var(--t2);text-decoration:none;white-space:nowrap}
.toc-r.u{padding-left:max(20px,env(safe-area-inset-left))}
.toc .up{flex:none;margin:0 6px 0 0}
.toc .up:hover{background:var(--tint)}
.hero .crumb{margin-bottom:8px}
.crumb .up{margin-left:3px;padding:6px 14px;border-radius:99px;background:rgba(255,255,255,.8);color:var(--ink);font-weight:600}
.toc .up+.wrap{padding-left:4px}
.toc .up+.wrap a:first-child{margin-left:0}
'''
W_SCENE = {'usa': 'w-usa', 'japan': 'w-japan', 'korea': 'w-korea', 'others': 'w-others'}

import ja, note, photos, plain as flat, run_icons, toc as index, wrap
from skin_pages import ICON, SUBS, OPEN, FOLD, CROP, WORD          # 페이지마다의 한 줄 소개와 예외


def scene_of(path):
    d, fn = path.split('/') if '/' in path else ('', path)
    k = fn[:-5]
    if d == 'whisky' and k != 'index':
        return W_SCENE.get(k, k)
    if d == 'wine' and k != 'index':
        return k
    return d or 'home'


# ── 글자 다듬기 ─────────────────────────────────────────
def svg_skin(s):
    """그림 속 글자: 굵기 두 단계, 고정폭 글꼴과 명조 없앰, 너무 작은 글자 키움."""
    s = re.sub(r'font-weight="(\d+)"', lambda m: f'font-weight="{600 if int(m.group(1)) >= 650 else 400}"', s)
    s = re.sub(r' font-family="[^"]*"', '', s)
    s = re.sub(r'font-size="([\d.]+)"', lambda m: 'font-size="%s"' % (m.group(1) if float(m.group(1)) >= 11 else '11' if float(m.group(1)) >= 9.4 else m.group(1)), s)
    s = re.sub(r' letter-spacing="[^"]*"', '', s)
    s = re.sub(r'(<rect [^>]*rx="[3-9]" fill=")(#[0-9A-Fa-f]{6})"', lambda m: m.group(1) + soften(m.group(2)) + '"', s)     # 막대
    s = re.sub(r'(<svg[^>]*?) style="display:block;max-width:(\d+)px[^"]*"', r'\1 style="max-width:\2px"', s, count=1)
    return bigpins(s).replace('#F7F6F1', '#FAF7F2')


PIN = re.compile(r'<circle cx="([\d.]+)" cy="([\d.]+)" r="(8.5|9|9.5)"([^>]*stroke-width="1.8"/>)<text x="[\d.]+" y="[\d.]+" font-size="([\d.]+)"')


def bigpins(s):
    """지도의 번호: 폰에서도 6과 5가 가려지도록 키움. 서로 겹치지 않을 만큼 떨어진 지도만."""
    c = [(float(m[1]), float(m[2])) for m in PIN.finditer(s)]
    if 'gmap' not in s[:300] or not c or any((a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2 < 25 ** 2 for i, a in enumerate(c) for b in c[:i]):
        return s
    def big(m):
        fs = 15 if float(m[5]) > 9 else 13
        return f'<circle cx="{m[1]}" cy="{m[2]}" r="12"{m[4]}<text x="{m[1]}" y="{float(m[2]) + fs * .36:.1f}" font-size="{fs}"'
    return PIN.sub(big, s)


def maptone(c):
    """지도와 그 범례의 칠: 순서는 그대로 두고 전체를 연하게."""
    r, g, b = art.rgb(c)
    return lt(c, .34) if (.299 * r + .587 * g + .114 * b) / 255 < .78 else c


soften = art.soften


def silo(svg):
    """나라 실루엣은 연한 톤으로."""
    return re.sub(r'fill="(#[0-9A-Fa-f]{6})"', lambda m: f'fill="{lt(m.group(1), .45)}"', svg)


def split_lead(html, limit=240):
    """아주 긴 머리글만 앞 문장까지 보이고 나머지는 접음. (보이는 글, 나머지)"""
    plain = lambda h: re.sub(r'<[^>]+>', '', h)
    if len(plain(html)) <= limit + 20:
        return html, ''
    cut = 0
    for m in re.finditer(r'(?<=[가-힣\)」\'"])\.(?=\s)', html):
        a = html[:m.end()]
        if a.count('<') and len(re.findall(r'<(?!/)[a-z]', a)) - a.count('<br') != len(re.findall(r'</', a)):
            continue
        if len(plain(a)) > limit and cut:
            break
        cut = m.end()
    return (html[:cut], html[cut:].strip()) if cut else (html, '')


def plain(h):
    return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', '', h)).strip()


def nobtn(node):
    """버튼 안에 버튼을 넣지 않도록 이름의 버튼만 벗김."""
    return re.sub(r'</?button[^>]*>', '', node.inner() if isinstance(node, El) else node)


class Page:
    def __init__(s, path, html):
        s.path, s.html = path, html
        s.dir = path.split('/')[0] if '/' in path else ''
        s.up = '../' if s.dir else ''
        s.key = path.split('/')[-1][:-5]
        s.pops, s.n, s.ids = [], 0, set()
        s.pc = '#8A5A24'
        s.root = parse(html)
        s.log = []

    # 창 하나 등록
    def pop(s, body, slug=''):
        slug = re.sub(r'[^a-z0-9]+', '-', slug.lower()).strip('-')
        if not slug or slug in s.ids:
            s.n += 1
            slug = f'{slug or "p"}-{s.n}'
        s.ids.add(slug)
        wide = ' data-w' if re.search('<table|<svg class="gmap|class="(fig|gscroll|gd|mapwrap|yr|src)', body) else ''
        s.pops.append(f'<template id="pop-{slug}"{wide}>{body}</template>')
        return slug

    # ── 낱개 조각 ───────────────────────────────────
    def clean(s, node):
        """안쪽 조각의 옛 클래스를 새 부품으로. 글은 그대로."""
        for e in [node] + list(node.walk()):
            c = e.cls
            if 'font-size' in (e.a.get('style') or ''):
                e.a.pop('style')
                e.a['class'] = 'ot'
            if 'tbl-wrap' in c:
                e.a['class'] = 'tbl'
            if 'cmp' in c:
                keep = [x for x in c if x in ('heat', 'ckt', 'show', 'fame')]
                e.a.pop('class', None)
                if keep:
                    e.a['class'] = ' '.join(keep)
            if 'ch-ot' in c:
                e.a['class'] = 'ot'
            if 'bj-hz' in c:
                e.a['class'] = 'ot'
            if e.has('ch-key', 'wk-key', 'bj-key', 'su-key'):
                e.a['class'] = 'key'
            if e.has('bj-mash', 'wk-mash'):                   # 좁은 칸의 글은 줄 아래에 다시
                for li in e.els():
                    seg = [i for i in li.find('div').els()]
                    if any(float(re.search(r'width:([\d.]+)', i.a['style']).group(1)) < 17 for i in seg):
                        li.kids.append(Raw('<small class="all">' + ', '.join(i.text() for i in seg) + '</small>'))
            if e.has('nl2', 'nl4'):
                e.a['class'] = 'nl'
            if e.tag == 'table' and e.find('tr') and len(e.find('tr').els()) >= 5:
                e.a['class'] = ((e.a.get('class') or '') + ' c5').strip()
            if e.tag == 'table' and 'style' in e.a:
                m = re.search(r'min-width:(\d+)px', e.a['style'])
                e.a['style'] = f'min-width:{min(int(m.group(1)), 620)}px' if m else e.a['style']
            if e.tag == 'i' and 'background:#' in (e.a.get('style') or '') and 'width' in e.a['style'] and '%' in e.a['style']:
                e.a['style'] = re.sub(r'background:(#[0-9A-Fa-f]{6})', lambda m: 'background:' + soften(m.group(1)), e.a['style'])
            e.kids = [Raw(svg_skin(k)) if isinstance(k, Raw) and k.svg() else k for k in e.kids]
        return node

    def graphic(s, raw, scroll=True):
        """큰 SVG: 폰에서는 읽을 수 있는 크기까지만 줄이고 옆으로 밀어 봄."""
        raw = svg_skin(raw)
        m = re.search(r'viewBox="[\d.\-]+ [\d.\-]+ ([\d.]+) ([\d.]+)"', raw)
        if not m:
            return raw
        w, h = float(m.group(1)), float(m.group(2))
        ismap = 'gmap' in raw[:300]
        fit = 'gmap fit' in raw[:300]                         # 누르는 지도: 폰에서도 한눈에 다 보이게
        if ismap:
            raw = re.sub(r'(<path[^>]*? fill=")(#[0-9A-Fa-f]{6})"', lambda m: m.group(1) + maptone(m.group(2)) + '"', raw)
        if not ismap and 'max-width' not in raw[:raw.index('>')]:
            raw = raw.replace('<svg ', f'<svg style="width:100%;max-width:{round(w)}px" ', 1)
        elif not ismap:
            raw = re.sub(r'style="max-width', 'style="width:100%;max-width', raw, count=1)
        if w > 430 and scroll and not fit:
            mw = round(min(w, 900) * .8) if not ismap else round(w * .62) if w > 640 else 0
            top = round(470 * w / h) if h else 9999                          # 폰에서 그림 하나의 키는 470px까지
            mw = min(mw, top)
            return Raw(f'<div class="gscroll{" wide" if mw > 380 else ""}" style="--mw:{mw if mw > 350 else 0}px{f";--xw:{top}px" if top < 350 else ""}">{raw}</div>')
        return Raw(raw)

    def numlist(s, ol):
        """지도 옆 번호 목록: 이름만 보이고 덧말은 접음."""
        subs, out, g, tap = [], [], s.group(), False
        for li in ol.els():
            i, sp = li.find('i'), li.find('span')
            b = sp.find('b')
            sm = sp.find('small')
            nm = re.sub(r'(</button>)\s*·\s*([^<]+)$', r'\1<small>\2</small>', b.inner() if b else sp.inner())
            if sm and sm.inner().strip() and '<button' not in nm and '<a ' not in nm:      # 이름을 누르면 덧말
                pid = s.pop(f'<div class="dlg-t"><h3>{nm}</h3></div><p>{sm.inner()}</p>')
                out.append(f'<li>{ser(i)}<span><button type="button" class="nb" data-pop="{pid}" data-g="{g}">{nm}</button></span></li>')
                tap = True
                continue
            out.append(f'<li>{ser(i)}<span>{nm}</span></li>')
            if sm and sm.inner().strip():
                subs.append(f'<li><b>{nobtn(b)}</b> {sm.inner()}</li>')
        h = f'<ol class="nl">{"".join(out)}</ol>' + ('<p class="memo">이름을 누르면 설명</p>' if tap else '')
        if subs:
            h += f'<details class="note"><summary>지도 속 이름 설명 {len(subs)}개</summary><ul>{"".join(subs)}</ul></details>'
        return h

    def notes(s, html, label='자세한 설명과 근거'):
        return f'<details class="note"><summary>{label}</summary><p>{html}</p></details>' if html.strip() else ''

    def timeline(s, ol, inner=False):
        li = ol.els()
        st = f' style="{ol.a["style"]}"' if ol.a.get('style') else ''
        ks = [ser(s.clean(x)) for x in li]
        return f'<ol class="tl"{st}>{"".join(ks)}</ol>'

    def merge_rows(s, node):
        """같은 갈래를 견주는 비율 막대 여러 줄: 줄마다 있던 범례를 하나로 모으고 값은 막대 안에."""
        rows = [k for k in node.els() if k.has('sh-row') and k.has('gr')]
        if len(rows) < 3:
            return ''
        seen = {}
        for r in rows:
            leg = r.find('.share-l')
            small = []
            for b, i in zip(leg.els(), r.find('.share').els()):
                nm, v = b.text().rsplit(' ', 1)
                if nm.endswith(' 약'):
                    nm, v = nm[:-2], '약 ' + v
                seen.setdefault(nm, ser(b.find('b')))
                w = float(re.search(r'width:([\d.]+)', i.a['style']).group(1))
                i.kids = [v] if w >= 4 + 2 * (len(v) > 3) else []
                if not i.kids:
                    small.append(f'{nm} {v}')
            if small:                                         # 너무 좁아 칸에 못 적은 값은 이름 옆에
                r.find('b').kids.append(Raw(f'<small>{", ".join(small)}</small>'))
        for r in rows:
            for e in r.walk():
                e.kids = [k for k in e.kids if not (isinstance(k, El) and k.has('share-l'))]
        return '<div class="share-l top">' + ''.join(f'<span>{b}{n}</span>' for n, b in seen.items()) + '</div>'

    def inside(s, node):
        """도표 몸통 안의 것들을 새 부품으로 바꾼 HTML."""
        out, run = [s.merge_rows(node)], []
        for j, k in enumerate(node.kids):
            if isinstance(k, El) and k.has('tile'):                       # 짧은 사실 묶음
                run.append(k)
                nx = next((x for x in node.kids[j + 1:] if isinstance(x, El)), None)
                if not (nx is not None and nx.has('tile')):
                    out.append(s.tiles(run))
                    run = []
                continue
            if isinstance(k, Raw):
                out.append(s.graphic(k) if k.svg() else k)
            elif not isinstance(k, El):
                out.append(k)
            elif k.has('mapbox'):
                out.append(s.mapbox(k))
            elif k.has('flow') and k.find('.fl') and k.find('ol'):
                out.append(s.flow(k))
            elif k.has('bandbox'):
                out.append(s.band(k))
            elif k.has('mk') and k.a.get('data-run'):
                out.append(s.mkrun(k))
            elif k.has('stages'):
                ks = [x for x in node.els() if x.has('stages')]
                out.append(s.stages(k, max(len(x.els()) for x in ks)) + ('<p class="memo onph">칸을 누르면 설명</p>' if k is ks[-1] else ''))
            elif k.has('nl'):
                out.append(s.numlist(k))
            elif k.has('treebox'):                            # 나무 그림: 넓은 화면용과 폰용
                out += [f'<div class="{t}">{s.graphic(next(x for x in k.kids if isinstance(x, Raw) and t in x[:60]), t == "tree-w")}</div>' for t in ('tree-w', 'tree-t')]
            elif k.has('mscroll', 'wk-wheel', 'su-pairs', 'narrow'):
                out.append(s.inside(k))
            elif k.has('map-hint'):
                continue
            elif k.has('note'):
                out.append(s.notes(k.inner()) if len(k.text()) > 70 else f'<p class="memo">{k.inner()}</p>')
            elif k.has('mythbox'):
                out.append(s.fold(*s.box(k)))
            elif k.has('tl'):
                out.append(s.timeline(k, True))
            elif k.has('g2', 'g3', 'stk', 'wk-side') or (k.tag == 'div' and not k.cls):
                out.append(s.inside(k))
            elif k.has('fc-w'):
                out.append(s.winelist(k))
            elif k.tag == 'p' and not k.cls and len(k.text()) > 80 and (node.find('.nl') or any(isinstance(x, Raw) and 'gmap' in x[:300] for x in node.kids)):
                out.append(s.notes(k.inner()))
            elif k.has('chart'):
                t, sub, body, note, _ = s.chart(k)
                out.append(f'<figure class="fig"><figcaption><b>{t}</b>{f"<span>{sub}</span>" if sub else ""}</figcaption>{body}{s.notes(note)}</figure>')
            else:
                out.append(ser(s.clean(k)))
        return ''.join(out)

    def mapbox(s, box):
        g = box.find('.mapgrid')
        rest = ''
        if g:
            a, b = g.els()[:2]
            side = s.inside(b)
            rest = s.inside(El('div', {}, [k for k in box.kids if k is not g]))
            tall = ' tall' if g.has('tall') else ''
            h = f'<div class="mapwrap side{tall}"><div>{s.inside(a)}</div><div>{side}</div></div>{rest}'
        else:
            h = f'<div class="mapwrap"><div>{s.inside(box)}</div></div>'
        return re.sub(r'(--c:|background:)(#[0-9A-Fa-f]{6})', lambda m: m.group(1) + maptone(m.group(2)), h)

    def box(s, k):
        b = k.els()[0]
        rest = El('div', {}, [x for x in k.kids if x is not b])
        return b.inner(), '', s.inside(rest)

    def fold(s, title, sub, body, id=''):
        i = f' id="{id}"' if id else ''
        return f'<details class="fold"{i}><summary><b>{nobtn(title)}</b>{f"<span>{nobtn(sub)}</span>" if sub else ""}</summary><div class="in">{body}</div></details>'

    def chart(s, k):
        cap = k.find('figcaption')
        t = cap.find('b')
        sub = cap.find('span')
        note = [x for x in k.els() if x.has('note')]
        rest = El('div', {}, [x for x in k.kids if x is not cap and x not in note])
        html = ''.join(ser(x) if isinstance(x, El) else x for x in rest.kids)
        isvis = bool(re.search(r'<svg|class="hb|class="share|class="ag|class="dg|class="flow|class="mk|class="wk-mash|class="bj-mash|class="su-|class="bshape|class="sp"|class="picrow|class="cut3|class="stave|class="stages|class="fork|class="cells|class="nest|class="axis|class="bandbox|class="chem', html))
        return (t.inner(), sub.inner() if sub else '', s.inside(rest), '<br>'.join(x.inner() for x in note), isvis)

    def winelist(s, w):
        h = w.find('.fc-wh')
        return (f'<p class="wl-t">{h.inner()}</p>' if h else '') + f'<ul class="wl">{w.find("ul").inner()}</ul>'

    # ── 카드 ────────────────────────────────────────
    def card(s, k, fallback, used=None):
        """갈래 카드 하나 → (버튼 HTML)."""
        c = k.var('fc') or k.var('c') or s.pc
        h3 = k.find('h3')
        no = k.find('.fc-no') or k.find('.k') or k.find('.n')
        line = k.find('.fc-line') or k.find('.l') or k.find('.q')
        flag = k.find('.fc-flag')
        icon = next((x for e in [k] + list(k.walk()) for x in e.kids if isinstance(x, Raw) and x.svg()), None)
        words = [x.text() for x in (h3, line, no) if x]
        pic = art.wineglass(h3.text()) if icon and 'glass' in icon[:200] else silo(icon) if icon and 'sil' in icon[:200] else (svg_skin(icon) if icon else art.picto(ICON.get(h3.text().strip()) or words, c, fallback, used))
        body = []
        for e in k.els():
            if e.has('fc-top'):
                continue
            if e in (h3, no, line, flag):
                continue
            if e.has('fc-spec'):
                body.append('<dl class="kv">' + e.inner() + '</dl>')
            elif e.has('fc-desc', 'd', 'ar') or (e.tag == 'p' and not e.cls):
                body.append(f'<p>{e.inner()}</p>')
            elif e.has('fc-note'):
                body.append(f'<p class="src-n">{e.inner()}</p>')
            elif e.has('en'):
                body.insert(0, f'<p class="en">{e.inner()}</p>')
            elif e.has('fc-w'):
                body.append(s.winelist(e))
            elif e.has('fc-chips'):
                body.append(f'<div class="chips">{e.inner()}</div>')
            elif e.tag == 'ul':
                body.append('<ul class="wl">' + e.inner() + '</ul>')
            else:
                body.append(s.inside(El('div', {}, [e])))
        if no and re.fullmatch(r'[^가-힣]*[A-Z][^가-힣]*', no.text() or ''):       # 로마자 이름표는 창 안에서만
            no_tile = None
        else:
            no_tile = no
        head = (f'{f"<p class=no>{nobtn(no)}</p>" if no_tile and no.text() else ""}<h3>{nobtn(h3)}</h3>' + (f'<p>{nobtn(line)}</p>' if line and line.text() else ''))
        st = f' style="--pc:{c}"'
        if not body:
            return f'<div class="card"{st}>{pic}<div>{head}</div></div>', ''
        tid = k.a.get('id', '')
        pid = s.pop(f'<div class="dlg-h">{COPY}<div>{f"<p class=pl>{no.inner()}</p>" if no and no.text() else ""}<h3>{h3.inner()}</h3>{f"<p class=ln>{line.inner()}</p>" if line and line.text() else ""}{f"<p class=pl>{flag.inner()}</p>" if flag else ""}</div></div>' + ''.join(body), tid or '')
        at = f' data-at="{tid}"' if tid else ''
        return f'<button type="button" class="card" data-pop="{pid}"{at}{st}>{pic}<div>{head}</div></button>', pid

    def cards(s, items, fallback='hill', cls=''):
        used = set()
        o = [s.card(k, fallback, used)[0] for k in items]
        n = len(o)
        if n >= 6 and all('class="card"' in x for x in o):
            long = max(len(plain(x)) for x in o) > 26
            return f'<div class="cards mini{" m2" if long else ""}{cls}" style="--n:{n if n < 7 else (n + 1) // 2 if n < 13 else 6}">{"".join(o)}</div>'
        return f'<div class="cards{" k3" if n % 3 == 0 else " k4" if n in (2, 4) else ""}{cls}">{"".join(o)}</div>'

    def tiles(s, run):
        """짧은 사실 묶음. 이 쪽 안의 나라로 가는 것은 실루엣과 함께."""
        if run[0].tag == 'a':
            o = []
            for a in run:
                sil = next((x for x in a.kids if isinstance(x, Raw)), '')
                o.append(f'<a class="card" href="{a.a["href"]}" style="--pc:{a.var("pc") or s.pc}">{silo(sil) or art.picto("세계", a.var("pc") or s.pc)}<div><h3>{a.find("strong").inner()}</h3><p>{a.find("p").inner()}</p></div></a>')
            return f'<div class="cards{" k3" if len(o) % 3 == 0 else " k4"}">{"".join(o)}</div>'
        o = []
        for t in run:
            b = t.find('b')
            lab = re.sub(r'^[^가-힣]*· ', '', b.inner()) if re.search('[가-힣]', b.text()) else b.inner()
            o.append(f'<li><small>{lab}</small><b>{t.find("strong").inner()}</b><p>{t.find("p").inner()}</p></li>')
        return f'<ul class="facts">{"".join(o)}</ul>'

    # ── 한 줄 순서 그림: 칸 수만큼 똑같이 나누고, 이름은 줄을 바꾸지 않음 ──
    def run(s, its, g, n=0):
        """its: (이름, 작은 글, 그림, 창의 글, 강조)"""
        o = ''
        for a, sm, pic, body, on in its:
            c = ' class="on"' if on else ''
            t = f'{pic}<b>{a}</b>{f"<small>{sm}</small>" if sm else ""}'
            o += f'<li><button type="button"{c} data-pop="{s.pop(body)}" data-g="{g}">{t}</button></li>' if body else f'<li><div{c}>{t}</div></li>'
        return f'<ol class="run" style="--n:{n or len(its)}">{o}</ol>'

    def group(s):
        s.g = getattr(s, 'g', 0) + 1
        return f'run{s.g}'

    def flow(s, k):
        h, tap = '', False
        for f in k.els():
            name, lis, c = f.els()[0], f.els()[1].els(), f.var('c') or s.pc
            its = []
            for i, li in enumerate(lis):
                ic = li.find('i')
                if ic:
                    tap = True
                    d = li.find('p').inner()
                    its.append((li.find('b').inner(), '', art.picto(ic.text(), c, 'drop'), f'<div class="dlg-h">{COPY}<div><p class="pl">{name.inner()}, {i + 1}번째</p><h3>{li.find("h4").inner()}</h3></div></div>' + (f'<p>{d}</p>' if d else ''), li.has('on')))
                else:
                    its.append((li.find('b').inner(), li.find('small').inner(), '', '', li.has('on')))
            h += f'<div class="fl" style="--c:{c}"><b>{name.inner()}</b>{s.run(its, s.group())}</div>'
        return f'<div class="flow">{h}{"<p class=memo>칸을 누르면 설명</p>" if tap else ""}</div>'

    def band(s, k):
        """정도를 나타내는 가로 띠. 칸에 창의 글(template)이 있으면 단추로."""
        g, tap = s.group(), False
        for li in k.find('.bd').els():
            t = next((x for x in li.kids if isinstance(x, Raw)), None)
            if t is None:
                li.kids = [El('div', {}, li.kids)]
                continue
            tap = True
            li.kids = [El('button', {'type': 'button', 'data-pop': s.pop(re.sub(r'^<template[^>]*>|</template>$', '', t)), 'data-g': g}, [x for x in li.kids if x is not t])]
        return ser(k) + ('<p class="memo">칸을 누르면 설명</p>' if tap else '')

    def mkrun(s, k):
        """그림이 있는 만드는 순서: 한 줄에는 그림과 짧은 이름, 창 안에 큰 그림과 글."""
        names, lis, c = [x.split(':') for x in k.a['data-run'].split(',')], k.els(), k.var('c') or s.pc
        its = []
        for (n, ic), li in zip(names, lis):
            raw = next(x for x in li.kids if isinstance(x, Raw))
            pic, b, i = svg_skin(raw), li.find('b'), li.find('i')
            its.append((n, '', run_icons.icon(ic, c), f'<h3>{b.inner().replace(ser(i), "")}</h3><div class="pics">{pic}</div><p>{li.els()[-1].inner()}</p>', li.has('key')))
        rest = ''.join(f'<p class="memo"><b>{li.find("b").inner().replace(ser(li.find("i")), "")}</b>. {li.els()[-1].inner()}</p>' for li in lis[len(names):])
        return f'<div class="flow" style="--c:{k.var("c") or s.pc}">{s.run(its, s.group())}<p class="memo">칸을 누르면 설명</p>{rest}</div>'

    def stages(s, k, n):
        """넓은 화면은 그림과 글을 그대로, 폰은 한 줄에 그림과 짧은 이름. 누르면 설명."""
        g, o = s.group(), ''
        for li in k.els():
            pic = next(x for x in li.kids if isinstance(x, Raw))
            d = li.find('div')
            a, t, sm = d.find('b').inner(), d.find('span').inner(), d.find('small')
            sm = sm.inner() if sm else ''
            pid = s.pop(f'<div class="dlg-h">{COPY}<div><h3>{a}</h3>{f"<p class=ln>{t}</p>" if t else ""}</div></div>' + (f'<p>{sm}</p>' if sm else ''))
            o += (f'<li><button type="button" data-pop="{pid}" data-g="{g}">{pic}<span class="tx"><b><i class="lg">{a}</i><i class="sh">{SHORT.get(a, a)}</i></b>'
                  f'<span>{t}</span>{f"<small>{sm}</small>" if sm else ""}</span></button></li>')
        return f'<ol class="stages tap" style="--n:{len(k.els())};--m:{n}">{o}</ol>'

    def steps(s, ol):
        """차례대로 가는 단계: 그림과 이름, 누르면 설명."""
        o, used = [], set()
        lis = [x for x in ol.els()]
        for li in lis:
            a = li.find('a')
            box = a if a and a.has() is False and a.find('h3') else li
            src = El('li', dict(li.a), box.kids if box is not li else li.kids)
            if a and a is box:
                src.a['style'] = a.a.get('style', '')
            div = src.find('div')
            if div and div.find('h3'):
                src.kids = [k for k in src.kids if k is not div] + div.kids
            c = src.var('c') or s.pc
            h3, n, q = src.find('h3'), src.find('.n'), src.find('.q')
            icon = next((x for x in src.kids if isinstance(x, Raw)), None)
            ps = [e for e in src.els() if e.tag == 'p' and e not in (n, q)]
            ov = ICON.get(h3.text().strip())
            pic = art.picto(ov, c, 'drop') if ov else svg_skin(icon) if icon else art.picto([h3.text(), q.text() if q else ''], c, 'drop', used)
            go = f'<a class="go" href="{a.a["href"]}">{h3.inner()} 구역으로</a>' if a and a is box else ''
            pid = s.pop(f'<div class="dlg-h">{COPY}<div>{f"<p class=pl>{n.inner()}</p>" if n else ""}<h3>{h3.inner()}</h3>{f"<p class=ln>{q.inner()}</p>" if q else ""}</div></div>' + ''.join(f'<p>{p.inner()}</p>' for p in ps) + go)
            o.append(f'<li><button type="button" class="card" data-pop="{pid}" style="--pc:{c}">{pic}<div><h3><i class="lg">{h3.inner()}</i><i class="sh">{SHORT.get(h3.text().strip(), h3.inner())}</i></h3>{f"<p>{q.inner()}</p>" if q else ""}</div></button></li>')
        n = len(o)
        return f'<ol class="cards steps" style="--n:{n if n < 8 else (n + 1) // 2}">{"".join(o)}</ol><p class="memo onph">칸을 누르면 설명</p>'

    def recipes(s, ul):
        o = []
        for li in ul.els():
            b, ot, sp, sm = li.find('b'), li.find('.ch-ot'), li.find('span') if not li.find('.ch-ot') else [x for x in li.all('span') if not x.has('ch-ot')][0], li.find('small')
            t = sp.text() + b.text()
            kind = 'martini' if any(k in t for k in ('마티니', '코스모', '사이드카', '김렛', '마가리타', '다이키리', '알렉산더', '맨해튼')) else 'tall' if any(k in t for k in ('토닉', '콜린스', '피즈', '하이볼', '소다', '콜라', '진저', '모히토', '선라이즈', '팔로마', '주스', '뮬')) else 'champ' if '샴페인' in t or '스파클링' in t else 'rocks'
            col = '#C2503E' if any(k in t for k in ('캄파리', '토마토', '크랜베리', '체리')) else '#8A5A34' if any(k in t for k in ('커피', '콜라', '깔루아')) else '#E3A93C' if any(k in t for k in ('위스키', '코냑', '브랜디', '럼', '오렌지')) else '#DDE6B8'
            pic = f'<svg class="pic" viewBox="0 0 80 80" aria-hidden="true">{art.cup_at(40, 74, 62, kind, col)}</svg>'
            pid = s.pop(f'<div class="dlg-h">{COPY}<div><h3>{b.inner()}</h3>{f"<p class=en>{ot.inner()}</p>" if ot else ""}</div></div><p>{sp.inner()}</p>' + (f'<p class="src-n">{sm.inner()}</p>' if sm else ''))
            o.append(f'<button type="button" class="card" data-pop="{pid}">{pic}<div><h3>{b.inner()}</h3></div></button>')
        return f'<div class="cards mini" style="--n:{len(o) if len(o) < 7 else (len(o) + 1) // 2}">{"".join(o)}</div>'

    # ── 진열장 ──────────────────────────────────────
    def shelf(s, wis, label=''):
        o = []
        for k in wis.els():
            h4, en, pl = k.find('h4'), None, None
            head = k.find('.wi-h')
            en, pl = head.find('i'), head.find('span')
            c = k.var('fc') or s.pc
            facts = [(d.find('dt').text(), d.find('dd')) for d in k.find('.wi-f').els()]
            ft = {a: b.text() for a, b in facts}
            pic = art.bottle_svg(**look(s, h4.text(), en.text() if en else '', pl.text() if pl else '', ft, c, k))
            g = k.find('.wi-g')
            body = (f'<div class="dlg-h">{COPY}<div><h3>{h4.inner()}</h3>{f"<p class=en lang=und>{en.inner()}</p>" if en else ""}{f"<p class=ln>{pl.inner()}</p>" if pl else ""}</div></div>'
                    + (s.inside(g).replace('class="wi-b"', 'class="memo"') if g else '')
                    + '<dl class="kv">' + ''.join(f'<div><dt>{a}</dt><dd>{b.inner()}</dd></div>' for a, b in facts) + '</dl>')
            pid = s.pop(body, en.text() if en else '')
            o.append(f'<li><button type="button" class="bt" data-pop="{pid}" data-at="{pid}"><span class="stand">{pic}</span><b>{nobtn(h4)}</b></button></li>')
        n = len(o)
        return (f'<div class="shelf-h"><span>{label or "병을 누르면 설명"}</span><span>{n}병</span></div><ul class="shelf{" rail" if n > 3 else ""}">{"".join(o)}</ul>')

    # ── 구역 ────────────────────────────────────────
    FLAT = ('g2', 'g3', 'g4', 'br-two', 'gn-two', 'vd-two', 'rm-two', 'jt-two', 'stk')

    def flat(s, kids):
        for k in kids:
            if isinstance(k, El) and (k.has(*s.FLAT) or (k.tag == 'div' and not k.cls and not k.a.get('id'))):
                yield from s.flat(k.kids)
            elif isinstance(k, El) or (isinstance(k, Raw)) or k.strip():
                yield k

    def listed(s, name, t):
        t = plain(t)
        return any(t.startswith(x) for x in name.get(s.path, ()))

    def section(s, sec):
        sid = sec.a.get('id', '')
        out, opens, folds = [], [], []
        state = {'vis': False}

        def flush():
            out.extend(opens)
            if folds:
                out.append('<div class="folds">' + ''.join(folds) + '</div>')
            opens.clear(), folds.clear()
            state['vis'] = False
        kids = list(s.flat(sec.kids))
        has_one = any(isinstance(k, El) and k.has('wk-one', 'bj-one', 'nh-one', 'ch-one', 'su-one') for k in kids)
        run, one, under = [], False, ''
        for j, k in enumerate(kids):
            if isinstance(k, El) and k.has('tile'):
                run.append(k)
                nx = kids[j + 1] if j + 1 < len(kids) else None
                if not (isinstance(nx, El) and nx.has('tile') and nx.tag == k.tag):
                    opens.append(s.tiles(run))
                    run = []
                continue
            if isinstance(k, Raw):
                opens.append(f'<div class="fig">{s.graphic(k)}</div>' if k.svg() else k)
            elif not isinstance(k, El):
                opens.append(k)
            elif k.has('sec-h'):
                out.append(f'<h2>{k.find("h2").inner().replace(" — ", ": ")}</h2>')
            elif k.has('sec-lead'):
                if has_one:                                   # 한 줄 정의가 있는 구역은 그 상자 바로 아래에
                    under = f'<p class="lead">{k.inner()}</p>'
                    if one:
                        opens.append(under)
                        under = ''
                    continue
                a, b = split_lead(k.inner())
                opens.append(f'<p class="lead">{a}</p>')
                if b:
                    folds.append(s.fold('조금 더 읽기', '', f'<p>{b}</p>'))
            elif k.has('sub-h') or k.has('maker'):
                flush()
                h = k.find('h3') or k
                sm = h.find('small')
                if sm:
                    h.drop(sm)
                i = f' id="{k.a["id"]}"' if k.a.get('id') else ''
                p = k.find('p') if k.has('maker') else None
                out.append(f'<h3 class="sub"{i}>{h.inner()}{f"<small>{sm.inner()}</small>" if sm else ""}</h3>' + (f'<p class="lead">{p.inner()}</p>' if p else ''))
            elif k.has('chart'):
                t, sub, body, note, vis = s.chart(k)
                cid = k.a.get('id', '')
                op = s.listed(OPEN, t) or (vis and not state['vis'] and not s.listed(FOLD, t))
                if op:
                    state['vis'] = True
                    opens.append(f'<figure class="fig"{f" id={cid}" if cid else ""}><figcaption><b>{t}</b>{f"<span>{sub}</span>" if sub else ""}</figcaption>{body}{s.notes(note)}</figure>')
                else:
                    folds.append(s.fold(t, sub, body + (f'<p class="memo">{note}</p>' if note else ''), cid))
            elif k.has('mythbox'):
                folds.append(s.fold(*s.box(k)))
            elif k.has('fcards', 'su-3', 'vgrid'):
                opens.append(s.cards([e for e in k.els()], 'vista' if s.dir == 'wine' else 'hill'))
            elif k.has('wis'):
                opens.append(s.shelf(k))
            elif k.has('wk-steps', 'bj-steps', 'nh-steps', 'ch-steps', 'su-steps'):
                opens.append(s.steps(k))
            elif k.has('ch-rules', 'bj-rules'):
                for li in k.els():
                    b = li.find('b')
                    folds.append(s.fold(b.inner(), '', '<p>' + ''.join(ser(x) for x in li.kids if x is not b) + '</p>'))
            elif k.has('ch-rcp'):
                opens.append(s.recipes(k))
            elif k.has('wk-one', 'bj-one', 'nh-one', 'ch-one', 'su-one'):
                opens.append(f'<p class="one">{k.inner()}</p>' + under)
                one, under = True, ''
            elif k.has('vd-q'):
                opens.append(f'<blockquote class="quote">{k.inner()}</blockquote>')
            elif k.has('mapbox'):
                opens.append(f'<div class="fig">{s.mapbox(k)}</div>')
                state['vis'] = True
            elif k.has('tbl-wrap') and k.find('.show'):       # 접지 않고 바로 보이는 표
                opens.append(ser(s.clean(k)))
            elif k.has('tbl-wrap'):
                heads = [t.text() for t in k.find('thead').all('th') if t.text()] if k.find('thead') else []
                folds.append(s.fold('표로 보기', ', '.join(heads), ser(s.clean(k))))
            elif k.has('tl'):
                opens.append(s.timeline(k))
            elif k.has('note'):
                (opens if len(k.text()) <= 90 else folds).append(f'<p class="memo">{k.inner()}</p>' if len(k.text()) <= 90 else s.fold('덧붙임', '', f'<p>{k.inner()}</p>'))
            elif k.has('cstrip'):
                opens.append(s.strip(k))
            elif k.has('door'):                               # 딸린 쪽으로 가는 큰 문 하나
                h = k.a['href']
                opens.append(f'<a class="door" href="{h}">{thumb(scene_of(s.dir + "/" + h), s.up)}<span><strong>{k.find("h3").inner()}</strong><span>{k.find("p").inner()}</span><b class="door-go">{k.find("b").inner()}</b></span></a>')
            elif k.has('kj', 'cgrid', 'wk-next', 'bj-next', 'nh-next', 'ch-next', 'su-next'):
                opens.append(s.links(k))
            elif k.has('flow', 'mk'):
                opens.append(s.inside(El('div', {}, [k])))
            elif k.has('eq'):
                opens.append(ser(k))
            elif k.has('kor'):
                t, p = k.find('h3'), k.find('p')
                folds.append(s.fold(t.inner(), k.find('.k').inner(), f'<p>{p.inner()}</p>' + ser(s.clean(k.find('.hb'))) + ''.join(f'<p class="memo">{x.inner()}</p>' for x in k.walk() if x.has('note'))))
            else:
                s.log.append('.'.join(k.cls) or k.tag)
                opens.append(s.inside(El('div', {}, [k])))
        flush()
        return f'<section class="sec" id="{sid}">{"".join(out)}</section>'

    def strip(s, k):
        its = k.all('a')
        cap = k.find('.cs-cap')
        g = ''.join(f'<span class="cs-item">{next(x for x in a.kids if isinstance(x, Raw))}</span>' for a in its)
        n = ''.join(f'<span>{a.find("span").inner()}<small>{a.find("small").inner()}</small></span>' for a in its)
        # 폰에서 두 줄이 되므로 잔과 이름을 다섯씩 묶음
        half = len(its) // 2
        f = lambda a: ''.join(f'<span class="cs-item">{next(x for x in e.kids if isinstance(x, Raw))}</span>' for e in a)
        h = lambda a: ''.join(f'<span>{e.find("span").inner()}<small>{e.find("small").inner()}</small></span>' for e in a)
        return f'<div class="fig glasses"><p class="cs-cap">{cap.inner()}</p><div class="cs-2">' + ''.join(f'<div><div class="cs-row">{f(p)}</div><div class="cs-names">{h(p)}</div></div>' for p in (its[:half], its[half:])) + '</div></div>'

    def links(s, k):
        """다른 쪽으로 가는 카드: 그 쪽의 풍경을 작게."""
        o = []
        for a in k.els():
            href = a.a.get('href', '')
            h = a.find('h3') or a.find('strong')
            p = a.find('p') if not a.has('kjc') else None
            if a.tag != 'a':
                s.log.append('link:' + '.'.join(a.cls))
                continue
            href = beer_link(href, s.up)
            tgt = href.split('#')[0]
            path = (tgt[3:] if tgt.startswith('../') else (s.dir + '/' + tgt if s.dir else tgt)) if tgt else ''
            desc = ''
            if a.has('kjc'):
                tags = [t.text() for t in a.find('.tags').els()] if a.find('.tags') else []
                desc = ', '.join(tags) or (a.find('p').text() if a.find('p') else '')
            else:
                ps = [x for x in a.walk() if x.tag == 'p' and not x.has('k')]
                desc = ps[0].inner() if ps else ''
            i = f' id="{a.a["id"]}"' if a.a.get('id') else ''
            if path and scene_of(path) in scenes.S:
                o.append(f'<a class="land" href="{href}"{i}>{thumb(scene_of(path), s.up)}<strong>{h.inner()}</strong><span>{desc}</span></a>')
            else:
                raw = next((x for e in [a] + list(a.walk()) for x in e.kids if isinstance(x, Raw)), None)
                o.append(f'<a class="card" href="{href}"{i} style="--pc:{a.var("pc") or a.var("c") or s.pc}">{(silo(raw) if raw and 'sil' in raw[:200] else raw) or art.picto(h.text(), s.pc)}<div><h3>{h.inner()}</h3><p>{desc}</p></div></a>')
        return f'<div class="{("lands few" if len(o) < 5 else "lands many" if len(o) > 8 else "lands") if "class=land" in o[0].replace(chr(34), "") else "cards k3" if len(o) % 3 == 0 else "cards"}">{"".join(o)}</div>'

    # ── 페이지 ──────────────────────────────────────
    def build(s):
        r = s.root
        meta = lambda n: next((e.a['content'] for e in r.all('meta') if e.a.get('name') == n), '')
        title = r.find('title').inner()
        st = r.find('body').a.get('style', '')
        m = re.search(r'--pc:\s*(#[0-9A-Fa-f]{6})', st)
        s.pc = m.group(1) if m else '#7B1E3A' if s.dir == 'wine' else s.pc
        s.ids |= {i[4:] for k in r.find('body').kids if isinstance(k, Raw) and k.startswith('<template') for i in re.findall(r'id="(pop-[^"]+)"', k[:k.index('>')])}
        wrap = r.find('.wrap')
        hero = wrap.find('.phero')
        facts = [(d.find('dt'), d.find('dd')) for d in hero.find('.ph-facts').els()]
        toc = [(a.a['href'], re.sub(r'^\d\d ', '', a.text())) for a in wrap.find('.toc').els()]
        body = ''.join(s.section(x) for x in wrap.els() if x.tag == 'section' and x.a.get('id') != 'sources')
        src = next((x for x in wrap.els() if x.a.get('id') == 'sources'), None)
        srch = ''
        if src:
            ol, ld = src.find('ol'), src.find('.sec-lead')
            srch = ('<section class="sec" id="sources"><h2>출처</h2><div class="folds">' + s.fold(f'근거 자료 {len(ol.els())}건', '제목을 누르면 원문', (f'<p>{ld.inner()}</p>' if ld else '') + f'<ol class="src">{ol.inner()}</ol>') + '</div></section>')
        foot = wrap.find('.sitefoot').els()[-1].inner()
        pops = [k for k in r.find('body').kids if isinstance(k, Raw)]
        old = []
        for k in pops:
            if k.startswith('<template'):
                old.append(s.oldpop(k))
            elif 'symbol' in k:
                old.insert(0, k)
        h1 = hero.find('h1').inner()
        h1 = re.sub(r'</?em>', '', h1)
        if '<br>' in h1 or '<br/>' in h1:                    # 앞말은 작게, 이름은 크게
            a, b = re.split(r'<br ?/?>', h1, maxsplit=1)
            h1 = f'<small>{a}</small> {b}'
        return page(s, title=title, search=meta('claude:search'), h1=h1, sub=SUBS.get(s.path) or hero.find('.sub').inner(), facts=facts, toc=toc, body=body + srch, foot=foot, pops=''.join(s.pops) + ''.join(old))

    def oldpop(s, raw):
        """증류소·메이커 설명 창을 새 틀로."""
        t = parse(raw[raw.index('>') + 1:raw.rindex('</template>')])
        i = re.search(r'id="([^"]+)"', raw).group(1)
        s.ids.add(i[4:])
        pics = ''.join(svg_skin(k) for k in t.find('.pop-pics').kids if isinstance(k, Raw))
        return (f'<template id="{i}"><div class="dlg-h" style="grid-template-columns:1fr"><div><p class="pl">{t.find(".pop-k").inner()}</p><h3>{t.find("h3").inner()}</h3><p class="en">{t.find(".pop-en").inner()}</p></div></div>'
                f'<div class="pics">{pics}</div><dl class="kv">{t.find(".pop-dl").inner()}</dl><p class="src-n">{t.find(".pop-src").inner()}</p></template>')


def beer_link(h, up):
    h = h.replace('genealogy/beer-genealogy.html', 'genealogy.html').replace('origin/korea-import-beer.html', 'origin.html')
    return h.replace('https://skda0228.github.io/beer/', up + 'beer/index.html') if h == 'https://skda0228.github.io/beer/' else h.replace('https://skda0228.github.io/beer/', up + 'beer/')


def thumb(name, up='../', draw=False):
    return (not draw and photos.thumb(name, up)) or f'<img class="scene" src="{up}img/{name}-s.svg" alt="" width="480" height="360" loading="lazy">'


def assets(root):
    """모든 쪽이 함께 쓰는 파일: 스타일, 스크립트, 풍경 그림."""
    os.makedirs(os.path.join(root, 'img'), exist_ok=True)
    out = {'skin.css': CSS, 'skin.js': JS}
    out['img/strip.svg'] = xml(scenes.svg('home', crop=(0, 0, 1200, 148)), 1200, 148)      # 첫 화면의 얇은 띠
    for n in scenes.S:
        if n == 'home':
            continue
        if n == 'sul':                                                                    # 첫 화면의 첫 카드에서만 쓰는 큰 그림
            out[f'img/{n}.svg'] = xml(scenes.svg(n), 1200, 420)
        out[f'img/{n}-b.svg'] = xml(*scenes.band(n))                                       # 쪽 머리의 얇은 띠
        out[f'img/{n}-s.svg'] = xml(scenes.svg(n, crop=CROP.get(n, (330, 60, 480, 360))), 480, 360)
    for k, v in out.items():
        open(os.path.join(root, k), 'w', encoding='utf-8').write(v)
    return out


def xml(svg, w, h):
    return re.sub(r'^<svg class="[^"]*"', f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}"', svg).replace(' preserveAspectRatio="xMidYMax slice"', '', 1).replace(' aria-hidden="true"', '')


# ── 병의 생김새 ─────────────────────────────────────────
def pick(seq, key):
    return seq[zlib.crc32(key.encode()) % len(seq)]


WCAP = ['#3B2F28', '#2F3E52', '#6A2A2A', '#4A5A45', '#5A4632']


def look(pg, name, en, place, ft, c, node):
    """갈래에 맞는 일반적인 병 모양과 술 색. 특정 상표의 병을 옮기지 않음."""
    allt = ' '.join([name, place] + list(ft.values()))
    if pg.dir == 'whisky':
        cask = ft.get('통', '') + ft.get('원액', '')
        liq = '#C9822F'
        if '피트' in allt and '셰리' not in cask:
            liq = '#D8AE58'
        elif '새' in cask and '오크' in cask or '버번' in place or pg.key == 'usa':
            liq = pick(['#B5651D', '#A9581C', '#BF7330'], name)
        elif '와인' in cask or '포트' in cask or '마데이라' in cask:
            liq = '#B0532E'
        elif '셰리' in cask and '버번' not in cask:
            liq = '#9A4B20'
        elif '셰리' in cask:
            liq = '#BC7030'
        elif '버번 통' in cask or '버번' in cask:
            liq = '#D9A044'
        shapes = {'usa': ['bourbon', 'wax', 'flask', 'round', 'square'], 'japan': ['decanter', 'malt', 'taper', 'round'], 'taiwan': ['taper', 'malt2', 'malt'], 'india': ['malt2', 'malt', 'islay'], 'korea': ['malt', 'taper', 'square', 'islay'],
                  'ireland': ['islay', 'malt', 'bourbon', 'malt2'], 'scotland': ['malt', 'malt2', 'islay', 'taper'], 'speyside': ['malt', 'malt2', 'islay', 'taper'], 'others': ['malt', 'round', 'bourbon', 'taper', 'islay']}.get(pg.key, ['malt'])
        sh = pick(shapes, en or name)
        if '블렌디드' in place and pg.key in ('scotland', 'korea'):
            sh = pick(['square', 'decanter', 'round'], name)
        m = re.search(r'(?<![\d~.])(\d{1,2})년(?!대)', name) or re.search(r'^(\d{1,2})년', ft.get('도수', ''))
        if any(k in name for k in ('화요', '소주')):
            liq, sh = '#E6EDEA', 'square'
        return dict(shape=sh, liquid=liq, cap=pick(WCAP, name), mark=m.group(1) if m else '', accent=c)
    # 와인
    g = ' '.join(re.findall(r'>([^<]+)</span>', ser(node.find('.share-l')))) if node.find('.share-l') else ''
    t = allt + g
    up = c.upper()
    white = up == '#B9942A' or any(k in g for k in ('샤르도네', '리슬링', '소비뇽 블랑', '알바리뇨', '슈냉', '고슈', '베르데호', '가르가네가'))
    if up == '#8E8A2E' or any(k in t for k in ('샴페인', '샹파뉴', '카바', '프로세코')):
        return dict(shape='champ', liquid=pick(['#7E9468', '#6F8A62', '#8FA06A'], name), cap='#D8B45A', accent='#A8842F')
    if up == '#C97A0A' or '귀부' in t or '스위트' in t:
        return dict(shape=pick(['half', 'flute'], name) if '토카이' in t else 'bordeaux', liquid='#DDA437', cap='#B9942A', accent='#A8741A')
    if up == '#9A5B2A' or any(k in t for k in ('셰리', '포트', '마데이라', '피노 ', '만사니야', '올로로소')):
        dry = any(k in name for k in ('피노', '만사니야', '라 기타', '티오 페페'))
        return dict(shape='port', liquid='#E3CF8E' if dry else pick(['#6E2E2A', '#8A4A24'], name), cap='#3B2F28', accent=c)
    if up == '#D9617B':
        return dict(shape='bordeaux', liquid='#E9A9A0', cap='#D9617B', accent='#C25A70')
    burg = any(k in g + place for k in ('피노 누아', '샤르도네', '부르고뉴', '시라', '그르나슈', '네비올로', '론'))
    if white:
        sh = 'flute' if any(k in g for k in ('리슬링', '게뷔르츠')) or '알자스' in t else 'burgundy' if '샤르도네' in g or '슈냉' in g else 'bordeaux'
        return dict(shape=sh, liquid=pick(['#D9C97E', '#CFC876', '#E0CE8C'], name), cap=pick(['#C9A54A', '#8E9A4A', '#7E9468'], name), accent='#A8902F')
    return dict(shape='burgundy' if burg else 'bordeaux', liquid=pick(['#7A2A3C', '#6B2338', '#86303F', '#5E2238'], name), cap=pick(['#5E1F2E', '#3B2A2E', '#7A2A3C', '#4B1F40', '#2F3A46'], name), accent='#7A2A3C')


# ── 틀 ────────────────────────────────────────────────
BRAND = f'<svg viewBox="4 2 52 146" aria-hidden="true">{art.bottle(shape="malt", liquid="#C2452D", cap="#2B2623", label="#fff")}</svg>'


def menu(cur, up):
    li = ''.join(f'<a href="{up}{h}"{" aria-current=page" if k == cur else ""}>{thumb(sc, up, True)}<b>{n}</b></a>' for k, n, h, sc in CHAPS)
    return (f'<dialog id="menu" aria-label="술 목록"><div class="dlg-bar"><b><a href="{up}index.html" style="text-decoration:none">{YO} 첫 화면</a></b><button type="button" class="x">닫기</button></div><nav class="menu">{li}</nav></dialog>')


def shell(*, title, search, path, pc, sky, up, crumb, h1, sub, scene, body, foot, pops='', cur='', extra_css='', extra_js=''):
    """모든 페이지가 함께 쓰는 바깥 틀."""
    ph = photos.credits(photos.used(scene + body, up), (len(photos.GLASS) + 1, photos.glasses()) if 'class="drinks"' in scene else (0, ''))
    if ph:
        foot = foot.replace('그림은 모두 직접 그린', '사진이 아닌 그림은 모두 직접 그린').replace('어느 회사의 로고도', '그림에는 어느 회사의 로고도')
    return wrap.fix(f'''<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="utf-8">
<title>{title}</title>
<meta name="claude:search" content="{search}">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="description" content="{search}">
<meta name="theme-color" content="{sky}">
{JFONTS if path in ('index.html', 'nihonshu/index.html', 'sk/index.html') else FONTS}
<link rel="stylesheet" href="{up}skin.css{V}">{f'<style>{extra_css}</style>' if extra_css else ''}
</head>
<body style="--pc:{pc};--sky:{sky}">
<!-- 이 파일은 src/build.py가 생성. 글은 src/의 내용 모듈, 생김새는 src/skin.py와 skin.css에서 수정. -->
<header class="bar"><div class="wrap"><a class="brand" href="{up}index.html" title="욧빠라테 첫 화면">{BRAND}<span>SK YOPPALATTE <i>LAB</i></span></a>{note.BUTTON}<button type="button" class="menu-b" aria-haspopup="dialog">술 목록</button></div></header>
<div class="hero"><div class="wrap">{f'<p class="crumb">{crumb}</p>' if crumb else ''}<h1>{h1}</h1><p class="sub">{sub}</p></div>{scene}</div>
{body}
<footer class="wrap"><div class="foot"><b>SK YOPPALATTE LAB</b> 제작, {STAMP} 작성<br>{foot}{ph}</div></footer>
{menu(cur, up)}
<dialog id="dlg" aria-label="설명"><div class="dlg-bar"><span><button type="button" class="bk" hidden>‹ 돌아가기</button><span class="cnt"></span></span><span><span class="pn-b" hidden><button type="button" data-step="-1" aria-label="이전">‹ 이전</button><button type="button" data-step="1" aria-label="다음">다음 ›</button></span></span><button type="button" class="x">닫기</button></div><div class="dlg"></div></dialog>
{note.POP}{pops}
<script src="{up}skin.js{V}"></script>{f'<script>{extra_js}</script>' if extra_js else ''}
</body>
</html>
''')


def roads(s, chap, sibs):
    """따라다니는 목차와 휴대폰의 「목차」 창에 넣는 바로 가기: 첫 화면, 윗쪽, 나란한 쪽들. 딸린 쪽은 제 윗쪽 바로 뒤에."""
    top = f'<a href="{s.up}index.html">욧빠라테 홈</a>'
    kin = list(sibs or (BEER if s.dir == 'beer' else []))
    if s.dir == 'whisky' and s.key in ('scotland', 'speyside'):
        kin.insert(1, ('speyside', '스페이사이드'))
    if s.key != 'index' and s.dir != 'beer':
        top += f'<a href="index.html">{chap[1]}</a>'
    else:                                                                      # 한 갈래의 첫 쪽: 다른 술로
        top += '<button type="button" class="rd-m" aria-haspopup="dialog">다른 술</button>'
    li = ''.join(f'<a href="{k}.html"{" aria-current=page" if k == s.key else ""}>{n}</a>' for k, n in kin)
    name = {'wine': '나라별 와인', 'whisky': '나라별 위스키'}.get(s.dir, '')
    if li:
        li = (f'<button type="button" class="rd-b" aria-expanded="{str(s.key == "speyside").lower()}">{name}</button>' if name else '') + f'<div class="rd-k">{li}</div>'
    return f'<div class="rd{" o" if s.key == "speyside" or not name else ""}"><div class="rd-t">{top}</div>{li}</div>'


def page(s, *, title, search, h1, sub, facts, toc, body, foot, pops, extra_css='', hero='', sky=''):
    tx = lambda x: x.inner() if isinstance(x, El) else x
    name = scene_of(s.path)
    sky = sky or scenes.S[name][0]
    chap = next((c for c in CHAPS if c[0] == s.dir), None)
    sibs = {'wine': WINE, 'whisky': WHISKY}.get(s.dir) if s.key != 'index' or s.dir in ('wine', 'whisky') else None
    crumb = f'<a href="{s.up}index.html">{YO}</a>'
    if s.key != 'index' and chap and s.dir != 'beer':                          # 맥주는 딸린 쪽의 단추가 곧 첫 쪽
        crumb += f' <span aria-hidden="true">›</span> <a href="index.html">{chap[1]}</a>'
    if s.path in INSIDE:
        crumb += ' <span aria-hidden="true">›</span> <a class="up" href="%s">%s</a>' % INSIDE[s.path]
    nums = '<dl class="nums">' + ''.join(f'<div><dt>{tx(a)}</dt><dd>{tx(b)}</dd></div>' for a, b in facts) + '</dl>'
    around = ''
    if sibs and s.key != 'index':
        around = (f'<nav class="around" aria-label="다른 나라"><h2>다른 나라 {("와인" if s.dir == "wine" else "위스키")}</h2><div class="chips">' + ''.join(f'<a href="{k}.html"{" aria-current=page" if k == s.key else ""}>{n}</a>' for k, n in sibs) + '</div></nav>')
    if s.dir == 'beer':
        around = '<nav class="around" aria-label="맥주의 다른 쪽"><h2>맥주저장창고의 세 쪽</h2><div class="chips">' + ''.join(f'<a href="{k}.html"{" aria-current=page" if k == s.key else ""}>{n}</a>' for k, n in BEER) + '</div></nav>'
    t = ''.join(f'<a href="{h}">{n}</a>' for h, n in toc)
    up = ''
    if s.path in INSIDE:                                                       # 딸린 쪽: 따라다니는 차례 맨 앞에 돌아가는 길
        up = '<a class="up" href="%s"><span aria-hidden="true">‹</span> %s</a>' % INSIDE[s.path]
        extra_css = UP_CSS + extra_css
    t = f'<div class="toc-r{" u" if up else ""}">{up}<div class="wrap">{t}</div><button type="button" class="toc-b" aria-haspopup="dialog">목차</button></div>'
    body = photos.rows(s.path, body, s.up)
    was, c = len(s.pops), Compact(s)
    body = c.go(body)
    for i in range(was):                                                       # 카드 창 안의 긴 목록도 같은 꼴로
        new = c.inpop(s.pops[i])
        if new != s.pops[i]:
            pops, s.pops[i] = pops.replace(s.pops[i], new, 1), new
    s.log = getattr(s, 'log', []) + ['compact: ' + x for x in c.log]
    pops += ''.join(s.pops[was:])                                              # 새로 생긴 창
    fl = flat.Plain(s.path, body, pops)                                        # 겉글과 다름없는 창은 본문으로
    body, pops = fl.go()
    s.flat = fl.log
    if True:
        ga = Gather(s.path, body, pops)                                        # 한두 줄뿐인 창은 하나로 모음
        body, pops = ga.go()
        s.gather = ga.log
    body, idx = index.build(body, toc, roads(s, chap, sibs))                                   # 넓은 화면의 오른쪽 목차. 좁으면 얇은 줄과 「목차」 창
    k = ' ww' if 'wideout' in body else ' n'                                   # 본문 밖으로 넓게 펴는 그림이 있는 쪽은 창이 아주 넓을 때만 오른쪽에
    word = f'<p class="word">{WORD[s.path]}</p>' if s.path in WORD else ''
    b = (f'<div class="wrap">{word}{nums}</div><nav class="toc{k}" aria-label="이 페이지 차례">{t}</nav><div class="col{k}"><main class="wrap">{body}{around}</main>{idx}</div>'
         '<dialog id="tocd" aria-label="목차"><div class="dlg-bar"><b>목차</b><button type="button" class="x">닫기</button></div><div class="idx-d"></div><div class="rd-d"></div></dialog>')
    html = shell(title=title, search=search, path=s.path, pc=s.pc, sky=sky, up=s.up, crumb=crumb, h1=h1, sub=sub, scene=hero or photos.hero(name, s.up) or f'<div class="band" role="img" aria-label="{scenes.NAMES.get(name, "")} 그림" style="background-image:url({s.up}img/{name}-b.svg)"></div>', body=b, foot=foot, pops=pops, cur=s.dir, extra_css=extra_css)
    return ja.put(html) if s.path == 'nihonshu/index.html' else html            # 일본어 병기


def skin(path, html):
    p = Page(path, html)
    out = p.build()
    out = re.sub(r'href="https://skda0228\.github\.io/beer/"', f'href="{p.up}beer/index.html"', out)
    return out, p.log
