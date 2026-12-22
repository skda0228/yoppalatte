"""와인의 세계 — 공통 부품(스타일, 지도, 도표).  내용은 hub.py와 나라별 파일에서 고친다."""
import json, math, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
with open(os.path.join(HERE, 'geo.json'), encoding='utf-8') as _f:
    GEO = json.load(_f)

INK, INK2, INK3, RULE, GROUND = '#17191B', '#474E54', '#868C93', '#E2DFD6', '#F7F6F1'
SANS = "IBM Plex Sans KR, Apple SD Gothic Neo, Malgun Gothic, sans-serif"
MONO = "IBM Plex Mono, Menlo, monospace"
SERIF = "Noto Serif KR, serif"

# 와인 종류 색
RED, WHITE, ROSE, SPARK, FORT, SWEET = '#7B1E3A', '#B9942A', '#D9617B', '#8E8A2E', '#9A5B2A', '#C97A0A'
SOFT = {RED: '#F6E9EC', WHITE: '#F7F0DA', ROSE: '#FBE9ED', SPARK: '#F1F0DC', FORT: '#F3E8DD', SWEET: '#FBEBD3'}

# 나라
COUNTRIES = [
    ('france', '프랑스', 'France', '#27408B', '#E8ECF7'),
    ('italy', '이탈리아', 'Italia', '#2F7D4A', '#E6F2EA'),
    ('spain', '스페인', 'España', '#C8501A', '#FAEBE2'),
    ('usa', '미국', 'United States', '#1F7A8C', '#E2F1F4'),
    ('chile', '칠레', 'Chile', '#B8243B', '#F8E6E9'),
    ('argentina', '아르헨티나', 'Argentina', '#2E7FB8', '#E4F0F8'),
    ('oceania', '호주·뉴질랜드', 'Australia · New Zealand', '#8A6A1F', '#F5EFDF'),
    ('others', '그 외', 'Germany · Portugal · South Africa · Japan · China', '#6B5B95', '#EEEAF5'),
]
CINFO = {k: dict(ko=ko, en=en, c=c, soft=s, file=f'{k}.html') for k, ko, en, c, s in COUNTRIES}


def _oceania_sil():
    """호주와 뉴질랜드를 한 그림에 담은 윤곽. 축척은 같게, 두 나라 사이 바다는 아이콘에 맞춰 좁힘."""
    au, nz = GEO['australia'], GEO['newzealand']
    k = au['proj']['pxkm'] / nz['proj']['pxkm']
    dx, dy = 446, (au['proj']['lat1'] - nz['proj']['lat1']) * au['proj']['k']
    move = re.sub(r'(-?[\d.]+),(-?[\d.]+)', lambda m: f'{float(m[1]) * k + dx:.1f},{float(m[2]) * k + dy:.1f}', nz['sil'])
    return dict(proj=dict(w=round(dx + nz['proj']['w'] * k), h=round(dy + nz['proj']['h'] * k)), sil=au['sil'] + move)


GEO['oceania'] = _oceania_sil()

_uid = [0]


def tint(col, a=.3):
    """색을 흰색과 섞어 연한 톤으로. a는 원래 색의 비율."""
    h = col.lstrip('#')
    if not col.startswith('#') or len(h) != 6:
        return col
    r, g, b = (int(h[i:i + 2], 16) for i in (0, 2, 4))
    return '#%02X%02X%02X' % tuple(round(255 - (255 - v) * a) for v in (r, g, b))


def uid(p='u'):
    _uid[0] += 1
    return f'{p}{_uid[0]}'


def num(x, d=0):
    return f'{x:,.{d}f}'


# ── 투영 ──────────────────────────────────────────────────
def pt(name, lon, lat):
    p = GEO[name]['proj']
    if p['t'] == 'eq':
        return (lon - p['lon0']) * p['c'] * p['k'], (p['lat1'] - lat) * p['k']
    if p['t'] == 'albers':
        rho = math.sqrt(p['C'] - 2 * p['n'] * math.sin(math.radians(lat))) / p['n']
        th = p['n'] * math.radians(lon - p['l0'])
        return rho * math.sin(th) * p['k'] + p['ox'], -(p['r0'] - rho * math.cos(th)) * p['k'] + p['oy']
    A1, A2, A3, A4, M = 1.340264, -0.081106, 0.000893, 0.003796, math.sqrt(3) / 2
    th = math.asin(M * math.sin(math.radians(lat)))
    t2, t6 = th * th, th ** 6
    x = math.radians(lon) * math.cos(th) / (M * (A1 + 3 * A2 * t2 + t6 * (7 * A3 + 9 * A4 * t2)))
    y = -th * (A1 + A2 * t2 + t6 * (A3 + A4 * t2))
    return x * p['k'] + p['w'] / 2, y * p['k'] - p['ytop']


# ── SVG 글자 ──────────────────────────────────────────────
def T(x, y, s, size=11, weight=700, fill=INK, anchor='start', halo=True, font=SANS, extra=''):
    a = (f'x="{x:.1f}" y="{y:.1f}" font-family="{font}" font-size="{size}" font-weight="{weight}" '
         f'text-anchor="{anchor}" {extra}')
    h = (f'<text {a} fill="none" stroke="#fff" stroke-width="{max(2.4, size * .3):.1f}" stroke-linejoin="round" '
         f'stroke-opacity=".92">{s}</text>') if halo else ''
    return f'{h}<text {a} fill="{fill}">{s}</text>'


def badge(x, y, n, color, r=8.5):
    fs = 9.5 if len(str(n)) < 2 else 8.4
    return (f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{tint(color, .16)}" stroke="{color}" stroke-width="1.8"/>'
            f'<text x="{x:.1f}" y="{y + fs * .36:.1f}" font-family="{MONO}" font-size="{fs}" font-weight="800" '
            f'text-anchor="middle" fill="{color}">{n}</text>')


# ── 지도 ──────────────────────────────────────────────────
def gmap(name, *, regions=(), admin=None, admin_base='#FBFAF6', admin_stroke='#CFCABD', marks=(), labels=(),
         extra='', under='', sea='#EDF3F5', aria='', cls='gmap', crop=None, rivers=True, land='#FBFAF6'):
    """regions: (id, 색[, 불투명도]) · admin: {이름: 색} · marks: (번호, 색, 지역id 또는 (lon,lat)[, dx, dy])
    labels: (lon, lat, 글자[, dict]) """
    m = GEO[name]
    w, h = m['proj']['w'], m['proj']['h']
    vb = crop or (0, 0, w, h)
    o = [f'<svg class="{cls}" viewBox="{vb[0]} {vb[1]} {vb[2]} {vb[3]}" role="img" aria-label="{aria}" '
         f'xmlns="http://www.w3.org/2000/svg">',
         f'<rect x="{vb[0]}" y="{vb[1]}" width="{vb[2]}" height="{vb[3]}" fill="{sea}"/>']
    if m.get('ctx'):
        o.append(f'<path d="{m["ctx"]}" fill="#ECE9E0" stroke="#D8D4C8" stroke-width=".6"/>')
    if m.get('focus'):
        o.append(f'<path d="{m["focus"]}" fill="{land}"/>')
    if m.get('admin') and admin is not None:
        for key, a in m['admin'].items():
            o.append(f'<path d="{a["d"]}" fill="{admin.get(key, admin_base)}" stroke="{admin_stroke}" stroke-width=".6" '
                     f'stroke-linejoin="round"/>')
    o.append(under)
    if rivers and m.get('rivers'):
        o.append(f'<path d="{m["rivers"]}" fill="none" stroke="#8DB4C6" stroke-width="1.1" stroke-linecap="round" '
                 f'stroke-linejoin="round"/>')
    for r in regions:
        rid, col = r[0], r[1]
        op = r[2] if len(r) > 2 else .78
        dash = ' stroke-dasharray="3 2.5"' if len(r) > 3 and r[3] else ''
        o.append(f'<path d="{m["regions"][rid]["d"]}" fill="{col}" fill-opacity="{op}" stroke="{col if dash else "#fff"}" '
                 f'stroke-width="{1 if dash else .9}"{dash}/>')
    if m.get('focus'):
        o.append(f'<path d="{m["focus"]}" fill="none" stroke="{INK}" stroke-width=".9" stroke-linejoin="round"/>')
    for lb in labels:
        x, y = pt(name, lb[0], lb[1])
        o.append(T(x, y, lb[2], **(lb[3] if len(lb) > 3 else {})))
    for mk in marks:
        n, col, at = mk[0], mk[1], mk[2]
        x, y = (m['regions'][at]['c'] if isinstance(at, str) else pt(name, *at))
        dx, dy = (mk[3], mk[4]) if len(mk) > 4 else (0, 0)
        o.append(badge(x + dx, y + dy, n, col))
    o.append(extra)
    o.append('</svg>')
    return ''.join(o)


def sil(name, color, size=64):
    """나라 윤곽 아이콘."""
    m = GEO[name]
    w, h = m['proj']['w'], m['proj']['h']
    return (f'<svg class="sil" viewBox="0 0 {w} {h}" width="{size}" height="{size}" preserveAspectRatio="xMidYMid meet" '
            f'aria-hidden="true"><path d="{m["sil"]}" fill="{color}"/></svg>')


# ── 잔 ────────────────────────────────────────────────────
GLASS = {  # 림 반폭, 최대 반폭, 볼 바닥 y, 채움 y
    'red': (11, 15.5, 37, 19), 'white': (9, 12, 36, 18), 'rose': (9.5, 12.5, 36, 18),
    'flute': (5.5, 6.5, 42, 12), 'small': (7, 9, 30, 14), 'sweet': (7.5, 9.5, 31, 16),
}


def glass(kind, color, cls='glass', title=''):
    r1, r2, yb, yf = GLASS[kind]
    cx, cid = 20, uid('g')
    bowl = (f'M{cx - r1},5 C{cx - r2 - 1.5},{yb - 20} {cx - r2},{yb - 3} {cx},{yb} '
            f'C{cx + r2},{yb - 3} {cx + r2 + 1.5},{yb - 20} {cx + r1},5 Z')
    return (f'<svg class="{cls}" viewBox="0 0 40 64" role="img" aria-label="{title}">'
            f'<defs><clipPath id="{cid}"><path d="{bowl}"/></clipPath></defs>'
            f'<rect x="0" y="{yf}" width="40" height="{yb - yf + 2}" fill="{color}" clip-path="url(#{cid})"/>'
            f'<path d="{bowl}" fill="none" stroke="{INK}" stroke-width="1.5" stroke-linejoin="round"/>'
            f'<path d="M{cx},{yb} V57 M{cx - 9},59.5 Q{cx},55.5 {cx + 9},59.5" fill="none" stroke="{INK}" stroke-width="1.5" '
            f'stroke-linecap="round"/></svg>')


# ── HTML 도표 ─────────────────────────────────────────────
def chart(title, body, sub='', note='', cls='', id=''):
    return (f'<figure class="chart {cls}"{f" id={id}" if id else ""}><figcaption><b>{title}</b>{f"<span>{sub}</span>" if sub else ""}</figcaption>'
            f'{body}{f"<p class=note>{note}</p>" if note else ""}</figure>')


def hbar(rows, color=INK, unit='', maxv=None, d=0, lw=None, fmt=None):
    """rows: (이름, 값[, 색[, 덧말]])"""
    mx = maxv or max(r[1] for r in rows)
    o = [f'<ol class="hb"{f" style=--lw:{lw}" if lw else ""}>']
    for r in rows:
        c = r[2] if len(r) > 2 and r[2] else color
        ext = f'<small>{r[3]}</small>' if len(r) > 3 and r[3] else ''
        v = fmt(r[1]) if fmt else num(r[1], d)
        o.append(f'<li><span class="hb-l">{r[0]}{ext}</span><span class="hb-t"><i style="width:{r[1] / mx * 100:.1f}%;'
                 f'background:{c}"></i></span><span class="hb-v">{v}{unit}</span></li>')
    o.append('</ol>')
    return ''.join(o)


def share(items, h=26, labels=True, d=0):
    """items: (이름, 값, 색) — 합계 100으로 환산한 누적 막대."""
    tot = sum(i[1] for i in items)
    def ink(c):  # 밝은 칸에는 어두운 글자
        try:
            r, g, b = (int(c[i:i + 2], 16) for i in (1, 3, 5))
        except Exception:
            return ''
        return ';color:#17191B' if (r * 299 + g * 587 + b * 114) / 1000 > 165 else ''
    bar = ''.join(f'<i style="width:{v / tot * 100:.2f}%;background:{tint(c, .45) if c.startswith("#") and len(c) == 7 else c};color:#17191B">{num(v, d) if v / tot > .09 and labels else ""}</i>'
                  for _, v, c in items)
    leg = ''.join(f'<span><b style="background:{tint(c, .45) if c.startswith("#") and len(c) == 7 else c};box-shadow:inset 0 0 0 1.5px {c}"></b>{n} {num(v, d)}</span>' for n, v, c in items)
    return f'<div class="share" style="height:{h}px">{bar}</div><div class="share-l">{leg}</div>'


def stackrows(rows, maxv, unit='개월', legend=(), lw=None):
    """rows: (이름, [(값, 색)], 덧말) — 최소 숙성 기간처럼 구간을 이어 붙인 막대."""
    o = []
    if legend:
        o.append('<div class="share-l sr-leg">' + ''.join(f'<span><b style="background:{c}"></b>{n}</span>' for n, c in legend) + '</div>')
    o.append(f'<ol class="hb sr"{f" style=--lw:{lw}" if lw else ""}>')
    for name, segs, tail in rows:
        tot = sum(s[0] for s in segs)
        bar = ''.join(f'<i style="width:{v / maxv * 100:.2f}%;background:{c}"></i>' for v, c in segs)
        o.append(f'<li><span class="hb-l">{name}</span><span class="hb-t">{bar}</span>'
                 f'<span class="hb-v">{tail if tail else f"{num(tot)}{unit}"}</span></li>')
    o.append('</ol>')
    return ''.join(o)


def agerows(rows, maxv, lw=None, oak='오크통', total='출시까지', rest='그 밖(통·탱크·병)', none='규정 없음'):
    """최소 숙성 기간. rows: (이름, 오크통 개월 | None, 전체 개월 | (막대용 개월, '칸에 적을 글') | None[, 덧말])
    오크통 개월이 None이면 규정에 오크통 최소 기간이 없다는 뜻. 막대와 숫자 두 칸(오크통, 출시까지)을 함께 찍는다."""
    D, L = 'var(--ag-d,#7B1E3A)', 'var(--ag-l,#D2A3AE)'
    o = [f'<div class="share-l sr-leg"><span><b style="background:{D}"></b>{oak} 최소 기간</span>'
         f'<span><b style="background:{L}"></b>{rest}</span>'
         f'<span><b class="ag-no"></b>{oak} {none}</span></div>']
    o.append(f'<ol class="ag"{f" style=--lw:{lw}" if lw else ""}>')
    o.append(f'<li class="ag-h" aria-hidden="true"><span></span><span></span><span>{oak}</span><span>{total}</span></li>')
    for r in rows:
        name, ok, tot = r[0], r[1], r[2]
        tail = r[3] if len(r) > 3 else ''
        lab = None
        if isinstance(tot, (tuple, list)):   # (막대 길이용 개월, 칸에 적을 글)
            tot, lab = tot
        span = tot if tot is not None else (ok or 0)
        if ok:
            bar = (f'<i class="o" style="width:{ok / maxv * 100:.2f}%">{num(ok)}</i>'
                   + (f'<i class="r" style="width:{(span - ok) / maxv * 100:.2f}%"></i>' if span > ok else ''))
            oakv = f'<span class="ag-o"><b>{num(ok)}</b>개월</span>'
        else:
            bar = f'<i class="n" style="width:{span / maxv * 100:.2f}%"></i>'
            oakv = f'<span class="ag-o no">{none}</span>'
        totv = lab if lab else (f'<b>{num(tot)}</b>개월' if tot is not None else '—')
        o.append(f'<li><span class="ag-l">{name}{f"<small>{tail}</small>" if tail else ""}</span>'
                 f'<span class="ag-t">{bar}</span>{oakv}<span class="ag-v">{totv}</span></li>')
    o.append('</ol>')
    return ''.join(o)


def dotrows(rows):
    """rows: (이름, 개수, 색[, 덧말]) — 개수만큼 점을 찍는다."""
    o = ['<ol class="dg">']
    for r in rows:
        ext = f'<small>{r[3]}</small>' if len(r) > 3 else ''
        o.append(f'<li><span class="dg-l">{r[0]}{ext}</span><span class="dg-d" style="--c:{r[2]}">{"<i></i>" * r[1]}</span>'
                 f'<span class="dg-n">{r[1]}</span></li>')
    o.append('</ol>')
    return ''.join(o)


def ranges(rows, x0, x1, ticks, unit='', refs=(), w=640, lw=150, rh=30, tickfmt=None, aria=''):
    """구간 막대. rows: (이름, lo, hi, 색[, 값 글자]) · refs: (값, 글자)"""
    pw = w - lw - 70
    X = lambda v: lw + (v - x0) / (x1 - x0) * pw
    top = 26 + (14 if refs else 0)
    h = top + rh * len(rows) + 8
    o = [f'<svg class="rg" viewBox="0 0 {w} {h}" role="img" aria-label="{aria}">']
    for t in ticks:
        o.append(f'<line x1="{X(t):.1f}" y1="{top - 6}" x2="{X(t):.1f}" y2="{h - 6}" stroke="{RULE}" stroke-width="1"/>')
        o.append(T(X(t), top - 11, (tickfmt(t) if tickfmt else f'{t}{unit}'), 10.5, 500, INK3, 'middle', False, MONO))
    for v, s in refs:
        o.append(f'<line x1="{X(v):.1f}" y1="12" x2="{X(v):.1f}" y2="{h - 6}" stroke="{INK}" stroke-width="1" stroke-dasharray="3 3"/>')
        o.append(T(X(v) + 4, 12, s, 10.5, 700, INK, 'start', True))
    for i, r in enumerate(rows):
        y = top + i * rh
        lo, hi, c = r[1], r[2], r[3]
        o.append(T(lw - 12, y + rh / 2 + 4, r[0], 12.5, 700, INK, 'end', False))
        xa, xb = X(max(lo, x0)), X(min(hi, x1))
        open_end = hi > x1
        o.append(f'<rect x="{xa:.1f}" y="{y + 6}" width="{max(xb - xa, 3):.1f}" height="{rh - 12}" rx="5" fill="{c}"/>')
        if open_end:
            o.append(f'<path d="M{xb:.1f},{y + 6} l9,{(rh - 12) / 2} l-9,{(rh - 12) / 2} z" fill="{c}"/>')
        if len(r) > 4:
            o.append(T(xb + (14 if open_end else 7), y + rh / 2 + 4, r[4], 11, 700, INK2, 'start', False, MONO))
    o.append('</svg>')
    return ''.join(o)


def pyramid(levels, w=560, tier=48, aria=''):
    """levels: (이름, 덧말, 색) 위에서 아래로."""
    n = len(levels)
    pw, x0 = 220, 12
    h = tier * n + 16
    cx = x0 + pw / 2
    o = [f'<svg class="pyr" viewBox="0 0 {w} {h}" role="img" aria-label="{aria}">']
    for i, (name, sub, col) in enumerate(levels):
        y0, y1 = 8 + i * tier, 8 + (i + 1) * tier - 4
        a, b = pw / 2 * (i + .12) / n, pw / 2 * (i + 1) / n
        o.append(f'<path d="M{cx - a:.1f},{y0} L{cx + a:.1f},{y0} L{cx + b:.1f},{y1} L{cx - b:.1f},{y1} Z" fill="{col}"/>')
        ym = (y0 + y1) / 2
        o.append(f'<line x1="{cx + (a + b) / 2 + 6:.1f}" y1="{ym}" x2="{x0 + pw + 18}" y2="{ym}" stroke="{col}" stroke-width="1.2"/>')
        o.append(T(x0 + pw + 26, ym - 2, name, 14, 700, INK, 'start', False))
        o.append(T(x0 + pw + 26, ym + 14, sub, 11.5, 500, INK2, 'start', False))
    o.append('</svg>')
    return ''.join(o)


def meter(label, v, color, mx=5):
    return (f'<div class="mt"><span>{label}</span><b style="--c:{color}">'
            + ''.join(f'<i class="{"on" if i < v else ""}"></i>' for i in range(mx)) + '</b></div>')


def flow(rows):
    """rows: (이름, 색, [단계 또는 (단계, True=강조)])"""
    o = ['<div class="flow">']
    for name, col, steps in rows:
        li = ''.join(f'<li class="{"key" if isinstance(s, tuple) else ""}">{s[0] if isinstance(s, tuple) else s}</li>' for s in steps)
        o.append(f'<div class="fl" style="--c:{col}"><b>{name}</b><ol>{li}</ol></div>')
    o.append('</div>')
    return ''.join(o)


def timeline(events, color=RED):
    return ('<ol class="tl" style="--c:%s">' % color
            + ''.join(f'<li><b>{y}</b><p><strong>{t}</strong>{f" {d}" if d else ""}</p></li>' for y, t, d in events) + '</ol>')


def sec(no, sid, title, lead=''):
    return (f'<section class="sec" id="{sid}"><div class="sec-h"><span class="no">{no}</span><h2>{title}</h2></div>'
            + (f'<p class="sec-lead">{lead}</p>' if lead else ''))


def winelist(wines, title='대표 와인'):
    """wines: (이름, 원어 표기, 한 줄 설명) — 카드 안이나 본문에 넣는 대표 와인 목록."""
    li = ''.join(f'<li><b>{w[0]}</b>{f"<i lang=und>{w[1]}</i>" if len(w) > 1 and w[1] else ""}'
                 f'{f"<span>{w[2]}</span>" if len(w) > 2 and w[2] else ""}</li>' for w in wines)
    return f'<div class="fc-w"><p class="fc-wh">{title}</p><ul>{li}</ul></div>'


def cards(items, cols=3):
    """items: dict(no, name, en, color, soft, line, spec=[(k,v)], desc, note, chips=[(글자, 링크)], icon,
    wines=[(이름, 원어 표기, 한 줄 설명)], wines_title, feat='띠에 적을 글', body='덧붙일 HTML')"""
    o = [f'<div class="fcards c{cols}">']
    for it in items:
        c, s = it['color'], it.get('soft', '#F3F1EA')
        spec = ''.join(f'<div><dt>{k}</dt><dd>{v}</dd></div>' for k, v in it.get('spec', []))
        chips = ''.join((f'<a href="{u}">{t}</a>' if u else f'<span>{t}</span>') for t, u in it.get('chips', []))
        feat = it.get('feat')
        o.append(
            f'<article class="fcard{" feat" if feat else ""}" style="--fc:{c};--fs:{s}"{" id=" + it["id"] if it.get("id") else ""}>'
            + (f'<p class="fc-flag">{feat}</p>' if feat else '')
            + f'<div class="fc-top">{it.get("icon", "")}<div><p class="fc-no">{it.get("no", "")}</p>'
            f'<h3>{it["name"]}</h3>{f"""<p class="fc-line">{it["line"]}</p>""" if it.get("line") else ""}</div></div>'
            + (f'<dl class="fc-spec n{len(it["spec"])}">{spec}</dl>' if spec else '')
            + (f'<p class="fc-desc">{it["desc"]}</p>' if it.get('desc') else '')
            + (it.get('body', ''))
            + (f'<p class="fc-note">{it["note"]}</p>' if it.get('note') else '')
            + (winelist(it['wines'], it.get('wines_title', '대표 와인')) if it.get('wines') else '')
            + (f'<div class="fc-chips">{chips}</div>' if chips else '')
            + '</article>')
    o.append('</div>')
    return ''.join(o)


def matrix(cols, rows, lw=132, w=900, rh=30, aria='', legend=('주력', '보조'), stagger=False):
    """점 행렬. cols: (이름, 색) · rows: (이름, {열 이름: 2 주력 | 1 보조})"""
    n = len(cols)
    cw = (w - lw - 10) / n
    top = 46
    h = top + rh * len(rows) + 30
    o = [f'<svg class="scroll mx" viewBox="0 0 {w} {h}" role="img" aria-label="{aria}">']
    for j, (cn, cc) in enumerate(cols):
        x = lw + cw * (j + .5)
        parts = cn.split(' ')
        y1 = top - 4
        if stagger:
            yy = top - 27 if j % 2 == 0 else top - 11
            o.append(T(x, yy, cn, 11.5, 700, cc, 'middle', False))
            y1 = yy + 5
        elif len(parts) > 1:
            o.append(T(x, top - 25, parts[0], 11, 700, cc, 'middle', False))
            o.append(T(x, top - 12, ' '.join(parts[1:]), 11, 700, cc, 'middle', False))
        else:
            o.append(T(x, top - 12, cn, 11, 700, cc, 'middle', False))
        o.append(f'<line x1="{x:.1f}" x2="{x:.1f}" y1="{y1}" y2="{top + rh * len(rows)}" stroke="{RULE}" stroke-width="1"/>')
    for i, (rn, cells) in enumerate(rows):
        y = top + rh * i
        if i % 2 == 0:
            o.append(f'<rect x="0" y="{y}" width="{w}" height="{rh}" fill="#F7F6F1" opacity=".75"/>')
        o.append(T(lw - 12, y + rh / 2 + 4.5, rn, 12.5, 700, INK, 'end', False))
        for j, (cn, cc) in enumerate(cols):
            v = cells.get(cn, 0)
            if v:
                x = lw + cw * (j + .5)
                o.append(f'<circle cx="{x:.1f}" cy="{y + rh / 2:.1f}" r="{9 if v == 2 else 4.6}" fill="{cc}" '
                         f'fill-opacity="{1 if v == 2 else .55}"/>')
    yl = top + rh * len(rows) + 19
    o.append(f'<circle cx="{lw + 9}" cy="{yl - 4}" r="9" fill="{INK2}"/>' + T(lw + 24, yl, legend[0], 11, 500, INK2, 'start', False))
    o.append(f'<circle cx="{lw + 78}" cy="{yl - 4}" r="4.6" fill="{INK2}" fill-opacity=".55"/>' + T(lw + 89, yl, legend[1], 11, 500, INK2, 'start', False))
    o.append('</svg>')
    return ''.join(o)


def table(head, rows, cls='', minw=None):
    """head: 열 제목 · rows: 칸 목록(첫 칸은 행 제목). 칸이 (글자, 'n')이면 숫자 꼴."""
    def td(c):
        return f'<td class="{c[1]}">{c[0]}</td>' if isinstance(c, tuple) else f'<td>{c}</td>'
    th = ''.join(f'<th>{x}</th>' for x in head)
    body = ''.join(f'<tr><th>{r[0]}</th>{"".join(td(c) for c in r[1:])}</tr>' for r in rows)
    st = f' style="min-width:{minw}px"' if minw else ''
    return f'<div class="tbl-wrap"><table class="cmp {cls}"{st}><thead><tr>{th}</tr></thead><tbody>{body}</tbody></table></div>'


def dotgrid(groups, per_row=29, cell=15, gap=3, aria=''):
    """개수만큼 네모를 찍는다. groups: (개수, 색)"""
    tot = sum(g[0] for g in groups)
    nrow = math.ceil(tot / per_row)
    w, h = per_row * (cell + gap) - gap, nrow * (cell + gap) - gap
    o = [f'<svg viewBox="0 0 {w} {h}" role="img" aria-label="{aria}">']
    i = 0
    for cnt, col in groups:
        for _ in range(cnt):
            o.append(f'<rect x="{(i % per_row) * (cell + gap)}" y="{(i // per_row) * (cell + gap)}" width="{cell}" height="{cell}" rx="3" fill="{col}"/>')
            i += 1
    o.append('</svg>')
    return ''.join(o)


def mapbox(svg, side='', cls='', below='', hint=False):
    """지도 상자. side가 있으면 지도 옆에 목록을 둔다."""
    m = re.search(r'viewBox="0 0 ([\d.]+)', svg[:400])
    vw = float(m.group(1)) if m else 0
    if vw >= 400 and not hint:  # 좁은 화면에서는 줄이지 않고 옆으로 밀어 본다
        svg = (f'<div class="mscroll" style="--mw:{int(min(vw, 620))}px"><p class="map-hint">옆으로 밀어서 보기 →</p>{svg}</div>')
    inner = f'<div class="mapgrid {cls}"><div>{svg}</div><div>{side}</div></div>' if side else svg
    return (f'<div class="mapbox{" wide" if hint else ""}">{"<p class=map-hint>옆으로 밀어서 보기 →</p>" if hint else ""}'
            f'{inner}{below}</div>')


def kicker(key):
    return f'<a href="index.html">와인의 세계</a> · {CINFO[key]["en"].upper() if key != "others" else "AND MORE"}'


def box(title, text):
    return f'<div class="mythbox"><b>{title}</b><p>{text}</p></div>'


def blend(rows, note='', sub='여러 원액을 섞어 맛을 맞추는 법, 물 말고 더할 수 있는 것과 없는 것'):
    """술마다 같은 꼴로 쓰는 「섞어서 맞추기」 표. rows: (곳, 섞기, 넣는 것). 빈 칸은 빼고 적는다."""
    def cell(a, b):
        parts = ([f'<b>섞기</b> {a}'] if a else []) + ([f'<b>넣는 것</b> {b}'] if b else [])
        return '<br>'.join(parts)
    return chart('섞어서 맞추기와 더할 수 있는 것', table(['', '법과 공식 문서가 정한 것'], [[r[0], cell(r[1], r[2])] for r in rows], minw=340), sub, note)



# ── 병 속: 대표 와인의 포도와 만드는 법 ───────────────────
GRAPE = {  # 품종 색. 막대에서는 연하게 칠함
    '카베르네 소비뇽': '#7B1E3A', '메를로': '#B0566D', '카베르네 프랑': '#D08FA0', '프티 베르도': '#5B3A6E', '말벡': '#6A2C70',
    '카르메네르': '#8A2F4E', '피노 누아': '#B23A48', '뫼니에': '#C97F8B', '시라': '#4E2A4F', '시라즈': '#4E2A4F', '그르나슈': '#C4553F',
    '가르나차': '#C4553F', '무르베드르': '#7A3B2E', '쿠누아즈': '#A8623F', '생소': '#D98B6A', '카리냥': '#93452F', '가메': '#C2416B',
    '산지오베제': '#B5452F', '네비올로': '#9C3D54', '바르베라': '#8C2B45', '코르비나': '#A63A50', '론디넬라': '#C7707F', '몰리나라': '#E0A6AF',
    '알리아니코': '#6B2338', '네렐로 마스칼레제': '#B24A5A', '네렐로 카푸초': '#D48A95', '템프라니요': '#8E2F3C', '틴토 피노': '#8E2F3C',
    '그라시아노': '#5E2B4A', '마수엘로': '#B76A5A', '진판델': '#8B3A62', '프티트 시라': '#3F2440', '피노타주': '#7E2D40',
    '투리가 나시오날': '#5A2040', '투리가 프란카': '#8A4563', '틴타 로리스': '#A8616F', '틴토 캉': '#C58C92', '바가': '#B2506A',
    '샤르도네': '#D8BC62', '소비뇽 블랑': '#B9C75A', '세미용': '#E2A93F', '뮈스카델': '#EAD9A0', '리슬링': '#A9C27A', '슈냉 블랑': '#E3C766',
    '비오니에': '#EDB86E', '가르가네가': '#D9C46A', '트레비아노 디 소아베': '#EADFA8', '글레라': '#CBD27C', '피노 비앙코': '#E8DDB0',
    '모스카토 비앙코': '#F0C766', '지비보': '#E9B04F', '알바리뇨': '#C6CF72', '베르데호': '#B4C86A', '팔로미노 피노': '#D9B25A',
    '페드로 히메네스': '#8A5A2B', '마카베오': '#D7CC7A', '사렐로': '#C3C96E', '파레야다': '#E6DDA4', '토론테스': '#E5CB6B', '고슈': '#E7B9B4',
    '뮈스카 드 프롱티냥': '#E6B04C',
}


def gshare(grapes, h=22):
    """품종 비율 막대. grapes: (품종, 값[, 색[, 범례에 적을 글]]). 색을 안 주면 GRAPE에서 찾고, 없으면 회색."""
    items = [(g[0], g[1], (g[2] if len(g) > 2 and g[2] else GRAPE.get(g[0], '#B9BEC4')), (g[3] if len(g) > 3 else None)) for g in grapes]
    tot = sum(i[1] for i in items)
    def lab(v, t):
        return t if t else (num(v) if abs(v - round(v)) < 1e-9 else num(v, 1))
    bar = ''.join(f'<i style="width:{v / tot * 100:.2f}%;background:{tint(c, .45)};color:#17191B">{lab(v, t) if v / tot > .1 else ""}</i>' for _n, v, c, t in items)
    leg = ''.join(f'<span><b style="background:{tint(c, .45)};box-shadow:inset 0 0 0 1.5px {c}"></b>{n} {lab(v, t)}</span>' for n, v, c, t in items)
    return f'<div class="share" style="height:{h}px">{bar}</div><div class="share-l">{leg}</div>'


def grows(rows, lw='10.5em'):
    """품종 막대를 줄지어 견주는 도표. rows: (이름, 덧말, [(품종, 값), ...])"""
    return ''.join(f'<div class="sh-row gr" style="--lw:{lw}"><b>{n}{f"<small>{s}</small>" if s else ""}</b><div>{gshare(g)}</div></div>'
                   for n, s, g in rows)


def bottles(items, cols=3):
    """대표 와인의 「병 속」 카드: 무슨 포도로 어떻게 만드는지.
    items: dict(name, en, place, kind=종류 색, grapes=[(품종, 값), ...], basis='비율의 기준', facts=[(갈래, 글), ...])"""
    o = [f'<div class="wis c{cols}">']
    for it in items:
        c = it.get('kind', RED)
        g = it.get('grapes')
        o.append(f'<article class="wi" style="--fc:{c};--fs:{SOFT.get(c, "#F3F1EA")}"><div class="wi-h"><h4>{it["name"]}</h4>'
                 + (f'<i lang="und">{it["en"]}</i>' if it.get('en') else '')
                 + (f'<span>{it["place"]}</span>' if it.get('place') else '') + '</div>'
                 + (f'<div class="wi-g">{gshare(g, 20)}{f"""<p class="wi-b">{it["basis"]}</p>""" if it.get("basis") else ""}</div>' if g else '')
                 + '<dl class="wi-f">' + ''.join(f'<div><dt>{k}</dt><dd>{v}</dd></div>' for k, v in it.get('facts', [])) + '</dl></article>')
    o.append('</div>')
    return ''.join(o)


def subh(title, small=''):
    return f'<h3 class="sub-h">{title}{f"<small>{small}</small>" if small else ""}</h3>'


def legend(items):
    return '<div class="legend">' + ''.join(f'<span><i style="background:{c}"></i>{t}</span>' for t, c in items) + '</div>'


def numlist(items):
    """지도 옆 번호 목록. items: (번호, 색, 이름, 덧말)"""
    return ('<ol class="nl">' + ''.join(
        f'<li><i style="--c:{c}">{n}</i><span><b>{name}</b>{f"<small>{sub}</small>" if sub else ""}</span></li>'
        for n, c, name, sub in items) + '</ol>')


# ── 스타일 ────────────────────────────────────────────────
CSS = r'''
:root{color-scheme:light;--ground:#F7F6F1;--ink:#17191B;--ink-2:#474E54;--ink-3:#868C93;--rule:#E2DFD6;
  --acc:#7B1E3A;--acc-mark:#E8AEBB;--acc-soft:#FBEEF0;--acc-line:#EFD2D8;--acc-ink:#7B1E3A;
  --serif:"Noto Serif KR",serif;--sans:"IBM Plex Sans KR","Apple SD Gothic Neo","Malgun Gothic",system-ui,sans-serif;
  --mono:"IBM Plex Mono",ui-monospace,Menlo,monospace}
*{box-sizing:border-box}
html{scroll-behavior:smooth}
body{margin:0;background:var(--ground);color:var(--ink);font-family:var(--sans);line-height:1.65;-webkit-font-smoothing:antialiased;word-break:keep-all}
a{color:inherit}
[id]{scroll-margin-top:72px}
.wrap{max-width:1240px;margin:0 auto;padding:0 28px}
.sitebar{position:sticky;top:0;z-index:30;background:rgba(247,246,241,.92);backdrop-filter:blur(10px);border-bottom:1px solid var(--rule)}
.sitebar-in{max-width:1240px;margin:0 auto;padding:0 28px;height:56px;display:flex;align-items:center;justify-content:space-between;gap:20px}
.sb-home{font-family:var(--mono);font-weight:700;font-size:.84rem;letter-spacing:.2em;text-decoration:none;color:var(--ink);white-space:nowrap}
.sb-home i{display:inline-block;width:9px;height:9px;border-radius:50%;background:var(--acc);margin-right:10px}
.sb-right{display:flex;align-items:center;gap:10px;min-width:0}
.sb-nav{display:flex;gap:2px;overflow-x:auto}
.sb-nav a{font-size:.88rem;font-weight:600;text-decoration:none;color:var(--ink-2);padding:7px 11px;border-radius:999px;white-space:nowrap}
.sb-nav a:hover,.sb-nav a:focus-visible{background:#fff;color:var(--ink);outline:none;box-shadow:inset 0 0 0 1px var(--rule)}
.sb-nav a[aria-current]{background:#F3F1EC;background:color-mix(in srgb,var(--pc,var(--ink)) 13%,#fff);color:var(--pc,var(--ink));box-shadow:inset 0 0 0 1.5px color-mix(in srgb,var(--pc,var(--ink)) 55%,#fff)}
.sb-cmp{flex:none;display:inline-flex;align-items:center;gap:6px;padding:8px 16px;border-radius:999px;background:#fff;color:var(--ink);box-shadow:inset 0 0 0 1.5px var(--ink);font-size:.9rem;font-weight:700;text-decoration:none;white-space:nowrap}
.sb-cmp:hover,.sb-cmp:focus-visible{background:#ECE9E1;background:color-mix(in srgb,var(--acc,var(--ink)) 20%,#fff);outline:none}
header.phero{display:grid;grid-template-columns:minmax(0,7fr) minmax(0,5fr);gap:24px 48px;align-items:end;padding:40px 0 30px}
.ph-kicker{font-family:var(--mono);font-size:.8rem;font-weight:700;letter-spacing:.18em;color:var(--ink-3);margin:22px 0 16px}
.ph-kicker a{color:var(--pc,var(--acc));text-decoration:none}
.phero h1{margin:0;font-family:var(--serif);font-weight:900;font-size:clamp(2.1rem,4.8vw,3.6rem);letter-spacing:-.035em;line-height:1.14;text-wrap:balance}
.phero h1 em{font-style:normal;background:linear-gradient(transparent 62%,var(--mark,var(--acc-mark)) 62%,var(--mark,var(--acc-mark)) 92%,transparent 92%)}
.phero .sub{margin:18px 0 0;max-width:38em;font-size:1.04rem;color:var(--ink-2)}
.phero .sub b{color:var(--ink)}
.ph-facts{margin:0;display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);background:var(--ps,var(--acc-soft));border:1px solid var(--pl,var(--acc-line));border-radius:14px;overflow:hidden}
.ph-facts div{padding:16px 18px 18px;border-top:1px solid var(--pl,var(--acc-line));border-left:1px solid var(--pl,var(--acc-line));min-width:0}
.ph-facts div:nth-child(-n+2){border-top:0}
.ph-facts div:nth-child(odd){border-left:0}
.ph-facts dt{font-family:var(--serif);font-weight:900;font-size:1.9rem;line-height:1;letter-spacing:-.03em;white-space:nowrap}
.ph-facts dt small{font-family:var(--sans);font-size:.85rem;font-weight:700;color:var(--pc,var(--acc-ink));margin-left:5px;letter-spacing:0}
.ph-facts dd{margin:8px 0 0;font-size:.86rem;line-height:1.5;color:var(--ink-2)}
.ph-facts dd b{color:var(--ink)}
.cstrip{background:#fff;border:1px solid var(--rule);border-radius:18px;padding:18px 14px 12px;margin:6px 0 0}
.cs-cap{display:flex;justify-content:space-between;gap:12px;font-family:var(--mono);font-size:.74rem;font-weight:700;letter-spacing:.12em;color:var(--ink-3);margin:0 6px 8px}
.cs-row{display:grid;grid-template-columns:repeat(10,minmax(0,1fr));gap:2px;align-items:end}
.cs-item{display:flex;flex-direction:column;align-items:center;gap:6px;text-decoration:none;padding:6px 2px 4px;border-radius:12px}
.cs-item:hover{background:var(--ground)}
.cs-item .glass{width:100%;max-width:54px;height:auto}
.cs-item span{font-size:.76rem;font-weight:700;line-height:1.25;text-align:center;color:var(--fc)}
.cs-item small{font-size:.68rem;color:var(--ink-3);text-align:center;line-height:1.3}
.cs-grad{height:8px;border-radius:4px;margin:8px 6px 0}
.toc{display:flex;flex-wrap:wrap;gap:8px;margin:26px 0 0}
.toc a{white-space:nowrap;display:inline-flex;align-items:center;gap:8px;padding:9px 15px;border-radius:999px;background:#fff;border:1px solid var(--rule);text-decoration:none;font-size:.9rem;font-weight:700;color:var(--ink-2)}
.toc a i{width:10px;height:10px;border-radius:50%;background:var(--c,var(--ink-3))}
.toc a:hover{color:var(--ink);border-color:var(--ink-3)}
.sec{margin-top:76px}
.sec>*+*{margin-top:16px}
.sec-h{display:flex;align-items:baseline;gap:14px;border-bottom:2px solid var(--ink);padding-bottom:12px;margin-bottom:22px}
.sec-h .no{font-family:var(--mono);font-size:.82rem;font-weight:700;letter-spacing:.16em;color:var(--ink-3)}
.sec-h h2{flex:1;min-width:0;margin:0;font-family:var(--serif);font-weight:900;font-size:clamp(1.5rem,3vw,2.1rem);letter-spacing:-.03em;line-height:1.2}
.sec-lead{margin:-8px 0 22px;max-width:62em;color:var(--ink-2)}
.sub-h{margin:34px 0 12px;font-family:var(--serif);font-weight:900;font-size:1.3rem;letter-spacing:-.03em;line-height:1.4}
.sub-h small{display:inline-block;margin-left:10px;font-family:var(--sans);font-size:.84rem;font-weight:500;color:var(--ink-3);letter-spacing:0}
.fcards{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px}
.fcards.c2{grid-template-columns:repeat(2,minmax(0,1fr))}
.fcards.c1{grid-template-columns:minmax(0,1fr)}
.fcards.c4{grid-template-columns:repeat(4,minmax(0,1fr))}
.fcard{background:#fff;border:1px solid var(--rule);border-top:6px solid var(--fc);border-radius:16px;padding:20px 20px 18px;display:flex;flex-direction:column;min-width:0}
.fc-top{display:flex;gap:14px;align-items:center}
.fc-top>div{flex:1;min-width:0}
.fc-top .glass{width:50px;height:auto;flex:none}
.fc-top .num{flex:none;width:34px;height:34px;border-radius:50%;background:#F3F1EC;background:color-mix(in srgb,var(--fc) 13%,#fff);color:var(--fc);box-shadow:inset 0 0 0 1.5px color-mix(in srgb,var(--fc) 55%,#fff);font-family:var(--mono);font-weight:700;font-size:.95rem;display:flex;align-items:center;justify-content:center}
.fc-no{margin:0;font-family:var(--mono);font-size:.72rem;font-weight:700;letter-spacing:.12em;color:var(--fc)}
.fcard h3{margin:2px 0 0;font-family:var(--serif);font-weight:900;font-size:1.5rem;letter-spacing:-.03em;line-height:1.15;color:var(--fc)}
.fc-line{margin:4px 0 0;font-weight:700;font-size:.93rem}
.fc-spec{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:0;margin:16px 0 0;background:var(--fs);border-radius:10px;overflow:hidden}
.fc-spec.n2{grid-template-columns:repeat(2,minmax(0,1fr))}
.fc-spec.n1{grid-template-columns:minmax(0,1fr)}
.fc-spec div{padding:9px 12px;min-width:0}
.fc-spec div+div{border-left:1px solid #fff}
.fc-spec dt{font-family:var(--mono);font-size:.68rem;font-weight:700;letter-spacing:.1em;color:var(--fc)}
.fc-spec dd{margin:2px 0 0;font-size:.84rem;font-weight:700;line-height:1.35}
.fc-desc{margin:14px 0 0;font-size:.92rem;color:var(--ink-2)}
.fc-desc b{color:var(--ink)}
.fc-note{margin:10px 0 0;font-size:.84rem;color:var(--ink-2);padding:9px 12px;border-left:3px solid var(--fc);background:var(--fs);border-radius:0 8px 8px 0}
.fc-chips{display:flex;flex-wrap:wrap;gap:6px;margin-top:auto;padding-top:16px}
.fc-chips a,.fc-chips span{white-space:nowrap;font-size:.8rem;font-weight:700;text-decoration:none;padding:4px 10px;border-radius:999px;background:var(--fs);color:var(--fc);border:1px solid transparent}
.fc-chips a:hover{border-color:var(--fc)}
.mapbox{background:#fff;border:1px solid var(--rule);border-radius:18px;padding:16px}
.mapgrid{display:grid;grid-template-columns:minmax(0,3fr) minmax(0,2fr);gap:20px;align-items:start}
.mapgrid.tall{grid-template-columns:minmax(0,300px) minmax(0,1fr)}
.mapgrid>div,.g2>*,.g3>*,.g4>*,.cgrid>*,.fcards>*{min-width:0}
.mapgrid.even{grid-template-columns:minmax(0,1fr) minmax(0,1fr)}
.gmap{width:100%;height:auto;display:block;border-radius:10px}
.map-hint{display:none;margin:0 0 6px;font-size:.8rem;font-weight:700;color:var(--ink-3)}
.legend{display:flex;flex-wrap:wrap;gap:6px 16px;margin:10px 4px 2px;font-size:.84rem;color:var(--ink-2)}
.legend span{display:inline-flex;align-items:center;gap:6px;white-space:nowrap}
.legend i{width:12px;height:12px;border-radius:3px}
.nl{list-style:none;margin:0;padding:0;display:grid;gap:8px}
.nl li{display:grid;grid-template-columns:24px minmax(0,1fr);gap:10px;align-items:start;font-size:.9rem;line-height:1.45}
.nl i{font-style:normal;width:22px;height:22px;border-radius:50%;background:#F3F1EC;background:color-mix(in srgb,var(--c) 14%,#fff);color:var(--c);box-shadow:inset 0 0 0 1.5px var(--c);font-family:var(--mono);font-weight:700;font-size:.72rem;display:flex;align-items:center;justify-content:center;margin-top:1px}
.nl b{font-weight:700}
.nl small{display:block;font-size:.8rem;color:var(--ink-2)}
.chart{margin:0;background:#fff;border:1px solid var(--rule);border-radius:16px;padding:18px 18px 14px;min-width:0}
.chart figcaption{margin:0 0 12px;line-height:1.45}
.chart figcaption b{font-family:var(--serif);font-weight:900;font-size:1.08rem;letter-spacing:-.02em;margin-right:10px}
.chart figcaption span{display:inline-block;font-size:.8rem;color:var(--ink-3)}
.chart svg{width:100%;height:auto;display:block}
.g2{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:16px}
.g3{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px}
.g4{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:16px}
.chart+.chart,.g2+.g2,.chart+.g2,.g2+.chart{margin-top:16px}
.g2>.chart,.g3>.chart,.g4>.chart,.g2>div,.g3>div{margin-top:0}
.stk{display:grid;grid-template-columns:minmax(0,1fr);gap:16px;align-content:start}
.g2>.stk>.chart{margin-top:0}
.sec>*+.chart,.sec>*+.g2,.sec>*+.g3,.sec>*+.tbl-wrap,.sec>*+.fcards,.sec>*+.mapbox,.tbl-wrap+.chart,.chart+.tbl-wrap,.fcards+.chart,.chart+.fcards{margin-top:16px}
.narrow{max-width:760px;margin-left:auto;margin-right:auto}
.hb{list-style:none;margin:0;padding:0;display:grid;gap:7px}
.hb li{display:grid;grid-template-columns:var(--lw,7em) minmax(0,1fr) auto;gap:10px;align-items:center;font-size:.88rem}
.hb-l{font-weight:600;line-height:1.3}
.hb-l small{display:block;font-size:.74rem;font-weight:400;color:var(--ink-3)}
.hb-t{height:14px;background:#F0EDE5;border-radius:4px;overflow:hidden;display:flex}
.hb-t i{display:block;height:100%;min-width:2px}
.hb-t i:last-child{border-radius:0 4px 4px 0}
.hb-v{font-family:var(--mono);font-weight:700;font-size:.8rem;white-space:nowrap;min-width:3.6em;text-align:right}
.sr-leg{margin:0 0 10px}
.ag{list-style:none;margin:0;padding:0;display:grid;gap:8px}
.ag li{display:grid;grid-template-columns:var(--lw,12em) minmax(0,1fr) 5.4em 5.4em;gap:10px;align-items:center;font-size:.88rem}
.ag-h{font-family:var(--mono);font-size:.7rem!important;font-weight:700;letter-spacing:.06em;color:var(--ink-3);text-align:right}
.ag-l{font-weight:600;line-height:1.3}
.ag-l small{display:block;font-size:.74rem;font-weight:400;color:var(--ink-3)}
.ag-t{height:18px;background:#F0EDE5;border-radius:4px;overflow:hidden;display:flex}
.ag-t i{display:block;height:100%;min-width:2px;font-style:normal;font-family:var(--mono);font-size:.7rem;font-weight:700;line-height:18px;text-align:center;overflow:hidden}
.ag-t i.o{background:#F3F1EC;background:color-mix(in srgb,var(--ag-d,#7B1E3A) 13%,#fff);color:var(--ag-d,#7B1E3A);box-shadow:inset 0 0 0 1.5px color-mix(in srgb,var(--ag-d,#7B1E3A) 55%,#fff)}
.ag-t i.r{background:var(--ag-l,#D2A3AE)}
.ag-t i.n,.ag-no{background:repeating-linear-gradient(135deg,#D2A3AE 0,#D2A3AE 4px,#F4E7EA 4px,#F4E7EA 8px)!important}
.ag-t i:last-child{border-radius:0 4px 4px 0}
.ag-o,.ag-v{font-family:var(--mono);font-size:.8rem;white-space:nowrap;text-align:right;color:var(--ink-2)}
.ag-o b{color:var(--ag-d,#7B1E3A);font-size:.92rem}
.ag-v b{color:var(--ink);font-size:.92rem}
.ag-o.no{font-family:var(--sans);font-size:.76rem;font-weight:700;color:var(--ink-3)}
.fc-w{margin:14px 0 0;border-top:1px dashed var(--rule);padding-top:12px}
.fc-wh{margin:0 0 6px;font-family:var(--mono);font-size:.68rem;font-weight:700;letter-spacing:.12em;color:var(--fc,var(--ink-3))}
.fc-w ul{list-style:none;margin:0;padding:0;display:grid;gap:7px}
.fc-w li{font-size:.86rem;line-height:1.45;color:var(--ink-2);padding-left:12px;border-left:3px solid var(--fs,var(--rule))}
.fc-w li b{color:var(--ink);font-weight:700;margin-right:6px}
.fc-w li i{font-style:normal;font-family:var(--mono);font-size:.72rem;color:var(--ink-3);margin-right:6px;white-space:nowrap}
.fc-w li span{display:block}
.fcard.feat{border:2px solid var(--fc);border-top-width:6px;background:linear-gradient(180deg,var(--fs) 0,#fff 150px);box-shadow:0 10px 28px rgba(23,25,27,.07)}
.fc-flag{align-self:flex-start;margin:0 0 12px;padding:4px 12px;border-radius:999px;background:#F3F1EC;background:color-mix(in srgb,var(--fc) 13%,#fff);color:var(--fc);box-shadow:inset 0 0 0 1.5px color-mix(in srgb,var(--fc) 55%,#fff);font-size:.78rem;font-weight:700;letter-spacing:.02em}
.dg{list-style:none;margin:0;padding:0;display:grid;gap:9px}
.dg li{display:grid;grid-template-columns:var(--lw,8.5em) minmax(0,1fr) auto;gap:10px;align-items:start;font-size:.88rem}
.dg-l{font-weight:600;line-height:1.3}
.dg-l small{display:block;font-size:.74rem;font-weight:400;color:var(--ink-3)}
.dg-d{display:flex;flex-wrap:wrap;gap:3px;padding-top:3px}
.dg-d i{width:11px;height:11px;border-radius:50%;background:var(--c)}
.dg-n{font-family:var(--mono);font-weight:700;font-size:.84rem}
.share{display:flex;height:26px;border-radius:7px;overflow:hidden;margin:4px 0 8px}
.share i{display:flex;align-items:center;justify-content:center;font-style:normal;font-family:var(--mono);font-size:.72rem;font-weight:700;color:#17191B;white-space:nowrap;overflow:hidden}
.share-l{display:flex;flex-wrap:wrap;gap:4px 12px;font-size:.78rem;color:var(--ink-2)}
.share-l span{display:inline-flex;align-items:center;gap:5px;white-space:nowrap}
.share-l b{width:9px;height:9px;border-radius:2px;display:inline-block}
.sh-row{display:grid;grid-template-columns:var(--lw,6.5em) minmax(0,1fr);gap:10px;align-items:start;margin-top:12px}
.sh-row>b{font-size:.9rem;padding-top:6px}
.sh-row .share{margin-top:0}
.mt{display:grid;grid-template-columns:3.2em minmax(0,1fr);gap:8px;align-items:center;font-size:.76rem;color:var(--ink-2)}
.mt b{display:flex;gap:3px}
.mt i{width:100%;max-width:20px;height:7px;border-radius:3px;background:#EAE7DE}
.mt i.on{background:var(--c)}
.flow{display:grid;gap:10px;margin-bottom:18px}
.fl{display:grid;grid-template-columns:5.2em minmax(0,1fr);gap:12px;align-items:center;background:#fff;border:1px solid var(--rule);border-left:6px solid var(--c);border-radius:12px;padding:10px 14px}
.fl>b{font-family:var(--serif);font-weight:900;font-size:1.05rem;color:var(--c)}
.fl ol{list-style:none;margin:0;padding:0;display:flex;flex-wrap:wrap;gap:6px 0;align-items:center}
.fl li{font-size:.84rem;font-weight:600;padding:5px 10px;border-radius:8px;background:var(--ground);border:1px solid var(--rule);white-space:nowrap}
.fl li.key{background:#F3F1EC;background:color-mix(in srgb,var(--c) 14%,#fff);border-color:var(--c);color:var(--ink);font-weight:800}
.fl li+li{margin-left:20px;position:relative}
.fl li+li::before{content:"";position:absolute;left:-15px;top:50%;width:9px;height:2px;background:var(--ink-3)}
.fl li+li::after{content:"";position:absolute;left:-10px;top:50%;width:5px;height:5px;border-top:2px solid var(--ink-3);border-right:2px solid var(--ink-3);transform:translateY(-50%) rotate(45deg);margin-top:1px}
.mk{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:10px}
.mk.c2{grid-template-columns:repeat(2,minmax(0,1fr))}
.mk li{background:var(--ground);border:1px solid var(--rule);border-radius:12px;padding:10px 12px 12px;min-width:0}
.mk li.key{background:#fff;border-color:var(--c);box-shadow:inset 0 0 0 1.5px var(--c)}
.mk li.alt{background:#fff;border-style:dashed;border-color:var(--ink-3)}
.mk svg{display:block;width:100%;max-width:168px;height:auto;margin:0 auto 8px}
.mk li>b{display:block;font-size:.92rem;line-height:1.35}
.mk li>b i{display:inline-block;min-width:1.55em;height:1.55em;line-height:1.55em;margin-right:7px;border-radius:999px;background:#F3F1EC;background:color-mix(in srgb,var(--c) 13%,#fff);color:var(--c);box-shadow:inset 0 0 0 1.5px color-mix(in srgb,var(--c) 55%,#fff);font-family:var(--mono);font-style:normal;font-size:.76rem;font-weight:700;text-align:center;vertical-align:1px}
.mk li.alt>b i{background:var(--ink-3)}
.mk li>span{display:block;margin-top:4px;font-size:.82rem;line-height:1.55;color:var(--ink-2)}
.mk li>span b{color:var(--ink)}
.chart .note a{color:inherit;font-weight:700}
.sw{display:inline-block;width:13px;height:13px;border-radius:50%;margin-right:8px;vertical-align:-2px;box-shadow:inset 0 0 0 1px rgba(0,0,0,.18)}
.nl2{margin-top:14px;gap:0 28px}
.ck.y{color:var(--pc,var(--acc));font-size:1.05rem}.ck.n{color:var(--ink-3)}
table.ckt td{text-align:center}
table.ckt thead th+th{text-align:center}
.grp{margin:0 0 8px;font-family:var(--mono);font-size:.74rem;font-weight:700;letter-spacing:.12em;color:var(--c);border-top:2px solid var(--c);padding-top:8px}
.grp-b{break-inside:avoid;margin-bottom:16px}
.grp-cols{columns:2;column-gap:28px}
.tile{background:#fff;border:1px solid var(--rule);border-radius:14px;padding:14px 16px}
.tile b{display:block;font-family:var(--mono);font-size:.7rem;letter-spacing:.14em;color:var(--pc,var(--acc))}
.tile strong{display:block;font-family:var(--serif);font-weight:900;font-size:1.08rem;letter-spacing:-.02em;margin:3px 0 4px}
.tile p{margin:0;font-size:.86rem;color:var(--ink-2);line-height:1.55}
.sec>*+.g4,.sec>*+.tl{margin-top:16px}
.cgrid{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:12px}
a.tile{text-decoration:none;color:inherit;display:block;transition:border-color .15s,transform .15s}
a.tile:hover{border-color:var(--pc,var(--acc));transform:translateY(-1px)}
.ct{display:grid!important;grid-template-columns:minmax(0,1fr) auto;gap:8px;align-items:center}
.ct .sil{opacity:.9}
.sec>*+.cgrid,.cgrid+.g2,.cgrid+.g3{margin-top:16px}
@media (min-width:1001px){.cgrid.c3{grid-template-columns:repeat(3,minmax(0,1fr))}}
.tile+.tile{margin-top:0}
.terms{list-style:none;margin:0;padding:0}
.terms li{padding:9px 0;border-top:1px solid var(--rule);font-size:.9rem;color:var(--ink-2);line-height:1.6}
.terms li:first-child{border-top:0;padding-top:2px}
.terms li b{display:inline-block;min-width:5.6em;margin-right:10px;color:var(--ink);font-weight:700}
.tl{list-style:none;margin:0;padding:0;columns:2;column-gap:36px}
.tl li{break-inside:avoid;display:grid;grid-template-columns:5.6em minmax(0,1fr);gap:14px;padding:0 0 14px;position:relative}
.tl li b{font-family:var(--mono);font-weight:700;font-size:.9rem;color:var(--c);text-align:right;padding-top:1px}
.tl li p{margin:0;font-size:.9rem;color:var(--ink-2);padding-left:16px;border-left:2px solid var(--rule);position:relative}
.tl li p::before{content:"";position:absolute;left:-6px;top:6px;width:10px;height:10px;border-radius:50%;background:#fff;border:2.5px solid var(--c)}
.tl li p strong{color:var(--ink);display:block}
.mythbox{margin:18px 0 0;padding:14px 18px;border-radius:12px;background:var(--ps,var(--acc-soft));border:1px solid var(--pl,var(--acc-line))}
.mythbox>b{display:block;font-size:.95rem}
.mythbox>b::before{content:"알아두기";font-family:var(--mono);font-size:.68rem;letter-spacing:.12em;color:var(--pc,var(--acc-ink));margin-right:8px}
.mythbox p{margin:4px 0 0;font-size:.9rem;color:var(--ink-2)}
.note{font-size:.8rem;color:var(--ink-3);margin:10px 2px 0;line-height:1.5}
.kj{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:16px}
.kjc{display:flex;flex-direction:column;background:#fff;border:1px solid var(--rule);border-top:6px solid var(--fc);border-radius:18px;padding:18px 18px 16px;text-decoration:none;transition:transform .15s;min-width:0}
.kjc:hover{transform:translateY(-2px);border-color:var(--fc)}
.kjc-top{display:flex;justify-content:space-between;gap:10px;align-items:flex-start}
.kjc .k{font-family:var(--mono);font-size:.7rem;font-weight:700;letter-spacing:.12em;color:var(--ink-3)}
.kjc h3{white-space:nowrap;margin:2px 0 0;font-family:var(--serif);font-weight:900;font-size:1.55rem;letter-spacing:-.03em;color:var(--fc)}
.kjc .sil{flex:none;width:62px;height:62px}
.kjc p{margin:8px 0 0;font-size:.88rem;color:var(--ink-2)}
.kjc dl{margin:12px 0 0;display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);background:var(--fs);border-radius:10px;overflow:hidden}
.kjc dl div{padding:8px 10px}
.kjc dl div+div{border-left:1px solid #fff}
.kjc dt{font-family:var(--mono);font-size:.64rem;font-weight:700;letter-spacing:.08em;color:var(--fc)}
.kjc dd{margin:1px 0 0;font-family:var(--mono);font-weight:700;font-size:.92rem}
.kjc .tags{display:flex;flex-wrap:wrap;gap:5px;margin-top:12px}
.kjc .tags span{white-space:nowrap;font-size:.76rem;font-weight:700;padding:3px 9px;border-radius:999px;background:var(--fs);color:var(--fc)}
.kjc .go{margin-top:auto;padding-top:14px;font-weight:700;font-size:.9rem;color:var(--fc)}
.tbl-wrap{background:#fff;border:1px solid var(--rule);border-radius:16px;overflow-x:auto}
table.cmp{border-collapse:collapse;width:100%;font-size:.88rem;min-width:720px}
.cmp th,.cmp td{padding:10px 12px;text-align:left;border-bottom:1px solid var(--rule);vertical-align:top}
.cmp thead th{font-family:var(--mono);font-size:.7rem;letter-spacing:.1em;color:var(--ink-3);background:var(--ground);white-space:nowrap}
.cmp tbody th{font-family:var(--serif);font-weight:900;font-size:1rem;white-space:nowrap}
.cmp tbody tr:last-child th,.cmp tbody tr:last-child td{border-bottom:0}
.cmp td.n{font-family:var(--mono);font-weight:700;white-space:nowrap}
.cmp td.h{text-align:center;font-family:var(--mono);font-weight:700}
.cmp a{text-decoration:none}
.eq{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:10px}
.eq div{background:#fff;border:1px solid var(--rule);border-radius:12px;padding:10px 12px;display:flex;flex-direction:column;gap:2px}
.eq small{font-size:.74rem;color:var(--ink-3)}
.eq b{font-size:.98rem}
.eq span{font-size:.84rem;font-weight:700;color:var(--c)}
.eq span::before{content:"= ";color:var(--ink-3);font-weight:400}
.src{columns:2;font-size:.84rem;color:var(--ink-2);padding-left:18px;margin:14px 0 0}
.src li{break-inside:avoid;margin-bottom:3px}
.src a{text-decoration-color:var(--rule);overflow-wrap:anywhere}
.pager{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:14px;margin-top:56px}
.pager a{display:block;padding:18px 20px;border-radius:14px;background:#fff;border:1px solid var(--rule);text-decoration:none}
.pager a.home{background:#F3F1EC;border-color:var(--ink);color:var(--ink)}
.pager a.home small{color:#B9BEC4}
.pager a:hover{border-color:var(--ink-3)}
.pager small{display:block;font-family:var(--mono);font-size:.72rem;font-weight:700;letter-spacing:.14em;color:var(--ink-3)}
.pager b{font-size:1.05rem}
.pager.all{grid-template-columns:repeat(4,minmax(0,1fr));gap:10px}
.pager.all a{padding:14px 14px;border-top:5px solid var(--fc)}
.pager.all b{font-size:.98rem;white-space:nowrap}
.sitefoot{margin-top:56px;border-top:2px solid var(--ink);padding:24px 0 56px;display:flex;justify-content:space-between;gap:12px 40px;flex-wrap:wrap;font-size:.86rem;color:var(--ink-3)}
.sitefoot b{font-family:var(--mono);font-size:.84rem;letter-spacing:.2em;color:var(--ink)}
.vgrid{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:14px}
.vcard{background:#fff;border:1px solid var(--rule);border-left:6px solid var(--fc);border-radius:14px;padding:14px 16px 14px;display:flex;flex-direction:column;gap:5px;min-width:0}
.vcard h3{margin:0;font-family:var(--serif);font-weight:900;font-size:1.22rem;letter-spacing:-.03em;line-height:1.2;color:var(--fc)}
.vcard .en{margin:-4px 0 6px;font-size:.78rem;color:var(--ink-3)}
.vcard .ar{margin:6px 0 0;font-size:.84rem;color:var(--ink-2);line-height:1.45}
.vcard .fc-chips{padding-top:10px}
.bshape{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:10px;text-align:center}
.bshape svg{height:170px;width:auto;margin:0 auto 6px}
.bshape b{display:block;font-size:.92rem}
.bshape span{display:block;font-size:.8rem;color:var(--ink-2)}
.bshape small{display:block;font-size:.74rem;color:var(--ink-3);line-height:1.35}
.kjc.kor{margin-top:16px}
.kor-g{display:grid;grid-template-columns:minmax(0,5fr) minmax(0,7fr);gap:12px 36px;align-items:center}
.kjc.kor h3{font-size:1.2rem;color:var(--ink)}
.kjc.kor:hover{transform:none;border-color:var(--rule)}
.kjc.kor .share{margin-top:14px}
.kjc.kor .hb{margin-top:0;gap:6px}
.kjc.kor .hb li{gap:8px;font-size:.84rem}
.kjc.kor .hb-v{min-width:2.8em}
.cmp.heat td.h{border-left:1px solid #fff;font-size:.86rem}
.wis{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:14px}
.wis.c2{grid-template-columns:repeat(2,minmax(0,1fr))}
.wis.c4{grid-template-columns:repeat(4,minmax(0,1fr))}
.wis>*{min-width:0}
.wi{background:#fff;border:1px solid var(--rule);border-left:6px solid var(--fc);border-radius:14px;padding:14px 16px 14px}
.wi-g{margin-top:11px}
.wi-h h4{margin:0;font-family:var(--serif);font-weight:900;font-size:1.14rem;letter-spacing:-.02em;line-height:1.25;color:var(--fc)}
.wi-h i{display:block;font-style:normal;font-family:var(--mono);font-size:.72rem;color:var(--ink-3);margin-top:1px;overflow-wrap:anywhere}
.wi-h span{display:block;font-size:.82rem;font-weight:700;color:var(--ink-2);margin-top:3px}
.wi-g .share{margin:0 0 6px}
.wi-b{margin:5px 0 0;font-size:.74rem;color:var(--ink-3)}
.wi-f{margin:11px 0 0;display:grid;gap:5px}
.wi-f div{display:grid;grid-template-columns:3.4em minmax(0,1fr);gap:9px;font-size:.86rem;line-height:1.5}
.wi-f dt{font-family:var(--mono);font-size:.68rem;font-weight:700;letter-spacing:.04em;color:var(--fc);padding-top:3px}
.wi-f dd{margin:0;color:var(--ink-2)}
.wi-f dd b{color:var(--ink)}
.sec>*+.wis,.chart+.wis,.wis+.chart,.wis+.g2,.wis+.g3,.g3+.wis,.g2+.wis,.sub-h+.wis,.wis+.tbl-wrap,.tbl-wrap+.wis,.mk+.g3,.mk+.tbl-wrap,.g3+.mk,.chart+.mk{margin-top:16px}
.sh-row.gr>b{padding-top:1px;line-height:1.3}
.sh-row>b small{display:block;font-size:.74rem;font-weight:400;color:var(--ink-3)}
.sh-row.gr+.sh-row.gr{margin-top:10px;padding-top:10px;border-top:1px dashed var(--rule)}
.mk.c3{grid-template-columns:repeat(3,minmax(0,1fr))}
@media (max-width:1000px){
  header.phero{grid-template-columns:minmax(0,1fr)}
  .fcards,.fcards.c4,.g3,.g4,.cgrid{grid-template-columns:minmax(0,1fr) minmax(0,1fr)}
  .mk{grid-template-columns:repeat(3,minmax(0,1fr))}
  .kj,.vgrid,.wis,.wis.c4{grid-template-columns:minmax(0,1fr) minmax(0,1fr)}
  .mapgrid,.mapgrid.even{grid-template-columns:minmax(0,1fr)}
  .cs-row{grid-template-columns:repeat(5,minmax(0,1fr));row-gap:10px}
  .eq{grid-template-columns:repeat(3,minmax(0,1fr))}
}
@media (max-width:940px){.sb-nav{display:none}}
@media (max-width:640px){
  .wrap,.sitebar-in{padding-left:16px;padding-right:16px}
  .sb-cmp{padding:7px 13px;font-size:.84rem}
  .sb-home{font-size:.76rem;letter-spacing:.12em}
  .sb-home i{margin-right:7px}
  .fcards,.fcards.c2,.fcards.c4,.g2,.g3,.g4,.kj,.pager,.wis,.wis.c2,.wis.c4{grid-template-columns:minmax(0,1fr)}
  .sh-row.gr{grid-template-columns:minmax(0,1fr);gap:4px}
  .kor-g{grid-template-columns:minmax(0,1fr)}
  .grp-cols{columns:1}
  .bshape{grid-template-columns:minmax(0,1fr) minmax(0,1fr)}
  .pager.all{grid-template-columns:minmax(0,1fr) minmax(0,1fr)}
  .bshape svg{height:130px}
  .mapgrid.tall{grid-template-columns:minmax(0,1fr)}
  .mapgrid.tall .gmap{max-width:300px;margin:0 auto}
  .src,.tl{columns:1}
  .eq{grid-template-columns:minmax(0,1fr) minmax(0,1fr)}
  .mapbox.wide{overflow-x:auto;padding:14px 10px 8px}
  .mapbox.wide .gmap.w{min-width:720px}
  .mapbox.wide .map-hint{display:block}
  .mscroll{overflow-x:auto;-webkit-overflow-scrolling:touch;max-width:100%}
  .mscroll>.gmap{min-width:var(--mw,560px)}
  .mscroll>.map-hint{display:block;position:sticky;left:0}
  .ph-facts dt{font-size:1.5rem}
  .fl{grid-template-columns:minmax(0,1fr);gap:6px}
  .chart{overflow-x:auto}
  .chart>svg{min-width:540px}
  .chart>svg.scroll{min-width:680px}
  .chart>svg.xscroll{min-width:800px}
  .mk,.mk.c2,.mk.c3{grid-template-columns:minmax(0,1fr) minmax(0,1fr)}
  .chart:has(>svg)::after{content:'옆으로 밀어서 보기 →';display:block;position:sticky;left:0;margin-top:6px;font-family:var(--mono);font-size:.68rem;letter-spacing:.04em;color:var(--ink-3)}
  .hb li{grid-template-columns:var(--lw,6em) minmax(0,1fr) auto}
  .ag li{grid-template-columns:minmax(0,1fr) 4.6em 4.6em;gap:4px 8px}
  .ag li .ag-l{grid-column:1/4}
  .ag-h span:first-child{display:none}
  .ag-h span:nth-child(2){grid-column:1}
}
'''

# ── 여러 나라를 한 쪽에 담는 페이지(oceania.py, others.py)의 공용 부품 ──
def tile(d, n, t, c=None):
    return f'<div class="tile"{f" style=--pc:{c}" if c else ""}><b>{d}</b><strong>{n}</strong><p>{t}</p></div>'


def mapdot(name, lon, lat, col=INK, r=2.6):
    return '<circle cx="%.1f" cy="%.1f" r="%s" fill="#fff" stroke="%s" stroke-width="1.4"/>' % (*pt(name, lon, lat), r, col)


def grp(t, c, rows):
    return f'<div class="grp-b"><h3 class="grp" style="--c:{c}">{t}</h3>' + numlist(rows) + '</div>'


def wines(c, ta, a, tb, b):
    """나라별 대표 와인. 두 묶음(묶음 이름, 와인 목록)을 나란히 둔다."""
    return chart('대표 와인', f'<div class="g2" style="--fc:{c}">' + winelist(a, ta) + winelist(b, tb) + '</div>')


def inside_block(small, items, cols, note=''):
    return (subh('대표 와인의 병 속', small) + bottles(items, cols=cols)
            + (f'<p class="note">{note}</p>' if note else ''))


FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         '<link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@500;700&family=IBM+Plex+Sans+KR:wght@400;500;600;700'
         '&family=Noto+Serif+KR:wght@700;900&display=swap" rel="stylesheet">')

STAMP = '2026.12.11'
HOME = None  # build.py가 '../index.html'로 바꾼다. 왼쪽 위 상표가 이 주소(욧빠라테 첫 화면)로 간다.


def page(*, key, title, search, kicker, h1, sub, facts, toc, body, sources, pager=''):
    """key: 'hub' 또는 나라 키."""
    hub = key == 'hub'
    ci = None if hub else CINFO[key]
    var = '' if hub else f' style="--pc:{ci["c"]};--ps:{ci["soft"]};--pl:{ci["soft"]};--mark:{ci["soft"]}"'
    nav = ''.join(f'<a href="{CINFO[k]["file"]}"{" aria-current=page" if k == key else ""}>{CINFO[k]["ko"]}</a>' for k, *_ in COUNTRIES)
    cmp_ = ('<a class="sb-cmp" href="#countries">나라별 와인 <span aria-hidden="true">↓</span></a>' if hub
            else '<a class="sb-cmp" href="index.html"><span aria-hidden="true">←</span> 와인의 세계</a>')
    facts_h = ''.join(f'<div><dt>{a}<small>{b}</small></dt><dd>{c}</dd></div>' for a, b, c in facts)
    toc_h = ''.join(f'<a href="#{i}"><i style="--c:{c}"></i>{t}</a>' for i, t, c in toc)
    src_h = ''.join(f'<li><a href="{u}">{t}</a></li>' for t, u in sources)
    if hub and HOME:  # 욧빠라테 아래에 있을 때는 위로 가는 길을 덧붙인다
        kicker = f'<a href="{HOME}"><span class="yo" style="color:#C2452D">욧</span>빠라테</a> · {kicker}'
    return f'''<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="utf-8">
<title>{title}</title>
<meta name="claude:search" content="{search}">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="description" content="{search}">
{FONTS}
<style>{CSS}</style>
</head>
<body{var}>
<!-- 이 파일은 src/build.py가 생성. 내용은 src/ 안의 파일에서 수정. -->
<div class="sitebar"><div class="sitebar-in">
<a class="sb-home" href="{HOME or 'index.html'}"{' title="욧빠라테 첫 화면으로"' if HOME else ''}><i></i>SK YOPPALATTE LAB</a>
<div class="sb-right"><nav class="sb-nav" aria-label="나라별 페이지">{nav}</nav>{cmp_}</div>
</div></div>
<div class="wrap">
<header class="phero">
<div><p class="ph-kicker">{kicker}</p><h1>{h1}</h1><p class="sub">{sub}</p></div>
<dl class="ph-facts">{facts_h}</dl>
</header>
<nav class="toc" aria-label="이 페이지 차례">{toc_h}</nav>
{body}
<section class="sec" id="sources"><div class="sec-h"><span class="no">출처</span><h2>수치와 사실의 근거</h2></div>
<ol class="src">{src_h}</ol></section>
{pager}
<footer class="sitefoot"><span><b>SK YOPPALATTE LAB</b> 제작 · {STAMP} 작성</span>
<span>지도·잔·병 그림은 직접 그린 그래픽. 어느 회사의 로고도 사용하지 않음. 지도 바탕은 Natural Earth(퍼블릭 도메인), 산지 위치는 대략의 표시.</span></footer>
</div>
</body>
</html>
'''


def country_pager(key):
    ks = [k for k, *_ in COUNTRIES]
    i = ks.index(key)
    p, n = ks[i - 1], ks[(i + 1) % len(ks)]
    return (f'<nav class="pager" aria-label="다른 페이지">'
            f'<a href="{CINFO[p]["file"]}"><small>← 이전</small><b>{CINFO[p]["ko"]}</b></a>'
            f'<a class="home" href="index.html"><small>중심 페이지</small><b>← 와인의 세계</b></a>'
            f'<a href="{CINFO[n]["file"]}"><small>다음 →</small><b>{CINFO[n]["ko"]}</b></a></nav>')


def fit_svgs(html, k=1.0, classes=('wk-svg', 'nh-svg', 'bj-svg', 'rg', 'ch-svg')):
    """본문 그림(SVG)이 화면 폭만큼 늘어나 글자가 커지지 않도록, 그린 크기의 k배까지만 넓어지게 함.
    와인 페이지의 도표 글씨 크기에 맞추기 위한 것. 지도(gmap)는 건드리지 않음."""
    import re

    def rep(m):
        tag = m.group(0)
        cls = re.search(r'class="([^"]*)"', tag)
        vb = re.search(r'viewBox="[\d.\-]+ [\d.\-]+ ([\d.]+) [\d.]+"', tag)
        if not cls or not vb or 'style=' in tag or not set(cls.group(1).split()) & set(classes):
            return tag
        return tag.replace('<svg ', f'<svg style="display:block;max-width:{round(float(vb.group(1)) * k)}px;margin-left:auto;margin-right:auto" ', 1)
    return re.sub(r'<svg [^>]*>', rep, html)
