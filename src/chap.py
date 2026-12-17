"""07~11 챕터 공용 틀: 페이지 뼈대, 위쪽 바로가기, 공용 스타일, 작은 그림 도구, 지도.
바이주(06) 페이지의 틀을 그대로 따름. 지도 좌표는 make_more_geo.py가 만든 more_geo.json(Natural Earth, 퍼블릭 도메인)."""
import json, os, re, zlib
from lib import FONTS, CSS as BASE_CSS, INK, INK2, INK3, RULE, SANS, MONO, SERIF

HERE = os.path.dirname(os.path.abspath(__file__))
STAMP = '2026.12.17'
with open(os.path.join(HERE, 'more_geo.json'), encoding='utf-8') as _f:
    GEO = json.load(_f)

YO = '<span class="yo" style="color:#C2452D">욧</span>빠라테'

# 위쪽 바로가기: (키, 이름, 첫 화면 기준 주소)
NAV = [('sul', '술이란 무엇인가', 'sul/index.html'), ('beer', '맥주저장창고', 'https://skda0228.github.io/beer/'),
       ('wine', '와인의 세계', 'wine/index.html'), ('whisky', '위스키의 풍미', 'whisky/index.html'),
       ('nihonshu', '니혼슈·본격소주', 'nihonshu/index.html'), ('baijiu', '바이주?백주?빼갈?', 'baijiu/index.html'),
       ('rum', '열대의 술', 'rum/index.html'), ('jeontongju', '한국 전통주', 'jeontongju/index.html'),
       ('vodka', '보드카 전쟁', 'vodka/index.html'), ('brandy', '브랜디와 코냑', 'brandy/index.html'),
       ('gin', '진과 리큐르', 'gin/index.html')]


def href(key, up='../'):
    for k, _n, h in NAV:
        if k == key:
            return h if h.startswith('http') else up + h
    raise KeyError(key)


def nav_html(keys, up='../', current=None):
    o = []
    for k, n, h in NAV:
        if k not in keys:
            continue
        u = h if h.startswith('http') else up + h
        if k == current:
            o.append(f'<a href="index.html" aria-current="page">{n}</a>')
        else:
            o.append(f'<a href="{u}">{n}</a>')
    return ''.join(o)


def set_nav(html, keys, up='../', current=None):
    """페이지의 위쪽 바로가기(aria-label="바로가기")를 같은 목록으로 바꿈."""
    new = nav_html(keys, up, current)
    return re.sub(r'(<nav class="sb-nav" aria-label="바로가기">).*?(</nav>)', lambda m: m.group(1) + new + m.group(2), html, count=1, flags=re.S)


def tx(x, y, s, size=12, weight=600, fill=INK, anchor='start', font=SANS, extra=''):
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-family="{font}" font-size="{size}" font-weight="{weight}" fill="{fill}" '
            f'text-anchor="{anchor}"{extra}>{s}</text>')


def halo(x, y, s, size=12, weight=700, fill=INK, anchor='start', font=SANS):
    """흰 테두리가 있는 글자(지도 위)."""
    a = f'x="{x:.1f}" y="{y:.1f}" font-family="{font}" font-size="{size}" font-weight="{weight}" text-anchor="{anchor}"'
    return (f'<text {a} fill="#fff" stroke="#fff" stroke-width="{size * .28:.1f}" stroke-linejoin="round" aria-hidden="true">{s}</text>'
            f'<text {a} fill="{fill}">{s}</text>')


def spans(rows, x0, x1, ticks, unit='', W=760, LW=210, RW=210, RH=36, aria='', tickfmt=None):
    """구간 막대. rows: (이름, 덧말, lo, hi, 색, 글자, 열린 끝). 바이주 페이지와 같은 꼴."""
    pw = W - LW - RW
    X = lambda v: LW + (v - x0) / (x1 - x0) * pw
    TOP = 30
    H = TOP + RH * len(rows) + 10
    gid = 'sp' + str(zlib.crc32((aria + str(rows)).encode()) % 100000)
    o = [f'<svg class="ch-svg" viewBox="0 0 {W} {H}" role="img" aria-label="{aria}">']
    for t in ticks:
        o.append(f'<line x1="{X(t):.1f}" y1="{TOP - 6}" x2="{X(t):.1f}" y2="{H - 8}" stroke="{RULE}"/>')
        o.append(tx(X(t), TOP - 12, tickfmt(t) if tickfmt else f'{t}{unit}', 10.5, 500, INK3, 'middle', MONO))
    for i, (a, b, lo, hi, c, lab, op) in enumerate(rows):
        y = TOP + i * RH
        o.append(tx(LW - 12, y + (16 if b else 22), a, 12.5, 700, INK, 'end'))
        if b:
            o.append(tx(LW - 12, y + 30, b, 10, 500, INK2, 'end'))
        xa, xb = X(lo), X(hi)
        if hi > lo:
            o.append(f'<rect x="{xa:.1f}" y="{y + 9}" width="{xb - xa:.1f}" height="{RH - 18}" rx="5" fill="{c}"/>')
        else:
            o.append(f'<rect x="{xa - 2:.1f}" y="{y + 9}" width="4" height="{RH - 18}" rx="2" fill="{c}"/>')
        if op:
            o.append(f'<defs><linearGradient id="{gid}f{i}" x1="0" x2="1"><stop offset="0" stop-color="{c}" stop-opacity=".55"/>'
                     f'<stop offset="1" stop-color="{c}" stop-opacity="0"/></linearGradient></defs>')
            o.append(f'<rect x="{xb:.1f}" y="{y + 9}" width="34" height="{RH - 18}" fill="url(#{gid}f{i})"/>')
            o.append(f'<path d="M{xb + 30:.1f},{y + 11} l8,{(RH - 22) / 2} l-8,{(RH - 22) / 2}" fill="none" stroke="{c}" stroke-width="2"/>')
            xb += 42
        o.append(tx(xb + 8, y + 23, lab, 11.5, 700, c, 'start'))
    o.append('</svg>')
    return ''.join(o)


def ot(s, lang='und'):
    """원어 표기."""
    return f'<span class="ch-ot" lang="{lang}">{s}</span>'


# ── 지도 ──────────────────────────────────────────────
def P(name, lon, lat):
    p = GEO[name]['proj']
    return (lon - p['lon0']) * p['c'] * p['k'], (p['lat1'] - lat) * p['k']


def basemap(name, fills=None, admin_fills=None, base='#F2EFE6', stroke='#CFC8B8', sea='#EAF2F5', admin_stroke='#fff', admin_base=None):
    """나라(땅)와 주(행정구역) 모양을 깐다. fills: {ISO: 색}, admin_fills: {'MEX:Jalisco': 색}."""
    g = GEO[name]
    W, H = g['w'], g['h']
    fills = fills or {}
    o = [f'<rect width="{W}" height="{H}" fill="{sea}"/>']
    for iso, d in g['land'].items():
        o.append(f'<path d="{d}" fill="{fills.get(iso, base)}" stroke="{stroke}" stroke-width=".7" stroke-linejoin="round"/>')
    if admin_fills is not None:
        for k, d in g['admin'].items():
            c = admin_fills.get(k, admin_base)
            if c:
                o.append(f'<path d="{d}" fill="{c}" stroke="{admin_stroke}" stroke-width=".8" stroke-linejoin="round"/>')
    return W, H, ''.join(o)


def dot(x, y, n, c, r=9):
    fs = r * 1.17
    return (f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{c}" stroke="#fff" stroke-width="{r / 4.5:.1f}"/>'
            f'<text x="{x:.1f}" y="{y + fs * .36:.1f}" font-family="{MONO}" font-size="{fs:.1f}" font-weight="700" fill="#fff" text-anchor="middle">{n}</text>')


# ── 공용 HTML 조각 ──────────────────────────────────────
def one(html):
    return f'<p class="ch-one">{html}</p>'


def steps(items):
    """items: (번호, 이름, 한 줄 질문, 설명, 색, 앵커)"""
    li = ''.join(f'<li><a href="#{a}" style="--c:{c}"><p class="n">{n}</p><h3>{t}</h3><p class="q">{q}</p><p>{d}</p></a></li>'
                 for n, t, q, d, c, a in items)
    return f'<ol class="ch-steps n{len(items)}" style="--n:{len(items)}">{li}</ol>'


def rules(items):
    """items: (굵은 머리, 설명)"""
    return '<ol class="ch-rules">' + ''.join(f'<li><b>{a}</b>{b}</li>' for a, b in items) + '</ol>'


def key(items):
    return '<p class="ch-key">' + ''.join(f'<span><i style="--c:{c}"></i>{t}</span>' for t, c in items) + '</p>'


def nextcards(items):
    """items: (주소, 작은 머리, 제목, 설명, 색)"""
    return '<div class="ch-next">' + ''.join(
        f'<a href="{h}" style="--c:{c}"><p class="k">{k}</p><h3>{t}</h3><p>{d}</p></a>' for h, k, t, d, c in items if h) + '</div>'


def recipes(items):
    """items: (이름, 원어, 재료, 덧말)"""
    return '<ul class="ch-rcp">' + ''.join(
        f'<li><b>{a}</b>{ot(b) if b else ""}<span>{c}</span>{f"<small>{d}</small>" if d else ""}</li>' for a, b, c, d in items) + '</ul>'


def door(href, *, no, tag, title, desc, facts, keyline, keys, go, art, colors):
    """첫 화면의 문(카드). landing.py의 문과 같은 꼴. keys: (이름, 색)."""
    pc, ps, pl = colors
    facts_h = ''.join(f'<div><dt>{a}<small>{b}</small></dt><dd>{c}</dd></div>' for a, b, c in facts)
    keys_h = ''.join(f'<span><i style="--c:{c}"></i>{n}</span>' for n, c in keys)
    return (f'''<a class="door" href="{href}" style="--dc:{pc};--ds:{ps};--dl:{pl}">
<div class="art">{art}</div>
<div class="door-b">
<p class="d-no">{no} · {tag}</p>
<h2>{title}</h2>
<p class="d-desc">{desc}</p>
<dl class="d-facts">{facts_h}</dl>
<p class="d-key"><b>그림 읽기</b>{keyline}&ensp; {keys_h}</p>
<p class="d-go"><span>{go} →</span></p>
</div>
</a>
''')


CSS = r'''
.ch-steps{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(var(--n),minmax(0,1fr));gap:10px}
.ch-steps li{min-width:0}
.ch-steps a{display:block;height:100%;box-sizing:border-box;background:#fff;border:1px solid var(--rule);border-top:6px solid var(--c);border-radius:14px;padding:12px 12px 14px;text-decoration:none;color:inherit}
.ch-steps a:hover,.ch-steps a:focus-visible{border-color:var(--c);outline:none;box-shadow:0 8px 20px rgba(23,25,27,.08)}
.ch-steps .n{margin:0;font-family:var(--mono);font-size:.74rem;font-weight:700;letter-spacing:.1em;color:var(--c)}
.ch-steps h3{margin:2px 0 0;font-family:var(--serif);font-weight:900;font-size:1.2rem;letter-spacing:-.03em;color:var(--c)}
.ch-steps .q{margin:2px 0 8px;font-size:.8rem;font-weight:700;color:var(--ink)}
.ch-steps p{margin:0;font-size:.82rem;line-height:1.55;color:var(--ink-2)}
.ch-steps p b{color:var(--ink)}
.ch-svg{display:block;width:100%;height:auto}
.ch-map{display:block;width:100%;height:auto}
.ch-one{margin:0;padding:18px 22px;border-radius:14px;background:var(--ps);border:1px solid var(--pl);border-left:6px solid var(--pc);color:var(--ink);font-family:var(--serif);font-weight:800;font-size:clamp(1rem,1.7vw,1.14rem);letter-spacing:-.02em;line-height:1.65}
.ch-one em{font-style:normal;color:var(--pc)}
.ch-key{display:flex;flex-wrap:wrap;gap:6px 14px;margin:10px 0 0;font-size:.82rem;color:var(--ink-2)}
.ch-key span{display:inline-flex;align-items:center;gap:6px;white-space:nowrap}
.ch-key i{display:inline-block;width:14px;height:14px;border-radius:50%;background:var(--c)}
.ch-rules{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px}
.ch-rules li{background:#fff;border:1px solid var(--rule);border-radius:14px;padding:14px 18px;font-size:.92rem;line-height:1.6;color:var(--ink-2)}
.ch-rules li b{display:block;color:var(--ink);font-size:1rem;margin-bottom:2px}
.ch-next{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px}
.ch-next a{display:block;background:#fff;border:1px solid var(--rule);border-left:8px solid var(--c);border-radius:16px;padding:18px 22px 20px;text-decoration:none;color:inherit;min-width:0}
.ch-next a:hover,.ch-next a:focus-visible{border-color:var(--c);outline:none;box-shadow:0 10px 26px rgba(23,25,27,.08)}
.ch-next .k{margin:0;font-family:var(--mono);font-size:.72rem;font-weight:700;letter-spacing:.12em;color:var(--c)}
.ch-next h3{margin:4px 0 6px;font-family:var(--serif);font-weight:900;font-size:1.3rem;letter-spacing:-.03em}
.ch-next p{margin:0;font-size:.88rem;color:var(--ink-2)}
.ch-ot{font-family:var(--serif);font-weight:600;color:var(--ink-3);font-size:.86em;margin-left:4px}
.ch-rcp{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:10px}
.ch-rcp li{background:#fff;border:1px solid var(--rule);border-top:4px solid var(--pc);border-radius:12px;padding:12px 14px;font-size:.86rem;line-height:1.5;color:var(--ink-2);min-width:0}
.ch-rcp li b{font-family:var(--serif);font-weight:900;font-size:1.05rem;color:var(--ink)}
.ch-rcp li span{display:block;margin-top:4px}
.ch-rcp li small{display:block;margin-top:4px;color:var(--ink-3);font-size:.78rem}
@media (max-width:1100px){.ch-steps.n5,.ch-steps.n6,.ch-steps.n7,.ch-steps.n8{grid-template-columns:repeat(4,minmax(0,1fr))}.ch-rcp{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media (max-width:760px){
  .ch-steps{grid-template-columns:repeat(2,minmax(0,1fr))}
  .ch-rules{grid-template-columns:minmax(0,1fr)}
  .ch-next{grid-template-columns:minmax(0,1fr)}
  .ch-rcp{grid-template-columns:minmax(0,1fr)}
}
'''


def src_section(sources, lead):
    src = ''.join(f'<li>{t} — <a href="{u}">{u.split("/")[2]}</a></li>' for t, u in sources)
    return (f'<section class="sec" id="sources"><div class="sec-h"><span class="no">출처</span><h2>수치와 사실의 근거</h2></div>'
            f'<p class="sec-lead">{lead}</p><ol class="src">{src}</ol></section>')


def page(*, key, no, title, h1, sub, facts, toc, body, sources, src_lead, search, colors, css='', nav_keys=None, up='../',
         foot='그림과 지도는 직접 그린 그래픽(지도 경계는 Natural Earth). 어느 회사의 로고도 사용하지 않음.'):
    pc, ps, pl, mark = colors
    home = up + 'index.html'
    nav_keys = nav_keys or [k for k, *_ in NAV]
    facts_h = ''.join(f'<div><dt>{a}<small>{b}</small></dt><dd>{c}</dd></div>' for a, b, c in facts)
    toc_h = ''.join(f'<a href="#{i}"><i style="--c:{c}"></i>{t}</a>' for i, t, c in toc)
    return f'''<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="utf-8">
<title>{title} — 욧빠라테</title>
<meta name="claude:search" content="{search}">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="description" content="{search}">
{FONTS}
<style>{BASE_CSS}{CSS}{css}</style>
</head>
<body style="--pc:{pc};--ps:{ps};--pl:{pl};--mark:{mark};--acc:{pc}">
<!-- 이 파일은 src/build.py가 생성. 내용은 src/{key}.py에서 수정. -->
<div class="sitebar"><div class="sitebar-in">
<a class="sb-home" href="{home}" title="욧빠라테 첫 화면으로"><i></i>SK YOPPALATTE LAB</a>
<div class="sb-right"><nav class="sb-nav" aria-label="바로가기">{nav_html(nav_keys, up, key)}</nav>
<a class="sb-cmp" href="{home}"><span aria-hidden="true">←</span> {YO}</a></div>
</div></div>
<div class="wrap">
<header class="phero">
<div><p class="ph-kicker"><a href="{home}">{YO}</a> · 주제 {no}</p><h1>{h1}</h1>
<p class="sub">{sub}</p></div>
<dl class="ph-facts">{facts_h}</dl>
</header>
<nav class="toc" aria-label="이 페이지 차례">{toc_h}</nav>
{body}{src_section(sources, src_lead)}
<footer class="sitefoot"><span><b>SK YOPPALATTE LAB</b> 제작 · {STAMP} 작성</span>
<span>{foot}</span></footer>
</div>
</body>
</html>'''
