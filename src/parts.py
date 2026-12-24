"""새 디자인의 도표 부품. 폰에서도 옆으로 밀지 않고 읽히도록 글자는 HTML, 그림만 SVG."""
import art
from art import lt, dk


_soft = art.soften


def spanbars(rows, x0, x1, ticks=(), unit='', refs=(), aria='', base=False, tickfmt=None):
    """구간 막대. rows: (이름, 덧말, 아래, 위, 색, 값 글자, 열린 끝). base=True면 0부터 아래값까지 진하게, 위값까지 연하게.
    refs: (값, 글자) — 세로 점선."""
    P = lambda v: max(0, min(100, (v - x0) / (x1 - x0) * 100))
    li = []
    for r in rows:
        a, b, lo, hi, c, lab = r[:6]
        op = r[6] if len(r) > 6 else False
        c = _soft(c)
        L, R = P(lo), P(hi)
        if base:
            bar = f'<i style="left:0;width:{L:.1f}%;background:{c}"></i>' + (f'<i style="left:{L:.1f}%;width:{R - L:.1f}%;background:{lt(c, .55)}"></i>' if hi > lo else '')
        else:
            bar = f'<i style="left:{L:.1f}%;width:{max(R - L, 1.2):.1f}%;background:{c}"></i>'
        if len(r) > 7 and r[7]:                              # 이어지는 둘째 구간
            a2, b2, c2 = r[7]
            bar += f'<i style="left:{P(a2):.1f}%;width:{P(b2) - P(a2):.1f}%;background:{_soft(c2)}"></i>'
        if op:
            bar += f'<i class="op" style="left:{R:.1f}%;color:{c}"></i>'
        ref = ''.join(f'<u style="left:{P(v):.1f}%"></u>' for v, _t in refs)
        li.append(f'<li><p><b>{a}</b>{f"<small>{b}</small>" if b else ""}<span>{lab}</span></p><div>{bar}{ref}</div></li>')
    ax = ''.join(f'<span style="left:{P(t):.1f}%">{tickfmt(t) if tickfmt else f"{t}{unit}"}</span>' for t in ticks if x0 <= t <= x1)
    rf = ('<p class="key">' + ''.join(f'<span><i class="ln"></i>{t}</span>' for _v, t in refs) + '</p>') if refs else ''
    return f'<div class="sp" role="group" aria-label="{aria}"><ol>{"".join(li)}</ol>' + (f'<div class="ax" aria-hidden="true">{ax}</div>' if ax else '') + rf + '</div>'


def picrow(items, n=3, cls=''):
    """그림을 나란히. items: (svg, 이름, 덧말)"""
    return f'<ul class="picrow n{n} {cls}">' + ''.join(f'<li>{s}<b>{a}</b><span>{b}</span></li>' for s, a, b in items) + '</ul>'


def stills3():
    """목이 길고 좁은 증류기, 등불 모양, 짧고 넓은 양파 모양."""
    c = art.COPPER

    def one(neck, bulge=False, sx=1.0, flow=False):
        g = art.still(74, 246, 1.0, neck=neck)
        if sx != 1:
            g = f'<g transform="translate({74 - 74 * sx:.0f},0) scale({sx},1)">{g}</g>'
        if bulge:
            y = 246 - 84 - 92 * neck * .42
            g += f'<ellipse cx="74" cy="{y:.0f}" rx="26" ry="19" fill="{c}"/><path d="M76,{y - 19:.0f}a26,19 0 0 1 0,38q14,-19 0,-38z" fill="{dk(c, .3)}" opacity=".5"/><path d="M56,{y - 6:.0f}q4,-8 12,-9" stroke="{lt(c, .62)}" stroke-width="4" fill="none" stroke-linecap="round"/>'
        if flow:
            g += ''.join(f'<path d="M50,{y}v14m-5,-5l5,6l5,-6" fill="none" stroke="#5E93B0" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>' for y in (62, 90, 118))
        return f'<svg viewBox="0 0 {212 if sx == 1 else 236} 256" aria-hidden="true">{g}</svg>'
    return picrow([(one(1.32, flow=True), '목이 길고 좁은 증류기', '가볍고 섬세한 술'), (one(1.0, True), '등불 모양 증류기', '증류소마다 개성'), (one(.42, sx=1.18), '짧고 넓은 증류기', '무겁고 기름진 술')]) + '<p class="memo">파란 화살표는 목에서 식어 솥으로 되돌아가는 증기(환류)</p>'


def cask_sizes(rows):
    """통의 크기. 그림의 크기는 부피의 세제곱근에 비례. rows: (이름, 원어, 아래 L, 위 L, 덧말)"""
    o = []
    for a, en, lo, hi, lab in rows:
        k = (hi if hi else lo) ** (1 / 3) / 700 ** (1 / 3)
        w, h = 100 * k, 74 * k
        o.append((f'<svg viewBox="0 0 110 84" aria-hidden="true">{art.cask_side(55 - w / 2, 80, w, h)}</svg>', a, lab))
    return picrow(o, 3, 'six') + '<p class="memo">용량은 대략의 값, 펀천은 출처마다 500~700 L. 그림의 크기는 부피의 세제곱근에 비례. 스카치, 아일랜드, 일본, 캐나다 규칙의 상한은 <b>700 L</b></p>'


def cut3():
    """한 번의 증류를 셋으로 나누는 컷."""
    return ('<div class="cut3"><div class="a"><b>초류</b><span>먼저 나오는 독한 부분</span></div><div class="h"><b>중류, 하트</b><span>이 부분만 통에 담음</span></div><div class="a"><b>후류</b><span>나중에 나오는 무거운 부분</span></div></div>'
            '<p class="memo">왼쪽에서 오른쪽으로 시간이 흐름. 두 경계가 「컷」. 초류와 후류는 다음 증류의 솥으로 되돌림</p>')


def stave():
    """통 널 한 장의 단면."""
    grain = ''.join(f'<path d="M250,{18 + k * 19}C350,{10 + k * 19} 450,{28 + k * 19} 600,{18 + k * 19}" fill="none" stroke="#CDAA78" stroke-width="1.6"/>' for k in range(9))
    s = (f'<svg viewBox="0 0 600 190" role="img" aria-label="통 널 단면. 왼쪽부터 술, 숯층, 구운 층, 생나무" preserveAspectRatio="none"><rect width="100" height="190" fill="#F3D58E"/><rect x="100" width="56" height="190" fill="#5A4A42"/><rect x="156" width="94" height="190" fill="#B9804F"/><rect x="250" width="350" height="190" fill="#E8D0AB"/>{grain}'
         '<path d="M20,56H214m-12,-8l14,8l-14,8M214,134H34m12,-8l-14,8l14,8" fill="none" stroke="#fff" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></svg>')
    it = [('#F3D58E', '술', '통 안에서 나무 속으로 스며들었다 나오기를 거듭하며 성분을 녹여냄'), ('#5A4A42', '숯층(차)', '거름. 황 화합물(예: 다이메틸 설파이드)처럼 거친 성분을 붙잡아 줄임'),
          ('#B9804F', '구운 층(토스트)', '단맛과 향. 열이 헤미셀룰로스를 당으로(숯층 아래 캐러멜 같은 층), 리그닌을 바닐린(바닐라)과 과이어콜(연기) 같은 성분으로 바꿈'), ('#E8D0AB', '생나무', '향과 떫음. 오크 락톤(코코넛 같은 향), 타닌이 술에 녹아듦')]
    return f'<div class="stave">{s}</div>' + '<ul class="keyl">' + ''.join(f'<li><i style="background:{c}"></i><b>{a}</b><span>{b}</span></li>' for c, a, b in it) + '</ul>'


# ── 흐름과 갈래 ─────────────────────────────────────────
def _pic(p, c):
    return p if p.startswith('<svg') else art.picto(p, c, 'drop')


def stages(items, notes=()):
    """차례대로 가는 길. items: (이름, 그림 낱말, 색, 큰 글, 덧글). 넓은 화면은 가로, 폰은 세로."""
    li = ''.join(f'<li>{_pic(p, c)}<div><b>{a}</b><span>{t}</span>{f"<small>{d}</small>" if d else ""}</div></li>' for a, p, c, t, d in items)
    return f'<ol class="stages" style="--n:{len(items)}">{li}</ol>' + ''.join(f'<p class="memo">{n}</p>' for n in notes)


def fork(src, outs):
    """하나에서 갈라지는 길. src: (이름, 그림 낱말, 색, 글). outs: (이름, 그림 낱말, 색, 글, 덧글)."""
    a, p, c, t = src
    o = ''.join(f'<li>{_pic(q, k)}<div><b>{n}</b><span>{x}</span>{f"<small>{d}</small>" if d else ""}</div></li>' for n, q, k, x, d in outs)
    return f'<div class="fork"><div class="src">{_pic(p, c)}<b>{a}</b><span>{t}</span></div><ul>{o}</ul></div>'


def cells(items, left='', right='', n=None):
    """한 줄로 이어진 칸. items: (이름, 글, 색)."""
    h = f'<p class="ends"><span>{left}</span><span>{right}</span></p>' if left or right else ''
    return h + f'<ul class="cells" style="--n:{n or len(items)}">' + ''.join(f'<li style="background:{lt(c, .62)}"><b>{a}</b><span>{b}</span></li>' for a, b, c in items) + '</ul>'


def band(items, left='', right='', ticks=(), pins=(), aria='', line=True):
    """정도를 나타내는 가로 띠 하나. 세로로 쌓지 않음. 칸은 모두 같은 너비.
    items: dict(n=이름, s=폰에서 쓰는 짧은 이름, j=넓은 화면에서 이름 아래에 적는 일본어, v=칸 아래 값, c=연한 바탕색, t=창 제목, e=원어, d=창의 글). d가 있으면 눌러서 창이 열림(skin.band).
    ticks: (칸 경계의 자리, 글자). 자리는 0(왼쪽 끝)~칸 수. pins: (자리, 글자, 강조?) — 띠 위의 점. line=False면 점을 잇지 않음."""
    n = len(items)
    X = lambda v: f'{v / n * 100:.2f}%'
    h = f'<div class="ends"><span>{left}</span><span>{right}</span></div>' if left or right else ''
    if pins:
        h += ('<div class="pins">' + (f'<s style="left:{X(pins[0][0])};right:{100 - pins[-1][0] / n * 100:.2f}%"></s>' if line else '')
              + ''.join(f'<span{" class=on" if len(p) > 2 and p[2] else ""} style="left:{X(p[0])}"><b>{p[1]}</b><i></i></span>' for p in pins) + '</div>')
    li = ''
    for x in items:
        s = x.get('s', x['n'])
        li += (f'<li style="--b:{x["c"]}"><b class="lg">{x["n"]}</b><b class="sh">{s}</b>' + (f'<small class="lg" lang="ja">{x["j"]}</small>' if x.get('j') else '') + (f'<small>{x["v"]}</small>' if x.get('v') else '')
               + (f'<template><h3>{x.get("t", x["n"])}</h3>{"<p class=en>" + x["e"] + "</p>" if x.get("e") else ""}{x["d"]}</template>' if x.get('d') else '') + '</li>')
    ax = f'<div class="ax" aria-hidden="true">' + ''.join(f'<span style="left:{X(p)}">{t}</span>' for p, t in ticks) + '</div>' if ticks else ''
    return f'<div class="bandbox" role="group" aria-label="{aria}">{h}<ol class="bd" style="--n:{n}">{li}</ol>{ax}</div>'


def at(v, cuts):
    """값 v가 놓일 자리. cuts: 칸 경계의 값들(양 끝 포함), 작은 값부터. 칸 너비가 모두 같으므로 칸 안에서만 비례."""
    for i, (a, b) in enumerate(zip(cuts, cuts[1:])):
        if v <= b or i == len(cuts) - 2:
            return i + max(0, min(1, (v - a) / (b - a)))


def ramp(a, b, n, mid=None):
    """연한 색 n개: a에서 b로(가운데 mid를 거쳐)."""
    if mid:
        h = n // 2
        return [art.mix(a, mid, i / max(h, 1)) for i in range(h)] + ([mid] if n % 2 else []) + [art.mix(mid, b, (i + 1) / max(h, 1)) for i in range(h)]
    return [art.mix(a, b, i / max(n - 1, 1)) for i in range(n)]


def dots(rows, x1, ticks, unit='', tf=None):
    """점으로 찍는 값. rows: (이름, 덧말, [(값, 글자)], 색)."""
    P = lambda v: (tf(v) if tf else v) / (tf(x1) if tf else x1) * 100
    li = []
    for a, b, ps, c in rows:
        c = _soft(c)
        hi = max(v for v, _t in ps)
        li.append(f'<li><p><b>{a}</b>{f"<small>{b}</small>" if b else ""}<span>{", ".join(t for _v, t in ps)}</span></p><div><i style="left:0;width:{P(hi):.1f}%;background:{lt(c, .62)}"></i>'
                  + ''.join(f'<em style="left:{P(v):.1f}%;background:{c}"></em>' for v, _t in ps) + '</div></li>')
    return f'<div class="sp"><ol>{"".join(li)}</ol><div class="ax" aria-hidden="true">' + ''.join(f'<span style="left:{P(t):.1f}%">{t}{unit}</span>' for t in ticks) + '</div></div>'


def koji_grains(rows):
    """찐 쌀알에 핀 곰팡이. rows: (이름, 학명, 줄기 색, 홀씨 색)."""
    import math
    it = []
    for nm, sci, col, spore in rows:
        g = '<ellipse cx="80" cy="78" rx="52" ry="27" fill="#F4ECD6"/><ellipse cx="74" cy="80" rx="19" ry="8" fill="#E7DABA"/>'
        for k in range(15):
            a = math.pi * k / 14
            g += f'<path d="M{80 + math.cos(a) * 43:.1f},{75 - math.sin(a) * 20:.1f}L{80 + math.cos(a) * 58:.1f},{74 - math.sin(a) * 50:.1f}" stroke="{lt(col, .3)}" stroke-width="1.6"/><circle cx="{80 + math.cos(a) * 58:.1f}" cy="{74 - math.sin(a) * 50:.1f}" r="5.4" fill="{spore}"/>'
        it.append((f'<svg viewBox="8 14 144 96" aria-hidden="true">{g}</svg>', nm, f'<i>{sci}</i>'))
    return picrow(it).replace('class="picrow', 'style="align-items:start" class="picrow', 1)          # 학명의 줄 수가 달라도 쌀알의 높이는 같게


def polished(rows):
    """깎고 남은 쌀. rows: (비율, 이름, 덧말)."""
    it = []
    for p, a, b in rows:
        k = (p / 100) ** (1 / 3)
        it.append((f'<svg viewBox="0 0 110 74" aria-hidden="true"><ellipse cx="55" cy="37" rx="50" ry="33" fill="#F1E6CB"/><ellipse cx="55" cy="37" rx="{50 * k:.1f}" ry="{33 * k:.1f}" fill="#fff" stroke="#D9C89E" stroke-width="1.6"/><ellipse cx="55" cy="37" rx="{20 * k:.1f}" ry="{11 * k:.1f}" fill="#E4D3A6"/></svg>', f'{p}%' if p < 100 else '100', f'{a}<br>{b}'))
    return picrow(it, 5) + '<p class="memo">바깥 노란 테 = 깎아 낸 겨, 가운데 짙은 곳 = 심백(心白)</p>'
