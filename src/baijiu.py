"""욧빠라테 주제 06 — 바이주의 향.
한 잔의 향이 어디서 오는지를 곡물 → 곡(曲) → 고체 발효 → 시루(甑) 증류 → 도기 저장 → 블렌딩 → 병의 순서로 풀고,
열두 향형, 중국 산지 지도, 츠수이강 모식도, 규칙과 시장, 한국과의 연결로 정리한다.
그림은 모두 여기서 직접 그린 SVG. 지도 좌표는 make_baijiu_geo.py가 만든 baijiu_geo.json(Natural Earth, 퍼블릭 도메인).
baijiu/index.html 자리에 놓인다(build 인자로 주소를 받는다)."""
import json, os
from lib import blend
from lib import (tint, FONTS, CSS as BASE_CSS, INK, INK2, INK3, RULE, SANS, MONO, SERIF, T, badge, sec, chart, box, table, cards,
                 numlist, mapbox, flow, timeline, hbar, num)

HERE = os.path.dirname(os.path.abspath(__file__))
STAMP = '2026.12.17'
with open(os.path.join(HERE, 'baijiu_geo.json'), encoding='utf-8') as _f:
    BG = json.load(_f)

PC, PS, PL, MARK = '#A3352B', '#FBECE8', '#F0CFC8', '#F4C6BC'      # 이 페이지의 색: 붉은 흙
DEEP = '#5E1C14'
GRAIN, GRAIN_S = '#A8701A', '#FBF1DC'
QU, QU_S = '#8C6A2C', '#F5EEDF'
PIT, PIT_S = '#6B4A2F', '#F1EAE2'
ZENG, ZENG_S = '#B4622D', '#F8EADF'
JAR, JAR_S = '#8A5A44', '#F4EBE6'
BLEND, BLEND_S = '#7B3F6E', '#F3E8F0'
BOT, BOT_S = '#5B4A8A', '#ECE8F4'

# 향형: 키 → (한글, 원어, 색)
AR = {
    'jiang': ('장향', '酱香', '#7E2F14'), 'jian': ('농장겸향', '浓酱兼香', '#A65A1E'), 'nong': ('농향', '浓香', '#C08A1E'),
    'feng': ('봉향', '凤香', '#8A8F2E'), 'qing': ('청향', '清香', '#2F8A86'), 'mi': ('미향', '米香', '#4F86B8'),
    'chi': ('시향', '豉香', '#8B6BB0'), 'te': ('특향', '特香', '#C2577A'), 'dong': ('동향', '董香', '#3E6B3A'),
    'lbg': ('노백건향', '老白干香', '#6E7A86'), 'zhima': ('지마향', '芝麻香', '#B27B4E'), 'fuyu': ('복욱향', '馥郁香', '#D0602D'),
}


def ac(k):
    return AR[k][2]


def tx(x, y, s, size=12, weight=600, fill=INK, anchor='start', font=SANS, extra=''):
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-family="{font}" font-size="{size}" font-weight="{weight}" fill="{fill}" '
            f'text-anchor="{anchor}"{extra}>{s}</text>')


def P(lon, lat):
    p = BG['proj']
    return (lon - p['lon0']) * p['c'] * p['k'], (p['lat1'] - lat) * p['k']


def spans(rows, x0, x1, ticks, unit='', W=760, LW=210, RW=210, RH=36, aria=''):
    """구간 막대. rows: (이름, 덧말, lo, hi, 색, 글자, 열린 끝)"""
    pw = W - LW - RW
    X = lambda v: LW + (v - x0) / (x1 - x0) * pw
    TOP = 30
    H = TOP + RH * len(rows) + 10
    o = [f'<svg class="bj-svg" viewBox="0 0 {W} {H}" role="img" aria-label="{aria}">']
    for t in ticks:
        o.append(f'<line x1="{X(t):.1f}" y1="{TOP - 6}" x2="{X(t):.1f}" y2="{H - 8}" stroke="{RULE}"/>')
        o.append(tx(X(t), TOP - 12, f'{t}{unit}', 10.5, 500, INK3, 'middle', MONO))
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
            o.append(f'<rect x="{xb:.1f}" y="{y + 9}" width="34" height="{RH - 18}" fill="url(#bjfade{i})"/>')
            o.append(f'<defs><linearGradient id="bjfade{i}" x1="0" x2="1"><stop offset="0" stop-color="{c}" stop-opacity=".55"/>'
                     f'<stop offset="1" stop-color="{c}" stop-opacity="0"/></linearGradient></defs>')
            o.append(f'<path d="M{xb + 30:.1f},{y + 11} l8,{(RH - 22) / 2} l-8,{(RH - 22) / 2}" fill="none" stroke="{c}" stroke-width="2"/>')
            xb += 42
        o.append(tx(xb + 8, y + 23, lab, 11.5, 700, c, 'start'))
    o.append('</svg>')
    return ''.join(o)


# ── 01 한 잔까지의 일곱 단계 ─────────────────────────────
STAGES = [
    ('grain', '01', '곡물', GRAIN, GRAIN_S, '무엇으로 빚나', '가장 흔한 바탕은 <b>수수(고량)</b>. 우량예 계열은 다섯 곡물, 미향은 쌀.'),
    ('qu', '02', '곡(曲)', QU, QU_S, '무엇으로 띄우나', '밀·보리·완두 반죽을 띄운 누룩 벽돌. 곰팡이와 효모가 <b>당화와 발효를 함께</b> 맡음.'),
    ('pit', '03', '고체 발효', PIT, PIT_S, '어디에 묻나', '물에 풀지 않은 <b>젖은 곡물 그대로</b> 진흙 구덩이, 돌 구덩이, 땅에 묻은 항아리 속에서.'),
    ('zeng', '04', '시루 증류', ZENG, ZENG_S, '어떻게 받아내나', '발효된 곡물을 시루(甑)에 층층이 쌓고 <b>증기를 통과</b>시켜 술을 받음. 약 4% → 60~70%.'),
    ('store', '05', '도기 저장', JAR, JAR_S, '어디서 익히나', '나무통이 아닌 <b>흙으로 구운 항아리</b>. 나무 향 대신 거친 맛이 둥글어지는 시간.'),
    ('store', '06', '블렌딩', BLEND, BLEND_S, '어떻게 맞추나', '해마다, 회차마다, 도수마다 다른 원주를 섞어 맞춤. 마오타이는 <b>술로 술을 맞춤</b>(以酒勾酒).'),
    ('rules', '07', '병', BOT, BOT_S, '몇 도로 담나', '물로 낮춰 병입. 품질 통칙 초안(2025)의 범위는 <b>18~68%</b>. 마오타이는 53%와 43%.'),
]


def stages_html():
    return ('<ol class="bj-steps">' + ''.join(
        f'<li style="--c:{c};--s:{s}"><a href="#{sid}"><p class="n">{no}</p><h3>{n}</h3><p class="q">{q}</p><p>{d}</p></a></li>'
        for sid, no, n, c, s, q, d in STAGES) + '</ol>')


def strength_svg():
    """도수의 계단: 술덧에서 병까지."""
    rows = [('발효를 마친 술덧', '물에 풀지 않은 곡물 덩어리', 'bar', 4, 4, PIT, '약 4%'),
            ('시루에서 받은 원주', '고체 증류 한 번으로', 'bar', 60, 70, ZENG, '60~70%'),
            ('장향 기주', '장향 표준 초안의 하한', 'min', 50, 0, '#7E2F14', '50% 이상'),
            ('병에 담을 때', '품질 통칙 초안의 범위', 'bar', 18, 68, BOT, '18~68%'),
            ('마오타이', '페이톈 등', 'pts', 43, 53, '#7E2F14', '53% · 43%'),
            ('궈자오 1573', '루저우라오자오', 'pts', 38, 52, '#C08A1E', '52% · 38%')]
    W, LW, RW, RH, TOP = 760, 200, 110, 40, 30
    pw = W - LW - RW
    X = lambda v: LW + v / 80 * pw
    H = TOP + RH * len(rows) + 10
    o = [f'<svg class="bj-svg" viewBox="0 0 {W} {H}" role="img" aria-label="바이주 도수의 계단. 발효를 마친 술덧 약 4%, 시루에서 받은 원주 60~70%, '
         f'장향 기주 50% 이상(표준 초안), 병에 담을 때 18~68%(품질 통칙 초안), 마오타이 53%와 43%, 궈자오 1573 52%와 38%.">']
    for t in (0, 20, 40, 60, 80):
        o.append(f'<line x1="{X(t):.1f}" y1="{TOP - 6}" x2="{X(t):.1f}" y2="{H - 8}" stroke="{RULE}"/>')
        o.append(tx(X(t), TOP - 12, f'{t}%', 10.5, 500, INK3, 'middle', MONO))
    for i, (a, b, kind, lo, hi, c, lab) in enumerate(rows):
        y = TOP + i * RH
        o.append(tx(LW - 12, y + 17, a, 13, 700, INK, 'end'))
        o.append(tx(LW - 12, y + 31, b, 10.5, 500, INK2, 'end'))
        if kind == 'bar':
            if lo == hi:
                o.append(f'<rect x="{X(0):.1f}" y="{y + 9}" width="{X(lo) - X(0):.1f}" height="{RH - 18}" rx="5" fill="{c}"/>')
                xe = X(lo)
            else:
                o.append(f'<rect x="{X(0):.1f}" y="{y + 9}" width="{X(lo) - X(0):.1f}" height="{RH - 18}" rx="5" fill="{c}" fill-opacity=".22"/>')
                o.append(f'<rect x="{X(lo):.1f}" y="{y + 9}" width="{X(hi) - X(lo):.1f}" height="{RH - 18}" rx="5" fill="{c}"/>')
                xe = X(hi)
        elif kind == 'min':
            o.append(f'<rect x="{X(lo):.1f}" y="{y + 9}" width="{X(80) - X(lo):.1f}" height="{RH - 18}" rx="5" fill="{c}" fill-opacity=".28"/>')
            o.append(f'<line x1="{X(lo):.1f}" y1="{y + 5}" x2="{X(lo):.1f}" y2="{y + RH - 5}" stroke="{c}" stroke-width="3"/>')
            xe = X(80)
        else:
            o.append(f'<line x1="{X(0):.1f}" y1="{y + RH / 2}" x2="{X(hi):.1f}" y2="{y + RH / 2}" stroke="{c}" stroke-opacity=".3" stroke-width="2"/>')
            for v in (lo, hi):
                o.append(f'<circle cx="{X(v):.1f}" cy="{y + RH / 2}" r="7" fill="{c}" stroke="#fff" stroke-width="2"/>')
            xe = X(hi) + 4
        o.append(tx(xe + 9, y + 25, lab, 12, 700, c, 'start', MONO))
    o.append('</svg>')
    return ''.join(o)


# ── 02 곡물의 비율 ───────────────────────────────────────
def mash_html():
    SOR, RICE, GLU, WHE, CORN = '#B5472E', '#E9DFC4', '#F3EEDF', '#D8B25A', '#E8C93E'
    rows = [('우량예', '다섯 곡물 (중국일보 기사의 현행 배합)',
             [(36, SOR, '고량 36%'), (22, RICE, '쌀 22%'), (18, GLU, '찹쌀 18%'), (16, WHE, '밀 16%'), (8, CORN, '옥수수 8%')]),
            ('양허 대곡', '지리적 표시 표준 초안',
             [(45, SOR, '고량 45%'), (20, RICE, '쌀 20%'), (15, GLU, '찹쌀 15%'), (12, WHE, '밀 12%'), (8, CORN, '옥수수 8%')]),
            ('마오타이', '술을 빚는 곡물은 찰수수만 (곡은 밀)', [(100, '#8E2A1A', '찰수수(홍잉쯔) 100%')])]
    o = ['<ol class="bj-mash">']
    for name, sub, segs in rows:
        bar = ''.join(f'<i style="width:{v}%;background:{tint(c, .45)}"><span>{t}</span></i>'
                      for v, c, t in segs)
        o.append(f'<li><p><b>{name}</b><small>{sub}</small></p><div>{bar}</div></li>')
    o.append('</ol>')
    return ''.join(o)


# ── 04 발효 용기 단면 ───────────────────────────────────
def vessels_svg():
    W, H = 760, 300
    G = 70           # 지면 높이
    o = [f'<svg class="bj-svg" viewBox="0 0 {W} {H}" role="img" aria-label="세 가지 발효 용기의 단면. 농향의 진흙 구덩이는 벽과 바닥이 진흙, 바닥에 황수가 고임. '
         f'장향의 돌벽 진흙 바닥 구덩이는 벽은 돌, 바닥은 진흙. 청향의 땅에 묻은 항아리는 도기 항아리를 땅에 묻고 돌 뚜껑을 덮음.">']
    o.append(f'<defs><pattern id="bjsoil" width="10" height="10" patternUnits="userSpaceOnUse"><rect width="10" height="10" fill="#E9DFCF"/>'
             f'<circle cx="3" cy="4" r="1" fill="#CDBEA5"/><circle cx="8" cy="8" r=".8" fill="#CDBEA5"/></pattern>'
             f'<pattern id="bjgrain" width="8" height="8" patternUnits="userSpaceOnUse"><rect width="8" height="8" fill="#E2B477"/>'
             f'<circle cx="2" cy="2" r="1.4" fill="#C98F4E"/><circle cx="6" cy="6" r="1.4" fill="#C98F4E"/></pattern></defs>')
    o.append(f'<rect x="0" y="{G}" width="{W}" height="{H - G - 42}" fill="url(#bjsoil)"/>')
    o.append(f'<line x1="0" y1="{G}" x2="{W}" y2="{G}" stroke="{INK2}" stroke-width="1.4"/>')
    # 1 진흙 구덩이
    x, w, d = 40, 200, 160
    o.append(f'<rect x="{x - 12}" y="{G}" width="{w + 24}" height="{d + 12}" fill="#7A5236"/>')
    o.append(f'<rect x="{x}" y="{G}" width="{w}" height="{d}" fill="url(#bjgrain)"/>')
    o.append(f'<rect x="{x}" y="{G + d - 16}" width="{w}" height="16" fill="#B08B2E" fill-opacity=".85"/>')
    o.append(f'<path d="M{x - 14},{G} q{w / 2 + 14},-34 {w + 28},0 z" fill="#7A5236"/>')
    o.append(tx(x + w / 2, G - 34, '진흙으로 봉함', 10.5, 600, INK2, 'middle'))
    o.append(tx(x + w / 2, G + 60, '술덧', 13, 800, DEEP, 'middle'))
    o.append(tx(x + w / 2, G + d - 4, '황수(黃水)', 10, 700, '#fff', 'middle'))
    o.append(tx(x + w + 16, G + 40, '진흙 벽', 10.5, 700, '#7A5236'))
    # 2 돌벽 진흙 바닥
    x = 300
    for r in range(6):
        for s in range(2):
            o.append(f'<rect x="{x - 14 + (0 if s == 0 else w + 2)}" y="{G + r * 27 + 1}" width="12" height="25" rx="2" fill="#9A9184" stroke="#6E675D"/>')
    o.append(f'<rect x="{x}" y="{G}" width="{w}" height="{d}" fill="url(#bjgrain)"/>')
    o.append(f'<rect x="{x - 14}" y="{G + d}" width="{w + 28}" height="12" fill="#7A5236"/>')
    o.append(f'<path d="M{x - 14},{G} q{w / 2 + 14},-34 {w + 28},0 z" fill="#7A5236"/>')
    o.append(tx(x + w / 2, G - 34, '진흙으로 봉함', 10.5, 600, INK2, 'middle'))
    o.append(tx(x + w / 2, G + 60, '술덧', 13, 800, DEEP, 'middle'))
    o.append(tx(x + w / 2, G + d + 26, '바닥만 진흙', 10.5, 700, '#7A5236', 'middle'))
    # 3 땅에 묻은 항아리
    cx = 640
    o.append(f'<path d="M{cx - 46},{G - 6} C{cx - 70},{G + 40} {cx - 66},{G + 130} {cx - 34},{G + 150} L{cx + 34},{G + 150} '
             f'C{cx + 66},{G + 130} {cx + 70},{G + 40} {cx + 46},{G - 6} Z" fill="#B97A55" stroke="#6E3E22" stroke-width="2"/>')
    o.append(f'<path d="M{cx - 40},{G - 2} C{cx - 60},{G + 40} {cx - 57},{G + 124} {cx - 30},{G + 142} L{cx + 30},{G + 142} '
             f'C{cx + 57},{G + 124} {cx + 60},{G + 40} {cx + 40},{G - 2} Z" fill="url(#bjgrain)"/>')
    o.append(f'<rect x="{cx - 58}" y="{G - 16}" width="116" height="12" rx="4" fill="#9A9184" stroke="#6E675D"/>')
    o.append(tx(cx, G - 24, '돌 뚜껑', 10.5, 600, INK2, 'middle'))
    o.append(tx(cx, G + 70, '술덧', 13, 800, DEEP, 'middle'))
    o.append(tx(cx + 66, G + 120, '도기 항아리', 10.5, 700, '#6E3E22', 'start'))
    for xx, a, b, c in ((140, '진흙 구덩이(泥窖)', '농향 · 오래 쓴 진흙 속 미생물이 향을 보탬', ac('nong')),
                        (400, '돌벽 진흙 바닥 구덩이', '장향 · 돌을 쌓은 벽', ac('jiang')),
                        (640, '땅에 묻은 항아리(地缸)', '청향 · 펀주', ac('qing'))):
        o.append(tx(xx, H - 22, a, 13, 800, c, 'middle'))
        o.append(tx(xx, H - 6, b, 10.5, 600, INK2, 'middle'))
    o.append('</svg>')
    return ''.join(o)


# ── 05 장향 1년 주기 ─────────────────────────────────────
def cycle_svg():
    """두 번 투입, 아홉 번 찌기, 여덟 번 발효, 일곱 번 술 받기."""
    W, H = 760, 270
    x0, x1, y = 60, 720, 120
    n = 9
    xs = [x0 + i * (x1 - x0) / (n - 1) for i in range(n)]
    J = ac('jiang')
    o = [f'<svg class="bj-svg" viewBox="0 0 {W} {H}" role="img" aria-label="장향(마오타이)의 1년 주기. 중양절 무렵 첫 투입(하사), 두 번째 투입(조사), '
         f'그 뒤 일곱 번 술을 받음. 찌기 아홉 번 사이에 발효 여덟 번. 표준 초안의 회차별 술 비율은 1회 9% 이하, 3회 25% 이상, 7회 5% 이하.">']
    o.append(f'<line x1="{x0 - 30}" y1="{y}" x2="{x1 + 30}" y2="{y}" stroke="{RULE}" stroke-width="2"/>')
    for i in range(n - 1):
        a, b = xs[i], xs[i + 1]
        o.append(f'<path d="M{a + 14:.1f},{y - 6} Q{(a + b) / 2:.1f},{y - 58} {b - 14:.1f},{y - 6}" fill="none" stroke="{PIT}" stroke-width="2.2"/>')
        o.append(tx((a + b) / 2, y - 38, f'발효 {i + 1}', 10, 700, PIT, 'middle'))
    labels = ['하사', '조사', '1회', '2회', '3회', '4회', '5회', '6회', '7회']
    for i, xx in enumerate(xs):
        feed = i < 2
        o.append(f'<circle cx="{xx:.1f}" cy="{y}" r="13" fill="{tint(GRAIN if feed else J, .18)}" stroke="{GRAIN if feed else J}" stroke-width="2"/>')
        o.append(tx(xx, y + 4.5, str(i + 1), 11, 800, GRAIN if feed else J, 'middle', MONO))
        o.append(tx(xx, y + 32, labels[i], 11.5, 800, GRAIN if feed else J, 'middle'))
        o.append(tx(xx, y + 46, '곡물 투입' if feed else '술 받기', 9.5, 600, INK2, 'middle'))
    # 회차별 비율(초안)
    for k, v, s in ((2, '9% 이하', 1), (4, '25% 이상', 3), (8, '5% 이하', 7)):
        xx = xs[k]
        o.append(f'<rect x="{xx - 34:.1f}" y="{y + 56}" width="68" height="22" rx="11" fill="{J}" fill-opacity=".12" stroke="{J}"/>')
        o.append(tx(xx, y + 71, v, 10.5, 800, J, 'middle'))
    o.append(tx(x0 - 30, 22, '중양절 무렵(음력 9월 9일) 첫 투입', 11.5, 700, GRAIN))
    o.append(tx(x1 + 30, 22, '이듬해 가을, 한 해의 끝 →', 11.5, 700, J, 'end'))
    o.append(tx(x0 - 30, H - 34, '숫자 = 찌기(증자·증류) 9번 · 곡선 = 발효 8번 · 둥근 띠 = 그 회차 술이 한 해 술에서 차지하는 몫(단체표준 초안)', 10.5, 600, INK2))
    o.append(tx(x0 - 30, H - 16, '발효 한 번 = 바닥에 쌓아 50℃ 넘게 띄우기(퇴적) → 돌 구덩이에 30일 이상 묻기', 10.5, 600, INK2))
    o.append('</svg>')
    return ''.join(o)


# ── 06 시루 증류 ─────────────────────────────────────────
def zeng_svg():
    W, H = 760, 330
    o = [f'<svg class="bj-svg" viewBox="0 0 {W} {H}" role="img" aria-label="시루(甑) 증류의 단면. 아래 솥의 물이 끓어 증기가 층층이 쌓은 술덧을 지나며 알코올과 향을 싣고 올라가, '
         f'뚜껑의 관을 지나 냉각기에서 식어 술로 떨어짐. 술덧은 증기가 올라오는 곳을 보며 조금씩 뿌려 쌓음.">']
    o.append('<defs><marker id="bjar" viewBox="0 0 8 8" refX="4" refY="4" markerWidth="6" markerHeight="6" orient="auto">'
             f'<path d="M0,0 L8,4 L0,8 z" fill="{ZENG}"/></marker>'
             '<pattern id="bjgrain2" width="8" height="8" patternUnits="userSpaceOnUse"><rect width="8" height="8" fill="#E2B477"/>'
             '<circle cx="2" cy="2" r="1.4" fill="#C98F4E"/><circle cx="6" cy="6" r="1.4" fill="#C98F4E"/></pattern></defs>')
    cx, top, bot = 150, 70, 250
    # 솥
    o.append(f'<path d="M{cx - 130},{bot} h260 v34 q0,16 -16,16 h-228 q-16,0 -16,-16 z" fill="#6E675D"/>')
    o.append(f'<rect x="{cx - 122}" y="{bot + 4}" width="244" height="22" fill="#9CC3D5"/>')
    o.append(tx(cx, bot + 20, '끓는 물', 10.5, 700, '#1F4E63', 'middle'))
    # 시루 몸통
    o.append(f'<path d="M{cx - 120},{top} L{cx - 110},{bot} L{cx + 110},{bot} L{cx + 120},{top} Z" fill="#D7C2A3" stroke="#6E4A2A" stroke-width="2.4"/>')
    for k in range(6):
        yy = bot - 8 - k * 26
        o.append(f'<rect x="{cx - 106 - k * 1.6:.1f}" y="{yy - 20}" width="{212 + k * 3.2:.1f}" height="20" fill="url(#bjgrain2)" stroke="#fff" stroke-width="1.2"/>')
    for xx in (cx - 60, cx, cx + 60):
        o.append(f'<path d="M{xx},{bot - 4} C{xx - 10},{bot - 60} {xx + 10},{bot - 110} {xx},{top + 30}" fill="none" stroke="{ZENG}" stroke-width="2" '
                 f'stroke-dasharray="5 4" marker-end="url(#bjar)"/>')
    # 뚜껑과 관
    o.append(f'<path d="M{cx - 124},{top} q124,-56 248,0 z" fill="#8A7B68" stroke="#5E5244" stroke-width="2"/>')
    o.append(f'<path d="M{cx + 30},{top - 24} Q{cx + 110},{top - 70} {cx + 190},{top - 30}" fill="none" stroke="#6E675D" stroke-width="9" stroke-linecap="round"/>')
    # 냉각기
    kx = cx + 190
    o.append(f'<rect x="{kx}" y="{top - 44}" width="90" height="150" rx="10" fill="#CFE3EC" stroke="#5B8AA0" stroke-width="2"/>')
    for k in range(5):
        o.append(f'<path d="M{kx + 14},{top - 28 + k * 26} h62" stroke="#5B8AA0" stroke-width="3" stroke-linecap="round"/>')
    o.append(tx(kx + 45, top - 54, '냉각기', 11, 700, '#2E6E8E', 'middle'))
    o.append(f'<path d="M{kx + 45},{top + 106} v40" stroke="#6E675D" stroke-width="5"/>')
    o.append(f'<path d="M{kx + 20},{top + 150} h50 l-6,48 h-38 z" fill="#fff" stroke="{INK}" stroke-width="1.6"/>')
    o.append(f'<path d="M{kx + 23},{top + 172} h44 l-3,26 h-38 z" fill="#F3E9C8"/>')
    o.append(tx(kx + 45, top + 216, '받는 그릇', 10.5, 700, INK2, 'middle'))
    # 설명
    notes = [(470, 74, '1  술덧을 조금씩 뿌려 쌓음', '증기가 올라오는 자리를 보며 층층이'),
             (470, 122, '2  증기가 곡물 층을 통과', '알코올과 향 성분을 싣고 올라감'),
             (470, 170, '3  관을 지나 냉각기에서 식음', '약 4%의 술덧에서 60~70%의 원주'),
             (470, 218, '4  거품을 보고 끊음', '술머리 · 몸통 · 꼬리를 나눠 받음')]
    for x, y, a, b in notes:
        o.append(tx(x, y, a, 12, 800, INK))
        o.append(tx(x + 12, y + 16, b, 10.5, 500, INK2))
    o.append(tx(W / 2, H - 6, '시루 지름 약 1.3 m, 높이 약 0.5 m의 예(쓰촨 소곡 청향 증류장 실측). 한 번 증류에 약 26분', 10.5, 600, INK2, 'middle'))
    o.append('</svg>')
    return ''.join(o)


def cut_svg():
    W, H = 760, 150
    x0, x1 = 40, 720
    xs = [x0, x0 + 130, x0 + 470, x1]
    o = [f'<svg class="bj-svg" viewBox="0 0 {W} {H}" role="img" aria-label="한 번의 시루 증류에서 흘러나오는 술을 술머리(약 80%), 몸통(약 65%까지), 꼬리(약 45%)로 나눔.">']
    parts = [('술머리 · 酒頭', '약 80%', '#C9B79A', '먼저 나오는 독한 부분'), ('몸통 · 酒身', '약 65%까지', ZENG, '대부분의 원주'),
             ('꼬리 · 酒尾', '약 45%', '#8C7A66', '나중에 나오는 묽은 부분')]
    for i, (a, v, c, d) in enumerate(parts):
        o.append(f'<rect x="{xs[i]}" y="36" width="{xs[i + 1] - xs[i] - 4}" height="48" rx="8" fill="{tint(c, .3)}" stroke="{c}" stroke-width="{2.4 if i == 1 else 1.4}"/>')
        o.append(tx((xs[i] + xs[i + 1]) / 2, 57, a, 14, 800, INK, 'middle'))
        o.append(tx((xs[i] + xs[i + 1]) / 2, 75, v, 11, 700, INK2, 'middle', MONO))
        o.append(tx((xs[i] + xs[i + 1]) / 2, 104, d, 11.5, 600, INK2, 'middle'))
    o.append(tx(x0, 22, '시간 →  (쓰촨 소곡 청향 증류장 한 곳의 실측: 술머리 79%, 몸통 72%, 꼬리 49%)', 11, 700, INK3, 'start'))
    o.append(tx((x0 + x1) / 2, 136, '작업자는 받는 술 위에 이는 거품(酒花)의 크기와 꺼지는 속도로 도수를 가늠(看花摘酒)', 12, 700, INK2, 'middle'))
    o.append('</svg>')
    return ''.join(o)


# ── 08 향형 스펙트럼 ─────────────────────────────────────
def spectrum_svg():
    W, H = 760, 420
    keys = ['jiang', 'jian', 'nong', 'feng', 'qing']
    xs = [175, 295, 420, 555, 685]
    y = 118
    o = [f'<svg class="bj-svg" viewBox="0 0 {W} {H}" role="img" aria-label="향형의 축. 왼쪽부터 장향, 농장겸향, 농향, 봉향, 청향. 왼쪽으로 갈수록 곡을 높은 온도로 띄우고 돌 구덩이, '
         f'오른쪽으로 갈수록 낮은 온도의 곡과 땅에 묻은 항아리. 축 바깥에 진한 쪽부터 복욱향, 특향, 지마향, 동향, 노백건향, 미향, 시향.">']
    o.append(f'<defs><linearGradient id="bjax" x1="0" x2="1"><stop offset="0" stop-color="{ac("jiang")}"/><stop offset=".5" stop-color="{ac("nong")}"/>'
             f'<stop offset="1" stop-color="{ac("qing")}"/></linearGradient></defs>')
    o.append(f'<rect x="{xs[0]}" y="{y - 5}" width="{xs[-1] - xs[0]}" height="10" rx="5" fill="url(#bjax)"/>')
    subs = {'jiang': '마오타이 · 랑주 · 시주', 'jian': '바이윈볜', 'nong': '우량예 · 루저우라오자오', 'feng': '시펑주', 'qing': '펀주 · 얼궈터우'}
    for k, xx in zip(keys, xs):
        a, b, c = AR[k]
        o.append(f'<circle cx="{xx}" cy="{y}" r="{20 if k in ("jiang", "nong", "qing") else 14}" fill="{c}" stroke="#fff" stroke-width="3"/>')
        o.append(tx(xx, y - 34, a, 15 if k in ('jiang', 'nong', 'qing') else 13, 900, c, 'middle'))
        o.append(tx(xx, y - 50, b, 11, 600, INK3, 'middle', SERIF))
        o.append(tx(xx, y + 42, subs[k], 10.5, 600, INK2, 'middle'))
    # 축의 두 끝 설명
    o.append(tx(18, 24, '← 높은 온도로 띄운 곡 · 돌벽 구덩이 · 한 해 주기', 11.5, 700, ac('jiang')))
    o.append(tx(W - 14, 24, '땅에 묻은 항아리 · 따로 찌고 두 번 →', 11.5, 700, ac('qing'), 'end'))
    rows = [('곡 최고 온도', '60℃ 넘게(초안)', '', '자료마다 다름', '58~62℃', '중심 55℃ 이상'),
            ('발효 그릇', '돌벽 진흙 바닥', '', '진흙 구덩이', '해마다 새 흙 구덩이', '땅에 묻은 항아리'),
            ('중심 향 성분', '피라진류 · 산', '', '카프로산에틸', '아세트산에틸 + 카프로산에틸', '아세트산에틸 · 젖산에틸')]
    for r, row in enumerate(rows):
        yy = 196 + r * 22
        o.append(tx(18, yy, row[0], 10.5, 800, INK3))
        for k, (xx, v) in enumerate(zip(xs, row[1:])):
            if v:
                o.append(tx(xx, yy, v, 10, 600, INK2, 'middle'))
    # 축 바깥
    oy = 282
    o.append(f'<rect x="12" y="{oy}" width="{W - 24}" height="126" rx="14" fill="#F7F6F1" stroke="{RULE}"/>')
    o.append(tx(28, oy + 24, '축 바깥: 원료나 곡, 숙성이 아예 다른 갈래 (진한 쪽부터)', 12, 800, INK))
    off = [('fuyu', '대곡·소곡·부곡을 함께'), ('te', '쌀을 통째로, 홀수 탄소 에스터'), ('zhima', '3-메틸티오프로판올'),
           ('dong', '약초 130여 가지의 대곡·소곡'), ('lbg', '밀 대곡, 젖산에틸'), ('mi', '쌀 + 소곡, 반고체 발효'), ('chi', '쌀 + 큰 술떡, 돼지비계 숙성')]
    for i, (k, d) in enumerate(off):
        col, row = i % 4, i // 4
        xx, yy = 40 + col * 180, oy + 58 + row * 44
        a, b, c = AR[k]
        o.append(f'<circle cx="{xx}" cy="{yy - 4}" r="9" fill="{c}"/>')
        o.append(tx(xx + 16, yy, f'{a} <tspan font-family="{SERIF}" font-weight="600" fill="{INK3}" font-size="10">{b}</tspan>', 12.5, 800, c))
        o.append(tx(xx + 16, yy + 16, d, 10, 600, INK2))
    o.append('</svg>')
    return ''.join(o)


# ── 09 산지 지도 ─────────────────────────────────────────
MAKERS = [  # (번호, 이름, 원어, 향형, lon, lat, 보정 dx, dy, 한 줄)
    (1, '마오타이', '茅台', 'jiang', 106.3675, 27.8544, 10, 10, '구이저우 런화이 마오타이진, 츠수이강 동쪽 기슭(해발 약 450 m). 1년 주기, 생산에서 출하까지 최소 5년(회사 연보)'),
    (2, '랑주', '郎酒', 'jiang', 105.813, 28.039, -16, 6, '쓰촨 구린 얼랑진, 츠수이강 왼쪽 기슭. 동굴 저장 3회 이상(무형유산 설명). 지도 점은 현 소재지 기준'),
    (3, '시주', '習酒', 'jiang', 106.1972, 28.3329, -2, -12, '구이저우 시수이 시주진. 얼랑진과 강을 사이에 두고 마주 봄. 2022년 마오타이 그룹에서 떨어져 나옴'),
    (4, '둥주', '董酒', 'dong', 106.9201, 27.7134, 14, 6, '구이저우 쭌이. 약초 130여 가지로 빚는 곡. 동향의 대표'),
    (5, '우량예', '五粮液', 'nong', 104.643, 28.752, -8, 2, '쓰촨 이빈. 고량·쌀·찹쌀·밀·옥수수 다섯 곡물'),
    (6, '루저우라오자오', '瀘州老窖', 'nong', 105.442, 28.871, 2, -14, '쓰촨 루저우. 1573년부터 쓴다는 구덩이 무리, 1996년 국가 중점 문물'),
    (7, '젠난춘', '劍南春', 'nong', 104.2, 31.3333, 0, 0, '쓰촨 몐주. 청나라 강희 때 판 구덩이를 지금도 사용'),
    (8, '수이징팡', '水井坊', 'nong', 104.0633, 30.66, -10, 4, '쓰촨 청두. 1998년 공장 개조 중 발견된 600여 년 된 양조장 터. 한국 이름 수정방'),
    (9, '양허', '洋河', 'nong', 118.275, 33.963, 0, 0, '장쑤 쑤첸 양허진. 한국 이름 몽지람(夢之藍)의 회사'),
    (10, '구징궁주', '古井貢酒', 'nong', 115.7786, 33.8463, 0, 0, '안후이 보저우. 진흙 구덩이에서 60~180일 발효(무형유산 설명)'),
    (11, '펀주', '汾酒', 'qing', 111.7699, 37.2616, 0, 0, '산시(山西) 펀양 싱화춘. 보리·완두 곡, 땅에 묻은 항아리. 2025년 이 페이지의 일곱 회사 가운데 유일한 매출 증가'),
    (12, '얼궈터우', '二鍋頭', 'qing', 116.386, 39.931, 0, 0, '베이징. 훙싱, 뉴란산 등 청향의 대중 술'),
    (13, '시펑주', '西鳳酒', 'feng', 107.238, 34.363, -6, -8, '산시(陝西) 펑샹. 1952년 4대 명주. 술바다(酒海)에 3년 이상. 점은 바오지시 기준 근사'),
    (14, '구이린싼화', '桂林三花', 'mi', 110.296, 25.275, 0, 0, '광시 구이린. 샹비산 아래 동굴 저장고, 연중 약 20℃'),
    (15, '스완 위빙사오', '石灣玉冰燒', 'chi', 113.1216, 23.0214, 0, 0, '광둥 포산. 약 30도의 기주를 숙성 돼지비계와 함께 항아리에'),
    (16, '쓰터주', '四特酒', 'te', 115.5462, 28.0546, 0, 0, '장시 장수. 쌀을 빻지 않고 통째로'),
    (17, '바이윈볜', '白雲邊', 'jian', 111.757, 30.174, 0, 0, '후베이 쑹쯔. 농향과 장향 사이'),
    (18, '주구이주', '酒鬼酒', 'fuyu', 109.712, 28.276, 0, 0, '후난 지서우. 대곡·소곡·부곡을 함께'),
    (19, '헝수이 라오바이간', '衡水老白干', 'lbg', 115.70, 37.72, 0, 0, '허베이 헝수이. 밀 중온 대곡, 땅 항아리 발효. 지도 점은 시 중심 근사'),
    (20, '징즈', '景芝', 'zhima', 119.219, 36.478, 0, 0, '산둥 안추 징즈진. 지마향(芝麻=참깨)의 대표. 3년 이상 저장(무형유산 설명)'),
]
PROV_KO = {'Sichuan': '쓰촨', 'Guizhou': '구이저우', 'Chongqing': '충칭', 'Yunnan': '윈난', 'Guangxi': '광시', 'Guangdong': '광둥',
           'Hunan': '후난', 'Hubei': '후베이', 'Jiangxi': '장시', 'Anhui': '안후이', 'Jiangsu': '장쑤', 'Shandong': '산둥',
           'Hebei': '허베이', 'Henan': '허난', 'Shanxi': '산시(山西)', 'Shaanxi': '산시(陝西)', 'Gansu': '간쑤', 'Fujian': '푸젠',
           'Zhejiang': '저장', 'Qinghai': '칭하이', 'Ningxia': '닝샤', 'Inner Mongolia': '네이멍구', 'Tibet': '시짱', 'Liaoning': '랴오닝'}
PROV_NUDGE = {'Gansu': (40, 40), 'Qinghai': (90, 40), 'Inner Mongolia': (-80, 110), 'Tibet': (70, -80), 'Hebei': (-20, 40),
              'Shandong': (0, 10), 'Henan': (0, 0), 'Liaoning': (-40, 60), 'Yunnan': (20, -20)}


def china_map():
    p = BG['proj']
    w, h = p['w'], p['h']
    gold = ('Sichuan', 'Guizhou', 'Chongqing')
    o = [f'<svg class="gmap bj-map" viewBox="110.5 55.4 710 702" role="img" aria-label="중국 바이주 산지 지도. 번호는 이 페이지에 나오는 술 회사, 색은 향형. '
         f'쓰촨과 구이저우에 장향과 농향이 몰려 있고, 북쪽에 청향, 남쪽에 미향과 시향.">',
         f'<rect width="{w}" height="{h:.0f}" fill="#EDF3F5"/>',
         f'<path d="{BG["others"]}" fill="#ECE9E0" stroke="#D8D4C8" stroke-width=".5"/>']
    for k, v in BG['prov'].items():
        if not v['d']:
            continue
        fill = '#F6E3DE' if k in gold else '#FBFAF6'
        o.append(f'<path d="{v["d"]}" fill="{fill}" stroke="#CFCABD" stroke-width=".7" stroke-linejoin="round"/>')
    o.append(f'<path d="{BG["china"]}" fill="none" stroke="{INK2}" stroke-width="1" stroke-linejoin="round"/>')
    for k in ('huang', 'wei', 'fen', 'jinsha', 'min', 'yangtze'):
        sw = 2.4 if k in ('yangtze', 'huang') else 1.5
        o.append(f'<path d="{BG["rivers"][k]}" fill="none" stroke="#6FA6C0" stroke-width="{sw}" stroke-linejoin="round" stroke-linecap="round"/>')
    for k, ko in PROV_KO.items():
        if k not in BG['prov']:
            continue
        x, y = BG['prov'][k]['c']
        dx, dy = PROV_NUDGE.get(k, (0, 0))
        x, y = x + dx, y + dy
        if not (140 < x < 796 and 75 < y < 745):
            continue
        o.append(T(x, y, ko, 11.5, 700, '#9A9184', 'middle', True, SANS))
    for lon, lat, t in ((112.6, 30.15, '장강'), (101.0, 27.2, '진사강'), (110.6, 36.0, '황하'), (103.25, 30.05, '민강'),
                        (111.95, 36.15, '펀허'), (108.6, 34.62, '웨이허')):
        x, y = P(lon, lat)
        o.append(T(x, y, t, 11, 700, '#3E7C99', 'middle', True, SANS, 'font-style="italic"'))
    x, y = P(104.9, 26.6)
    o.append(T(x, y, '바이주 금삼각', 12, 800, PC, 'middle', True, SANS))
    o.append(T(x, y + 14, '이빈 · 루저우 · 쭌이', 10, 700, PC, 'middle', True, SANS))
    for n, name, hz, k, lon, lat, dx, dy, d in MAKERS:
        x, y = P(lon, lat)
        if dx or dy:
            o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="2.2" fill="{INK}"/>')
            o.append(f'<line x1="{x:.1f}" y1="{y:.1f}" x2="{x + dx:.1f}" y2="{y + dy:.1f}" stroke="{INK}" stroke-width=".8"/>')
        o.append(badge(x + dx, y + dy, n, ac(k)))
    o.append('</svg>')
    return ''.join(o)


def chishui_svg():
    """츠수이강 모식도. 거리와 굽이는 실제와 다름."""
    W, H = 760, 270
    o = [f'<svg class="bj-svg" viewBox="0 0 {W} {H}" role="img" aria-label="츠수이강 모식도. 윈난 전슝에서 시작해 구이저우와 쓰촨의 경계를 따라 흐르다 쓰촨 허장에서 장강에 합류. '
         f'상류 쪽부터 마오타이진(오른쪽 기슭, 구이저우), 얼랑진(왼쪽 기슭, 쓰촨)과 시주진(오른쪽 기슭, 구이저우)이 마주 봄. 거리와 굽이는 실제와 다름.">']
    o.append(f'<rect x="0" y="0" width="{W}" height="128" fill="#F6E3DE" fill-opacity=".55"/>')
    o.append(f'<rect x="0" y="128" width="{W}" height="{H - 128 - 30}" fill="#FBFAF6"/>')
    o.append(tx(W - 14, 22, '쓰촨 쪽 (강의 왼쪽 기슭)', 11.5, 800, '#9A9184', 'end'))
    o.append(tx(W - 14, H - 40, '구이저우 쪽 (강의 오른쪽 기슭)', 11.5, 800, '#9A9184', 'end'))
    path = 'M30,178 C90,190 120,150 180,146 S270,160 320,132 S420,110 470,128 S560,150 610,120 S690,80 724,74'
    o.append(f'<path d="{path}" fill="none" stroke="#6FA6C0" stroke-width="9" stroke-linecap="round"/>')
    o.append(f'<path d="M712,30 L740,118" stroke="#6FA6C0" stroke-width="14" stroke-linecap="round"/>')
    o.append(tx(744, 52, '장강', 13, 800, '#3E7C99'))
    o.append(tx(30, 206, '발원: 윈난 전슝', 11.5, 700, '#3E7C99'))
    o.append(tx(700, 100, '허장(쓰촨)에서 합류', 11, 700, '#3E7C99', 'end'))
    o.append(tx(360, 228 - 30, '흐름 →', 11, 700, '#3E7C99'))
    pts = [(240, 158, 'down', '1', '마오타이진', '마오타이 · 동쪽 기슭', ac('jiang')),
           (440, 118, 'up', '2', '얼랑진', '랑주', ac('jiang')),
           (470, 132, 'down', '3', '시주진', '시주', ac('jiang'))]
    for x, y, side, n, a, b, c in pts:
        yy = y - 44 if side == 'up' else y + 44
        o.append(f'<line x1="{x}" y1="{y}" x2="{x}" y2="{yy}" stroke="{INK}" stroke-width=".9"/>')
        o.append(badge(x, yy, n, c))
        o.append(tx(x + 14, yy + 4, a, 12.5, 800, INK))
        o.append(tx(x + 14, yy + 18, b, 10.5, 600, INK2))
    o.append(tx(18, H - 10, '모식도. 강의 길이 약 436.5 km, 유역 약 2만 400 km². 거리와 굽이, 기슭의 위치는 실제 지도와 다름', 10.5, 600, INK2))
    o.append('</svg>')
    return ''.join(o)


# ── 10 규칙: 도수의 경계 ─────────────────────────────────
def bands_svg():
    rows = [('농향', '2021 표준', 25, 40, 40, 68), ('미향', '2025 표준', 20, 40, 40, 68), ('봉향', '2025 표준', 25, 45, 45, 68),
            ('장향', '표준 초안', 35, 45, 45, 58), ('시향', '표준 초안', 18, 40, 40, 60), ('노백건향', '표준 초안', 20, 45, 45, 72),
            ('특향', '표준 초안', 25, 45, 45, 68), ('지마향', '1995 업계 기준', 35, 40, 40.1, 59), ('품질 통칙', '2025 초안 · 구분 없음', 18, 68, None, None)]
    W, LW, RW, RH, TOP = 760, 170, 40, 30, 46
    pw = W - LW - RW
    x0, x1 = 15, 75
    X = lambda v: LW + (v - x0) / (x1 - x0) * pw
    H = TOP + RH * len(rows) + 10
    LO, HI = '#8FB6C9', PC
    o = [f'<svg class="bj-svg" viewBox="0 0 {W} {H}" role="img" aria-label="향형별 저도와 고도의 경계. '
         + ', '.join(f'{a} 저도 {b1}~{b2}%, 고도 {c1}~{c2}%' if c1 else f'{a} {b1}~{b2}%' for a, s, b1, b2, c1, c2 in rows) + '.">']
    o.append(f'<rect x="{LW}" y="8" width="12" height="12" rx="3" fill="{LO}"/>' + tx(LW + 18, 18, '저도(低度)', 11, 700, INK2))
    o.append(f'<rect x="{LW + 100}" y="8" width="12" height="12" rx="3" fill="{HI}"/>' + tx(LW + 118, 18, '고도(高度)', 11, 700, INK2))
    for t in (20, 30, 40, 50, 60, 70):
        o.append(f'<line x1="{X(t):.1f}" y1="{TOP - 6}" x2="{X(t):.1f}" y2="{H - 8}" stroke="{RULE}"/>')
        o.append(tx(X(t), TOP - 10, f'{t}%', 10.5, 500, INK3, 'middle', MONO))
    for i, (a, s, b1, b2, c1, c2) in enumerate(rows):
        y = TOP + i * RH
        o.append(tx(LW - 12, y + 13, a, 12.5, 700, INK, 'end'))
        o.append(tx(LW - 12, y + 26, s, 9.5, 500, INK2, 'end'))
        if c1 is None:
            o.append(f'<rect x="{X(b1):.1f}" y="{y + 7}" width="{X(b2) - X(b1):.1f}" height="{RH - 14}" rx="4" fill="{INK2}" fill-opacity=".55"/>')
            continue
        o.append(f'<rect x="{X(b1):.1f}" y="{y + 7}" width="{X(b2) - X(b1):.1f}" height="{RH - 14}" rx="4" fill="{LO}"/>')
        o.append(f'<rect x="{X(c1) + 1:.1f}" y="{y + 7}" width="{X(c2) - X(c1) - 1:.1f}" height="{RH - 14}" rx="4" fill="{HI}"/>')
    o.append('</svg>')
    return ''.join(o)


OUTPUT = [(2016, 1358.4), (2017, 1198.1), (2018, 871.2), (2019, 785.9), (2020, 740.7), (2021, 715.6), (2022, 671.2),
          (2023, 449.2), (2024, 414.5), (2025, 354.9)]


def output_svg():
    W, H, L, B = 760, 300, 46, 250
    mx = 1400
    n = len(OUTPUT)
    bw = (W - L - 20) / n
    Y = lambda v: B - v / mx * (B - 30)
    o = [f'<svg class="bj-svg" viewBox="0 0 {W} {H}" role="img" aria-label="규모 이상 기업의 바이주 생산량, 단위 만 킬로리터(65도 환산). '
         + ', '.join(f'{y}년 {v}' for y, v in OUTPUT) + '. 2023년부터 조사 범위가 바뀌어 앞뒤 수치를 바로 비교하기 어려움.">']
    for t in (0, 400, 800, 1200):
        o.append(f'<line x1="{L}" y1="{Y(t):.1f}" x2="{W - 10}" y2="{Y(t):.1f}" stroke="{RULE}"/>')
        o.append(tx(L - 8, Y(t) + 4, f'{t:,}', 10, 500, INK3, 'end', MONO))
    for i, (yr, v) in enumerate(OUTPUT):
        x = L + 10 + i * bw
        c = PC if yr >= 2023 else '#D7A79F'
        o.append(f'<rect x="{x + 8:.1f}" y="{Y(v):.1f}" width="{bw - 16:.1f}" height="{B - Y(v):.1f}" rx="4" fill="{c}"/>')
        o.append(tx(x + bw / 2, Y(v) - 6, f'{v:,.1f}', 10.5, 700, INK, 'middle', MONO))
        o.append(tx(x + bw / 2, B + 18, str(yr), 11, 700, INK2, 'middle', MONO))
    xb = L + 10 + 7 * bw
    o.append(f'<line x1="{xb:.1f}" y1="26" x2="{xb:.1f}" y2="{B + 4}" stroke="{INK}" stroke-width="1.6" stroke-dasharray="5 4"/>')
    o.append(tx(xb + 6, 40, '조사 범위 변경', 11, 800, INK))
    o.append(tx(xb + 6, 54, '이 선의 앞뒤는 바로 비교 불가', 10, 600, INK2))
    o.append(tx(L, H - 8, '공식 증감률(같은 범위로 다시 잡은 값): 2023년 -2.8%, 2024년 -1.8%, 2025년 -12.1%', 10.5, 700, PC))
    o.append('</svg>')
    return ''.join(o)


# ── 첫 화면 카드 그림 ───────────────────────────────────
def baijiu_art(W=640, H=300):
    """땅에 묻은 항아리, 시루, 작은 잔. 직접 그린 그림."""
    o = [f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="도기 항아리 세 개와 김이 오르는 시루, 작은 바이주 잔 그림">']
    o.append(f'<line x1="10" y1="262" x2="{W - 10}" y2="262" stroke="{DEEP}" stroke-width="2"/>')
    # 시루
    cx = 120
    o.append(f'<path d="M{cx - 70},120 L{cx - 62},250 L{cx + 62},250 L{cx + 70},120 Z" fill="#D7C2A3" stroke="#6E4A2A" stroke-width="2"/>')
    for k in range(4):
        o.append(f'<line x1="{cx - 66 + k}" y1="{150 + k * 28}" x2="{cx + 66 - k}" y2="{150 + k * 28}" stroke="#6E4A2A" stroke-width="1.2" stroke-opacity=".5"/>')
    o.append(f'<path d="M{cx - 74},120 q74,-40 148,0 z" fill="#8A7B68" stroke="#5E5244" stroke-width="1.6"/>')
    for xx in (cx - 24, cx + 6, cx + 34):
        o.append(f'<path d="M{xx},92 c-10,-14 10,-22 0,-36 c-8,-12 6,-18 2,-28" fill="none" stroke="#B9B2A6" stroke-width="3" stroke-linecap="round"/>')
    o.append(f'<rect x="{cx - 76}" y="250" width="152" height="12" rx="3" fill="#6E675D"/>')
    # 항아리
    def jar(x, s=1.0):
        h, wd = 110 * s, 46 * s
        top = 262 - h
        return (f'<path d="M{x - wd * .45},{top} C{x - wd * 1.25},{top + h * .25} {x - wd * 1.1},{262 - h * .15} {x - wd * .6},262 '
                f'L{x + wd * .6},262 C{x + wd * 1.1},{262 - h * .15} {x + wd * 1.25},{top + h * .25} {x + wd * .45},{top} Z" fill="#B97A55" stroke="#6E3E22" stroke-width="1.6"/>'
                f'<rect x="{x - wd * .55}" y="{top - 10 * s}" width="{wd * 1.1}" height="{12 * s}" rx="3" fill="#A3352B"/>'
                f'<rect x="{x - wd * .35}" y="{top + h * .35}" width="{wd * .7}" height="{26 * s}" rx="2" fill="#F4E9D4" stroke="#6E3E22" stroke-width=".8"/>')
    o.append(jar(280, 1.05))
    o.append(jar(380, .92))
    o.append(jar(470, 1.0))
    # 잔
    gx = 580
    o.append(f'<path d="M{gx - 20},214 h40 l-5,44 q-.6,4 -5,4 h-20 q-4.4,0 -5,-4 z" fill="#fff" stroke="{INK}" stroke-width="1.6"/>')
    o.append(f'<path d="M{gx - 18},226 h36 l-3.6,32 q-.6,4 -5,4 h-19 q-4.4,0 -5,-4 z" fill="#F3EEDC"/>')
    o.append(f'<path d="M{gx - 20},214 h40 l-5,44 q-.6,4 -5,4 h-20 q-4.4,0 -5,-4 z" fill="none" stroke="{INK}" stroke-width="1.6"/>')
    o.append('</svg>')
    return ''.join(o)


CSS = r'''
.bj-steps{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(7,minmax(0,1fr));gap:10px}
.bj-steps li{min-width:0}
.bj-steps a{display:block;height:100%;box-sizing:border-box;background:#fff;border:1px solid var(--rule);border-top:6px solid var(--c);border-radius:14px;padding:12px 12px 14px;text-decoration:none;color:inherit}
.bj-steps a:hover,.bj-steps a:focus-visible{border-color:var(--c);outline:none;box-shadow:0 8px 20px rgba(23,25,27,.08)}
.bj-steps .n{margin:0;font-family:var(--mono);font-size:.74rem;font-weight:700;letter-spacing:.1em;color:var(--c)}
.bj-steps h3{margin:2px 0 0;font-family:var(--serif);font-weight:900;font-size:1.2rem;letter-spacing:-.03em;color:var(--c)}
.bj-steps .q{margin:2px 0 8px;font-size:.8rem;font-weight:700;color:var(--ink)}
.bj-steps p{margin:0;font-size:.82rem;line-height:1.55;color:var(--ink-2)}
.bj-steps p b{color:var(--ink)}
.bj-svg{display:block;width:100%;height:auto}
.bj-mash{list-style:none;margin:0;padding:0;display:grid;gap:10px}
.bj-mash li{display:grid;grid-template-columns:190px minmax(0,1fr);gap:12px;align-items:center}
.bj-mash p{margin:0;line-height:1.3}
.bj-mash p b{display:block;font-size:.95rem}
.bj-mash p small{display:block;font-size:.78rem;color:var(--ink-2)}
.bj-mash div{display:flex;height:34px;border-radius:8px;overflow:hidden;border:1px solid var(--rule)}
.bj-mash i{display:flex;align-items:center;justify-content:center;font-style:normal;min-width:0;border-right:2px solid #fff}
.bj-mash i:last-child{border-right:0}
.bj-mash span{font-size:.76rem;font-weight:700;color:#17191B;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;padding:0 6px}
.bj-one{margin:0;padding:18px 22px;border-radius:14px;background:var(--ps);border:1px solid var(--pl);border-left:6px solid var(--pc);color:var(--ink);font-family:var(--serif);font-weight:800;font-size:clamp(1rem,1.7vw,1.14rem);letter-spacing:-.02em;line-height:1.65}
.bj-one em{font-style:normal;color:var(--pc)}
.bj-map{display:block;width:100%;height:auto}
.bj-key{display:flex;flex-wrap:wrap;gap:6px 14px;margin:10px 0 0;font-size:.82rem;color:var(--ink-2)}
.bj-key span{display:inline-flex;align-items:center;gap:6px;white-space:nowrap}
.bj-key i{display:inline-block;width:14px;height:14px;border-radius:50%;background:var(--c)}
.bj-rules{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px}
.bj-rules li{background:#fff;border:1px solid var(--rule);border-radius:14px;padding:14px 18px;font-size:.92rem;line-height:1.6;color:var(--ink-2)}
.bj-rules li b{display:block;color:var(--ink);font-size:1rem;margin-bottom:2px}
.bj-next{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px}
.bj-next a{display:block;background:#fff;border:1px solid var(--rule);border-left:8px solid var(--c);border-radius:16px;padding:18px 22px 20px;text-decoration:none;color:inherit;min-width:0}
.bj-next a:hover,.bj-next a:focus-visible{border-color:var(--c);outline:none;box-shadow:0 10px 26px rgba(23,25,27,.08)}
.bj-next .k{margin:0;font-family:var(--mono);font-size:.72rem;font-weight:700;letter-spacing:.12em;color:var(--c)}
.bj-next h3{margin:4px 0 6px;font-family:var(--serif);font-weight:900;font-size:1.3rem;letter-spacing:-.03em}
.bj-next p{margin:0;font-size:.88rem;color:var(--ink-2)}
.bj-hz{font-family:var(--serif);font-weight:600;color:var(--ink-3);font-size:.86em;margin-left:3px}
@media (max-width:1100px){.bj-steps{grid-template-columns:repeat(4,minmax(0,1fr))}}
@media (max-width:760px){
  .bj-steps{grid-template-columns:repeat(2,minmax(0,1fr))}
  .bj-mash li{grid-template-columns:minmax(0,1fr)}
  .bj-mash span{font-size:.68rem;padding:0 3px}
  .bj-rules{grid-template-columns:minmax(0,1fr)}
  .bj-next{grid-template-columns:minmax(0,1fr)}
}
'''


def hz(s):
    return f'<span class="bj-hz" lang="zh">{s}</span>'


def body_html(home, sul_href, whisky_href, nihonshu_href):
    o = []
    # 01 이름
    o.append(sec('01', 'name', '한 술의 여러 이름: 바이주? 백주? 빼갈?',
                 '같은 술을 부르는 이름이 여럿. <b>바이주</b>는 白酒의 중국 발음, <b>백주</b>는 같은 글자의 한국 한자음, '
                 '<b>배갈·빼갈</b>은 중국의 다른 일상 이름 <b>바이간얼(白干兒)</b>이 한국에서 굳은 말, <b>고량주</b>는 원료 수수(高粱)에서 온 이름.'))
    o.append(table(['이름', '글자와 소리', '뜻과 쓰임'], [
        ['<b>바이주</b>', hz('白酒') + ' báijiǔ', '중국에서 쓰는 이름. 원음 그대로라 가장 정확한 통칭이라는 설명(GQ 코리아 2024).'],
        ['<b>백주</b>', hz('白酒') + '의 한국 한자음', '같은 글자를 한국식으로 읽은 이름. “백주(白酒)라고도 한다”(한국경제 생글생글).'],
        ['<b>배갈 · 빼갈</b>', hz('白干兒') + ' 바이간얼', '중국의 이 이름이 한국에서 배갈로 정착, 빼갈은 된소리로 굳은 꼴(한국경제 생글생글).'],
        ['<b>고량주</b>', hz('高粱酒') + ', 高粱 = 수수', '수수로 빚은 술. 한국에서는 바이주 전체를 고량주라 부르지만 모든 바이주가 수수 술은 아님(GQ 코리아 2024). 대만에서는 Kaoliang이 수수 술의 이름(위키백과).'],
    ], minw=340))
    o.append('<p class="note">중국 사전 漢典은 老白干儿을 방언으로 “白乾兒”, “白酒”로 풀이. 이 페이지의 향형 <b>노백건향(老白干香)</b>, 지도의 <b>헝수이 라오바이간</b>에 같은 白干이 들어감. '
             '</p>')
    o.append(chart('白干兒, 세 글자의 뜻', table(['글자', '뜻과 근거'], [
        [hz('白') + ' 바이', '<b>빛깔 없이 맑고 투명한 술.</b> “白是指酒液无色透明”(중신망 2001), “白指酒体清澈透明”(상하이증권보 2023)'],
        [hz('干') + ' 간', '<b>불을 붙이면 물기 없이 다 탈 만큼 독한 술.</b> “干是指用火燃烧后不剩水份”(중신망 2001), “干指燃烧后不留水分”(상하이증권보 2023). '
         '빚을 때 물을 적게 넣거나 넣지 않아 도수가 높다는 풀이도 있음(쉐추 개인 글 2024). 물이나 첨가물을 섞지 않은 순수 원액이라는 풀이는 출처 확인 못 함.'],
        [hz('兒') + ' 얼', '<b>말끝에 r 소리를 붙이는 얼화(儿化) 접미사.</b> 표준어보다 북쪽 지방 입말에서 흔한 현상(위키백과 Erhua). 漢典도 老白干儿을 방언으로 표기.'],
    ], minw=340), '중국 쪽 풀이', '白과 干의 풀이는 헝수이 라오바이간(衡水老白干) 이름을 설명한 중국 기사 두 곳에서 나온 것. 두 기사 모두 老는 오랜 역사로 풀이.'))
    o.append(chart('한국에서 빼갈이 되기까지', timeline([
        ('1883년쯤', '화교의 시작', '임오군란 때 청나라 군대를 따라 물건과 음식을 팔러 온 상인들. 대부분 산둥성 사람(박찬일 셰프, 에스콰이어 코리아 2023).'),
        ('1912', '공화춘 개업', '국내 최초의 중국집으로 알려진 인천 공화춘. 1920년대에 전국으로 중국집 확산(에스콰이어 코리아 2023).'),
        ('이름', '바이간얼 → 배갈', '중국에서 부르던 바이간얼(白干兒)이 한국에서 배갈로 정착(한국경제 생글생글).'),
        ('소리', '배갈 → 빼갈', '소주를 쏘주라 하듯 일상에서 된소리가 된 꼴. 표기는 배갈이 바름, 빼주도 잘못(한국경제 생글생글, 기자협회보 2011).'),
        ('지금', '중국집의 술', '고량주는 주로 중국음식점에서 취급(시대신문 2013). 중국집 진열장에 늘어선 술(GQ 코리아 2024).'),
    ], color=PC), '연도와 차례', '앞의 두 항목은 화교와 중국집의 역사, 뒤의 세 항목은 말의 변화. 말이 바뀐 해는 자료에 없음.'))
    o.append('<div class="g2">' + box('화교와 빼갈: 이 페이지의 추정',
                                      '중국집을 연 화교 대부분이 산둥 출신이라는 기록과, 바이간얼에서 배갈이 왔다는 설명을 이으면 <b>중국집을 통해 들어온 말</b>로 보임. '
                                      '화교가 이 말을 들여왔다고 직접 밝힌 자료는 찾지 못함.')
             + box('자료마다 다른 점', '바른 이름에 대한 설명이 셋으로 갈림. 한국경제 생글생글과 기자협회보(2011)는 <b>배갈</b>이 바른 표기, 시대신문(2013)은 <b>고량주·배갈</b>이 맞는 표현, '
                   'GQ 코리아(2024)는 빼갈도 고량주도 정확하지 않고 <b>바이주</b>가 가장 정확하다는 설명. 국어사전 원문은 이 페이지에서 직접 확인하지 못함.') + '</div>')
    o.append('</section>')

    # 02 한눈에
    o.append(sec('02', 'map', '한 잔의 향은 어디서 오나',
                 '바이주(白酒)는 곡물을 곡(曲)으로 띄워 <b>물에 풀지 않은 채</b> 발효하고, 그 덩어리를 시루에 쌓아 증기로 증류한 중국의 술. '
                 '같은 이름 아래 향이 열두 갈래로 나뉘는 까닭은 <b>곡, 발효 그릇, 찌는 방식, 저장</b>의 선택이 다르기 때문.'))
    o.append('<p class="bj-one">바이주 = <em>곡(曲)</em>으로 띄운 곡물을 <em>젖은 덩어리 그대로</em> 발효해 <em>시루</em>에서 증류한 술.<br>'
             '곡과 발효 그릇이 향의 갈래를, 찌는 방식과 회차가 무게를, 도기 항아리 속 시간과 블렌딩이 둥근 맛을 담당.</p>')
    o.append(stages_html())
    o.append(chart('도수의 계단: 술덧에서 병까지', strength_svg(), '고체 발효 술덧, 시루에서 받은 원주, 병의 도수',
                   '술덧 약 4%에서 원주 60~70%는 《양주과기(酿酒科技)》 2012년 시루 연구, 장향 기주 50% 이상은 장향형 표준 초안, 병의 18~68%는 2025년 「바이주 품질 통칙」 의견수렴 초안. '
                   '마오타이 53%·43%, 궈자오 1573 52%·38%는 제품 표기와 기사. 이 밖의 대표 술 도수는 출처로 확인하지 못해 싣지 않음.'))
    o.append(chart('위스키와 나란히 놓으면', table(
        ['', '위스키', '바이주'],
        [['당을 만드는 것', '싹 틔운 보리(맥아)의 효소', '곡(曲)에 자란 곰팡이와 효소'],
         ['발효할 때', '곡물 즙을 걸러 낸 액체(워시)', '<b>젖은 곡물 덩어리 그대로</b>(고체 발효)'],
         ['증류', '구리 증류기에 액체를 끓임', '<b>시루에 쌓은 술덧에 증기를 통과</b>'],
         ['익히는 그릇', '오크통', '도기 항아리, 술바다(酒海), 동굴'],
         ['맛을 맞추는 법', '여러 통의 원액을 섞음', '해·회차·도수가 다른 원주를 섞고 소량의 조미주로 다듬음']], minw=560),
        '위스키는 이 사이트의 「위스키의 풍미」 정리, 바이주는 이 페이지 아래 구역의 출처'))
    o.append('</section>')

    # 03 곡물
    o.append(sec('03', 'grain', '곡물: 무엇으로 빚나',
                 '가장 흔한 바탕은 <b>수수(고량, 高粱)</b>. 술을 빚는 곡물과 곡을 만드는 곡물이 따로 있어서, 곡물 이야기는 두 갈래.'))
    o.append(chart('술을 빚는 곡물의 비율', mash_html(), '무게 비율. 우량예는 기사, 양허는 지리적 표시 표준 초안',
                   '우량예의 다섯 곡물(고량·쌀·찹쌀·밀·옥수수)은 무형유산 설명에도 있으나, 36·22·18·16·8의 비율은 중국일보(中国日报网) 2021년 기사에만 나옴. '
                   '같은 기사에 따르면 1960년 이후 메밀 대신 밀. 양허 대곡의 45·20·15·12·8은 지리적 표시 표준 개정 초안(2025). 마오타이는 술을 빚는 곡물로 찰수수만 사용.'))
    o.append(cards([
        dict(no='SORGHUM', name='찰수수 ' + hz('糯高粱'), color='#8E2A1A', soft='#F6E3DE', line='마오타이의 원료, 품종 홍잉쯔(红缨子)',
             spec=[('아밀로펙틴', '88% 이상'), ('녹말', '60% 이상'), ('탄닌', '0.7% 이상'), ('재배지 해발', '1,200 m 이하')],
             desc='알이 작고 단단해 아홉 번 찌고 여덟 번 발효하는 긴 주기를 버팀. 수치는 마오타이 지리적 표시 표준 개정 초안의 원료 조건.'),
        dict(no='RICE', name='쌀 ' + hz('大米'), color=ac('mi'), soft='#E8F0F8', line='미향·시향·특향의 바탕',
             spec=[('미향', '쌀 + 소곡(2% 이하)'), ('특향', '쌀을 빻지 않고 통째로'), ('시향', '쌀 + 큰 술떡(大酒饼)')],
             desc='남쪽의 쌀 술. 미향은 반고체로 짧게 발효, 특향(쓰터주)은 통쌀을 진흙 바닥 돌 구덩이에서.'),
        dict(no='FOR QU', name='곡을 띄우는 곡물', color=QU, soft=QU_S, line='밀, 보리, 완두',
             spec=[('장향', '밀만'), ('청향(펀주)', '보리 + 완두'), ('봉향(시펑주)', '보리 : 완두 = 3 : 2')],
             desc='곡은 곡물 가루를 반죽해 벽돌처럼 눌러 띄운 것. 무엇으로 만드느냐가 곰팡이와 향의 차이로 이어짐. 펀주의 보리·완두 비율은 출처로 확인하지 못함.'),
    ], cols=3))
    o.append('</section>')

    # 04 곡
    o.append(sec('04', 'qu', '곡(曲): 향의 뼈대',
                 '곡은 곡물 반죽에 곰팡이, 효모, 세균을 자라게 한 발효의 씨앗. 중국 업계에서는 <b>“곡은 술의 뼈(曲为酒之骨)”, “곡이 술의 갈래를 정함(曲定酒型)”</b>이라고 말함. '
                 '학술 리뷰(Tu 등, 2022)에 따르면 바이주의 약 70%가 대곡으로 빚는 술.'))
    o.append(cards([
        dict(no='DAQU', name='대곡 ' + hz('大曲'), color=QU, soft=QU_S, line='큰 벽돌 모양의 곡',
             spec=[('크기', '약 25 × 15 × 5 cm'), ('무게', '3~4 kg'), ('재료', '밀, 보리, 완두'), ('쓰기 전', '3~6개월 묵힘')],
             desc='밟아 다진 반죽을 곡 방에서 띄움. 띄울 때 오르는 최고 온도로 고온·중고온·중온을 나눔. 장향, 농향, 청향, 봉향의 곡.'),
        dict(no='XIAOQU', name='소곡 ' + hz('小曲'), color='#5C8A6B', soft='#E7F1EA', line='작은 덩이의 곡',
             spec=[('재료', '쌀·수수·보리 + 약초'), ('일', '당화와 발효를 함께')],
             desc='쌀 술이 많은 남쪽과 서남쪽에서. 미향, 소곡 청향, 둥주(약초 95가지)의 곡.'),
        dict(no='FUQU', name='부곡 ' + hz('麸曲'), color='#6B7480', soft='#ECEEF1', line='밀기울에 누룩곰팡이를 키운 곡',
             spec=[('재료', '밀기울 + 아스페르길루스'), ('효모', '따로 키워 넣음')],
             desc='1950년대 산둥 옌타이 시험으로 퍼진 방식. 짧게 발효해 곡물을 아낌. 복욱향(주구이주)은 대곡·소곡과 함께 사용.'),
    ], cols=3))
    o.append(chart('곡을 띄울 때 오르는 최고 온도', spans([
        ('장향', '장향형 표준 초안', 60, 65, ac('jiang'), '60℃ 넘게', True),
        ('양허 대곡', '지리적 표시 초안, 센 불 단계', 58, 63, ac('nong'), '58~63℃', False),
        ('봉향', '2025 표준', 58, 62, ac('feng'), '58~62℃', False),
        ('특향', '특향형 표준 초안', 55, 58, ac('te'), '55℃ 이상', True),
        ('펀양 대곡(청향)', '2025 단체표준', 46, 55, ac('qing'), '겉 46℃ · 속 55℃ 이상', True),
    ], 40, 70, (40, 45, 50, 55, 60, 65, 70), '℃', aria='곡을 띄울 때 오르는 최고 온도. 장향 60℃ 넘게, 양허 대곡 58~63℃, 봉향 58~62℃, 특향 55℃ 이상, 펀양 대곡 겉 46℃ 속 55℃ 이상.'),
        '각 표준이 적은 곡 방의 최고 온도. 끝이 흐린 막대는 하한만 있는 값',
        '곡 방에 두는 기간은 장향 초안 40일 이상, 봉향 30일 이상, 펀양 대곡 26일 이상. 농향의 곡은 중온이라는 자료와 중고온이라는 자료가 엇갈려 싣지 않음.'))
    o.append(chart('“고온 곡”의 경계는 자료마다 다름', table(
        ['자료', '고온', '중고온', '중온', '저온'],
        [['대곡 생산 규범 편제 설명(2020)', '60℃ 넘게', '—', '50~60℃', '40~50℃'],
         ['《식품공업과기》 2025 논문', '60~65℃', '55~60℃', '50~55℃', '40~50℃'],
         ['Frontiers in Microbiology 2020', '60~65℃', '—', '50~60℃', '45~50℃']], minw=560),
        '같은 “중온 곡”이 50~60℃이기도 50~55℃이기도 함. 이 페이지에서는 이름보다 표준에 적힌 숫자를 사용'))
    o.append('</section>')

    # 05 발효 그릇
    o.append(sec('05', 'pit', '고체 발효: 어디에 묻나',
                 '곡과 찐 곡물을 섞은 덩어리(술덧, 酒醅)를 물에 풀지 않고 그대로 땅속 그릇에 묻음. <b>그릇의 벽과 바닥이 무엇이냐</b>가 향의 갈래를 가르는 두 번째 선택.'))
    o.append(chart('세 가지 발효 그릇', vessels_svg(), '직접 그린 단면도. 크기와 비례는 실제와 다름',
                   '농향의 진흙 구덩이는 오래 쓸수록 진흙에 사는 세균(클로스트리디움 등)이 카프로산을 만들고, 이것이 농향의 중심 향 카프로산에틸로 이어짐(학술 리뷰). '
                   '발효 중 구덩이 바닥에 고이는 누런 액체가 황수(黃水). 봉향의 흙 구덩이는 해마다 벽을 새 흙으로 바름(시펑주 무형유산 설명).'))
    o.append(chart('한 번 묻어 두는 날수', spans([
        ('미향', '2025 표준, 반고체', 7, 15, ac('mi'), '7~15일', False),
        ('복욱향', '단체 평가 규범', 25, 35, ac('fuyu'), '25~35일', False),
        ('청향(펀양)', '대사·이사 각각', 28, 34, ac('qing'), '각 28일 이상', True),
        ('장향', '한 회차, 표준 초안', 30, 36, ac('jiang'), '회차마다 30일 이상', True),
        ('봉향', '2025 표준', 30, 36, ac('feng'), '30일 이상', True),
        ('농향', '학술 리뷰(JIB)', 60, 90, ac('nong'), '60~90일', False),
        ('우량예 계열', '오량 농향 단체 초안', 70, 76, ac('nong'), '70일 넘게 · 이중 바닥 140일 넘게', True),
        ('구징궁주', '무형유산 설명', 60, 180, ac('nong'), '60~180일', False),
    ], 0, 200, (0, 30, 60, 90, 120, 150, 180), '일', W=760, LW=190, RW=230,
        aria='한 번 묻어 두는 날수. 미향 7~15일, 복욱향 25~35일, 청향 대사와 이사 각 28일 이상, 장향 회차마다 30일 이상, 봉향 30일 이상, 농향 60~90일, 우량예 계열 70일 넘게, 구징궁주 60~180일.'),
        '끝이 흐린 막대는 하한만 있는 값',
        '농향 단체 기준은 60일 이상, 바닥 술덧을 두 번 발효하는 이중 바닥(双轮底)은 120일 이상. 양허 지리적 표시 초안은 기주 70일 넘게, 조미주용은 약 180일. '
        '장향은 이 발효를 한 해에 일곱~여덟 번 반복.'))
    o.append('<div class="g2">' + box('루저우라오자오의 1573 구덩이',
                                      '1573년부터 쓴다는 구덩이 무리. 1996년 국가 중점 문물 보호 단위로 지정, 2013년에는 100년 넘은 구덩이 1,619곳이 국가 문물(인민일보·무형유산 설명). '
                                      '“천 년 묵은 구덩이, 만 년 이어 쓰는 술덧(千年老窖万年糟)”이라는 말처럼 술덧을 버리지 않고 이어 씀. 지금 몇 곳을 쓰는지는 출처로 확인하지 못함.')
             + box('수이징팡 터', '1998년 청두 수이징가 옛 공장을 고치다가 발견된 양조장 터. 원나라 말~명나라 초부터 600여 년 쓴 것으로 보고, 2001년 전국 중점 문물 보호 단위. '
                   '옛 구덩이에서 600여 년 살아남은 미생물 무리를 따로 분리했다는 보도도 있음(第一财经 2023).') + '</div>')
    o.append('</section>')

    # 06 찌는 방식
    o.append(sec('06', 'method', '찌는 방식: 세 갈래의 순서',
                 '같은 곡과 그릇이라도 <b>새 곡물을 언제 넣고, 술덧을 몇 번 다시 쓰느냐</b>에 따라 술이 다름. 농향은 이어 쓰고, 청향은 두 번 쓰고 버리고, 장향은 한 해 동안 일곱 번 받음.'))
    o.append(chart('세 향형의 작업 순서', flow([
        ('농향 · 이어 쓰기(续糟)', ac('nong'), ['묵은 술덧에 새 곡물과 곡을 섞음', ('찌기와 증류를 한 시루에서 함께(混蒸混烧)', True), '진흙 구덩이에 다시 묻음', '술덧 대부분을 다음 판으로']),
        ('청향 · 두 번 쓰고 끝(清蒸二次清)', ac('qing'), ['곡물만 따로 찜(清蒸)', '땅 항아리에 28일 이상(대사)', '증류 뒤 곡을 더해 다시 28일 이상(이사)', ('두 번 받고 술덧은 내보냄', True)]),
        ('장향 · 한 해 주기(12987)', ac('jiang'), ['두 번에 나눠 투입(하사·조사)', '바닥에 쌓아 50℃ 넘게 띄움', '돌벽 구덩이에 30일 이상', ('아홉 번 찌고 일곱 번 술 받기', True)]),
    ]), '루저우라오자오·펀주·마오타이 무형유산 설명과 각 향형 표준(초안 포함)'))
    o.append(chart('장향의 한 해: 12987', cycle_svg(), '두 번 투입, 아홉 번 찌기, 여덟 번 발효, 일곱 번 술 받기',
                   '마오타이 무형유산 설명: 단오에 곡을 밟고 중양절에 곡물을 넣음, 생산 주기 1년, 분류 저장과 블렌딩을 거쳐 5년 뒤 포장. '
                   '회차별 몫은 단체표준 초안(王德芳 곤사 공법, 2022)의 값. 첫 투입(하사)과 두 번째 투입(조사)의 곡물 양은 1 : 1.'))
    o.append('<div class="g2">' + box('셋은 높게, 셋은 길게(三高三长)',
                                      '마오타이 지리적 표시 표준(GB/T 18356-2007)이 적은 공법의 요약. 높은 온도로 곡을 띄우고, 높은 온도로 쌓아 발효하고, 높은 온도로 술을 받음. '
                                      '곡을 오래 묵히고, 여러 번 발효하고, 한 해 주기로. 기주는 3년 이상 저장, 대곡은 6개월 이상 저장.')
             + box('곤사(坤沙)라는 말', '통 수수를 거의 깨지 않고 쓰는 장향의 정통 방식을 가리키는 업계 말. 잘게 부숴 짧게 빚는 방식과 구분하려는 말로, '
                   '이 페이지의 회차별 몫도 곤사 공법 단체표준 초안에서 옴.') + '</div>')
    o.append('</section>')

    # 07 시루 증류
    o.append(sec('07', 'zeng', '시루 증류: 고체를 그대로 증류',
                 '바이주의 증류는 액체를 끓이지 않음. 발효를 마친 술덧을 <b>시루(甑, 쩡)</b>에 층층이 쌓고 아래에서 증기를 올려, 증기가 곡물 층을 지나며 알코올과 향을 싣고 나오게 함.'))
    o.append(chart('시루의 단면', zeng_svg(), '직접 그린 그림',
                   '《양주과기》 2012년 연구는 시루를 <b>“특수한 충전탑(填料塔)”</b>으로 봄. 곡물 덩어리가 증류탑 속 충전물 구실을 해서 한 번의 증류로 약 4%의 술덧이 60~70%의 원주가 됨. '
                   '증기가 올라오는 자리를 보며 술덧을 뿌려 쌓는 것이 기술(探汽上甑).'))
    o.append(chart('한 번의 증류를 셋으로', cut_svg(), '쓰촨 소곡 청향 증류장 실측(Foods, 2025)',
                   '머리는 독하고 거친 성분이 많아 따로 받고, 몸통이 원주. 청향(펀양 대곡) 단체표준은 술머리를 1 kg 덜어 내고, 원주 도수를 대사 67% 이상, 이사 65% 이상으로 정함.'))
    o.append(chart('술을 받는 온도의 기준', table(
        ['향형 · 자료', '흘러나오는 술의 온도'],
        [['장향 · 표준 초안', ('35℃ 이상', 'n')], ['마오타이 · 새 술', ('37~45℃', 'n')], ['미향 · 2025 표준', ('35℃ 이하', 'n')],
         ['소곡 고체법 · 표준 초안', ('33℃ 이하', 'n')], ['봉향 · 2025 표준', ('32℃ 이하', 'n')], ['양허 · 지리적 표시 초안', ('20~30℃', 'n')]], minw=420),
        '장향은 높은 온도로 술을 받음(三高의 하나). 나머지 기준은 상한'))
    o.append(box('솥으로 증류하는 예외', '시향(스완 위빙사오 등)은 반고체로 발효한 쌀 술을 <b>솥 모양의 증류기(釜式)</b>로 증류(시향형 표준 초안). 시루가 아닌 액체 증류라는 점에서 다른 향형과 갈림.'))
    o.append('</section>')

    # 08 저장과 블렌딩
    o.append(sec('08', 'store', '저장과 블렌딩: 흙 그릇 속의 시간',
                 '새로 받은 술은 거칠고 자극이 셈. 바이주는 나무통 대신 <b>흙으로 구운 그릇</b>에서 익혀 나무 향을 보태지 않고 거친 맛만 둥글게 함. 그다음 여러 원주를 섞어 한 병의 맛을 맞춤.'))
    o.append(cards([
        dict(no='JAR', name='도기 항아리 ' + hz('陶坛'), color=JAR, soft=JAR_S, line='가장 흔한 저장 그릇',
             desc='유약을 얇게 바르거나 바르지 않은 항아리의 미세한 구멍으로 공기가 조금씩 드나듦. 장향 항아리의 재질과 배합이 맛에 영향을 준다는 연구도 있음(2025).'),
        dict(no='JIUHAI', name='술바다 ' + hz('酒海'), color=ac('feng'), soft='#F1F2E1', line='시펑주의 큰 저장 그릇',
             desc='싸리나 나무로 짠 틀 안쪽에 종이를 여러 겹 바르고 동물 피로 만든 풀, 밀랍 등으로 막은 그릇. 새 술을 3년 이상 둠(무형유산 설명).'),
        dict(no='CAVE', name='동굴 ' + hz('洞藏'), color=ac('jiang'), soft='#F4E6E0', line='온도와 습도가 고른 자연 저장고',
             desc='랑주는 동굴 저장을 최소 3회(무형유산 설명). 구이린 샹비산 아래 저장고는 약 5,000 m², 연중 약 20℃, 습도 약 85%(중국신문망 2025).'),
        dict(no='PORK', name='돼지비계 숙성 ' + hz('陈肉酝浸'), color=ac('chi'), soft='#F0EBF6', line='시향만의 방식',
             desc='약 30도의 기주를 익혀 묵힌 돼지비계를 넣은 항아리에 담가 익힘. “고기가 묵을수록 술이 순해짐(肉越陈、酒越醇)”이라는 말이 전함.'),
    ], cols=4))
    o.append(chart('저장 기간의 기준', spans([
        ('흔한 기간', '학술 리뷰(Ye 2021)', 1, 3, JAR, '1~3년', False),
        ('특향', '표준 초안, 1급 · 우급', 0.5, 1, ac('te'), '반년 · 1년 이상', True),
        ('장향 기주', '단체 초안', 0.5, 3.5, ac('jiang'), '0.5~3.5년', False),
        ('마오타이 기주', 'GB/T 18356-2007', 3, 4, ac('jiang'), '3년 이상', True),
        ('시펑주 술바다', '무형유산 설명', 3, 4, ac('feng'), '3년 이상', True),
        ('양허 조미주', '지리적 표시 초안', 5, 6, ac('nong'), '5년 이상(기주 3년 이상)', True),
        ('오량 농향 조미주', '단체 초안', 15, 16, ac('nong'), '15년 이상(기주 5년 이상)', True),
    ], 0, 20, (0, 2, 4, 6, 8, 10, 12, 14, 16, 18, 20), '년', W=760, LW=190, RW=200,
        aria='저장 기간의 기준. 흔한 기간 1~3년, 특향 반년과 1년 이상, 장향 기주 0.5~3.5년, 마오타이 기주 3년 이상, 시펑주 술바다 3년 이상, 양허 조미주 5년 이상, 오량 농향 조미주 15년 이상.'),
        '끝이 흐린 막대는 하한만 있는 값',
        '병에 담은 뒤의 시간을 따로 세는 “병 저장 연도주(瓶储年份酒)”는 병에서 5년 이상(중국주업협회 단체표준 2025).'))
    o.append('<div class="g2">' + box('술로 술을 맞춤(以酒勾酒)',
                                      '물 말고는 아무것도 더하지 않고, 해마다·회차마다·향마다 따로 저장한 원주끼리 섞어 맛을 맞추는 방식. '
                                      '마오타이는 분류 저장 → 블렌딩 → 다시 저장의 순서(무형유산 설명).')
             + box('조미주(调味酒)', '향이 아주 진한 특별한 원주. 장향 단체 초안은 블렌딩에서 만분의 1~천분의 1 정도만 넣는 술로 설명. '
                   '오래 묵힌 조미주가 비싼 술의 마지막 손질을 맡음.') + '</div>')
    o.append('<div class="g2">' + box('블렌딩의 순서',
                                      '장향 회사 한 곳의 수석 블렌더 설명(중화망 2024): 원주를 향의 유형별로 나눠 흙 항아리에 2년 저장 → 제품 기준에 맞춘 작은 시험 블렌딩(小样) → 큰 블렌딩(大样) → '
                                      '정화주·조미주로 향과 맛을 보탬 → 반년 더 두어 안정시킨 뒤 출하. 블렌더는 하루 100개 넘는 술을 맛보고, 한 배합에 수십~백 번의 시험. '
                                      '7회차 장향 술의 쓴맛·신맛도 블렌딩의 재료. “일곱은 빚기, 셋은 맞추기(七分在酿，三分在调)”.')
             + box('섞을 때 넣으면 안 되는 것', '장향 국가 표준 초안(GB/T 10781.4, 2023)의 정의: 식용 알코올과 <b>자기 발효에서 나오지 않은</b> 색·향·맛 물질을 직접이든 간접이든 넣지 않음. '
                   '2025년 「바이주 품질 통칙」 초안 5.1.8도 블렌딩에서 같은 금지. 둘 다 의견수렴 초안의 문구.') + '</div>')
    o.append('</section>')

    # 09 향형
    o.append(sec('09', 'aroma', '열두 향형: 향으로 나눈 지도',
                 '바이주는 1979년 다롄의 제3회 전국 평주회에서 처음 향으로 나뉨. 지금은 <b>열두 향형</b>이 모두 국가 표준(GB/T 10781 계열)을 가짐. '
                 '학술 리뷰에 따르면 바이주에서 확인된 향 성분은 2,400가지가 넘고, 청향·농향·장향 셋이 전체의 60~70%.'))
    o.append(chart('향형의 축과 축 바깥', spectrum_svg(), '왼쪽 끝 장향, 오른쪽 끝 청향. 가운데 농향',
                   '축은 원 Baijiu 페이지의 정리를 바탕으로 한 이 페이지의 그림. 곡 최고 온도는 04 구역의 표준 값. 농향의 곡 온도는 자료가 엇갈려 비움.'))
    rows = [
        ('jiang', '진한 쪽', 'GB/T 10781.4-2024', '마오타이, 랑주, 시주', '피라진류. 카프로산에틸은 0.30 g/L 이하(초안)'),
        ('jian', '진한 쪽', 'GB/T 10781.8', '바이윈볜', '농향과 장향을 함께'),
        ('nong', '진한 쪽', 'GB/T 10781.1-2021', '우량예, 루저우라오자오, 양허, 구징궁주', '카프로산에틸(고도 우급 1.20 g/L 이상)'),
        ('fuyu', '가운데', 'GB/T 10781.11', '주구이주', '앞은 농향, 가운데 청향, 끝은 장향(前浓中清后酱)'),
        ('te', '가운데', 'GB/T 10781.7-2025', '쓰터주', '농·청·장 세 향을 갖되 어느 것도 앞서지 않음. 탄소 수가 홀수인 에스터'),
        ('zhima', '가운데', 'GB/T 10781.9-2021', '징즈', '3-메틸티오프로판올(1995 업계 기준 0.50 mg/L 이상)'),
        ('dong', '가운데', 'GB/T 10781.12-2026', '둥주', '약초를 넣은 대곡·소곡, 두 술덧을 함께 증류(串蒸)'),
        ('feng', '가운데', 'GB/T 10781.6-2025', '시펑주', '농향과 청향을 함께(浓清兼备). 아세트산에틸 중심, 카프로산에틸 0.20~1.20 g/L'),
        ('lbg', '가벼운 쪽', 'GB/T 10781.10', '헝수이 라오바이간', '젖산에틸(우급 0.45 g/L 이상, 초안)'),
        ('mi', '가벼운 쪽', 'GB/T 10781.3-2025', '구이린싼화', '꿀 같은 향(蜜香), 부드러운 술. β-페닐에틸알코올(우급 20 mg/L 이상)'),
        ('chi', '가벼운 쪽', 'GB/T 10781.5-2025', '스완 위빙사오', '쌀 향과 꽃 향 중심. β-페닐에틸알코올(우급 35 mg/L 이상, 초안)'),
        ('qing', '가벼운 쪽', 'GB/T 10781.2-2022', '펀주, 얼궈터우', '아세트산에틸, 젖산에틸. 맑고 깔끔한 술'),
    ]
    o.append(chart('열두 향형: 장향에서 청향까지', table(
        ['향형', '자리', '국가 표준', '대표 술', '중심 성분 · 특징'],
        [[f'<span style="color:{ac(k)}">●</span> {AR[k][0]}{hz(AR[k][1])}', g, s, r, c] for k, g, s, r, c in rows], minw=760),
        '진한 쪽 · 가운데 · 가벼운 쪽의 세 묶음. 묶음 안의 차례는 순위가 아님',
        '열두 향형 모두에 진하기 순위를 매긴 공식 자료는 없음. 세 묶음은 각 향형이 장향·농향·청향 가운데 어느 쪽에 가까운지(표준과 텐센트 뉴스 2026-10-04 정리)를 바탕으로 한 이 페이지의 배열. '
        '표준 번호 뒤 연도가 없는 셋(겸향·노백건향·복욱향)은 현행판 연도를 출처로 확인하지 못함. '
        '대표 술은 1979·1989 평주회 목록과 같은 텐센트 뉴스 정리. 동향 표준은 2026년 제33호 공고, 2027년 2월 1일 시행. '
        '학술 리뷰에 따르면 에스터가 향 성분의 60% 넘게, 그중 아세트산·부티르산·카프로산·젖산의 에틸 에스터 넷이 약 75%.'))
    o.append(chart('평주회와 명주', timeline([
        ('1952', '제1회 · 베이징', '4대 명주: 마오타이, 펀주, 루저우 대곡, 시펑주'),
        ('1963', '제2회 · 베이징', '명주 18가지 가운데 바이주 8가지'),
        ('1979', '제3회 · 다롄', '처음으로 향형을 나눔. 바이주 명주 8가지(마오타이, 펀주, 우량예, 젠난춘, 구징궁주, 양허 대곡, 둥주, 루저우라오자오 특곡)'),
        ('1984', '제4회 · 타이위안', '바이주 명주 13가지'),
        ('1989', '제5회 · 허페이', '마지막 평주회. 바이주 명주 17가지(랑주, 시펑주 등 추가)'),
        ('2026', '동향 표준 공고', '열두 향형 모두 국가 표준 보유'),
    ], PC), '澎湃新闻 2021 정리, 신화망 2021·2022, 东方财富 2026'))
    o.append(box('1915년 파나마 금상은 다툼 중',
                 '마오타이 회사는 1915년 파나마·태평양 박람회 금상을 내세우지만, 1939년 《귀주경제(贵州经济)》는 2등상으로 기록(장강상보 2015 보도). '
                 '펀주와 우량예도 같은 박람회 수상을 주장. 이 페이지는 어느 쪽으로도 정하지 않음.'))
    o.append('</section>')

    # 10 산지
    side = numlist([(n, ac(k), f'{name}{hz(h)}', f'{AR[k][0]} · {d}') for n, name, h, k, lon, lat, dx, dy, d in MAKERS])
    key = '<p class="bj-key">' + ''.join(f'<span><i style="--c:{v[2]}"></i>{v[0]}</span>' for v in AR.values()) + '</p>'
    o.append(sec('10', 'place', '산지: 남서쪽 강가에 모인 술',
                 '이름난 바이주 회사는 쓰촨과 구이저우, 장강과 그 지류 가에 몰려 있음. 북쪽에는 청향과 노백건향, 남쪽에는 쌀로 빚는 미향과 시향.'))
    o.append(mapbox(china_map(), side=side, below=key))
    o.append('<p class="note">점은 회사 소재 시·현의 근사 위치. 연한 붉은 칸은 쓰촨, 충칭, 구이저우. 지도 경계는 Natural Earth(퍼블릭 도메인), 남중국해 섬은 생략.</p>')
    o.append(chart('츠수이강(赤水河)', chishui_svg(), '장향의 강. 모식도',
                   '윈난에서 시작해 구이저우를 지나 쓰촨 허장에서 장강에 합류. 장강 상류의 1급 지류 가운데 본류에 댐을 짓지 않은 유일한 강(광명일보·인민일보 2021). '
                   '2021년 7월 1일부터 윈난·구이저우·쓰촨 세 성이 함께 보호 규정을 시행.'))
    o.append('<div class="g2">' + box('바이주 금삼각',
                                      '2008년 쓰촨성이 루저우와 이빈을 묶어 “중국 바이주 금삼각”을 내세웠고, 2012년 쓰촨과 구이저우가 <b>이빈·루저우·쭌이</b> 세 도시를 함께 키우기로 함(每日经济新闻·前瞻网). '
                                      '지도의 1~6번이 이 안에 있음.')
             + box('마오타이의 핵심 산지', '마오타이 이사회 비서는 핵심 산지를 15.03 km², 그중 약 8 km²를 쓰고 있다고 밝힘(時代周報 2022). '
                   '2001년 약 7.5 km²에 2013년 약 7.53 km²를 더했다는 정리가 있으나 공고 원문은 확인하지 못함.') + '</div>')
    o.append('</section>')

    # 11 규칙과 시장
    o.append(sec('11', 'rules', '규칙과 시장: 곡물 아닌 알코올은 바이주가 아님',
                 '2022년 6월 1일 바뀐 국가 표준(GB/T 15109-2021)은 바이주를 <b>곡물을 원료로 곡을 써서 빚고 증류한 술</b>로 좁힘. '
                 '곡물이 아닌 알코올과 식품 첨가물로 향을 맞춘 술은 더 이상 바이주가 아닌 “배제주(配制酒)”.'))
    o.append(cards([
        dict(no='SOLID', name='고체법 ' + hz('固态法'), color=PC, soft=PS, line='전통 방식',
             desc='곡으로 고체 발효하고 시루로 증류. 이 페이지가 다루는 대부분의 술.'),
        dict(no='MIXED', name='고액법 ' + hz('固液法'), color='#B9803A', soft='#F8EFE2', line='고체법 술 30% 이상 + 곡물 알코올',
             desc='고체법 술을 30% 이상 섞어야 함. 나머지는 곡물로 만든 알코올. 2022년부터 곡물 아닌 알코올과 식품 첨가물 금지.'),
        dict(no='LIQUID', name='액체법 ' + hz('液态法'), color='#6B7480', soft='#ECEEF1', line='곡물 원료 알코올을 바탕으로',
             desc='액체로 발효·증류한 곡물 알코올이 바탕. 2022년부터 마찬가지로 곡물 아닌 알코올과 식품 첨가물 금지. 향료를 넣은 “조향 바이주”였던 술(예: 일부 얼궈터우)은 배제주로 분류.'),
    ], cols=3))
    o.append(blend([
        ('고체법', '해·회차·향 유형이 다른 원주끼리 섞고 조미주로 다듬음(술로 술을 맞춤, 08 구역)', '물 말고 자기 발효에서 나오지 않은 색·향·맛 물질과 식용 알코올 금지(장향 초안·품질 통칙 초안)'),
        ('고액법', '고체법 술 30% 이상과 액체법 술을 섞은 것(GB/T 20822 정의)', '2022년부터 곡물 아닌 알코올과 식품 첨가물 금지'),
        ('액체법', '', '2022년부터 곡물 아닌 알코올과 식품 첨가물 금지. 향료로 맞춘 술은 바이주가 아닌 배제주'),
    ], 'GB/T 15109-2021 시행 보도(중국신문망 2022), GB/T 20822 정의는 『酿酒科技』 2009년 논문의 인용으로 확인(2007년판, 2022년 개정 내용은 확인하지 못함). '
       '장향 초안 머리말: GB/T 10781 계열에 액체법(13부), 고액법(14부), 소곡 고체법(15부) 표준도 둘 계획.'))
    o.append(chart('고도와 저도의 경계', bands_svg(), '알코올 도수(%vol). 파랑은 저도, 붉은색은 고도',
                   '표준마다 경계가 다름. 2025년 「바이주 품질 통칙」 의견수렴 초안은 18.0~68.0%로 고도·저도를 나누지 않음(2026년 GB/T 48009-2026으로 발표, 최종 수치는 원문으로 확인하지 못함). '
                   '궈자오 1573 38도는 2024년 매출 100억 위안을 넘었다는 보도(신화망 2025).'))
    o.append(chart('바이주 생산량', output_svg(), '규모 이상 기업, 만 킬로리터(65도 환산)',
                   '국가통계국 수치를 인용한 기사들(界面·川观新闻·同花顺·KPMG 보고서). 2023년부터 집계 대상이 바뀌어 막대 높이를 서로 비교해 증감을 계산하면 안 됨. 증감률은 같은 범위로 다시 잡은 공식 값.'))
    o.append(chart('2025년 매출', hbar([
        ('마오타이', 1720.54, ac('jiang'), '-1.2%'), ('우량예', 405.29, ac('nong'), '-54.55%, 소급 조정 기준'), ('펀주', 387.18, ac('qing'), '+7.52%'),
        ('루저우라오자오', 257.31, ac('nong'), '-17.52%'), ('양허', 192.11, ac('nong'), '-33.47%'), ('수이징팡', 30.38, ac('nong'), '-41.77%'),
        ('주구이주', 11.08, ac('fuyu'), '-22.17%')], unit='억 위안', d=2), '영업 총수입, 단위 억 위안. 괄호 안은 전년 대비',
        '각 사 연차 보고서를 다룬 신화망·澎湃·界面 기사. 2024년 업계 전체는 규모 이상 989곳, 매출 7,963.84억 위안, 이익 2,508.65억 위안. '
        '상위 6곳(마오타이·우량예·펀주·루저우라오자오·양허·구징궁주)이 업계 이익의 86%(중국주업협회·KPMG 2025).'))
    o.append(chart('페이톈 마오타이 53% 500 ml 값', table(
        ['때', '회사가 받는 값(출고가)', '회사 직영 소매가'],
        [['2023-11-01 전', ('969위안', 'n'), ('1,499위안', 'n')], ['2023-11-01부터', ('1,169위안', 'n'), ('1,499위안', 'n')],
         ['2026-03-31부터', ('1,269위안', 'n'), ('1,539위안', 'n')], ['2026-07-18부터', ('1,369위안', 'n'), ('1,639위안(i마오타이)', 'n')]], minw=460),
        '新浪财经 2023, 澎湃 2026-07-17. 비교로 8세대 우량예 52%는 출고가 1,019위안, 권장 소매가 1,499위안(中国基金报 2026-08)'))
    o.append('</section>')

    # 12 마시는 법과 한국
    o.append(sec('12', 'drink', '마시는 법, 그리고 한국',
                 '바이주는 작은 잔에 상온으로 마시는 술. 중국의 술자리는 <b>건배(敬酒)의 순서</b>가 중심.'))
    o.append('<ol class="bj-rules">'
             '<li><b>먼저 마시지 않음</b>주인이나 다른 사람의 건배를 기다렸다 마심.</li>'
             '<li><b>두 손으로, 일어나서</b>건배를 청할 때는 일어나 두 손으로 잔을 듦.</li>'
             '<li><b>잔은 낮게</b>잔을 부딪칠 때 내 잔을 주인이나 윗사람의 잔보다 낮게.</li>'
             '<li><b>음식과 함께</b>빈속에 마시지 않고 요리와 함께. “간베이(干杯)”는 잔을 비운다는 뜻.</li>'
             '</ol>')
    o.append('<p class="note">상하이시 정부 국제 서비스 포털 「중국 술 문화」(2024), 작은 잔과 상온은 여행 안내서(China Educational Tours). 잔 용량은 출처로 확인하지 못함.</p>')
    o.append(chart('한국의 바이주 수입액', hbar([
        ('2020', 1216, PC), ('2021', 1296.3, PC), ('2022', 1754.8, PC), ('2024', 1831, PC), ('2025', 1751, PC, '-4.4%'),
        ('2026년 1~5월', 841.6, '#D7A79F', '+19.8%')], unit='만 달러', d=1, fmt=lambda v: f'{v:,.1f}'.rstrip('0').rstrip('.')),
        '단위 만 달러. 2023년 값은 출처로 확인하지 못해 비움',
        '관세청 통계를 정리한 한국주류수입협회 자료(한국경제 2026-08-06), SBS Biz 2023. 2026년 1~5월은 양은 약 297만 리터로 거의 같고 리터당 값이 2.37달러에서 2.84달러로 오름. '
        '중국 쪽 자료로는 2021·2022년 바이주 수출의 약 3분의 1이 한국행(界面 2024).'))
    o.append('<div class="g2">' + box('연태고량주의 정체',
                                      '흔히 부르는 연태고량주의 중국 이름은 <b>烟台古酿(옌타이구냥)</b>. 고량(高粱)이 아니라 “옛날식으로 빚음(古酿)”. '
                                      '식품의약품안전처 수입 정보의 제품명은 연태구냥, 제조사는 SHANDONG YANTAI WINERY CO.,LTD, 식품 유형은 일반증류주.')
             + box('한국에서의 세금과 이름', '주세법상 증류주는 종류를 가리지 않고 세율 72%(값에 매기는 세금). 바이주는 소주·위스키·브랜디가 아닌 <b>일반증류주</b>. '
                   '양허의 몽지람(夢之藍)은 남경무역이 독점 수입하고 2026년 5월 42% “양하 블루”를 내놓음. 수이징팡(수정방)은 2024년부터 하이트진로가 수입.') + '</div>')
    o.append('</section>')

    # 13 이어지는 이야기
    nx = [(sul_href, '01 · 술이란 무엇인가', '증류주의 자리', '당이 알코올이 되는 데서 출발해, 곡식 줄기 아래 증류주로 이어지는 바이주의 자리.', '#5B4A8A'),
          (whisky_href, '04 · 위스키의 풍미', '나무통에서 익히는 곡물 증류주', '같은 곡물 증류주라도 맥아로 당화하고 오크통에서 익히는 술. 이 페이지와 나란히 읽기 좋은 짝.', '#9A5B1E'),
          (nihonshu_href, '05 · 니혼슈와 본격소주', '코지의 술', '곰팡이로 당을 만든다는 점에서 바이주의 곡과 닮은 일본의 코지. 본격소주는 한 번 증류하는 일본의 증류주.', '#2F6E8E')]
    o.append(sec('13', 'next', '이어지는 이야기', '<span class="yo" style="color:#C2452D">욧</span>빠라테의 다른 주제와 이어지는 곳.'))
    o.append('<div class="bj-next">' + ''.join(
        f'<a href="{h}" style="--c:{c}"><p class="k">{k}</p><h3>{t}</h3><p>{d}</p></a>' for h, k, t, d, c in nx if h) + '</div>')
    o.append('</section>')
    return ''.join(o)


SOURCES = [
    ('GB/T 15109-2021 바이주 공업 용어 (chinesestandard.net 목록)', 'https://www.chinesestandard.net/Related.aspx/GBT15109-2021'),
    ('중국신문망 2022-06-01, 바이주 새 국가 표준 시행', 'https://www.chinanews.com.cn/cj/2022/06-01/9768896.shtml'),
    ('신화망(北京青年报) 2022-05-31, 얼궈터우와 배제주', 'https://www.news.cn/food/20220531/d1d45af6a9234eb89a0019c53d50c09f/c.html'),
    ('중화망 2024-10-15, 邓昌伟: 七分在酿，三分在调(장향 블렌딩 순서)', 'https://m.tech.china.com/hea/article/20241015/102024_1588093.html'),
    ('宋书玉·赵建华, 中国白酒标准系统性研究(『酿酒科技』 2009-11): GB/T 20822 고액법 정의', 'https://www.chemalink.net/data/download/9c308ece63a75b63.html'),
    ('「바이주 품질 통칙」 국가 표준 의견수렴 초안(2025-02)', 'https://image.cls.cn/admin/20250221/pdf/KAGe5lJteSK8/%E9%99%84%E4%BB%B61%E3%80%8A%E7%99%BD%E9%85%92%E8%B4%A8%E9%87%8F%E9%80%9A%E5%88%99%E3%80%8B%E5%9B%BD%E5%AE%B6%E6%A0%87%E5%87%86%EF%BC%88%E5%BE%81%E6%B1%82%E6%84%8F%E8%A7%81%E7%A8%BF%EF%BC%89.pdf'),
    ('Tu 등 2022, Frontiers in Microbiology 13:919044 (바이주 향과 미생물 리뷰)', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC9245514'),
    ('Cheng 등 2023, Journal of the Institute of Brewing 129 (농향 진흙 구덩이)', 'https://jib.cibd.org.uk/index.php/jib/article/download/12/32/37'),
    ('Ye 등 2021, Foods 10:680 (저장)', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC8004889'),
    ('Tian 등 2025, Foods 14(16):2814 (시루 증류 실측)', 'https://www.mdpi.com/2304-8158/14/16/2814'),
    ('장향 바이주 도기 항아리 연구 2025 (PMC11941882)', 'https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11941882/'),
    ('《식품공업과기》 2025, 46(2) 고온·중고온 대곡', 'https://www.spgykj.com/cn/article/pdf/preview/10.13386/j.issn1002-0306.2024030064.pdf'),
    ('Deng 등 2020, Frontiers in Microbiology 11:588117 (대곡 온도)', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC7732550'),
    ('「양주 대곡 생산 기술 규범」 편제 설명(2020)', 'https://www.ttbz.org.cn/upload/file/20200615/6372783366944577837215038.pdf'),
    ('杨平 등, 《양주과기》 2012(10) 시루 술덧 층 높이', 'https://www.chemalink.net/data/download/52f6920797032ec8.html'),
    ('T/LLBJ 0001-2025 펀양 대곡 청향 바이주 원주', 'https://www.ttbz.org.cn/Home/PdfFileStreamGet/c3QsMTQ1Nzky'),
    ('GB/T 10781.4 장향형 바이주 의견수렴 초안(2023)', 'https://www.cqn.com.cn/zj/attachment/2023-11/24/2aa3ecdc-2878-4614-8607-74dd3eda15e0.pdf'),
    ('GB/T 10781.3-2025 미향형 바이주', 'https://file.jgvogel.cn/134/upload/resources/file/595379.pdf'),
    ('GB/T 10781.5 시향형 바이주 의견수렴 초안(2024)', 'https://m.cqn.com.cn/zj/att/2024-12/27/286be0f3-92e2-4193-811b-9436ffa2b3d5.pdf'),
    ('GB/T 10781.6-2025 봉향형 바이주', 'https://www.fzmq.gov.cn/xjwz/zwgk/zfxxgkzdgz/spypaq/spaqbz/202509/P020250904339784241910.pdf'),
    ('GB/T 10781.7 특향형 바이주 의견수렴 초안', 'https://file.smejs.cn/file/group1/M00/00/75/rBIAAWfFJTKABVgBABPi4Bl-VtM393.pdf'),
    ('GB/T 10781.10 노백건향형 바이주 의견수렴 초안', 'https://file.smejs.cn/file/group1/M00/00/28/rBIAAWbEMQiATD9YABr1jcu63pY488.pdf'),
    ('GB/T 10781.15 소곡 고체법 바이주 의견수렴 초안', 'https://file.smejs.cn/file/group1/M00/00/93/rBIAAWgLStaAEv_aABv12GkQh88638.pdf'),
    ('GB/T 10781.1-2021 농향형 바이주 (chinesestandard.net 목록)', 'https://www.chinesestandard.net/Related.aspx/GBT10781.1-2021'),
    ('「랴오닝 우품 농향형 바이주」 편제 설명(2024), 국가 표준 대조표', 'https://www.ttbz.org.cn/upload/file/20241015/6386459635551284513384129.pdf'),
    ('오량 농향형 바이주 핵심 산지 품질 평가 규범 초안(2024)', 'https://www.ttbz.org.cn/upload/file/20241112/6386700723630882467915384.pdf'),
    ('GB/T 22046 양허 대곡 지리적 표시 의견수렴 초안(2025)', 'https://www.cqn.com.cn/zj/attachment/2025-03/21/5413357c-430f-4d6b-809e-f5e547dec086.pdf'),
    ('GB/T 18356-2007 구이저우 마오타이주 (영문 발췌)', 'https://www.chinesestandard.net/PDF-EN/GBT18356-2007EN-P07P-H5844H-580360.pdf'),
    ('GB/T 18356 마오타이주 지리적 표시 개정 초안', 'https://file.smejs.cn/file/group1/M00/00/75/rBIAAWfFJTuAWfvfAE0-Ez5ffEk607.pdf'),
    ('王德芳 곤사 공법 술 생산 흐름 규범 초안(2022)', 'https://www.ttbz.org.cn/upload/file/20220923/6379955055052537831440339.pdf'),
    ('QB/T 2187-1995 지마향형 바이주', 'https://www.chemalink.net/standard/download/afcf8b70129b227b.html'),
    ('복욱향형 바이주 특징 등급 평가 단체표준(2024)', 'https://www.ttbz.org.cn/Home/PdfFileStreamGet/c3QsMTEyOTUz'),
    ('T/CBJ 1108-2025 병 저장 연도주(중국주업협회)', 'https://www.ttbz.org.cn/Home/PdfFileStreamGet/c3QsMTQ2MDc5'),
    ('东方财富 2026-08-07, 동향형 국가 표준', 'https://finance.eastmoney.com/a/202608073835494918.html'),
    ('텐센트 뉴스 2026-10-04, 열두 향형 정리', 'https://news.qq.com/rain/a/20261004A048XB00'),
    ('澎湃新闻 2021-02-13, 중국 바이주 평주회', 'https://www.thepaper.cn/newsDetail_forward_11332852'),
    ('신화망 2021-10-18, 1952년 평주회', 'https://www.news.cn/food/20211018/b962ab69fcf44c41922b8dbdfec734ca/c.html'),
    ('신화망 2022-09-01, 명주 70년', 'https://www.xinhuanet.com/food/20220901/003c6bb07dde4f9397ee615bbfbbfa5b/c.html'),
    ('인민정협망(장강상보) 2015-03-17, 마오타이와 파나마 박람회', 'https://www.rmzxw.com.cn/yw/fd/2015/03/17/467231.shtml'),
    ('중국 무형문화유산망, 마오타이주 양조 기예', 'https://www.ihchina.cn/project_details/14365'),
    ('중국 무형문화유산망, 우량예주 전통 양조 기예', 'https://www.ihchina.cn/project_details/14597'),
    ('중국 무형문화유산망, 루저우라오자오주 양조 기예', 'https://www.ihchina.cn/project_details/14366/'),
    ('중국 무형문화유산망, 싱화춘 펀주 양조 기예', 'https://www.ihchina.cn/project_details/14367'),
    ('중국 무형문화유산망, 시펑주 양조 기예', 'https://www.ihchina.cn/project_details/23776'),
    ('중국 무형문화유산망, 랑주 전통 양조 기예', 'https://www.ihchina.cn/project_details/14594'),
    ('중국 무형문화유산망, 구징궁주 양조 기예', 'https://www.ihchina.cn/project_details/23773'),
    ('중국 무형문화유산망, 둥주 양조 기예', 'https://www.ihchina.cn/project_details/23775'),
    ('중국일보망 2021-08-17, 우량예의 다섯 곡물', 'https://cn.chinadaily.com.cn/a/202108/17/WS611b739fa3101e7ce975f101.html'),
    ('인민일보 2024-02-01, 루저우라오자오 1573 구덩이', 'https://paper.people.com.cn/rmrbwap/html/2024-02/01/nw.D110000renmrb_20240201_1-12.htm'),
    ('川观新闻 2023-08-16, 수이징가 양조장 터', 'https://cbgc.scol.com.cn/news/4362641'),
    ('중국신문망(봉황망) 2025-01-20, 구이린 샹산 동굴 저장고', 'https://news.ifeng.com/c/8gJ32JdLzmE'),
    ('澎湃新闻 2024-01-23, 스완 위빙사오', 'https://www.thepaper.cn/newsDetail_forward_26116133'),
    ('중국신문망 2021-06-20, 츠수이강', 'https://www.chinanews.com/gn/2021/06-20/9503121.shtml'),
    ('중국일보망 2021-07-29, 츠수이강 보호', 'https://cn.chinadaily.com.cn/a/202107/29/WS61026805a3101e7ce975c2a2.html'),
    ('每日经济新闻 2010-07-02, 바이주 금삼각', 'https://www.nbd.com.cn/articles/2010-07-02/305952.html'),
    ('澎湃新闻(時代周報) 2022-12-15, 마오타이 핵심 산지', 'https://www.thepaper.cn/newsDetail_forward_21183889'),
    ('界面新闻, 2025년 바이주 생산량', 'https://m.jiemian.com/article/13967611.html'),
    ('川观新闻 2026-03-17, 2025년 생산량', 'https://cbgc.scol.com.cn/news/7390603'),
    ('KPMG·중국주업협회 2025 중국 바이주 시장 중기 보고서', 'https://assets.kpmg.com/content/dam/kpmg/cn/pdf/zh/2025/06/mid-term-research-report-on-the-chinese-baijiu-market-2025.pdf'),
    ('新京报 2025-06-20, 상위 6곳 이익 86%', 'https://m.bjnews.com.cn/detail/1750421126168343.html'),
    ('신화망 2026-04-17, 마오타이 2025년 실적', 'https://www.news.cn/enterprise/20260417/340a7d4e5e114425938635001a79efe4/c.html'),
    ('澎湃新闻 2026-05-04, 바이주 상장사 2025년 실적', 'https://m.thepaper.cn/newsDetail_forward_33093588'),
    ('界面新闻 2026-04-29, 루저우라오자오 2025년 실적', 'https://m.jiemian.com/article/14349571.html'),
    ('新浪财经 2023-11-01, 마오타이 출고가 인상', 'https://finance.sina.cn/2023-11-01/detail-imztanss6797880.d.html'),
    ('澎湃新闻 2026-07-17, 페이톈 마오타이 값', 'https://m.thepaper.cn/newsDetail_forward_33608521'),
    ('中国基金报 2026-08, 8세대 우량예 값', 'https://www.chnfund.com/article/AR58ad541e-e654-d616-ce00-3a22e9c2f0f4'),
    ('신화망 2025-08-28, 저도 바이주', 'https://www.news.cn/food/20250828/610c578b022444a6a4f848ba8fc21b46/c.html'),
    ('한국경제 2026-08-06, 바이주 수입', 'https://www.hankyung.com/article/202608056539i'),
    ('SBS Biz 2023-08-18, 바이주 수입', 'https://biz.sbs.co.kr/amp/article/20000132021'),
    ('界面新闻 2024-04-19, 바이주 수출과 한국', 'https://www.jiemian.com/article/11064478.html'),
    ('식품의약품안전처 수입식품정보, 연태구냥 1930', 'https://impfood.mfds.go.kr/CFCCC01F03?rcno=202600840047'),
    ('아주경제 2019-06-12, 연태고량주(煙臺古釀)', 'https://www.ajunews.com/view/20190612142837909'),
    ('국가법령정보센터, 주세법 영문(제8조 세율)', 'https://www.law.go.kr/LSW/eng/engLsInfoR.do?lsiSeq=267559'),
    ('아시아경제 2026-05-26, 몽지람 신제품', 'https://view.asiae.co.kr/en/article/2026052615571815847'),
    ('상하이시 정부 국제 서비스 포털 2024-03-08, 중국 술 문화', 'https://english.shanghai.gov.cn/en-LearnChinese/20240308/2291216072f4495b8d351bcb822911ab.html'),
    ('China Educational Tours, 바이주 예절', 'https://chinaeducationaltours.com/guide/culture-baijiu-etiquette.htm'),
    ('한국경제 생글생글, 우리말 기사: 배갈 표기, 바이간얼(白干兒)에서 정착, 빼갈은 된소리(날짜 표시 없음)', 'https://sgsg.hankyung.com/article/2006092079161'),
    ('기자협회보 2011-05-09, 엄민용 우리말 칼럼: 고량주를 이르는 말은 배갈', 'https://www.journalist.or.kr/m/m_article.html?no=26046'),
    ('漢典, 老白干儿(방언, 白乾兒, 白酒)', 'https://www.zdic.net/hant/老白干儿'),
    ('에스콰이어 코리아 2023-12-25, 오성윤: 화교의 시작(박찬일 셰프), 공화춘 1912', 'https://www.esquirekorea.co.kr/article/83159'),
    ('시대신문 2013-11-04, 강동완: 고량주와 빼갈, 중국음식점', 'https://www.sidae.com/article/2013110323488094938'),
    ('GQ 코리아 2024-02-05, 송지현: 중국집에서 꼭 마셔야 할 고량주 5', 'https://www.gqkorea.co.kr/?p=275251'),
    ('Wikipedia, Baijiu (Kaoliang은 대만의 이름)', 'https://en.wikipedia.org/wiki/Baijiu'),
    ('중신망(中新网) 2001-05-14, 衡水“老白干”美名扬: 老·白·干의 풀이', 'https://www.chinanews.com/zhuanzhu/2001-05-14/527.html'),
    ('상하이증권보(上海证券报) 2023-05-26, 看老白干酒如何讲好“老”酒的新故事: 老·白·干의 풀이', 'https://paper.cnstock.com/html/2023-05/26/content_1772041.htm'),
    ('쉐추(雪球) 개인 글 2024-04-19, 老白干酒: 干을 물을 넣지 않는 양조로 보는 풀이', 'https://www.xueqiu.com/6533758312/286842975'),
    ('漢典, 白干(무색의 독한 술, 고량주 등)', 'https://www.zdic.net/hans/白干'),
    ('Wikipedia, Erhua (얼화)', 'https://en.wikipedia.org/wiki/Erhua'),
    ('Natural Earth (지도 경계, 퍼블릭 도메인)', 'https://www.naturalearthdata.com/'),
]

TOC = [('name', '이름', PC), ('map', '한눈에', PC), ('grain', '곡물', GRAIN), ('qu', '곡', QU), ('pit', '고체 발효', PIT), ('method', '찌는 방식', ac('jiang')),
       ('zeng', '시루 증류', ZENG), ('store', '저장·블렌딩', JAR), ('aroma', '열두 향형', ac('nong')), ('place', '산지', ac('qing')),
       ('rules', '규칙·시장', BOT), ('drink', '마시는 법·한국', ac('chi')), ('next', '이어서', INK2), ('sources', '출처', INK3)]


def build(home='../index.html', sul_href='../sul/index.html', beer_href='https://skda0228.github.io/beer/', wine_href='../wine/index.html',
          whisky_href='../whisky/index.html', nihonshu_href='../nihonshu/index.html'):
    search = ('욧빠라테(SK YOPPALATTE LAB)의 여섯 번째 주제 바이주(白酒). 바이주·백주·배갈·빼갈·고량주라는 이름과 빼갈의 유래(바이간얼 白干兒, 화교와 중국집), 곡물, 곡(대곡·소곡·부곡), 고체 발효(진흙 구덩이·돌벽 구덩이·땅 항아리), '
              '시루 증류, 도기 저장과 블렌딩, 열두 향형(장향·농향·청향·미향 등)과 국가 표준, 평주회와 명주, 중국 산지 지도와 츠수이강, '
              '2022년 새 국가 표준, 생산량과 매출, 마오타이 값, 마시는 예절, 한국 수입과 연태고량주, 주세.')
    facts = [('12', '향형', '모두 국가 표준 보유(2026)'), ('7', '번', '장향의 한 해 술 받기'), ('4→60', '%', '술덧에서 원주로'), ('72', '%', '한국 증류주 세율')]
    facts_h = ''.join(f'<div><dt>{a}<small>{b}</small></dt><dd>{c}</dd></div>' for a, b, c in facts)
    toc_h = ''.join(f'<a href="#{i}"><i style="--c:{c}"></i>{t}</a>' for i, t, c in TOC)
    src = ''.join(f'<li>{t} — <a href="{u}">{u.split("/")[2]}</a></li>' for t, u in SOURCES)
    src_sec = (f'<section class="sec" id="sources"><div class="sec-h"><span class="no">출처</span><h2>수치와 사실의 근거</h2></div>'
               f'<p class="sec-lead">모두 직접 열어 본 자료. “초안”은 국가 표준의 의견수렴안으로, 확정판과 숫자가 다를 수 있음. 자료끼리 엇갈리는 값은 범위로 적거나 싣지 않음.</p>'
               f'<ol class="src">{src}</ol></section>')
    body = body_html(home, sul_href, whisky_href, nihonshu_href)
    nav_wk = f'<a href="{whisky_href}">위스키의 풍미</a>' if whisky_href else ''
    nav_nh = f'<a href="{nihonshu_href}">니혼슈·본격소주</a>' if nihonshu_href else ''
    return f'''<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="utf-8">
<title>바이주?백주?빼갈? — 욧빠라테</title>
<meta name="claude:search" content="{search}">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="description" content="{search}">
{FONTS}
<style>{BASE_CSS}{CSS}</style>
</head>
<body style="--pc:{PC};--ps:{PS};--pl:{PL};--mark:{MARK};--acc:{PC}">
<!-- 이 파일은 src/build.py가 생성. 내용은 src/baijiu.py에서 수정. -->
<div class="sitebar"><div class="sitebar-in">
<a class="sb-home" href="{home}" title="욧빠라테 첫 화면으로"><i></i>SK YOPPALATTE LAB</a>
<div class="sb-right"><nav class="sb-nav" aria-label="바로가기"><a href="{sul_href}">술이란 무엇인가</a><a href="{beer_href}">맥주저장창고</a><a href="{wine_href}">와인의 세계</a>{nav_wk}{nav_nh}<a href="index.html" aria-current="page">바이주?백주?빼갈?</a></nav>
<a class="sb-cmp" href="{home}"><span aria-hidden="true">←</span> <span class="yo" style="color:#C2452D">욧</span>빠라테</a></div>
</div></div>
<div class="wrap">
<header class="phero">
<div><p class="ph-kicker"><a href="{home}"><span class="yo" style="color:#C2452D">욧</span>빠라테</a> · 주제 06</p><h1><em>바이주</em>?백주?빼갈?</h1>
<p class="sub">중국의 곡물 증류주 바이주(白酒). 곡으로 띄운 곡물을 <b>젖은 덩어리 그대로</b> 땅속에서 발효하고 시루에서 증류해 도기 항아리에서 익히는 술. 그 향이 열두 갈래로 나뉘는 까닭을 단계와 지도, 표준으로 정리.</p></div>
<dl class="ph-facts">{facts_h}</dl>
</header>
<nav class="toc" aria-label="이 페이지 차례">{toc_h}</nav>
{body}{src_sec}
<footer class="sitefoot"><span><b>SK YOPPALATTE LAB</b> 제작 · {STAMP} 작성</span>
<span>그림과 지도는 직접 그린 그래픽(지도 경계는 Natural Earth). 어느 회사의 로고도 사용하지 않음.</span></footer>
</div>
</body>
</html>'''


if __name__ == '__main__':
    import sys
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, '..', 'baijiu', 'index.html')
    html = build()
    with open(out, 'w', encoding='utf-8') as f:
        f.write(html)
    print(out, f'{len(html.encode()) / 1024:.0f} KB')
