"""위스키 나라별 페이지의 공용 틀: 페이지 뼈대, 위아래 바로가기, 지도, 상품 카드(「대표 위스키의 병 속」), 설명 창 붙이기.
나라별 내용은 whisky_scot.py, whisky_ireland.py, whisky_usa.py, whisky_japan.py, whisky_taiwan.py, whisky_india.py, whisky_korea.py, whisky_others.py.
중심 페이지는 whisky.py. 지도 좌표는 make_whisky_lands_geo.py가 만든 whisky_lands_geo.json(Natural Earth, 퍼블릭 도메인)."""
import json, os, re
from lib import (tint, FONTS, CSS as BASE_CSS, INK, INK2, INK3, RULE, SANS, MONO, T, badge, sec, chart, box, table, cards, numlist,
                 mapbox, bottles, grows, subh, GEO)
import whisky_more as wm
import whisky_pops
from whisky_more import pn, tx

HERE = os.path.dirname(os.path.abspath(__file__))
STAMP = '2026.12.22'
with open(os.path.join(HERE, 'whisky_lands_geo.json'), encoding='utf-8') as _f:
    LG = json.load(_f)
with open(os.path.join(HERE, 'more_geo.json'), encoding='utf-8') as _f:
    MG = json.load(_f)

YO = '<span class="yo" style="color:#C2452D">욧</span>빠라테'
# (키, 나라 이름, 술 이름, 원어, 색)
LANDS = [('scotland', '스코틀랜드', '스카치', 'SCOTCH', '#9A6418'), ('ireland', '아일랜드', '아이리시', 'IRISH', '#2F7250'),
         ('usa', '미국', '버번', 'BOURBON', '#A9283C'),
         ('japan', '일본', '재패니즈', 'JAPANESE', '#35679A'), ('taiwan', '대만', '타이완', 'TAIWANESE', '#A8541C'),
         ('india', '인도', '인디언', 'INDIAN', '#7A4E2A'), ('korea', '한국', '코리안', 'KOREAN', '#5B4A8A'),
         ('others', '그 외', '그 외', 'AND MORE', '#4C6A86')]
INFO = {k: dict(ko=ko, sul=s, en=en, c=c, soft=tint(c, .1), line=tint(c, .28), file=f'{k}.html') for k, ko, s, en, c in LANDS}

# 곡물 색: 버번 막대에 씀
CORN, RYE, WHEAT, BARLEY, HIDE = '#D9A21B', '#8E5A3C', '#C98F5A', '#7E8F4E', '#C9C4B6'


def mash(corn=0, rye=0, wheat=0, malt=0):
    return [(n, v, c) for n, v, c in (('옥수수', corn, CORN), ('호밀', rye, RYE), ('밀', wheat, WHEAT), ('맥아 보리', malt, BARLEY)) if v]


def w(name, en, place, *facts, src=(), mash=None, basis='', kind=None):
    """상품 하나. facts: (갈래, 글) — 곡물, 통, 도수, 만듦, 컷, 맛, 이야기."""
    return dict(name=name, en=en, place=place, facts=list(facts), src=list(src), grapes=mash, basis=basis, kind=kind)


def shelf(items, color, cols=3):
    for it in items:
        it['kind'] = it['kind'] or color
    return bottles(items, cols)


def srcs_of(*groups):
    """상품 묶음에서 출처 목록을 만든다. 같은 주소는 한 번만."""
    seen, out = set(), []
    for g in groups:
        for it in g:
            for u in it['src']:
                if u not in seen:
                    seen.add(u)
                    out.append((re.sub(r'<[^>]+>', '', it['name']), u))
    return out


# ── 지도 ──────────────────────────────────────────────────
def P(name, lon, lat, G=None):
    p = (G or LG)[name]['proj']
    return (lon - p['lon0']) * p['c'] * p['k'], (p['lat1'] - lat) * p['k']


def pinmap(name, pins, color, aria, *, focus=(), fills=None, labels=(), G=None, base='#ECE9E0', fbase='#F8F4EA', crop=None):
    """pins: (번호, lon, lat, dx, dy) · focus: 밝게 칠할 나라 · fills: {주 이름: 색} · labels: (lon, lat, 글, 크기, 색)"""
    g = (G or LG)[name]
    W, H = g['w'], g['h']
    vb = crop or (0, 0, W, H)
    o = [f'<svg class="gmap wk-map" viewBox="{vb[0]} {vb[1]} {vb[2]} {vb[3]}" role="img" aria-label="{aria}">',
         f'<rect x="{vb[0]}" y="{vb[1]}" width="{vb[2]}" height="{vb[3]}" fill="#EDF3F5"/>']
    for iso, d in g['land'].items():
        o.append(f'<path d="{d}" fill="{fbase if iso in focus else base}" stroke="{"#A9A390" if iso in focus else "#D8D4C8"}" stroke-width=".8" stroke-linejoin="round"/>')
    for n, d in g['admin'].items():
        c = (fills or {}).get(n)
        if fills is None or c:
            o.append(f'<path d="{d}" fill="{c or "none"}" stroke="#CFC8B5" stroke-width=".7" stroke-linejoin="round"/>')
    for lon, lat, t, s, c in labels:
        x, y = P(name, lon, lat, G)
        o.append(T(x, y, t, s, 800, c, 'middle', True, SANS))
    for n, lon, lat, dx, dy in pins:
        x, y = P(name, lon, lat, G)
        if dx or dy:
            o.append(f'<line x1="{x:.1f}" y1="{y:.1f}" x2="{x + dx:.1f}" y2="{y + dy:.1f}" stroke="{INK}" stroke-width=".8"/>'
                     f'<circle cx="{x:.1f}" cy="{y:.1f}" r="2.2" fill="{INK}"/>')
        o.append(badge(x + dx, y + dy, n, color, 9))
    o.append('</svg>')
    return ''.join(o)


def shape_icon(key, size=62):
    """나라 카드 오른쪽 위의 윤곽."""
    c = INFO[key]['c']
    if key == 'others':
        return (f'<svg class="sil" viewBox="0 0 62 62" aria-hidden="true"><circle cx="31" cy="31" r="26" fill="{INFO[key]["soft"]}" stroke="{c}" stroke-width="2.4"/>'
                f'<path d="M5,31 h52 M31,5 v52 M31,5 c-16,12 -16,40 0,52 M31,5 c16,12 16,40 0,52 M9,18 h44 M9,44 h44" fill="none" stroke="{c}" stroke-width="1.6"/></svg>')
    if key == 'scotland':
        p = wm.WG['scot']['proj']
        d, W, H = wm.SCOT_LOC, p['w'], p['h']
    elif key in ('usa', 'japan'):
        d, W, H = GEO[key]['sil'], GEO[key]['proj']['w'], GEO[key]['proj']['h']
    elif key == 'korea':
        d, W, H = wm.simplify(MG['korea']['land']['KOR'], 6), 560, 698
    else:
        g = LG[key]
        d, W, H = wm.simplify(g['land'][{'taiwan': 'TWN', 'india': 'IND', 'ireland': 'IRL'}[key]], 3), g['w'], g['h']
    return (f'<svg class="sil" viewBox="0 0 {W} {H:.0f}" width="{size}" height="{size}" preserveAspectRatio="xMidYMid meet" aria-hidden="true">'
            f'<path d="{d}" fill="{c}"/></svg>')


# ── 설명 창 ───────────────────────────────────────────────
def with_pops(html):
    """본문에 나온 이름의 설명 창만 붙인다."""
    ids = set(re.findall(r'data-pop="([^"]+)"', html))
    if not ids:
        return html
    return html + wm.symbols(ids) + wm.pop_templates(ids) + wm.POP_DIALOG + wm.POP_JS


# ── 페이지 ────────────────────────────────────────────────
def nav(cur):
    return ''.join(f'<a href="{v["file"]}"{" aria-current=page" if k == cur else ""}>{v["ko"]}</a>' for k, v in INFO.items())


def pager(key):
    ks = list(INFO)
    i = ks.index(key)
    p, n = INFO[ks[i - 1]], INFO[ks[(i + 1) % len(ks)]]
    return (f'<nav class="pager" aria-label="다른 페이지"><a href="{p["file"]}"><small>← 이전</small><b>{p["ko"]}</b></a>'
            f'<a class="home" href="index.html"><small>중심 페이지</small><b>← 위스키의 풍미</b></a>'
            f'<a href="{n["file"]}"><small>다음 →</small><b>{n["ko"]}</b></a></nav>')


def pager_all():
    return ('<nav class="pager all" aria-label="나라별 위스키">' + ''.join(
        f'<a href="{v["file"]}" style="--fc:{v["c"]}"><small>나라별 {i:02d}</small><b>{v["ko"]} →</b></a>' for i, v in enumerate(INFO.values(), 1)) + '</nav>')


def page(key, *, h1, title, sub, facts, toc, body, sources, search, css=''):
    import whisky                                   # 공용 스타일(wk-*)은 중심 페이지의 것
    ci = INFO[key]
    seen, src = set(), []
    for t, u in sources:
        if u not in seen:
            seen.add(u)
            src.append((t, u))
    facts_h = ''.join(f'<div><dt>{a}<small>{b}</small></dt><dd>{c}</dd></div>' for a, b, c in facts)
    toc_h = ''.join(f'<a href="#{i}"><i style="--c:{c}"></i>{t}</a>' for i, t, c in toc)
    src_h = ''.join(f'<li><a href="{u}">{t}</a> <small>{u.split("/")[2].replace("www.", "")}</small></li>' for t, u in src)
    html = f'''<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="utf-8">
<title>{title} — 위스키의 풍미</title>
<meta name="claude:search" content="{search}">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="description" content="{search}">
{FONTS}
<style>{BASE_CSS}{whisky.CSS}{wm.CSS}{CSS}{css}</style>
</head>
<body style="--pc:{ci["c"]};--ps:{ci["soft"]};--pl:{ci["line"]};--mark:{ci["line"]};--acc:{ci["c"]}">
<!-- 이 파일은 src/build.py가 생성. 내용은 src/whisky_{'scot' if key == 'scotland' else key}.py에서 수정. -->
<div class="sitebar"><div class="sitebar-in">
<a class="sb-home" href="../index.html" title="욧빠라테 첫 화면으로"><i></i>SK YOPPALATTE LAB</a>
<div class="sb-right"><nav class="sb-nav" aria-label="나라별 위스키">{nav(key)}</nav>
<a class="sb-cmp" href="index.html"><span aria-hidden="true">←</span> 위스키의 풍미</a></div>
</div></div>
<div class="wrap">
<header class="phero">
<div><p class="ph-kicker"><a href="index.html">위스키의 풍미</a> · {ci["en"]}</p><h1>{h1}</h1><p class="sub">{sub}</p></div>
<dl class="ph-facts">{facts_h}</dl>
</header>
<nav class="toc" aria-label="이 페이지 차례">{toc_h}</nav>
{body}
<section class="sec" id="sources"><div class="sec-h"><span class="no">출처</span><h2>수치와 사실의 근거</h2></div>
<p class="sec-lead">메이커와 공식 기관의 자료를 우선. 그 밖은 전문지와 판매점, 수입사의 자료. 맛 표현은 대부분 만든 회사의 말. 열어 읽은 날은 2026년 12월.</p>
<p class="sec-lead">메이커와 공식 기관의 자료를 우선하고, 없으면 전문지와 판매점, 수입사의 자료. 맛 표현은 회사나 전문지의 말을 옮긴 것. 열어 읽은 날은 2026년 12월.</p>
<ol class="src">{src_h}</ol></section>
{pager(key)}
<footer class="sitefoot"><span><b>SK YOPPALATTE LAB</b> 제작 · {STAMP} 작성</span>
<span>지도, 증류기와 통 그림은 직접 그린 그래픽(지도 경계는 Natural Earth, 위치는 대략). 어느 회사의 로고도 사용하지 않음.</span></footer>
</div>
</body>
</html>
'''
    html = html.replace('</body>\n</html>', '@@POPS@@</body>\n</html>')
    pops = with_pops(html)[len(html):]
    return html.replace('@@POPS@@', pops)


CSS = r'''
.src li small{color:var(--ink-3);font-size:.76rem}
.maker{margin:34px 0 12px;padding:0 0 0 14px;border-left:6px solid var(--pc)}
.maker h3{margin:0;font-family:var(--serif);font-weight:900;font-size:1.3rem;letter-spacing:-.03em;line-height:1.35}
.maker p{margin:4px 0 0;font-size:.92rem;color:var(--ink-2);line-height:1.6}
.maker p b{color:var(--ink)}
.maker+.wis{margin-top:0}
.wis+.maker,.wis+.sub-h{margin-top:34px}
.wi-h h4 .pn{font-family:inherit}
.mapgrid.mid{grid-template-columns:minmax(0,400px) minmax(0,1fr)}
.wk-side .mythbox{margin:14px 0 0}
@media(max-width:900px){.mapgrid.mid{grid-template-columns:minmax(0,1fr)}}
'''


def maker(name, text, sid=''):
    return f'<div class="maker"{f" id={sid}" if sid else ""}><h3>{name}</h3><p>{text}</p></div>'
