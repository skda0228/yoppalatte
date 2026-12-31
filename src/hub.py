"""와인의 세계 — 중심 페이지(index.html)."""
import math
from lib import *
import making
import parts

OIV = 'OIV 「2025년 세계 와인 산업 현황」(2026.5 발표, 2025년은 잠정치)'

# 나라 색 (사이트의 여덟 갈래)
KC = {k: CINFO[k]['c'] for k in CINFO}
OC = KC['others']
OZ = KC['oceania']
GREY = '#A9A59A'


# ── 세계 지도 ─────────────────────────────────────────────
def world_map():
    fills = {'FRA': KC['france'], 'ITA': KC['italy'], 'ESP': KC['spain'], 'USA': KC['usa'], 'CHL': KC['chile'],
             'ARG': KC['argentina'], 'DEU': OC, 'PRT': OC, 'AUS': OZ, 'NZL': OZ, 'ZAF': OC, 'JPN': OC, 'CHN': OC}
    m = GEO['world']
    w, h = m['proj']['w'], m['proj']['h']
    R = lambda v: 2.55 * math.sqrt(v)
    land = [f'<path d="{m["ctx"]}" fill="#E9E6DC"/>']
    for k, a in m['admin'].items():
        land.append(f'<path d="{a["d"]}" fill="{fills.get(k, "#E9E6DC")}" fill-opacity="{.9 if k in fills else 1}" '
                    f'stroke="#fff" stroke-width=".5"/>')
    o = [f'<svg class="gmap w" viewBox="0 0 {w} {h}" role="img" aria-label="세계 와인 생산 지도. 포도밭은 대부분 남북위 30도에서 50도 사이에 분포." '
         f'xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink">',
         f'<rect width="{w}" height="{h}" fill="#EDF3F5"/>']
    # 위도대
    for a, b, name in ((50, 30, '북위 30~50°'), (-30, -50, '남위 30~50°')):
        ya, yb = pt('world', 0, a)[1], pt('world', 0, b)[1]
        o.append(f'<rect x="0" y="{ya:.1f}" width="{w}" height="{yb - ya:.1f}" fill="{RED}" fill-opacity=".07"/>')
        for y in (ya, yb):
            o.append(f'<line x1="0" x2="{w}" y1="{y:.1f}" y2="{y:.1f}" stroke="{RED}" stroke-opacity=".45" stroke-width=".8" stroke-dasharray="4 4"/>')
        o.append(T(w - 10, ya + 13, name, 11, 700, RED, 'end', True, MONO))
    o.append(f'<g id="wland">{"".join(land)}</g>')
    ye = pt('world', 0, 0)[1]
    o.append(f'<line x1="0" x2="{w}" y1="{ye:.1f}" y2="{ye:.1f}" stroke="{INK3}" stroke-opacity=".5" stroke-width=".6"/>')
    o.append(T(10, ye - 5, '적도', 10, 500, INK3, 'start', True, MONO))

    def bub(lon, lat, v, name, col, lx=0, ly=0, anchor='middle', scale=1.0, ox=0, oy=0):
        x, y = pt('world', lon, lat)
        x, y = x * scale + ox, y * scale + oy
        r = R(v)
        txt = f'{name} {num(v * 100)}만'
        s = (f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{col}" fill-opacity=".3" stroke="{col}" stroke-width="1.4"/>'
             f'<circle cx="{x:.1f}" cy="{y:.1f}" r="1.6" fill="{col}"/>')
        return s + T(x + lx, y + ly, txt, 11.5, 700, INK, anchor)

    # 유럽 밖
    o.append(bub(-99, 39.5, 20.0, '미국', KC['usa'], 0, 27))
    o.append(bub(-72.5, -33, 8.4, '칠레', KC['chile'], -3, -13, 'start'))
    o.append(bub(-64.5, -36.5, 10.8, '아르헨티나', KC['argentina'], 13, 6, 'start'))
    o.append(bub(21.5, -32, 10.2, '남아공', OC, 13, 5, 'start'))
    o.append(bub(135, -26, 11.3, '호주', OZ, 0, 25))
    o.append(bub(173, -41.5, 3.7, '뉴질랜드', OZ, 0, 19))
    o.append(bub(104, 35.5, 2.2, '중국', OC, 0, -9))
    xj, yj = pt('world', 138.5, 36.5)
    o.append(f'<circle cx="{xj:.1f}" cy="{yj:.1f}" r="1.8" fill="{OC}"/>' + T(xj + 7, yj - 4, '일본', 11.5, 700, INK))
    # 유럽 확대
    ex0, ey0 = pt('world', -17.5, 56)
    ex1, ey1 = pt('world', 21, 35)
    ew, eh = ex1 - ex0, ey1 - ey0
    S = 2.7
    ix, iy = 22, h - eh * S - 20
    o.append(f'<rect x="{ex0:.1f}" y="{ey0:.1f}" width="{ew:.1f}" height="{eh:.1f}" fill="none" stroke="{INK}" stroke-width="1"/>')
    o.append(f'<path d="M{ex0:.1f},{ey1:.1f} L{ix + ew * S:.1f},{iy:.1f}" stroke="{INK}" stroke-width=".7" stroke-dasharray="2 3" fill="none"/>')
    cid = uid('c')
    o.append(f'<defs><clipPath id="{cid}"><rect x="{ix}" y="{iy:.1f}" width="{ew * S:.1f}" height="{eh * S:.1f}" rx="8"/></clipPath></defs>')
    tx, ty = ix - ex0 * S, iy - ey0 * S
    o.append(f'<g clip-path="url(#{cid})"><rect x="{ix}" y="{iy:.1f}" width="{ew * S:.1f}" height="{eh * S:.1f}" fill="#EDF3F5"/>'
             f'<use href="#wland" xlink:href="#wland" transform="translate({tx:.1f},{ty:.1f}) scale({S})"/>')
    for lon, lat, v, name, col, lx, ly, an in (
            (2.3, 46.8, 36.1, '프랑스', KC['france'], 0, -4, 'middle'), (12.3, 43.2, 44.4, '이탈리아', KC['italy'], 2, 30, 'middle'),
            (-3.6, 40.0, 28.7, '스페인', KC['spain'], 4, 5, 'middle'), (10.2, 51.0, 7.6, '독일', OC, 0, -11, 'middle'),
            (-8.3, 39.6, 6.0, '포르투갈', OC, -6, 25, 'middle')):
        o.append(bub(lon, lat, v, name, col, lx, ly, an, S, tx, ty))
    o.append('</g>')
    o.append(f'<rect x="{ix}" y="{iy:.1f}" width="{ew * S:.1f}" height="{eh * S:.1f}" rx="8" fill="none" stroke="{INK}" stroke-width="1.2"/>')
    o.append(T(ix + 10, iy + 17, '유럽 확대', 11, 700, INK, 'start', True, MONO))
    # 범례(원 크기)
    gx, gy = 52, ye - 14
    for v in (40, 10):
        o.append(f'<circle cx="{gx}" cy="{gy - R(v):.1f}" r="{R(v):.1f}" fill="none" stroke="{INK2}" stroke-width="1"/>')
        o.append(T(gx + R(40) + 6, gy - 2 * R(v) + 9, f'{v * 100:,}만 hl', 10.5, 500, INK2, 'start', True, MONO))
    o.append('</svg>')
    return ''.join(o)


# ── 만드는 나라, 마시는 나라 ──────────────────────────────
def dumbbell():
    rows = [('이탈리아', 44.4, 20.2), ('프랑스', 36.1, 22.0), ('스페인', 28.7, 9.4), ('호주', 11.3, 5.3), ('아르헨티나', 10.8, 7.5),
            ('남아공', 10.2, 4.0), ('포르투갈', 6.0, 5.6), ('중국', 2.2, 4.8), ('독일', 7.6, 17.8), ('미국', 20.0, 31.9)]
    w, lw, rh = 640, 92, 30
    pw = w - lw - 118
    X = lambda v: lw + v / 46 * pw
    h = 40 + rh * len(rows) + 6
    o = [f'<svg viewBox="0 0 {w} {h}" role="img" aria-label="나라별 2025년 와인 생산량과 소비량 비교">']
    for t in range(0, 50, 10):
        o.append(f'<line x1="{X(t):.1f}" x2="{X(t):.1f}" y1="30" y2="{h - 4}" stroke="{RULE}"/>')
        o.append(T(X(t), 22, f'{t * 100:,}만' if t else '0', 10.5, 500, INK3, 'middle', False, MONO))
    for i, (n, p, c) in enumerate(rows):
        y = 40 + i * rh + rh / 2
        col = RED if p > c else '#2B6CA3'
        o.append(T(lw - 14, y + 4, n, 12.5, 700, INK, 'end', False))
        o.append(f'<line x1="{X(p):.1f}" x2="{X(c):.1f}" y1="{y}" y2="{y}" stroke="{col}" stroke-width="5" stroke-opacity=".28" stroke-linecap="round"/>')
        o.append(f'<circle cx="{X(p):.1f}" cy="{y}" r="6.5" fill="{col}"/>')
        o.append(f'<circle cx="{X(c):.1f}" cy="{y}" r="5.5" fill="#fff" stroke="{col}" stroke-width="2.4"/>')
        hi = max(p, c)
        o.append(T(X(hi) + 12, y + 4, ('남음 ' if p > c else '부족 ') + f'{abs(p - c) * 100:,.0f}만', 10.5, 700, col, 'start', False))
    o.append('</svg>')
    leg = (f'<div class="share-l" style="margin-bottom:8px"><span><b style="background:{INK2};border-radius:50%"></b>생산량</span>'
           f'<span><b style="background:#fff;border:2px solid {INK2};border-radius:50%"></b>소비량</span>'
           f'<span><b style="background:{RED}"></b>생산이 더 많은 나라</span><span><b style="background:#2B6CA3"></b>소비가 더 많은 나라</span></div>')
    return leg + ''.join(o)


def trend():
    yrs = [2020, 2021, 2022, 2023, 2024, 2025]
    S = [('이탈리아', KC['italy'], [49.1, 50.2, 49.8, 38.3, 44.1, 44.4]), ('프랑스', KC['france'], [46.7, 37.6, 46.0, 47.2, 36.1, 36.1]),
         ('스페인', KC['spain'], [40.9, 35.5, 36.0, 28.4, 31.1, 28.7]), ('미국', KC['usa'], [23.9, 25.3, 23.5, 25.5, 21.1, 20.0])]
    w, h, l, r, t, b = 640, 330, 44, 96, 16, 30
    X = lambda i: l + i / 5 * (w - l - r)
    Y = lambda v: t + (55 - v) / 45 * (h - t - b)
    o = [f'<svg viewBox="0 0 {w} {h}" role="img" aria-label="4대 생산국의 2020~2025년 와인 생산량 추이">']
    for v in range(10, 56, 10):
        o.append(f'<line x1="{l}" x2="{w - r}" y1="{Y(v):.1f}" y2="{Y(v):.1f}" stroke="{RULE}"/>')
        o.append(T(l - 8, Y(v) + 4, f'{v * 100:,}', 10.5, 500, INK3, 'end', False, MONO))
    for i, y in enumerate(yrs):
        o.append(T(X(i), h - 9, str(y), 10.5, 500, INK3, 'middle', False, MONO))
    for name, col, vs in S:
        pts = ' '.join(f'{X(i):.1f},{Y(v):.1f}' for i, v in enumerate(vs))
        o.append(f'<polyline points="{pts}" fill="none" stroke="{col}" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round"/>')
        o += [f'<circle cx="{X(i):.1f}" cy="{Y(v):.1f}" r="3.4" fill="#fff" stroke="{col}" stroke-width="2"/>' for i, v in enumerate(vs)]
        o.append(T(X(5) + 10, Y(vs[-1]) + 4, f'{name} {vs[-1] * 100:,.0f}만', 12, 700, col, 'start', False))
    o.append(T(l + 4, t + 8, '만 hl', 10.5, 500, INK3, 'start', False, MONO))
    o.append('</svg>')
    return ''.join(o)


# ── 소비량 ────────────────────────────────────────────────
CN_C, UK_C = '#7B1E3A', '#6F757B'
KOR_C = '#2B6CA3'  # 표에서 한국을 가리키는 색


def cworld():
    """세계 소비량 2020~2025 (OIV, 백만 hl). 막대는 0에서 시작."""
    vs = [232, 234, 228, 220, 214, 208]
    w, h, l, r, t, b = 640, 236, 16, 16, 40, 30
    step, bw = (w - l - r) / 6, 72
    X = lambda i: l + (i + .5) * step
    Y = lambda v: t + (240 - v) / 240 * (h - t - b)
    o = [f'<svg viewBox="0 0 {w} {h}" role="img" aria-label="세계 와인 소비량 2020~2025년. 2억 3,200만 hl에서 2억 800만 hl로 감소.">']
    # 2020년 높이를 끝까지 이은 점선(막대 뒤)과 줄어든 양
    o.append(f'<line x1="{X(0):.1f}" x2="{X(5) + bw / 2:.1f}" y1="{Y(232):.1f}" y2="{Y(232):.1f}" stroke="{INK3}" stroke-dasharray="3 4"/>')
    for i, v in enumerate(vs):
        last = i == 5
        o.append(f'<rect x="{X(i) - bw / 2:.1f}" y="{Y(v):.1f}" width="{bw}" height="{Y(0) - Y(v):.1f}" rx="3" fill="{tint(RED, .45) if last else "#EBDDE1"}" stroke="{RED if last else "#DCC3CA"}" stroke-width="1.2"/>')
        o.append(T(X(i), Y(v) + 19, f'2억 {v * 100 - 20000:,}만', 11.5, 700, INK, 'middle', False))
        o.append(T(X(i), h - 9, str(2020 + i), 10.5, 500, INK3, 'middle', False, MONO))
    o.append(f'<line x1="{l}" x2="{w - r}" y1="{Y(0):.1f}" y2="{Y(0):.1f}" stroke="{INK3}"/>')
    o.append(T(X(5) + bw / 2, 20, '2020년보다 2,400만 hl 감소', 11.5, 700, RED, 'end', False))
    o.append('</svg>')
    return ''.join(o)


def ctrend():
    """주요 소비국의 소비량 2020~2025 (OIV, 백만 hl)."""
    S = [('미국', KC['usa'], [34.1, 34.2, 35.5, 35.4, 33.3, 31.9], 0), ('프랑스', KC['france'], [23.2, 24.6, 24.4, 23.5, 22.7, 22.0], -2),
         ('이탈리아', KC['italy'], [24.2, 24.2, 22.4, 21.8, 22.3, 20.2], 2), ('독일', OC, [19.8, 19.9, 19.4, 18.4, 18.6, 17.8], 3),
         ('영국', UK_C, [13.7, 13.9, 13.1, 12.8, 12.6, 12.3], 0), ('중국', CN_C, [12.4, 10.5, 9.1, 6.8, 5.5, 4.8], 0)]
    w, h, l, r, t, b = 640, 330, 44, 104, 16, 30
    X = lambda i: l + i / 5 * (w - l - r)
    Y = lambda v: t + (40 - v) / 40 * (h - t - b)
    o = [f'<svg viewBox="0 0 {w} {h}" role="img" aria-label="미국·프랑스·이탈리아·독일·영국·중국의 2020~2025년 와인 소비량 추이. 중국이 가장 크게 감소.">']
    for v in range(0, 41, 10):
        o.append(f'<line x1="{l}" x2="{w - r}" y1="{Y(v):.1f}" y2="{Y(v):.1f}" stroke="{RULE}"/>')
        o.append(T(l - 8, Y(v) + 4, f'{v * 100:,}', 10.5, 500, INK3, 'end', False, MONO))
    for i in range(6):
        o.append(T(X(i), h - 9, str(2020 + i), 10.5, 500, INK3, 'middle', False, MONO))
    for name, col, vs, dy in S:
        pts = ' '.join(f'{X(i):.1f},{Y(v):.1f}' for i, v in enumerate(vs))
        o.append(f'<polyline points="{pts}" fill="none" stroke="{col}" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round"/>')
        o += [f'<circle cx="{X(i):.1f}" cy="{Y(v):.1f}" r="3.4" fill="#fff" stroke="{col}" stroke-width="2"/>' for i, v in enumerate(vs)]
        o.append(T(X(5) + 10, Y(vs[-1]) + 4 + dy, f'{name} {vs[-1] * 100:,.0f}만', 12, 700, col, 'start', False))
    o.append(T(l + 4, t + 8, '만 hl', 10.5, 500, INK3, 'start', False, MONO))
    o.append('</svg>')
    return ''.join(o)


# ── 품종 ──────────────────────────────────────────────────
def grape_map():
    reds = [('피노 누아', 2.0, 4.05), ('가메', 1.45, 3.75), ('산지오베제', 3.25, 4.35), ('네비올로', 4.2, 4.75), ('템프라니요', 3.3, 3.05),
            ('메를로', 3.75, 2.6), ('그르나슈', 3.85, 2.05), ('카베르네 소비뇽', 4.65, 3.6), ('시라(쉬라즈)', 4.6, 3.1), ('말벡', 4.45, 2.6),
            ('진판델', 4.15, 2.2), ('카르메네르', 3.6, 2.85)]
    whites = [('리슬링', 1.45, 4.8), ('소비뇽 블랑', 1.95, 4.5), ('슈냉 블랑', 2.75, 4.5), ('알바리뇨', 2.3, 4.15), ('피노 그리(조)', 2.1, 3.05),
              ('샤르도네', 3.3, 3.45), ('비오니에', 3.7, 1.85), ('게뷔르츠트라미너', 3.3, 1.5)]
    w, h, l, r, t, b = 1000, 500, 70, 30, 26, 54
    X = lambda v: l + (v - 1) / 4 * (w - l - r)
    Y = lambda v: t + (5.1 - v) / 4 * (h - t - b)
    o = [f'<svg class="scroll" viewBox="0 0 {w} {h}" role="img" aria-label="주요 품종의 바디와 산도 경향">',
         f'<rect x="{l}" y="{t}" width="{w - l - r}" height="{h - t - b}" fill="#FCFBF7" stroke="{RULE}"/>']
    for v in (2, 3, 4):
        o.append(f'<line x1="{X(v):.1f}" x2="{X(v):.1f}" y1="{t}" y2="{h - b}" stroke="{RULE}" stroke-dasharray="3 4"/>')
        o.append(f'<line x1="{l}" x2="{w - r}" y1="{Y(v):.1f}" y2="{Y(v):.1f}" stroke="{RULE}" stroke-dasharray="3 4"/>')
    o.append(T(l, h - b + 22, '← 가벼움', 12, 700, INK2, 'start', False))
    o.append(T(w - r, h - b + 22, '묵직함 →', 12, 700, INK2, 'end', False))
    o.append(T((l + w - r) / 2, h - b + 22, '바디(입안에서 느끼는 무게)', 12, 500, INK3, 'middle', False))
    o.append(T(l - 14, t + 12, '산도 높음', 12, 700, INK2, 'end', False, SANS, f'transform="rotate(-90 {l - 14} {t + 12})"'))
    o.append(T(l - 14, h - b, '산도 낮음', 12, 700, INK2, 'start', False, SANS, f'transform="rotate(-90 {l - 14} {h - b})"'))
    for col, pts in ((RED, reds), (WHITE, whites)):
        for n, bx, ay in pts:
            x, y = X(bx), Y(ay)
            o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="7" fill="{col}" stroke="#fff" stroke-width="2"/>')
            flip = x + 11 + 12.5 * len(n) > w - r - 4
            o.append(T(x - 11 if flip else x + 11, y + 4.5, n, 13, 700, col if col == RED else '#7A5F10', 'end' if flip else 'start'))
    o.append('</svg>')
    return ''.join(o)


GRAPES = [  # 이름, 원어, 색, 바디·산도·타닌(또는 향), 향, 산지[(글자, 링크)]
    ('카베르네 소비뇽', 'Cabernet Sauvignon', RED, (5, 3, 5), '껍질이 두꺼워 떫고 진함. 늦게 익어 따뜻한 땅을 좋아함. 블랙커런트, 삼나무, 피망 향', [('보르도 좌안', 'france.html#bordeaux'), ('나파', 'usa.html'), ('마이포', 'chile.html')]),
    ('메를로', 'Merlot', RED, (4, 2, 3), '일찍 익고 신맛이 낮아 부드러움. 카베르네의 떫은맛을 달래는 짝. 자두, 블랙체리, 초콜릿 향', [('보르도 우안', 'france.html#bordeaux'), ('워싱턴', 'usa.html'), ('콜차과', 'chile.html')]),
    ('피노 누아', 'Pinot Noir', RED, (2, 4, 2), '색이 옅고 떫은맛이 적은 대신 향이 섬세함. 자라는 곳을 가림. 체리, 산딸기, 숙성하면 버섯 향', [('부르고뉴', 'france.html#bourgogne'), ('오리건', 'usa.html'), ('센트럴 오타고', 'oceania.html#nz')]),
    ('시라 · 쉬라즈', 'Syrah / Shiraz', RED, (5, 3, 4), '껍질이 두꺼워 색이 짙고 묵직함. 덜 더운 론에서는 후추, 더운 호주에서는 잘 익은 블랙베리 향', [('론 북부', 'france.html'), ('바로사', 'oceania.html#australia')]),
    ('템프라니요', 'Tempranillo', RED, (3, 3, 3), '바디도 신맛도 치우치지 않아 오크 향을 입히기 좋음. 딸기, 가죽, 오크의 바닐라 향', [('리오하', 'spain.html'), ('리베라 델 두에로', 'spain.html')]),
    ('산지오베제', 'Sangiovese', RED, (3, 5, 4), '신맛이 높고 타닌도 단단해 오래 묵힐 수 있음. 신 체리, 말린 허브, 토마토 잎 향', [('키안티 클라시코', 'italy.html'), ('브루넬로', 'italy.html')]),
    ('네비올로', 'Nebbiolo', RED, (4, 5, 5), '색은 옅은데 떫은맛과 신맛은 가장 강한 축. 그래서 오래 재워야 풀림. 장미, 타르, 말린 체리 향', [('바롤로', 'italy.html'), ('바르바레스코', 'italy.html')]),
    ('말벡', 'Malbec', RED, (4, 3, 4), '색이 짙고 묵직함. 서늘한 고지대에서 향이 맑아짐. 자두, 블랙베리, 제비꽃 향', [('멘도사', 'argentina.html'), ('카오르', 'france.html')]),
    ('샤르도네', 'Chardonnay', WHITE, (4, 3, 0), '제 향이 순해 땅과 만드는 법을 그대로 비춤. 서늘하면 사과와 레몬, 오크를 쓰면 버터와 바닐라 향', [('부르고뉴', 'france.html#bourgogne'), ('샹파뉴', 'france.html#champagne'), ('소노마', 'usa.html')]),
    ('소비뇽 블랑', 'Sauvignon Blanc', WHITE, (2, 5, 0), '신맛이 높고 향이 또렷해 산뜻함. 풀, 구스베리, 패션프루트 향', [('상세르', 'france.html'), ('말버러', 'oceania.html#nz'), ('카사블랑카', 'chile.html')]),
    ('리슬링', 'Riesling', WHITE, (1, 5, 0), '신맛이 아주 높아 단맛을 남겨도 무겁지 않고, 오래 묵힐 수 있음. 라임, 복숭아, 숙성하면 휘발유 향', [('모젤', 'others.html#germany'), ('알자스', 'france.html'), ('클레어 밸리', 'oceania.html#australia')]),
    ('슈냉 블랑', 'Chenin Blanc', WHITE, (3, 5, 0), '신맛이 높아 드라이, 스위트, 스파클링을 모두 만드는 품종. 사과, 모과, 꿀 향', [('부브레', 'france.html'), ('남아공', 'others.html#southafrica')]),
]


def grape_cards():
    o = ['<div class="vgrid">']
    for ko, en, col, (bd, ac, tn), aroma, places in GRAPES:
        chips = ''.join(f'<a href="{u}">{t}</a>' for t, u in places)
        o.append(f'<article class="vcard" style="--fc:{col};--fs:{SOFT[col]}"><p class="fc-no">{"RED" if col == RED else "WHITE"}</p>'
                 f'<h3>{ko}</h3><p class="en">{en}</p>'
                 + meter('바디', bd, col) + meter('산도', ac, col) + (meter('타닌', tn, col) if tn else '')
                 + f'<p class="ar">{aroma}</p><div class="fc-chips">{chips}</div></article>')
    o.append('</div>')
    return ''.join(o)


# ── 병 ────────────────────────────────────────────────────
BOTTLE = {
    'bordeaux': 'M24,6 h12 v40 c0,10 12,12 12,26 v118 q0,6 -6,6 h-24 q-6,0 -6,-6 v-118 c0,-14 12,-16 12,-26 z',
    'bourgogne': 'M25,6 h10 v32 c0,28 14,38 14,64 v88 q0,6 -6,6 h-26 q-6,0 -6,-6 v-88 c0,-26 14,-36 14,-64 z',
    'flute': 'M26,-14 h8 v44 c0,44 9,60 9,92 v68 q0,6 -5,6 h-16 q-5,0 -5,-6 v-68 c0,-32 9,-48 9,-92 z',
    'champagne': 'M24,6 h12 v9 h-1.5 v24 c0,28 16.5,38 16.5,66 v85 q0,6 -6,6 h-30 q-6,0 -6,-6 v-85 c0,-28 16.5,-38 16.5,-66 v-24 h-1.5 z',
}


def bottle_shapes():
    items = [('bordeaux', '보르도형', '각진 어깨', '카베르네 소비뇽, 메를로', '#2E4A36'), ('bourgogne', '부르고뉴형', '완만한 어깨', '피노 누아, 샤르도네', '#4A5A2A'),
             ('flute', '플루트형', '가늘고 긴 몸통', '알자스·모젤의 리슬링', '#5B6B2E'), ('champagne', '샴페인형', '두껍고 무거운 병', '약 6기압을 견딤', '#33402A')]
    o = ['<div class="bshape">']
    for k, name, a, b, col in items:
        o.append(f'<div><svg viewBox="0 -18 60 220" aria-hidden="true"><path d="{BOTTLE[k]}" fill="{col}"/>'
                 f'<rect x="14" y="112" width="32" height="46" rx="2" fill="#F4F0E4"/></svg>'
                 f'<b>{name}</b><span>{a}</span><small>{b}</small></div>')
    o.append('</div>')
    return ''.join(o)


def bottle_sizes():
    S = [(0.375, '드미', '반 병'), (0.75, '표준', '1병'), (1.5, '매그넘', '2병'), (3, '더블 매그넘', '4병'), (6, '임페리얼', '8병'),
         (9, '살마나자르', '12병'), (12, '발타자르', '16병'), (15, '네부카드네자르', '20병')]
    w, base = 1000, 250
    o = [f'<svg class="scroll" viewBox="0 0 {w} 310" role="img" aria-label="와인 병 크기 비교">',
         f'<line x1="20" x2="{w - 20}" y1="{base}" y2="{base}" stroke="{INK}" stroke-width="1.5"/>']
    x = 50
    for v, name, eq in S:
        k = (v / 0.75) ** (1 / 3) * 0.44
        bw, bh = 60 * k, 202 * k
        o.append(f'<g transform="translate({x:.1f},{base - bh:.1f}) scale({k:.3f})"><path d="{BOTTLE["bordeaux"]}" fill="#2E4A36"/>'
                 f'<rect x="14" y="112" width="32" height="46" rx="2" fill="#F4F0E4"/></g>')
        cx = x + bw / 2
        o.append(T(cx, base + 20, f'{v:g} L', 12.5, 700, INK, 'middle', False, MONO))
        o.append(T(cx, base + 37, name, 12, 700, INK, 'middle', False))
        o.append(T(cx, base + 52, eq, 11, 500, INK3, 'middle', False))
        x += bw + 75
    o.append('</svg>')
    return ''.join(o)


def heat(v):
    if not isinstance(v, (int, float)):
        return f'<td class="h">{v}</td>'
    c = {75: ('#F8EEF0', INK), 85: ('#F0D8DE', INK), 90: ('#E7C1CB', INK), 95: ('#DCA7B5', INK), 100: ('#CF8C9E', INK)}[v]
    return f'<td class="h" style="background:{c[0]};color:{c[1]}">{v}%</td>'


def build():
    b = []
    # 색 띠
    strip = [('flute', '#F0E2A2', SPARK, '스파클링', '샴페인, 카바'), ('white', '#F2EBB6', WHITE, '가벼운 화이트', '소비뇽 블랑, 리슬링'),
             ('white', '#E4C55C', WHITE, '묵직한 화이트', '오크 숙성 샤르도네'), ('rose', '#F2A4AE', ROSE, '로제', '프로방스'),
             ('red', '#B83A52', RED, '가벼운 레드', '피노 누아, 가메'), ('red', '#8C2340', RED, '중간 레드', '메를로, 산지오베제'),
             ('red', '#56122A', RED, '묵직한 레드', '카베르네 소비뇽, 시라'), ('sweet', '#E2A31C', SWEET, '스위트', '소테른, 토카이'),
             ('small', '#D9A54A', FORT, '주정강화 드라이', '피노 셰리'), ('small', '#6A1630', FORT, '주정강화 스위트', '포트')]
    b.append('<div class="cstrip"><p class="cs-cap"><span>색으로 보는 열 가지 스타일</span><span>가벼움 → 진함 → 달콤함</span></p><div class="cs-row">'
             + ''.join(f'<a class="cs-item" href="#types" style="--fc:{fc}">{glass(k, c, title=n)}<span>{n}</span><small>{ex}</small></a>'
                       for k, c, fc, n, ex in strip)
             + '</div><div class="cs-grad" style="background:linear-gradient(90deg,#F0E2A2,#E4C55C 22%,#F2A4AE 36%,#B83A52 48%,#56122A 68%,#E2A31C 80%,#6A1630)"></div></div>')

    # 01 종류
    b.append(sec('01', 'types', '와인의 큰 갈래',
                 '색은 껍질에서 나옴. 껍질과 함께 발효하면 레드, 껍질을 걸러 낸 즙만 발효하면 화이트, 잠깐만 담그면 로제. '
                 '여기에 기포를 가두면 스파클링, 포도 증류주를 더하면 주정강화, 포도의 당을 남기면 스위트 와인. '
                 '만드는 순서는 바로 아래 <a href="#making">02 만드는 법</a>에 그림으로 설명.'))
    b.append(cards([
        dict(no='RED', name='레드', color=RED, soft=SOFT[RED], icon=glass('red', '#8C2340'), line='껍질째 발효',
             desc='색과 <b>타닌</b>(떫은맛)은 껍질과 씨에서 나옴. 그래서 껍질을 오래 담글수록 짙고 떫음. 떫은 와인은 오크통에서 재워 부드럽게 하는 일이 많음.',
             chips=[('카베르네 소비뇽', ''), ('피노 누아', ''), ('시라', '')]),
        dict(no='WHITE', name='화이트', color=WHITE, soft=SOFT[WHITE], icon=glass('white', '#EBD98A'), line='껍질을 걸러 낸 즙만 발효',
             desc='포도를 눌러 즙만 받고 껍질은 그때 제거. 색은 껍질에 있으니 적포도로도 화이트를 만들 수 있음. 샴페인에 들어가는 피노 누아가 그 예. 떫은맛이 없는 대신 <b>산도</b>(신맛)가 맛의 뼈대.',
             chips=[('샤르도네', ''), ('소비뇽 블랑', ''), ('리슬링', '')]),
        dict(no='ROSÉ', name='로제', color=ROSE, soft=SOFT[ROSE], icon=glass('rose', '#F2A4AE'), line='껍질을 잠깐만 담금',
             desc='적포도 껍질을 몇 시간에서 하루 남짓만 담가, 떫은맛이 배기 전에 색만 옅게 얻음. 레드와 화이트를 섞은 것이 아님. 레드 와인을 조금 섞어 색을 내는 것은 샴페인 로제의 방식.',
             chips=[('프로방스', 'france.html'), ('타벨', 'france.html')]),
        dict(no='SPARKLING', name='스파클링', color=SPARK, soft=SOFT[SPARK], icon=glass('flute', '#F0E2A2'), line='발효의 기포를 가둠',
             desc='마개를 막고 한 번 더 발효하면, 저절로 나는 탄산이 빠져나가지 못하고 와인에 녹음. '
                  '샴페인과 카바는 병 속에서(<b>전통 방식</b>), 프로세코는 큰 탱크에서(<b>탱크 방식</b>). 병 속 압력이 약 6기압이라 샴페인 병은 두껍고 무거움.',
             chips=[('샴페인', 'france.html#champagne'), ('카바', 'spain.html#cava'), ('프로세코', 'italy.html#sparkling')]),
        dict(no='SWEET', name='스위트', color=SWEET, soft=SOFT[SWEET], icon=glass('sweet', '#E2A31C'), line='포도의 당을 남김',
             desc='당이 아주 진하면 효모가 다 먹지 못하고 멈춰 단맛이 남음. 그래서 포도의 물을 빼 당을 모음. 늦게 따거나, 곰팡이(귀부균)가 수분을 날리게 두거나, 얼리거나, 말리는 네 가지 길.',
             chips=[('소테른', 'france.html#yquem'), ('토카이', 'others.html#more'), ('독일 TBA', 'others.html#germany')]),
        dict(no='FORTIFIED', name='주정강화', color=FORT, soft=SOFT[FORT], icon=glass('small', '#9A4A2A'), line='포도 증류주 첨가',
             desc='도수가 높으면 효모가 살지 못함. 그래서 증류주를 발효 도중에 부은 <b>포트</b>는 당이 남아 달고(19~22%), 발효가 끝난 뒤에 부은 <b>셰리</b>는 드라이(14~22%).',
             chips=[('포트', 'others.html#portugal'), ('셰리', 'spain.html#sherry'), ('마데이라', 'others.html#portugal')]),
    ]))
    sc = parts.ramp('#F4F0DC', '#EDC199', 7)
    sweet = parts.band([dict(n=n, c=c, t=t, d=f'<p>잔당 1 L에 {d}</p>') for (n, t, d), c in zip([
        ('Brut<br>Nature', 'Brut Nature', '<b>3 g 미만</b>. 당을 더하지 않은 것'), ('Extra<br>Brut', 'Extra Brut', '<b>6 g 이하</b>'), ('Brut', 'Brut', '<b>12 g 미만</b>'),
        ('Extra<br>Dry', 'Extra Dry', '<b>12~17 g</b>. Brut보다 단맛이 강함'), ('Sec', 'Sec (Dry)', '<b>17~32 g</b>'), ('Demi-<br>Sec', 'Demi-Sec', '<b>32~50 g</b>'), ('Doux', 'Doux', '<b>50 g 초과</b>')], sc)],
        '← 드라이하게', '달게 →', ((1, '3'), (2, '6'), (3, '12'), (4, '17'), (5, '32'), (6, '50')), aria='스파클링 와인의 당도 표시와 잔당')
    b.append('<div class="g2">'
             + chart('스파클링 라벨의 당도 표시', sweet, '잔당 g/L · EU 규정',
                     '<b>Extra Dry가 Brut보다 단맛이 강함.</b> 스틸 와인은 드라이 4 g/L 이하(산도가 높으면 9까지), 스위트 45 g/L 이상.')
             + chart('스파클링 3대 산지의 출하량', hbar([('프로세코 DOC', 667, '#2F7D4A', '이탈리아 · 탱크 방식'), ('샴페인', 266, KC['france'], '프랑스 · 전통 방식'),
                                              ('카바', 190, KC['spain'], '스페인 · 전통 방식')], unit='', lw='9em',
                                             fmt=lambda v: f'{v / 100:.2f}억 병'), '2025년 · 병',
                     '샴페인은 병 속에서 최소 15개월, 카바는 최소 9개월을 숙성해야 함. 프로세코는 탱크에서 짧게 만들어 과일 향을 살림. 각 산지 협회 발표.')
             + '</div></section>')

    # 02 만드는 법
    b.append(making.section())

    # 03 세계
    b.append(sec('03', 'world', '세계 지도로 보는 와인',
                 '포도밭은 대부분 남북위 30~50도 사이에 분포. 너무 더우면 산도가 빠지고, 너무 추우면 포도가 익지 않기 때문. '
                 f'원의 크기는 2025년 생산량. 이탈리아·프랑스·스페인 세 나라가 세계 생산량 2억 2,700만 hl의 절반 가까이(48%)를 생산.'))
    b.append('<div class="mapbox wide"><p class="map-hint">옆으로 밀어서 보기 →</p>' + world_map()
             + legend([(CINFO[k]['ko'], CINFO[k]['c']) for k, *_ in COUNTRIES])
             + f'<p class="note">단위 hl(헥토리터, 100 L). 100만 hl는 750 mL 병 약 1억 3,300만 병. 색칠한 나라는 이 사이트가 다루는 나라. {OIV}.</p></div>')

    def cc(n):
        return {'프랑스': KC['france'], '이탈리아': KC['italy'], '스페인': KC['spain'], '미국': KC['usa'], '칠레': KC['chile'],
                '아르헨티나': KC['argentina'], '독일': OC, '포르투갈': OC, '호주': OZ, '뉴질랜드': OZ, '남아공': OC, '중국': OC, '일본': OC}.get(n, GREY)

    def bars(rows, **kw):
        return hbar([(n, v, cc(n)) for n, v in rows], lw='5.6em', **kw)

    b.append('<div class="g4">'
             + chart('생산량', bars([('이탈리아', 4440), ('프랑스', 3610), ('스페인', 2870), ('미국', 2000), ('호주', 1130), ('아르헨티나', 1080),
                                  ('남아공', 1020), ('칠레', 840), ('독일', 760), ('포르투갈', 600)]), '2025 · 만 hl')
             + chart('소비량', hbar([(n, v, cc(n)) for n, v in [('미국', 3190), ('프랑스', 2200), ('이탈리아', 2020), ('독일', 1780), ('영국', 1230),
                                                              ('스페인', 940), ('러시아', 800), ('아르헨티나', 750), ('포르투갈', 560), ('호주', 530)]]
                                 + [('한국', 57, KOR_C, '수입량 환산')], lw='5.6em'), '2025 · 만 hl')
             + chart('포도밭 면적', bars([('스페인', 91.9), ('프랑스', 74.0), ('중국', 73.3), ('이탈리아', 72.6), ('미국', 41.5), ('튀르키예', 39.5),
                                    ('인도', 19.7), ('아르헨티나', 19.6), ('루마니아', 18.7), ('포르투갈', 17.1)], d=1), '2025 · 만 ha')
             + chart('수출액', bars([('프랑스', 112), ('이탈리아', 78), ('스페인', 30), ('칠레', 14), ('호주', 13), ('뉴질랜드', 11),
                                  ('독일', 9.9), ('포르투갈', 9.6), ('미국', 7.6), ('아르헨티나', 6.0)], d=1), '2025 · 억 유로')
             + '</div>')
    b.append('<p class="note">포도밭 면적은 식용·건포도용을 포함. 그래서 중국·튀르키예·인도는 밭은 넓어도 와인은 적음. 프랑스는 스페인보다 적게(1,250만 hl) 수출하고도 '
             '값은 네 배 가까이. 스페인 수출(1,960만 hl)의 절반 이상이 병에 담지 않은 벌크 와인이기 때문. 한국의 소비량은 <a href="#korea-drink">수입량으로 가늠한 값</a>.</p>')
    b.append('<div class="g2">'
             + chart('만드는 나라, 마시는 나라', dumbbell(), '2025 · 만 hl',
                     '스페인은 만든 것의 3분의 1만 자국에서 소비. 미국과 독일은 만드는 것보다 훨씬 많이 마시는 세계 최대 수입국.', 'sx')
             + chart('4대 생산국의 6년', trend(), '2020~2025',
                     '세계 생산량은 2020년 2억 6,400만 hl에서 2025년 2억 2,700만 hl로 감소. 가뭄·서리·폭염과 소비 감소가 겹친 결과.', 'sx')
             + '</div>')

    # 소비량: 1인당, 세계 추이, 주요 소비국 추이
    PCX = {'포르투갈': '1위', '미국': '총량은 1위', '한국': '수입량 기준 추정'}
    pc = [('포르투갈', 62.0), ('프랑스', 39.7), ('이탈리아', 38.6), ('스위스', 30.7), ('오스트리아', 30.4), ('독일', 24.6), ('호주', 24.4),
          ('스페인', 22.5), ('체코', 22.3), ('루마니아', 21.8), ('영국', 21.7), ('아르헨티나', 21.1), ('네덜란드', 19.1), ('미국', 11.3),
          ('캐나다', 8.5), ('남아공', 8.5), ('러시아', 6.7), ('일본', 3.0), ('브라질', 2.6), ('한국', 1.2), ('중국', 0.4)]
    b.append('<h3 class="sub-h" id="drink">누가 얼마나 마시나 <small>소비량 · OIV 2025</small></h3>')
    b.append('<div class="g2">'
             + chart('한 사람이 한 해에 마시는 양', hbar([(n, v, KOR_C if n == '한국' else cc(n), PCX.get(n)) for n, v in pc], d=1, lw='6.4em', unit=' L'),
                     '2025 · 15세 이상 1인당 L',
                     '2025년 소비량이 200만 hl를 넘는 20개국의 OIV 집계. 포르투갈의 62 L는 750 mL 병으로 약 83병. '
                     '미국은 총량 1위지만 1인당으로는 약 15병. '
                     '한국은 이 20개국에 들지 않아, 2025년 수입량 약 57만 hl를 15세 이상 인구 4,659만 명으로 나눈 추정치. 병으로 1.6병꼴. '
                     '와인21의 집계로 계산하면 약 1.0 L.')
             + '<div class="stk">'
             + chart('세계 소비량의 6년', cworld(), '2020~2025 · hl',
                     '2018년 이후 14% 감소. 2025년 2억 800만 hl는 1957년 이후 가장 적은 양. '
                     'OIV는 생활 방식과 세대의 변화, 물가 상승을 원인으로 설명.', 'sx')
             + chart('주요 소비국의 6년', ctrend(), '2020~2025',
                     '중국은 1,240만 hl에서 480만 hl로 감소, 2018년부터 이어진 내수 조정. '
                     '거꾸로 포르투갈(560만 hl)과 브라질(440만 hl)은 사상 최고.', 'sx')
             + '</div></div>')

    # 한국: 수입 통계로 본 소비
    PALE = '#D3B4BC'
    ktype = ''.join(f'<div class="sh-row" style="--lw:3.2em"><b>{y}</b><div>'
                    + share([('레드', r, RED), ('화이트', wv, WHITE), ('그 밖', round(100 - r - wv, 2), GREY)], d=1) + '</div></div>'
                    for y, r, wv in (('2020', 69.42, 19.37), ('2025', 51.49, 33.74)))
    b.append('<h3 class="sub-h" id="korea-drink">한국은 얼마나 마시나 <small>수입 통계로 가늠 · 2025</small></h3>')
    b.append('<div class="g2">'
             + chart('수입량', hbar([('2024', 52.0, PALE), ('2025', 56.6, RED)], d=1, lw='3.6em'),
                     '만 hl', '2025년 약 57만 hl. 값은 줄고 양은 8.8% 증가, 값싼 와인 쪽으로 소비가 옮겨 간 것으로 풀이됨. '
                     '2025년 양으로는 칠레(11.3만 hl)가 1위, 스페인(9.9만 hl)이 2위.')
             + chart('이웃 나라와 견주면', hbar([('중국', 480, OC), ('일본', 330, OC), ('한국', 57, KOR_C, '수입량 환산')], lw='4.6em'),
                     '2025 · 만 hl', '한국은 일본의 6분의 1, 중국의 8분의 1 수준. '
                     '1인당으로는 일본 3.0 L, 한국 약 1.2 L, 중국 0.4 L.')
             + chart('수입액', hbar([('2021', 55981, PALE, '정점'), ('2024', 46211, PALE), ('2025', 43428, RED)], lw='3.6em', fmt=lambda v: f'{v:,}'),
                     '만 달러', '2021년 5억 5,981만 달러를 정점으로 감소. 2025년은 2024년보다 6.0% 적은 4억 3,428만 달러.')
             + chart('레드에서 화이트로', ktype, '수입 물량 비중 · %',
                     '레드는 5년 사이 69%에서 51%로, 화이트는 19%에서 34%로 이동. 와인21의 집계.')
             + '</div>')
    b.append('<p class="note">한국에서 마시는 와인은 거의 전부 수입산이라, 관세청의 수입량을 소비량으로 봄. 국산 와인과 재고는 뺀 값. '
             '무게로 적힌 통계는 와인 1 L를 약 1 kg으로 보고 환산. '
                          '어느 나라 와인을 사 오는지는 <a href="#countries">05 나라별 와인</a>의 「한국이 사 오는 와인」 참고.</p></section>')

    # 03 품종
    b.append(sec('04', 'grapes', '품종으로 읽기',
                 '알려진 포도 품종은 약 1만 가지지만, 13가지가 세계 포도밭의 3분의 1을 차지. 그래서 열두 품종만 익혀도 대부분의 와인 진열대를 읽을 수 있음. '
                 '성격을 가르는 것은 셋. 입안의 무게(바디), 신맛(산도), 껍질에서 나온 떫은맛(타닌).'))
    b.append(chart('품종 지도: 바디와 산도', grape_map(), '빨간 점은 적포도, 금색 점은 청포도',
                   '교과서에서 말하는 일반적인 경향을 그린 그림. 같은 품종도 산지의 기후와 양조 방식에 따라 자리가 달라짐.', 'sx'))
    b.append('<h3 class="sub-h">먼저 익힐 열두 품종 <small>막대가 길수록 강함 · 이름표를 누르면 그 산지로 이동</small></h3>' + grape_cards())
    b.append(chart('세계에서 가장 넓게 심은 양조용 품종', hbar([
        ('카베르네 소비뇽', 34.1, RED), ('메를로', 26.6, RED), ('템프라니요', 23.1, RED), ('아이렌', 21.8, WHITE, '스페인 라만차의 청포도'),
        ('샤르도네', 21.0, WHITE), ('시라', 19.0, RED), ('그르나슈', 16.3, RED), ('소비뇽 블랑', 12.3, WHITE), ('피노 누아', 11.2, RED),
        ('트레비아노 토스카노', 11.1, WHITE, '프랑스 이름 위니 블랑')], d=1, lw='10.5em'), '만 ha · 2015년 기준',
        'OIV가 2017년에 낸 보고서의 수치. 나라별 최신 수치는 각 나라 쪽에.'))
    b.append('</section>')

    # 04 나라별
    b.append(sec('05', 'countries', '나라별 와인',
                 '산지 지도와 등급, 품종은 나라마다 따로 정리. 카드를 누르면 그 나라 페이지로 이동.'))
    kc = [
        ('france', '지역 이름이 곧 스타일. 보르도·부르고뉴·샹파뉴가 세계 와인의 기준.', '3,610만', '74.0만', ['카베르네 소비뇽', '메를로', '피노 누아', '샤르도네']),
        ('italy', '생산량 세계 1위. 20개 주 모두에서 와인을 만들고 토착 품종이 유난히 많음.', '4,440만', '72.6만', ['산지오베제', '네비올로', '글레라']),
        ('spain', '포도밭이 세계에서 가장 넓음. 라벨에 통과 병에서 익힌 기간을 적고, 셰리와 카바도 이곳의 술.', '2,870만', '91.9만', ['템프라니요', '아이렌', '가르나차']),
        ('usa', '세계에서 와인을 가장 많이 마시는 나라. 생산의 약 80%가 캘리포니아산.', '2,000만', '41.5만', ['카베르네 소비뇽', '샤르도네', '진판델']),
        ('chile', '안데스와 태평양 사이의 좁고 긴 나라. 필록세라가 퍼진 적이 없음.', '840만', '15.4만', ['카베르네 소비뇽', '카르메네르', '소비뇽 블랑']),
        ('argentina', '안데스 기슭 고지대의 와인. 포도밭 넷 중 하나가 말벡.', '1,080만', '19.6만', ['말벡', '보나르다', '토론테스']),
    ]
    o = ['<div class="kj">']
    for k, p, prod, area, tags in kc:
        ci = CINFO[k]
        o.append(f'<a class="kjc" href="{ci["file"]}" style="--fc:{ci["c"]};--fs:{ci["soft"]}"><div class="kjc-top"><div><span class="k">{ci["en"].upper()}</span>'
                 f'<h3>{ci["ko"]}</h3></div>{sil(k, ci["c"], 62)}</div><p>{p}</p>'
                 f'<dl><div><dt>2025 생산</dt><dd>{prod} hl</dd></div><div><dt>포도밭</dt><dd>{area} ha</dd></div></dl>'
                 f'<div class="tags">{"".join(f"<span>{t}</span>" for t in tags)}</div><span class="go">{ci["ko"]} 산지 지도 →</span></a>')
    ci = CINFO['oceania']
    o.append(f'<a class="kjc" href="{ci["file"]}" style="--fc:{ci["c"]};--fs:{ci["soft"]}"><div class="kjc-top"><div><span class="k">AUSTRALIA · NZ</span>'
             f'<h3>{ci["ko"]}</h3></div>{sil("oceania", ci["c"], 62)}</div><p>호주는 바로사의 쉬라즈, 뉴질랜드는 말버러의 소비뇽 블랑. 품종 이름을 앞세운 라벨.</p>'
             f'<dl><div><dt>호주 생산</dt><dd>1,130만 hl</dd></div><div><dt>뉴질랜드 생산</dt><dd>370만 hl</dd></div></dl>'
             f'<div class="tags"><span>쉬라즈</span><span>소비뇽 블랑</span><span>피노 누아</span></div><span class="go">{ci["ko"]} 산지 지도 →</span></a>')
    ci = CINFO['others']
    globe = (f'<svg class="sil" viewBox="0 0 62 62" aria-hidden="true"><circle cx="31" cy="31" r="26" fill="{ci["soft"]}" stroke="{ci["c"]}" stroke-width="2.4"/>'
             f'<path d="M5,31 h52 M31,5 v52 M31,5 c-16,12 -16,40 0,52 M31,5 c16,12 16,40 0,52 M9,18 h44 M9,44 h44" fill="none" stroke="{ci["c"]}" stroke-width="1.6"/></svg>')
    o.append(f'<a class="kjc" href="others.html" style="--fc:{ci["c"]};--fs:{ci["soft"]}"><div class="kjc-top"><div><span class="k">AND MORE</span>'
             f'<h3>그 외</h3></div>{globe}</div><p>독일 리슬링, 포르투갈 포트, 남아공 슈냉 블랑, 그리고 일본과 중국.</p>'
             f'<dl><div><dt>남아공 생산</dt><dd>1,020만 hl</dd></div><div><dt>독일 생산</dt><dd>760만 hl</dd></div></dl>'
             f'<div class="tags"><span>리슬링</span><span>슈냉 블랑</span><span>고슈</span></div><span class="go">그 외 나라 보기 →</span></a>')
    kraw = [('프랑스', 70.6, KC['france']), ('미국', 27.6, KC['usa']), ('이탈리아', 23.2, KC['italy']), ('칠레', 16.4, KC['chile']),
            ('뉴질랜드', 13.9, OZ), ('스페인', 13.2, KC['spain']), ('그 밖', 19.23, GREY)]  # 2026년 1~6월 수입액, 백만 유로(합계 184.13)
    kvol = {'프랑스': 4.1, '미국': 3.0, '이탈리아': 3.2, '칠레': 4.9, '뉴질랜드': 2.6, '스페인': 6.3, '그 밖': 3.5}  # 같은 기간 수입량, 만 hl(합계 27.6)
    assert abs(sum(kvol.values()) - 27.6) < 0.05
    ktot = sum(v for _, v, _ in kraw)
    kpct = [(nm, round(v / ktot * 100), c) for nm, v, c in kraw]
    assert sum(p for _, p, _ in kpct) == 100
    kor = hbar([(nm, p, c, f'{kvol[nm]:.1f}만 hl') for nm, p, c in kpct], lw='4.9em', unit='%', maxv=40)
    o.append(f'</div><div class="kjc kor" style="--fc:{INK};--fs:#F0EDE5"><div class="kor-g"><div><span class="k">KOREA · 2026년 1~6월</span><h3>한국이 사 오는 와인</h3>'
             f'<p>막대는 수입한 와인 값의 몫, 이름 아래는 수입량. 값으로는 프랑스(38%), 양으로는 스페인(6.3만 hl)이 1위. 1 L의 수입값이 프랑스는 약 17유로, 스페인은 약 2유로로 여덟 배쯤 차이 나기 때문.</p></div>{kor}</div>'
             f'<p class="note">여섯 달 수입액 1억 8,413만 유로, 수입량 27.6만 hl(1년 전보다 0.8% 감소). '
             f'스페인 와인협회(OIVE)가 분석한 한국의 무역통계라 금액이 유로.</p></div>')
    b.append(''.join(o))
    rows = [
        ('france', '3,610', '74.0', '2,200 / 39.7', '1,250 / 112', '메를로(브랜디용 위니 블랑 제외)', 'AOP (AOC)', '산지 이름'),
        ('italy', '4,440', '72.6', '2,020 / 38.6', '2,100 / 78', '산지오베제', 'DOCG', '산지 이름, 일부는 품종'),
        ('spain', '2,870', '91.9', '940 / 22.5', '1,960 / 30', '템프라니요', 'DOCa', '산지 이름과 숙성 등급'),
        ('usa', '2,000', '41.5', '3,190 / 11.3', '200 / 7.6', '카베르네 소비뇽', 'AVA (등급은 아님)', '품종 이름'),
        ('chile', '840', '15.4', '', '710 / 14', '카베르네 소비뇽', 'DO', '품종 이름'),
        ('argentina', '1,080', '19.6', '750 / 21.1', '190 / 6.0', '말벡', 'DOC · IG', '품종 이름'),
    ]
    tr = ''.join(f'<tr><th><a href="{CINFO[k]["file"]}" style="color:{CINFO[k]["c"]}">{CINFO[k]["ko"]}</a></th>'
                 f'<td class="n">{c.split(" /")[0]}</td><td class="n">{d.split("/ ")[1]}</td><td>{e}</td><td>{f}</td><td>{g}</td></tr>'
                 for k, a, bb, c, d, e, f, g in rows)
    tr += (f'<tr><th><a href="oceania.html#australia" style="color:{OZ}">호주</a></th><td class="n">530</td>'
           f'<td class="n">13</td><td>쉬라즈</td><td>GI (지리적 표시)</td><td>품종 이름</td></tr>'
           f'<tr><th><a href="others.html#germany" style="color:{OC}">독일</a></th><td class="n">1,780</td>'
           f'<td class="n">9.9</td><td>리슬링</td><td>Prädikatswein</td><td>품종 이름과 당도 등급</td></tr>')
    b.append('<h3 class="sub-h">한눈에 비교 <small>2025년 · OIV 잠정치</small></h3><div class="tbl-wrap"><table class="cmp"><thead><tr><th>나라</th><th>소비 총량 (만 hl)</th>'
             '<th>수출액 (억 유로)</th><th>가장 넓게 심은 양조용 품종</th><th>최상위 산지 표시</th><th>라벨 앞에 서는 것</th></tr></thead>'
             f'<tbody>{tr}</tbody></table></div></section>')

    # 05 등급과 라벨
    b.append(sec('06', 'labels', '등급과 라벨 읽는 법',
                 '유럽은 “어디서 났는가”를 법으로 보호하고 라벨에 산지를 표기. 미국·칠레·호주 같은 신대륙은 “무슨 품종인가”를 앞에 내세움.'))
    pyr = pyramid([('PDO · 원산지 보호 명칭', '포도 100%가 그 산지. 품종·수확량·양조법까지 규정.', RED),
                   ('PGI · 지리적 표시', '포도 85% 이상이 그 지역. 품종 선택이 자유로움.', '#B4566B'),
                   ('일반 와인', '산지 표시 없이 나라 이름만 표기.', '#D9A9B4')], aria='유럽연합 와인 표시 3단계')
    eu = ('<div class="tbl-wrap" style="border:0"><table class="cmp" style="min-width:0"><thead><tr><th></th><th>PDO</th><th>PGI</th><th>일반</th></tr></thead><tbody>'
          '<tr><th>프랑스</th><td>AOP(AOC) 386개</td><td>IGP 77개</td><td>Vin de France</td></tr>'
          '<tr><th>이탈리아</th><td>DOCG 79 · DOC 333</td><td>IGT 119</td><td>Vino</td></tr>'
          '<tr><th>스페인</th><td>DOCa 2 · DO 70 · Vino de Pago 27 등</td><td>Vino de la Tierra 43</td><td>Vino</td></tr>'
          '<tr><th>포르투갈</th><td>DOC 31</td><td>Vinho Regional 14</td><td>Vinho</td></tr>'
          '<tr><th>독일</th><td>Prädikatswein · Qualitätswein (13개 산지)</td><td>Landwein</td><td>Deutscher Wein</td></tr></tbody></table></div>')
    b.append('<div class="g2">' + chart('유럽연합의 세 단계', pyr, '2009년 8월부터 적용',
                                      '위로 갈수록 산지가 좁고 규정이 엄격함. 등급이 높다고 반드시 더 맛있다는 뜻은 아님.')
             + chart('나라마다 다른 이름', eu, '같은 단계, 다른 약자') + '</div>')
    eqs = [('샤블리', '프랑스', '샤르도네', WHITE), ('상세르', '프랑스', '소비뇽 블랑', WHITE), ('부브레', '프랑스', '슈냉 블랑', WHITE), ('부르고뉴 루주', '프랑스', '피노 누아', RED),
           ('보졸레', '프랑스', '가메', RED), ('에르미타주', '프랑스', '시라', RED), ('바롤로', '이탈리아', '네비올로', RED), ('키안티', '이탈리아', '주로 산지오베제', RED),
           ('리오하', '스페인', '주로 템프라니요', RED), ('프로세코', '이탈리아', '주로 글레라', WHITE)]
    b.append('<h3 class="sub-h">산지 이름 번역표 <small>산지마다 주로 쓰는 포도. 산지 이름이 곧 품종 이름은 아님</small></h3><div class="eq">'
             + ''.join(f'<div style="--c:{"#7A5F10" if c == WHITE else c}"><small>{co}</small><b>{a}</b><span>{g}</span></div>' for a, co, g, c in eqs) + '</div>')
    lab = [('유럽연합', 85, 85, 'PDO 100 · PGI 85'), ('미국', 75, '95 · 85', 'AVA 85 · 주 75'), ('칠레', 75, 75, 75), ('아르헨티나', 85, 85, '-'),
           ('호주', 85, 85, 85), ('뉴질랜드', 85, 85, 85), ('남아공', 85, 85, 100), ('일본', 85, 85, 85)]
    b.append('<h3 class="sub-h">라벨에 쓰려면 몇 %가 들어가야 하나 <small>품종·수확 연도·산지의 최소 비율</small></h3>'
             '<div class="tbl-wrap"><table class="cmp heat"><thead><tr><th>나라</th><th>품종 이름</th><th>빈티지(수확 연도)</th><th>산지 이름</th></tr></thead><tbody>'
             + ''.join(f'<tr><th>{n}</th>{heat(a)}{heat(v)}{heat(g)}</tr>' for n, a, v, g in lab) + '</tbody></table></div>'
             '<p class="note">미국은 품종 75%가 연방 기준이고 오리건주는 대부분 90%. 빈티지는 AVA를 쓰면 95%, 주·카운티만 쓰면 85%. 캘리포니아라고 쓰려면 포도 100%가 캘리포니아산이어야 함. '
             '칠레는 국내에서 파는 와인, 일본은 「일본 와인」이라고 적는 술의 기준.</p></section>')

    # 06 연표
    b.append(sec('07', 'history', '8,000년의 연표'))
    b.append(timeline([
        ('기원전 6000년경', '조지아', '토기 항아리에서 가장 오래된 포도주 흔적 발견.'),
        ('기원전 4100년경', '아르메니아 아레니 동굴', '지금까지 찾은 가장 오래된 양조장 유적.'),
        ('1662', '병 속 2차 발효의 첫 기록', '영국의 메렛이 설탕을 넣어 기포를 만드는 법을 왕립학회에 보고. 돔 페리뇽이 스파클링을 발명했다는 이야기는 사실이 아님. 영국이 먼저인 까닭은 유리. 1615년 나무를 아끼려고 유리 가마를 석탄으로 바꾸게 하자, 더 뜨거운 불에서 기포를 견디는 튼튼한 병이 나옴.'),
        ('1716', '키안티 경계 획정', '토스카나 대공 코시모 3세가 산지 경계를 법으로 확정.'),
        ('1756', '도루 산지 지정', '포르투갈이 포트 산지를 구획하고 규제.'),
        ('1855', '보르도 등급', '파리 만국박람회에 맞춰 레드 61개 샤토를 5등급으로 분류.'),
        ('1863년경', '필록세라', '뿌리를 갉는 진딧물이 프랑스 남부에서 퍼져 유럽 포도밭을 무너뜨림. 프랑스 생산량은 1875년 8,400만 hl에서 1889년 약 2,300만 hl로 감소. 해법은 이 벌레를 견디는 미국 포도 뿌리에 접붙이기. 32만 프랑으로 불어난 상금은 끝내 아무도 받지 못함. 막은 것이지 고친 것은 아니라는 까닭.'),
        ('1866', '파스퇴르 『와인 연구』', '발효와 변질이 미생물의 일임을 규명.'),
        ('1920~1933', '미국 금주법', '13년 동안 와인을 팔 수 없어 와이너리 대부분이 문을 닫음.'),
        ('1935~1936', '프랑스 AOC', '필록세라 뒤로 수입 와인과 가짜가 넘쳐 값이 무너지자, 1905년 속임수를 막고 산지의 경계를 정하는 법을 만듦. 이것이 자라 1935년의 AOC가 됨. 첫 지정은 1936년 5월 아르부아, 카시스, 샤토뇌프 뒤 파프 등.'),
        ('1963', '이탈리아 DOC 법', '첫 DOC는 1966년, 첫 DOCG는 1980년.'),
        ('1976', '파리의 심판', '파리에서 열린 블라인드 시음에서 캘리포니아 와인이 레드와 화이트 모두 프랑스 와인을 제치고 1위. <a href="usa.html#paris">나온 와인과 2006년 재대결</a>'),
        ('1980', '미국 첫 AVA', '미주리주 오거스타. 나파 밸리는 1981년.'),
        ('1994', '칠레의 카르메네르', '칠레에서 메를로로 알던 포도가 보르도의 옛 품종 카르메네르로 밝혀짐.'),
        ('2009', 'EU 표시 제도 개편', '지금의 PDO·PGI 체계 적용.'),
        ('2013 · 2015', '유네스코 등재', '조지아의 크베브리 양조법(2013), 부르고뉴의 클리마(2015).'),
    ]))
    b.append('</section>')

    # 07 마시는 법
    b.append(sec('08', 'serve', '마시는 법: 온도와 병',
                 '차가울수록 산도와 기포가 살고 단맛이 덜 느껴짐. 따뜻할수록 향이 풀리지만 알코올이 도드라짐.'))
    temp = parts.band([dict(n=n, s=s, v=v, c=c, t=t, d=f'<p><b>{x}</b></p>') for (n, s, v, t, x), c in zip([
        ('스위트', '스위트', '6~8°', '스위트', '6~8°C, 잘 식혀서'), ('스파클링', '스파클링', '6~10°', '스파클링', '6~10°C, 잘 식혀서'), ('가벼운<br>화이트', '가벼운<br>화이트', '7~10°', '가벼운 화이트와 로제', '7~10°C, 식혀서'),
        ('묵직한<br>화이트', '묵직한<br>화이트', '10~13°', '묵직한 화이트', '10~13°C, 살짝 식혀서'), ('가벼운<br>레드', '가벼운<br>레드', '약 13°', '가벼운 레드', '13°C 안팎'), ('묵직한<br>레드', '묵직한<br>레드', '15~18°', '중간이나 묵직한 레드', '15~18°C, 실온')],
        parts.ramp('#D3E3EE', '#F0CFC6', 6, '#F4F1EA'))], '← 차게', '실온 →', aria='와인 종류별 마시는 온도')
    b.append('<div class="g2">' + chart('종류별 마시는 온도', temp, '°C',
                                      '여기서 실온은 15~18°C. 한국의 여름 실내라면 레드도 냉장고에 20분쯤 넣었다 꺼내는 편이 좋음. WSET 교재의 표현을 온도로 옮긴 것으로, 자료마다 1~2°C 차이가 있음.')
             + chart('병 모양으로 짐작하기', bottle_shapes(), '전통적인 네 가지',
                     '병 모양은 관습이지 법이 아님. 신대륙에서는 품종의 고향을 따라 병을 고르는 경우가 많음.') + '</div>')
    b.append(chart('병 크기', bottle_sizes(), '표준 병 750 mL의 몇 배인가',
                   '보르도식 이름으로 표기. 샹파뉴에서는 3 L를 제로보암, 6 L를 므두셀라라고 부름. 큰 병일수록 와인에 견주어 공기가 적어 천천히 익음.', 'sx'))
    b.append('</section>')

    return page(
        key='hub', title='와인의 세계 — 한 잔으로 읽는 와인 지도',
        search='와인의 종류와 만드는 법, 세계 생산 지도와 나라별 소비량, 주요 포도 품종, 나라별 등급과 라벨 읽는 법을 지도와 도표로 정리한 중심 페이지. '
               '프랑스, 이탈리아, 스페인, 미국, 칠레, 아르헨티나, 호주·뉴질랜드와 그 외 나라의 산지 페이지로 연결. 수치는 OIV 2025년 통계 기준.',
        kicker='와인 · 2026.12 기준',
        h1='한 잔으로 읽는<br><em>와인의 세계</em>',
        sub='와인은 <b>품종</b>, <b>산지</b>, <b>만드는 법</b> 세 가지로 갈림. 세계 지도에서 시작해 품종과 라벨 읽는 법을 그림으로 정리. '
            '나라별 산지 지도는 각 나라 페이지로 연결.',
        facts=[('2억 2,700만', 'hl', '2025년 세계 와인 생산량. 2년 연속 2억 3,000만 hl 미만.'),
               ('703만', 'ha', '세계 포도밭 면적. 식용·건포도용 포도밭도 포함.'),
               ('8,000', '년', '조지아 토기에서 찾은 가장 오래된 포도주 흔적의 나이.'),
               ('13', '품종', '약 1만 가지 품종 가운데 13가지가 세계 포도밭의 3분의 1을 차지.')],
        toc=[('types', '01 큰 갈래', RED), ('making', '02 만드는 법', ROSE), ('world', '03 세계 지도', KC['usa']), ('grapes', '04 품종', WHITE),
             ('countries', '05 나라별', KC['france']),
             ('labels', '06 등급과 라벨', FORT), ('history', '07 연표', INK3), ('serve', '08 마시는 법', SPARK)],
        body=''.join(b),
        sources=[
            ('OIV, State of the World Wine Sector in 2025 (2026.5): 생산·소비·면적·수출입', 'https://www.oiv.int/sites/default/files/2026-05/OIV-State_of_the_World_Wine_Sector_in_2025.pdf'),
            ('OIV, State of the World Wine Sector in 2025 발표 자료 (2026.5): 1인당 소비량, 1957년 이후 최저', 'https://www.oiv.int/sites/default/files/2026-05/OIV_State_of_the_World_Wine_Sector_in_2025_PPT.pdf'),
            ('OIV, Distribution of the world’s grapevine varieties (2017): 품종별 면적', 'https://www.oiv.int/public/medias/5888/en-distribution-of-the-worlds-grapevine-varieties.pdf'),
            ('EU 위임규정 2019/33 부속서 III: 당도 표시 기준', 'https://eur-lex.europa.eu/eli/reg_del/2019/33/oj'),
            ('EU 규정 1308/2013: PDO·PGI 정의와 표시 기준', 'https://eur-lex.europa.eu/eli/reg/2013/1308/oj'),
            ('미국 연방규정 27 CFR Part 4: 품종·산지·빈티지 표시', 'https://www.ecfr.gov/current/title-27/chapter-I/subchapter-A/part-4'),
            ('McGovern 외, Early Neolithic wine of Georgia, PNAS (2017)', 'https://www.pnas.org/doi/10.1073/pnas.1714728114'),
            ('WSET Level 2 Award in Wines 교재 규격: 양조 방식과 서빙 온도 표현', 'https://www.wsetglobal.com/'),
            ('Comité Champagne · Consorzio Prosecco DOC · DO Cava: 2025년 출하량과 숙성 규정', 'https://www.champagne.fr/'),
            ('Comité Champagne, The Champagne-making process: 압착부터 도자주까지의 순서와 수치', 'https://www.champagne.fr/system/files/2022-10/The%20Champagne-making%20process.pdf'),
            ('CIVP(프로방스 와인 협회): 로제를 만드는 법, 직접 압착과 2~20시간 침용', 'https://vinsdeprovence.com/en/le-rose/l-elaboration-du-rose'),
            ('OIV 결의 OIV-ECO 647-2020: 껍질과 함께 둔 화이트 와인(오렌지 와인)의 정의', 'https://www.oiv.int/node/2760'),
            ('Consejo Regulador de Jerez: 셰리에 증류주를 넣는 때와 도수', 'https://www.sherry.wine/news/what-is-fortification-in-sherry-wine'),
            ('Wines of Germany(독일와인협회): 아이스바인과 귀부 와인', 'https://www.winesofgermany.com/our-wine/wine-tasting/wine-tasting/418/eiswein'),
            ('INAO: 1905~1935년, 필록세라 뒤의 가짜 와인과 산지 이름의 법', 'https://www.inao.gouv.fr/en/history-1905-1935'),
            ('Napa Valley Wine Academy: 품종의 껍질, 익는 때, 신맛과 타닌', 'https://napavalleywineacademy.com/blogs/pouring-points/types-of-wine-grapes'),
            ('INAO · Federdoc · MAPA · IVV: 나라별 PDO·PGI 개수', 'https://www.inao.gouv.fr/'),
            ('Vinetur (2026.8), 한국 2026년 상반기 와인 수입 통계', 'https://www.vinetur.com/en/20260810105461/france-us-and-italy-command-two-thirds-of-south-koreas-wine-market-by-value.html'),
            ('Vinetur (2026.10), 한국 2026년 상반기 와인 수입: 금액 1억 8,413만 유로, 양 2,760만 L, 나라별 양', 'https://www.vinetur.com/en/20261023109648/south-koreas-wine-import-bill-fell-to-18413-million-euros-in-the-first-half-of-2026.html'),
            ('아시아경제 (2026.2): 관세청 수출입무역통계의 2025년 한국 와인 수입액·수입량', 'https://view.asiae.co.kr/en/article/2026013011294666500'),
            ('세계일보 (2026.7): 2025년 인구주택총조사 결과(국가데이터처), 15~64세 3,587만 명과 65세 이상 1,072만 3천 명', 'https://www.segye.com/newsView/20260728514655'),
            ('Wine Australia, Market Bulletin 354 (2025.12): 한국 성인 1인당 약 1 L, 2024년 소비 500만 상자', 'https://www.wineaustralia.com/news/market-bulletin/issue-354'),
            ('미국 농무부 해외농업국(USDA FAS) 서울 농업무역관, South Korea Wine Market Report (2024): 한국 소비 와인의 거의 전부가 수입산, 수입 통계는 kg 기준',
             'https://apps.fas.usda.gov/newgainapi/api/Report/DownloadReportByFileName?fileName=South+Korea+Wine+Market+Report_Seoul+ATO_Korea+-+Republic+of_KS2024-0021'),
            ('아이뉴스24 (2026.3): 한국 와인 수입액의 2021년 정점과 2024·2025년 수치', 'https://www.inews24.com/view/1946265'),
            ('와인21, 2025년 시장 요약과 2026년 한국 수입 와인 시장 전망 (정휘웅, 2026.1): 레드·화이트 물량 비중, 수입 물량(hl)', 'https://www.wine21.com/11_news/news_view.html?Idx=20943'),
        ],
        pager=('<nav class="pager all" aria-label="나라별 페이지">'
               + ''.join(f'<a href="{CINFO[k]["file"]}" style="--fc:{CINFO[k]["c"]}"><small>나라별 {i:02d}</small><b>{CINFO[k]["ko"]} →</b></a>'
                         for i, (k, *_) in enumerate(COUNTRIES, 1)) + '</nav>'))
