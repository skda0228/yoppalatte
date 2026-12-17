"""욧빠라테 주제 05 — 니혼슈와 본격소주.
누룩(코지) 하나에서 갈라지는 두 술: 거르기만 하는 니혼슈(清酒)와 한 번 증류하는 본격소주(本格焼酎)·아와모리(泡盛).
법의 정의, 코지 세 가지, 만드는 순서, 정미비율과 여덟 이름, 쌀·물·효모, 맛의 지표와 온도, 산지 지도, 숫자, 마시는 법, 연표.
그림은 모두 여기서 직접 그린 SVG. 지도 좌표는 make_nihonshu_geo.py가 만든 nihonshu_geo.json(Natural Earth, 퍼블릭 도메인).
nihonshu/index.html 자리에 놓인다(build 인자로 주소를 받는다)."""
import json, math, os
from lib import blend
from lib import (tint, FONTS, CSS as BASE_CSS, INK, INK2, INK3, RULE, SANS, MONO, SERIF, T, badge, sec, chart, box, table, cards,
                 numlist, mapbox, num, hbar, share, flow, timeline, ranges, legend)

HERE = os.path.dirname(os.path.abspath(__file__))
STAMP = '2026.12.17'
with open(os.path.join(HERE, 'nihonshu_geo.json'), encoding='utf-8') as _f:
    NG = json.load(_f)

PC, PS, PL, MARK = '#2F4B7C', '#EAEFF7', '#C9D5E8', '#B9CBE6'     # 이 페이지의 색: 쪽빛
SAKE, SAKE_S = '#2F4B7C', '#EAEFF7'          # 니혼슈
SHO, SHO_S = '#9A4A2A', '#F8EAE2'            # 본격소주
AWA, AWA_S = '#1F7A8C', '#E2F1F4'            # 아와모리
KI, KI_S = '#C9A227', '#FBF4DC'              # 황국
KURO, KURO_S = '#2B2B2B', '#ECECEA'          # 흑국
SHIRO, SHIRO_S = '#8C969E', '#F1F3F4'        # 백국
RICE, RICE_S = '#B8892E', '#FBF3E2'
WATER = '#3E7FB0'


def tx(x, y, s, size=12, weight=600, fill=INK, anchor='start', font=SANS, extra=''):
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-family="{font}" font-size="{size}" font-weight="{weight}" fill="{fill}" '
            f'text-anchor="{anchor}"{extra}>{s}</text>')


def P(m, lon, lat, inset=False):
    p = NG[m]['inset' if inset else 'proj']
    return p['ox'] + (lon - p['lon0']) * p['c'] * p['k'], p['oy'] + (p['lat1'] - lat) * p['k']


# ── 01 두 갈래 ───────────────────────────────────────────
def strength_svg():
    rows = [('니혼슈 모로미', 18, 20, SAKE, '발효를 마칠 때 약 18~20%'),
            ('니혼슈 원주', 20, 22, SAKE, '20%를 넘기도'),
            ('니혼슈 출하', 15, 16, SAKE, '물로 낮춰 약 15~16%'),
            ('본격소주 시판', 20, 25, SHO, '20%와 25%가 일반적'),
            ('아와모리 증류 직후', 49, 51, AWA, '약 50%'),
            ('아와모리 제품', 30, 40, AWA, '30~40%')]
    return ranges(rows, 0, 55, [0, 10, 20, 30, 40, 50], unit='%', refs=((22, '청주 상한(미만)'), (45, '단식 소주 상한')),
                  w=680, lw=150, aria='도수의 범위. 니혼슈는 발효만으로 18~20%, 원주는 20%를 넘기도 하고 법의 상한은 22% 미만, 출하 때 15~16%. '
                  '본격소주 시판 제품은 20~25%, 법의 상한 45%. 아와모리는 증류 직후 약 50%, 제품 30~40%.')


# ── 02 코지 ─────────────────────────────────────────────
def koji_svg():
    """쌀알에 핀 곰팡이 세 가지. 직접 그린 그림."""
    W, H = 660, 190
    o = [f'<svg class="nh-svg" viewBox="0 0 {W} {H}" role="img" aria-label="황국, 흑국, 백국. 찐 쌀알 위에 곰팡이가 핀 모양을 세 색으로 그린 그림">']
    for i, (name, sci, col, spore) in enumerate((('황국', 'Aspergillus oryzae', KI, '#E9D37A'),
                                                 ('흑국', 'A. luchuensis', KURO, '#4A4A4A'),
                                                 ('백국', 'A. luchuensis mut. kawachii', SHIRO, '#D9DEE2'))):
        cx = 110 + i * 220
        o.append(f'<ellipse cx="{cx}" cy="96" rx="58" ry="30" fill="#FBF8EF" stroke="{INK}" stroke-width="1.4"/>')
        o.append(f'<ellipse cx="{cx - 6}" cy="98" rx="20" ry="9" fill="#EFE7D2"/>')
        for k in range(15):
            a = math.pi * (k / 14)
            x0 = cx + math.cos(a) * 48
            y0 = 92 - math.sin(a) * 22
            x1 = cx + math.cos(a) * 62
            y1 = 92 - math.sin(a) * 52
            o.append(f'<line x1="{x0:.1f}" y1="{y0:.1f}" x2="{x1:.1f}" y2="{y1:.1f}" stroke="{col}" stroke-width="1.2"/>')
            o.append(f'<circle cx="{x1:.1f}" cy="{y1:.1f}" r="5.2" fill="{spore}" stroke="{col}" stroke-width="1"/>')
        o.append(T(cx, 152, name, 16, 800, col if col != SHIRO else '#5E676E', 'middle', False, SANS))
        o.append(T(cx, 171, sci, 10.5, 500, INK2, 'middle', False, SANS, 'font-style="italic"'))
    o.append('</svg>')
    return ''.join(o)


# ── 04 정미비율 ──────────────────────────────────────────
def polish_svg():
    rows = [(100, '현미', '깎지 않은 쌀', INK3), (70, '70% 이하', '혼조조', '#6F86AE'), (60, '60% 이하', '긴조 · 도쿠베쓰', '#4D689A'),
            (50, '50% 이하', '다이긴조', SAKE), (35, '35%', '하쿠쓰루의 야마다니시키', '#1E3358')]
    W, H = 700, 210
    o = [f'<svg class="nh-svg scroll" viewBox="0 0 {W} {H}" role="img" aria-label="정미비율. 현미 무게를 100으로 할 때 남긴 백미의 비율. '
         '70% 이하는 혼조조, 60% 이하는 긴조, 50% 이하는 다이긴조. 35%까지 깎은 예도 있음.">']
    R = 44
    for i, (p, a, b, c) in enumerate(rows):
        cx = 70 + i * 140
        s = (p / 100) ** (1 / 3)   # 무게는 부피, 크기는 세제곱근
        o.append(f'<ellipse cx="{cx}" cy="86" rx="{R * 1.25:.1f}" ry="{R * .82:.1f}" fill="none" stroke="{INK3}" stroke-width="1.2" stroke-dasharray="3 3"/>')
        o.append(f'<ellipse cx="{cx}" cy="86" rx="{R * 1.25 * s:.1f}" ry="{R * .82 * s:.1f}" fill="#FBF8EF" stroke="{c}" stroke-width="2.2"/>')
        o.append(f'<ellipse cx="{cx}" cy="86" rx="{R * .5 * s:.1f}" ry="{R * .3 * s:.1f}" fill="#E7DCC0"/>')
        o.append(T(cx, 160, f'{p}%' if p < 100 else '100', 20, 800, c, 'middle', False, SERIF))
        o.append(T(cx, 180, a, 12, 700, INK, 'middle', False))
        o.append(T(cx, 197, b, 10.5, 500, INK2, 'middle', False))
    o.append(tx(4, 18, '점선 = 깎기 전 현미 · 가운데 짙은 곳 = 심백(心白)', 11, 600, INK2))
    o.append('</svg>')
    return ''.join(o)


# ── 06 맛의 지표와 온도 ─────────────────────────────────
def av_svg():
    """감신 4단계 (AV = G − A)."""
    W, H = 680, 120
    x0, x1, L, R = -0.6, 2.6, 30, W - 30
    X = lambda v: L + (v - x0) / (x1 - x0) * (R - L)
    bands = [(-0.6, 0.25, '신구치(辛口)', '0.2 이하', '#2F4B7C'), (0.25, 1.05, '야야 신구치', '0.3~1.0', '#6F86AE'),
             (1.05, 1.85, '야야 아마구치', '1.1~1.8', '#D9A54A'), (1.85, 2.6, '아마구치(甘口)', '1.9 이상', '#C97A0A')]
    o = [f'<svg class="nh-svg scroll" viewBox="0 0 {W} {H}" role="img" aria-label="감신 4단계. AV는 포도당 값에서 산도를 뺀 값. '
         '0.2 이하 신구치, 0.3~1.0 야야 신구치, 1.1~1.8 야야 아마구치, 1.9 이상 아마구치.">']
    for a, b, n, r, c in bands:
        o.append(f'<rect x="{X(a):.1f}" y="30" width="{X(b) - X(a) - 2:.1f}" height="34" rx="6" fill="{tint(c, .3)}" stroke="{c}" stroke-width="1.6"/>')
        o.append(T((X(a) + X(b)) / 2, 52, n, 12.5, 800, INK, 'middle', False))
        o.append(T((X(a) + X(b)) / 2, 84, f'AV {r}', 11.5, 700, INK2, 'middle', False, MONO))
    o.append(tx(L, 18, '← 더 드라이', 11, 700, INK2))
    o.append(tx(R, 18, '더 달게 →', 11, 700, INK2, 'end'))
    o.append(tx(W / 2, 108, 'AV = G(포도당 g/100 mL) − A(산도)', 11.5, 700, INK, 'middle', MONO))
    o.append('</svg>')
    return ''.join(o)


TEMPS = [(5, '유키비에', '雪冷え', 'cold'), (10, '하나비에', '花冷え', 'cold'), (15, '스즈비에', '涼冷え', 'cold'),
         (30, '히나타칸', '日向燗', 'hot'), (35, '히토하다칸', '人肌燗', 'hot'), (40, '누루칸', 'ぬる燗', 'hot'),
         (45, '조칸', '上燗', 'hot'), (50, '아쓰칸', 'あつ燗', 'hot'), (55, '도비키리칸', '飛びきり燗', 'hot')]


def temp_svg():
    W, H = 680, 170
    L, R = 40, W - 30
    X = lambda v: L + v / 60 * (R - L)
    o = [f'<svg class="nh-svg scroll" viewBox="0 0 {W} {H}" role="img" aria-label="니혼슈 온도의 이름. 차게: 5도 유키비에, 10도 하나비에, 15도 스즈비에. '
         '데워서: 30도 히나타칸, 35도 히토하다칸, 40도 누루칸, 45도 조칸, 50도 아쓰칸, 55도 이상 도비키리칸.">',
         '<defs><linearGradient id="nhtemp" x1="0" x2="1"><stop offset="0" stop-color="#5B8FC6"/><stop offset=".42" stop-color="#E7E2D4"/>'
         '<stop offset="1" stop-color="#C8553A"/></linearGradient></defs>',
         f'<rect x="{L}" y="78" width="{R - L}" height="14" rx="7" fill="url(#nhtemp)"/>']
    for t in range(0, 61, 10):
        o.append(f'<line x1="{X(t):.1f}" y1="94" x2="{X(t):.1f}" y2="100" stroke="{INK3}"/>')
        o.append(T(X(t), 114, f'{t}℃', 10.5, 500, INK3, 'middle', False, MONO))
    for i, (t, ko, ja, k) in enumerate(TEMPS):
        x = X(t)
        up = k == 'cold' or i % 2 == 1
        c = '#2F5E92' if k == 'cold' else '#A4402A'
        y = 54 if up else 140
        y2 = 70 if up else 128
        o.append(f'<circle cx="{x:.1f}" cy="85" r="4.5" fill="#fff" stroke="{c}" stroke-width="2"/>')
        o.append(f'<line x1="{x:.1f}" y1="{78 if up else 92}" x2="{x:.1f}" y2="{y2}" stroke="{c}" stroke-width="1"/>')
        o.append(T(x, y - 16 if up else y, ko, 11.5, 800, c, 'middle', True))
        o.append(T(x, y - 2 if up else y + 14, f'{ja} {t}℃{"+" if t == 55 else ""}', 10, 600, INK2, 'middle', True))
    o.append(T(L, 14, '차게 마시는 이름 (冷)', 11, 800, '#2F5E92', 'start', False))
    o.append(T(R, 14, '데워 마시는 이름 (燗)', 11, 800, '#A4402A', 'end', False))
    o.append('</svg>')
    return ''.join(o)


# ── 07 니혼슈 지도 ───────────────────────────────────────
PROD = {'JP-28': ('효고', 76957), 'JP-26': ('교토', 43245), 'JP-15': ('니가타', 25109), 'JP-11': ('사이타마', 17286),
        'JP-05': ('아키타', 10736), 'JP-23': ('아이치', 8411), 'JP-35': ('야마구치', 6971), 'JP-07': ('후쿠시마', 6365),
        'JP-20': ('나가노', 5616), 'JP-34': ('히로시마', 5137)}
PROD_BINS = [(40000, '#1E3358', '4만 kL 이상'), (15000, '#3F5F95', '1.5만~4만'), (8000, '#7891BC', '8천~1.5만'), (5000, '#B4C3DD', '5천~8천')]

BREW = [  # (번호, 술 이름, 양조장, 현, lon, lat, 한 줄)
    (1, '닷사이(獺祭)', '주식회사 닷사이(옛 아사히슈조)', '야마구치', 132.00, 34.07, '1948년 1월 설립. 2025년 6월 회사 이름을 술 이름으로 바꿈'),
    (2, '구보타(久保田)', '아사히슈조(朝日酒造)', '니가타', 138.85, 37.35, '1830년 창업, 1985년 구보타 발매'),
    (3, '핫카이산(八海山)', '핫카이조조(八海醸造)', '니가타', 138.87, 37.07, '1922년 창업'),
    (4, '주욘다이(十四代)', '다카기슈조(高木酒造)', '야마가타', 140.38, 38.48, '센다이 국세국 일람의 대표 술'),
    (5, '고쿠류(黒龍)', '고쿠류슈조(黒龍酒造)', '후쿠이', 136.29, 36.09, '1804년 창업. 7대째가 다이긴조를 확립했다는 회사 설명'),
    (6, '겟케이칸(月桂冠)', '겟케이칸', '교토 후시미', 135.76, 34.93, '1637년 창업, 당시 술 이름은 다마노이즈미'),
    (7, '기쿠마사무네(菊正宗)', '기쿠마사무네슈조', '고베 미카게(나다)', 135.23, 34.71, '1659년 창업'),
    (8, '하쿠쓰루(白鶴)', '하쿠쓰루슈조', '고베 스미요시(나다)', 135.28, 34.73, '1743년 창업'),
    (9, '아라마사(新政)', '아라마사슈조(新政酒造)', '아키타', 140.10, 39.72, '협회 6호 효모가 나온 곳. 전 제품을 기모토 계열로, 양조용 젖산 쓰지 않음'),
    (10, '마스미(真澄)', '미야사카조조(宮坂醸造)', '나가노 스와', 138.12, 36.04, '1662년 창업. 1946년 이 술 곳간에서 협회 7호 효모 발견'),
    (11, '덴슈(田酒)', '니시다슈조텐(西田酒造店)', '아오모리', 140.74, 40.82, '센다이 국세국 일람의 대표 술'),
    (12, '이소지만(磯自慢)', '이소지만슈조', '시즈오카 야이즈', 138.32, 34.87, '1830년 창업'),
    (13, '히로키(飛露喜)', '히로키슈조(廣木酒造)', '후쿠시마 아이즈반게', 139.82, 37.56, '마을 누리집이 꼽는 대표 술'),
]

GI_SAKE = [  # (번호, 이름, 지정, 범위 종류 'pref'|'local'|'unk', ISO 또는 lon,lat)
    (1, '하쿠산(白山)', '2005.12', 'local', (136.56, 36.51), '이시카와현 하쿠산시'),
    (2, '야마가타', '2016.12', 'pref', 'JP-06', '야마가타현'),
    (3, '나다고고(灘五郷)', '2018.6', 'local', (135.27, 34.72), '고베시 나다구·히가시나다구, 아시야시, 니시노미야시'),
    (4, '하리마', '2020.3', 'local', (134.69, 34.85), '효고현 22개 시정'),
    (5, '미에', '2020.6', 'pref', 'JP-24', '미에현'),
    (6, '도네누마타', '2021.1', 'local', (139.06, 36.66), '군마현 누마타시와 도네군 4개 정촌'),
    (7, '하기(萩)', '2021.3', 'local', (131.40, 34.41), '야마구치현 하기시, 아부정'),
    (8, '야마나시', '2021.4', 'pref', 'JP-19', '야마나시현'),
    (9, '사가', '2021.6', 'pref', 'JP-41', '사가현'),
    (10, '나가노', '2021.6', 'pref', 'JP-20', '나가노현'),
    (11, '니가타', '2022.2', 'pref', 'JP-15', '니가타현'),
    (12, '시가', '2022.4', 'pref', 'JP-25', '시가현'),
    (13, '시나노오마치', '2023.6', 'local', (137.85, 36.50), '나가노현 오마치시'),
    (14, '이와테', '2023.9', 'pref', 'JP-03', '이와테현'),
    (15, '시즈오카', '2023.11', 'pref', 'JP-22', '시즈오카현'),
    (16, '미나미아이즈', '2024.8', 'local', (139.77, 37.20), '후쿠시마현 미나미아이즈정'),
    (17, '이타미(伊丹)', '2024.11', 'local', (135.40, 34.78), '효고현 이타미시'),
    (18, '기타카타', '2024.12', 'local', (139.87, 37.65), '후쿠시마현 기타카타시, 니시아이즈정'),
    (19, '아오모리', '2025.6', 'pref', 'JP-02', '아오모리현'),
    (20, '교토', '2025.10', 'unk', 'JP-26', '범위 원문 미확인'),
    (21, '돗토리', '2025.10', 'unk', 'JP-31', '범위 원문 미확인'),
    (22, '후쿠오카', '2025.10', 'unk', 'JP-40', '범위 원문 미확인'),
]
GI_C, GI_S = '#8A3B78', '#F1E3EE'


def japan_base(fill):
    m = NG['japan']
    w, h = m['proj']['w'], m['proj']['h']
    ins = m['inset']
    o = [f'<rect width="{w}" height="{h:.0f}" fill="#EDF3F5"/>',
         f'<rect x="{ins["ox"] - 6:.1f}" y="{ins["oy"] - 6:.1f}" width="{ins["w"] + 12:.1f}" height="{ins["h"] + 12:.1f}" rx="6" fill="#E3ECF0" stroke="{INK3}" stroke-width="1"/>',
         T(ins['ox'] - 2, ins['oy'] - 12, '오키나와 · 아마미 (같은 축척)', 10, 700, INK2, 'start', True)]
    for iso, p in m['pref'].items():
        f, s = fill(iso)
        o.append(f'<path d="{p["d"]}" fill="{f}" stroke="{s}" stroke-width=".6" stroke-linejoin="round"/>')
    return w, h, o


def sake_map():
    def fill(iso):
        if iso in PROD:
            v = PROD[iso][1]
            for lim, c, _ in PROD_BINS:
                if v >= lim:
                    return c, '#fff'
        return '#F3F1EA', '#C9C4B6'
    w, h, o = japan_base(fill)
    o.insert(0, f'<svg class="gmap nh-map" viewBox="0 0 {w} {h:.0f}" role="img" aria-label="니혼슈 제조량 지도(2024 주조연도, 20도 환산). '
             '효고 7만 7천 kL, 교토 4만 3천 kL, 니가타 2만 5천 kL 순. 번호는 이 페이지에 나오는 양조장.">')
    for iso, (n, v) in PROD.items():
        if v >= 15000:
            x, y = NG['japan']['pref'][iso]['c']
            dx, dy = {'JP-28': (-30, 22), 'JP-26': (16, -30), 'JP-15': (-36, -26), 'JP-11': (30, 14)}.get(iso, (0, 0))
            o.append(T(x + dx, y + dy, n, 11.5, 800, INK, 'middle', True))
    for n, name, co, pref, lon, lat, d in BREW:
        x, y = P('japan', lon, lat)
        off = {7: (-12, 8), 8: (6, 14), 2: (-12, -6), 3: (10, 8), 6: (6, -12)}.get(n, (0, 0))
        if off != (0, 0):
            o.append(f'<line x1="{x:.1f}" y1="{y:.1f}" x2="{x + off[0]:.1f}" y2="{y + off[1]:.1f}" stroke="{INK}" stroke-width=".8"/>')
        o.append(badge(x + off[0], y + off[1], n, SHO, 8))
    o.append('</svg>')
    return ''.join(o)


def gi_map():
    pref = {g[4]: g for g in GI_SAKE if g[3] == 'pref'}
    unk = {g[4]: g for g in GI_SAKE if g[3] == 'unk'}

    def fill(iso):
        if iso in pref:
            return GI_C, '#fff'
        if iso in unk:
            return GI_S, '#B98AAE'
        return '#F3F1EA', '#C9C4B6'
    w, h, o = japan_base(fill)
    o.insert(0, f'<svg class="gmap nh-map" viewBox="0 0 {w} {h:.0f}" role="img" aria-label="청주의 지리적 표시 지도. 현 전체가 지정된 곳은 진하게, '
             '시나 지역 단위는 점으로. 니혼슈라는 이름 자체도 일본 전체를 범위로 한 지리적 표시.">')
    for n, name, when, kind, where, d in GI_SAKE:
        if kind == 'local':
            x, y = P('japan', *where)
            off = {3: (8, 16), 17: (6, -16), 4: (-16, -8), 16: (-14, 8), 18: (12, -10)}.get(n, (0, 0))
        else:
            x, y = NG['japan']['pref'][where]['c']
            off = {10: (6, 14), 13: (0, 0)}.get(n, (0, 0))
        if off != (0, 0):
            o.append(f'<line x1="{x:.1f}" y1="{y:.1f}" x2="{x + off[0]:.1f}" y2="{y + off[1]:.1f}" stroke="{INK}" stroke-width=".8"/>')
        if kind == 'unk':
            o.append(f'<circle cx="{x + off[0]:.1f}" cy="{y + off[1]:.1f}" r="8.5" fill="#fff" stroke="{GI_C}" stroke-width="2"/>'
                     + T(x + off[0], y + off[1] + 3.4, str(n), 9.2, 700, GI_C, 'middle', False, MONO))
        else:
            o.append(badge(x + off[0], y + off[1], n, INK if kind == 'pref' else GI_C, 8.5))
    o.append('</svg>')
    return ''.join(o)


# ── 09 본격소주 지도 ─────────────────────────────────────
SHIP = {'JP-45': ('미야자키', 138558), 'JP-46': ('가고시마', 105427), 'JP-44': ('오이타', 89763), 'JP-43': ('구마모토', 13468),
        'JP-40': ('후쿠오카', 11765), 'JP-41': ('사가', 3431), 'JP-42': ('나가사키', 2866)}
SHIP_BINS = [(80000, '#B65E33', '8만 kL 이상'), (10000, '#E0A27E', '1만~8만'), (0, '#F4D9C8', '1만 미만')]

PRODUCTS = [  # (번호, 이름, 원료, 회사, 곳, lon, lat, 한 줄)
    (1, '구로키리시마(黒霧島)', '고구마', '기리시마슈조(霧島酒造)', '미야자키 미야코노조', 131.06, 31.72, '1998년 발매. 고가네센간, 국산 쌀 코지, 흑국, 25%'),
    (2, '이이치코(いいちこ)', '보리', '산와슈루이(三和酒類)', '오이타 우사', 131.35, 33.53, '1979년 발매. 이름은 오이타 북부 사투리로 "좋아요"'),
    (3, '니카이도 · 깃초무(吉四六)', '보리', '니카이도슈조(二階堂酒造)', '오이타 히지', 131.53, 33.37, '1866년 창업. 1973년 일본 첫 보리 100% 소주'),
    (4, '햐쿠넨노코도쿠(百年の孤独)', '보리', '구로키혼텐(黒木本店)', '미야자키 다카나베', 131.50, 32.13, '보리와 보리 코지, 40%'),
    (5, '하쿠타케(白岳)', '쌀', '다카하시슈조(高橋酒造)', '구마모토 히토요시', 130.76, 32.21, '1900년 창업한 구마 소주 양조장'),
    (6, '운카이(雲海)', '메밀', '운카이슈조(雲海酒造)', '미야자키 고카세', 131.19, 32.68, '1973년 10월, 일본 첫 메밀 소주'),
    (7, '모리이조(森伊蔵)', '고구마', '모리이조슈조', '가고시마 다루미즈', 130.70, 31.49, '마오, 무라오와 묶어 「3M」으로 부르기도 함(2차 출처)'),
    (8, '무라오(村尾)', '고구마', '무라오슈조', '가고시마 사쓰마센다이', 130.30, 31.81, '국세청 지도에는 「사쓰마차야」로 등재'),
    (9, '마오(魔王)', '고구마', '시라타마조조(白玉醸造)', '가고시마 긴코', 130.80, 31.24, '1904년 창업. 「3M」의 하나(2차 출처)'),
    (10, '사토노아케보노(里の曙)', '흑당', '마치다슈조(町田酒造)', '아마미오시마 다쓰고', 129.58, 28.41, '흑당소주'),
    (11, '아사히(朝日)', '흑당', '아사히슈조', '기카이지마', 129.95, 28.32, '흑당소주'),
    (12, '미타케(三岳)', '고구마', '미타케슈조', '야쿠시마', 130.53, 30.35, '야쿠시마의 양조장'),
]
MAT = {'고구마': '#8A3B78', '보리': '#C9A227', '쌀': '#B8892E', '메밀': '#6B5B3A', '흑당': '#3A2A1E'}


def kyushu_map():
    m = NG['kyushu']
    w, h = m['proj']['w'], m['proj']['h']
    iz = m['inset']

    def fill(iso):
        if iso in SHIP:
            v = SHIP[iso][1]
            for lim, c, _ in SHIP_BINS:
                if v >= lim:
                    return c
        return '#F3F1EA'
    o = [f'<svg class="gmap nh-map" viewBox="0 0 {w} {h:.0f}" role="img" aria-label="규슈와 아마미, 오키나와의 본격소주 지도. 색은 2018년도 현별 출하량: '
         '미야자키, 가고시마, 오이타 순. 굵은 선은 지리적 표시 다섯 곳: 사쓰마, 이키, 구마, 류큐, 도쿄시마자케(이즈 제도, 오른쪽 상자). '
         '아마미 제도는 흑당소주를 만들 수 있는 유일한 곳. 번호는 이 페이지에 나오는 소주.">',
         f'<rect width="{w}" height="{h:.0f}" fill="#EDF3F5"/>',
         f'<path d="{m["ctx"]}" fill="#ECE9E0" stroke="#D8D4C8" stroke-width=".6"/>']
    for iso, p in m['pref'].items():
        if iso == 'JP-46':
            o.append(f'<path d="{m["satsuma"]["d"]}" fill="{fill(iso)}" stroke="#fff" stroke-width=".8" stroke-linejoin="round"/>')
            o.append(f'<path d="{m["amami"]["d"]}" fill="#E7D7C8" stroke="#fff" stroke-width=".6"/>')
        elif iso == 'JP-47':
            o.append(f'<path d="{p["d"]}" fill="{AWA_S}" stroke="#fff" stroke-width=".6"/>')
        else:
            o.append(f'<path d="{p["d"]}" fill="{fill(iso)}" stroke="#fff" stroke-width=".8" stroke-linejoin="round"/>')
    # 지리적 표시 테두리
    o.append(f'<path d="{m["satsuma"]["d"]}" fill="none" stroke="{SHO}" stroke-width="2.4" stroke-linejoin="round"/>')
    o.append(f'<path d="{m["iki"]["d"]}" fill="{SHO}" stroke="{SHO}" stroke-width="2"/>')
    o.append(f'<path d="{m["pref"]["JP-47"]["d"]}" fill="none" stroke="{AWA}" stroke-width="2"/>')
    o.append(f'<path d="{m["amami"]["d"]}" fill="none" stroke="#3A2A1E" stroke-width="1.6" stroke-dasharray="3 2"/>')
    kx, ky = P('kyushu', 130.76, 32.21)
    o.append(f'<circle cx="{kx:.1f}" cy="{ky:.1f}" r="15" fill="{SHO}" fill-opacity=".18" stroke="{SHO}" stroke-width="2.2"/>')
    # 이즈 상자
    o.append(f'<rect x="{iz["ox"] - 8:.1f}" y="{iz["oy"] - 8:.1f}" width="{iz["w"] + 16:.1f}" height="{iz["h"] + 16:.1f}" rx="6" fill="#E3ECF0" stroke="{INK3}"/>')
    o.append(f'<path d="{m["izu"]["d"]}" fill="{SHO}" stroke="{SHO}" stroke-width="1.4"/>')
    o.append(T(iz['ox'] + iz['w'] / 2, iz['oy'] + iz['h'] + 24, '이즈 제도', 10.5, 800, INK, 'middle', True))
    o.append(T(iz['ox'] + iz['w'] / 2, iz['oy'] + iz['h'] + 37, '(도쿄도, 축척 다름)', 9.5, 600, INK2, 'middle', True))
    labs = [(131.0, 33.25, '오이타', 0), (131.25, 32.35, '미야자키', 0), (130.75, 32.68, '구마모토', 0), (130.62, 33.55, '후쿠오카', 0),
            (130.0, 33.33, '사가', 0), (129.95, 32.85, '나가사키', 0), (130.45, 31.42, '가고시마', 0)]
    for lon, lat, t, _ in labs:
        x, y = P('kyushu', lon, lat)
        o.append(T(x, y, t, 11, 700, INK2, 'middle', True))
    gil = [(130.18, 31.05, '사쓰마 GI', SHO, 'end'), (129.62, 33.95, '이키 GI', SHO, 'end'), (130.95, 32.02, '구마 GI', SHO, 'start'),
           (128.4, 26.5, '류큐 GI(오키나와)', AWA, 'start'), (128.95, 28.75, '아마미: 흑당소주', '#3A2A1E', 'end')]
    for lon, lat, t, c, a in gil:
        x, y = P('kyushu', lon, lat)
        o.append(T(x, y, t, 12, 800, c, a, True))
    for n, name, mat, co, where, lon, lat, d in PRODUCTS:
        x, y = P('kyushu', lon, lat)
        off = {2: (10, -8), 3: (12, 8), 5: (0, 0), 7: (10, 6), 9: (8, 12), 8: (-12, -2)}.get(n, (0, 0))
        if off != (0, 0):
            o.append(f'<line x1="{x:.1f}" y1="{y:.1f}" x2="{x + off[0]:.1f}" y2="{y + off[1]:.1f}" stroke="{INK}" stroke-width=".8"/>')
        o.append(badge(x + off[0], y + off[1], n, MAT[mat], 8))
    o.append('</svg>')
    return ''.join(o)


# ── 10 아와모리의 시쓰기 ─────────────────────────────────
def shitsugi_svg():
    W, H = 680, 200
    o = [f'<svg class="nh-svg scroll" viewBox="0 0 {W} {H}" role="img" aria-label="시쓰기. 가장 오래된 항아리에서 마신 만큼 두 번째로 오래된 술을, '
         '그 자리는 세 번째 술로 차례로 채워 넣는 방식. 맨 끝에는 새 술.">']
    labels = [('가장 오래된 술', AWA), ('두 번째', '#3C8E9E'), ('세 번째', '#6FAAB5'), ('새 술', '#A9CDD4')]
    for i, (t, c) in enumerate(labels):
        cx = 90 + i * 168
        o.append(f'<path d="M{cx - 22},48 h44 v8 q30,10 32,46 q2,40 -24,58 h-60 q-26,-18 -24,-58 q2,-36 32,-46 z" fill="{c}" stroke="{INK}" stroke-width="1.6" stroke-linejoin="round"/>')
        o.append(f'<rect x="{cx - 26}" y="40" width="52" height="10" rx="3" fill="#6B4E2E" stroke="{INK}" stroke-width="1.2"/>')
        o.append(T(cx, 186, t, 12.5, 800, INK, 'middle', False))
        if i < 3:
            x1, x2 = cx + 128, cx + 46
            o.append(f'<path d="M{x1},96 C{x1 - 20},70 {x2 + 20},70 {x2 + 4},92" fill="none" stroke="{INK}" stroke-width="1.6"/>'
                     f'<path d="M{x2 + 4},92 l-2,-11 l9,6 z" fill="{INK}"/>')
            o.append(T((x1 + x2) / 2, 66, '마신 만큼 채움', 10.5, 700, INK2, 'middle', True))
    o.append(T(90, 22, '↑ 마시는 항아리', 11, 800, AWA, 'middle', False))
    o.append('</svg>')
    return ''.join(o)


# ── 11 숫자 ─────────────────────────────────────────────
SAKE_VOL = [(1970, 1601), (1975, 1747), (1980, 1473), (1985, 1355), (2023, 387)]
SHO_VOL = [(1970, 53), (1985, 260), (2000, 357), (2004, 534), (2007, 569), (2014, 477), (2023, 360), (2024, 353)]


def volume_svg():
    W, H = 700, 300
    L, R, Tp, B = 56, W - 30, 44, H - 40
    X = lambda y: L + (y - 1968) / (2026 - 1968) * (R - L)
    Y = lambda v: B - v / 1800 * (B - Tp)
    o = [f'<svg class="nh-svg scroll" viewBox="0 0 {W} {H}" role="img" aria-label="과세 수량의 변화, 단위 천 kL. 청주는 1975년 174만 7천 kL에서 2023년 38만 7천 kL로. '
         '단식 증류 소주는 1970년 5만 3천 kL에서 2007년 56만 9천 kL로 가장 많았다가 2024년 35만 3천 kL.">']
    for v in range(0, 1801, 300):
        o.append(f'<line x1="{L}" x2="{R}" y1="{Y(v):.1f}" y2="{Y(v):.1f}" stroke="{RULE}"/>')
        o.append(T(L - 8, Y(v) + 4, num(v), 10.5, 500, INK3, 'end', False, MONO))
    for y in (1970, 1980, 1990, 2000, 2010, 2020):
        o.append(T(X(y), B + 18, str(y), 10.5, 500, INK3, 'middle', False, MONO))
    for pts, c, name in ((SAKE_VOL, SAKE, '청주'), (SHO_VOL, SHO, '단식 증류 소주')):
        for (y1, v1), (y2, v2) in zip(pts, pts[1:]):
            dash = ' stroke-dasharray="5 5"' if y2 - y1 > 10 else ''
            o.append(f'<line x1="{X(y1):.1f}" y1="{Y(v1):.1f}" x2="{X(y2):.1f}" y2="{Y(v2):.1f}" stroke="{c}" stroke-width="2.4"{dash}/>')
        for y, v in pts:
            o.append(f'<circle cx="{X(y):.1f}" cy="{Y(v):.1f}" r="4.2" fill="#fff" stroke="{c}" stroke-width="2.2"/>')
    o.append(T(X(1975), Y(1747) - 12, '1975년 1,747', 11.5, 800, SAKE, 'middle', True))
    o.append(T(X(2023) - 6, Y(387) - 12, '2023년 387', 11.5, 800, SAKE, 'end', True))
    o.append(T(X(2007), Y(569) - 12, '2007년 569 (최고)', 11.5, 800, SHO, 'middle', True))
    o.append(T(X(2024) + 4, Y(353) + 22, '2024년 353', 11.5, 800, SHO, 'end', True))
    o.append(T(X(1970) + 6, Y(53) - 10, '1970년 53', 11, 700, SHO, 'start', True))
    o.append(tx(L, 12, '천 kL · 국세국과 세관분 합계', 10.5, 600, INK2))
    lx = R - 210
    o.append(f'<line x1="{lx}" x2="{lx + 22}" y1="40" y2="40" stroke="{SAKE}" stroke-width="2.4"/>' + tx(lx + 28, 44, '청주', 11.5, 700, INK))
    o.append(f'<line x1="{lx + 80}" x2="{lx + 102}" y1="40" y2="40" stroke="{SHO}" stroke-width="2.4"/>' + tx(lx + 108, 44, '단식 증류 소주', 11.5, 700, INK))
    o.append('</svg>')
    return ''.join(o)


# ── 12 마시는 법 ─────────────────────────────────────────
def mix_svg():
    W, H = 680, 230
    cups = [('오유와리 6:4', [(4, '뜨거운 물', '#F1E6D6'), (6, '소주', '#E6C9A8')], '25% 소주면 약 15%', '물을 먼저, 소주를 나중에'),
            ('오유와리 4:6', [(6, '뜨거운 물', '#F1E6D6'), (4, '소주', '#E6C9A8')], '약 10%', '요즘 더 묽게 마시는 쪽'),
            ('탄산와리 4:6', [(4, '소주', '#E6C9A8'), (6, '탄산수', '#DCEBF2')], '약 10%', '얼음에 탄산수를 바로 붓지 않기'),
            ('미즈와리', [(5, '소주', '#E6C9A8'), (5, '물', '#E3EEF5')], '', '얼음 → 소주 → 젓고 → 물')]
    o = [f'<svg class="nh-svg scroll" viewBox="0 0 {W} {H}" role="img" aria-label="본격소주 타는 법. 오유와리 소주 6 대 뜨거운 물 4, 25% 소주면 약 15%. '
         '4 대 6이면 약 10%. 탄산와리 4 대 6. 미즈와리는 얼음, 소주, 물 순서.">']
    for i, (name, parts, res, tip) in enumerate(cups):
        cx = 85 + i * 170
        top, bot, wt, wb = 40, 150, 76, 58
        y = bot
        tot = sum(p[0] for p in parts)
        for j, (n, lab, c) in enumerate(parts):
            hh = (bot - top - 10) * n / tot
            def wid(yy):
                return wb + (wt - wb) * (bot - yy) / (bot - top)
            y2 = y - hh
            o.append(f'<path d="M{cx - wid(y) / 2:.1f},{y:.1f} L{cx - wid(y2) / 2:.1f},{y2:.1f} L{cx + wid(y2) / 2:.1f},{y2:.1f} L{cx + wid(y) / 2:.1f},{y:.1f} Z" fill="{c}"/>')
            o.append(T(cx, (y + y2) / 2 + 4, f'{lab} {n}', 10.5, 700, INK, 'middle', False))
            y = y2
        o.append(f'<path d="M{cx - wt / 2},{top} L{cx - wb / 2},{bot} L{cx + wb / 2},{bot} L{cx + wt / 2},{top}" fill="none" stroke="{INK}" stroke-width="1.8" stroke-linejoin="round"/>')
        o.append(T(cx, 22, name, 12.5, 800, SHO, 'middle', False))
        if res:
            o.append(T(cx, 174, res, 11.5, 800, INK, 'middle', False))
        o.append(T(cx, 194 if res else 178, tip, 10, 600, INK2, 'middle', False))
    o.append('</svg>')
    return ''.join(o)


# ── 첫 화면 카드 그림 ────────────────────────────────────
def nihonshu_art(W=640, H=300):
    """큰 술병, 도쿠리와 잔, 구로조카, 볏단. 직접 그린 그림. 로고 없음."""
    g = 262
    o = [f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="쪽빛 라벨의 큰 술병, 흰 도쿠리와 작은 잔 둘, 검은 질그릇 주전자 구로조카와 소주잔, 볏단 그림">']
    o.append(f'<line x1="10" y1="{g}" x2="{W - 10}" y2="{g}" stroke="{INK}" stroke-width="2"/>')
    # 볏단
    for k in range(9):
        x = 46 + k * 5
        o.append(f'<path d="M{x},{g} C{x - 2},{g - 60} {x + 8 - k * 2},{g - 120} {x + 18 - k * 3},{g - 150}" fill="none" stroke="#B8892E" stroke-width="2.2"/>')
    o.append(f'<path d="M40,{g - 70} q26,-8 52,0" fill="none" stroke="#6B4E2E" stroke-width="4" stroke-linecap="round"/>')
    for k in range(7):
        o.append(f'<ellipse cx="{58 + k * 7 - 12}" cy="{g - 150 - (k % 3) * 6}" rx="3.2" ry="6" fill="#D9B45A" transform="rotate({-20 + k * 7} {58 + k * 7 - 12} {g - 150})"/>')
    # 큰 병(一升瓶 모양)
    bx = 168
    o.append(f'<path d="M{bx - 9},{g - 230} h18 v40 c0,16 28,22 28,48 v{126} q0,8 -8,8 h-58 q-8,0 -8,-8 v-126 c0,-26 28,-32 28,-48 z" '
             f'fill="#3E5A3A" stroke="{INK}" stroke-width="1.8" stroke-linejoin="round"/>')
    o.append(f'<rect x="{bx - 11}" y="{g - 238}" width="22" height="14" rx="3" fill="{SAKE}" stroke="{INK}" stroke-width="1.4"/>')
    o.append(f'<rect x="{bx - 26}" y="{g - 128}" width="52" height="82" rx="3" fill="#FBF8EF" stroke="{INK}" stroke-width="1.4"/>')
    o.append(f'<rect x="{bx - 26}" y="{g - 128}" width="52" height="14" fill="{SAKE}"/>')
    o.append(f'<circle cx="{bx}" cy="{g - 80}" r="15" fill="none" stroke="{SAKE}" stroke-width="2.4"/>')
    o.append(f'<line x1="{bx - 7}" y1="{g - 160}" x2="{bx - 7}" y2="{g - 140}" stroke="#fff" stroke-opacity=".45" stroke-width="2" stroke-linecap="round"/>')
    # 도쿠리
    tx_ = 290
    o.append(f'<path d="M{tx_ - 8},{g - 130} q-4,6 0,12 c2,10 -34,28 -34,72 q0,46 42,46 q42,0 42,-46 c0,-44 -36,-62 -34,-72 q4,-6 0,-12 z" '
             f'fill="#F7F4EC" stroke="{INK}" stroke-width="1.8" stroke-linejoin="round"/>')
    o.append(f'<path d="M{tx_ - 36},{g - 60} q36,14 72,0" fill="none" stroke="{SAKE}" stroke-width="5"/>')
    for cx in (352, 392):
        o.append(f'<path d="M{cx - 17},{g - 26} h34 l-6,22 q-1,4 -5,4 h-12 q-4,0 -5,-4 z" fill="#F7F4EC" stroke="{INK}" stroke-width="1.6"/>')
        o.append(f'<ellipse cx="{cx}" cy="{g - 26}" rx="17" ry="4" fill="#EAD9A4" stroke="{INK}" stroke-width="1.2"/>')
        o.append(f'<circle cx="{cx}" cy="{g - 13}" r="5" fill="none" stroke="{SAKE}" stroke-width="1.6"/>')
    # 구로조카
    kx = 512
    o.append(f'<path d="M{kx - 62},{g - 22} q0,-58 62,-60 q62,2 62,60 q0,22 -62,22 q-62,0 -62,-22 z" fill="#2A2522" stroke="{INK}" stroke-width="1.8"/>')
    o.append(f'<path d="M{kx + 56},{g - 46} q30,-6 40,-30" fill="none" stroke="#2A2522" stroke-width="9" stroke-linecap="round"/>')
    o.append(f'<ellipse cx="{kx}" cy="{g - 82}" rx="24" ry="6" fill="#3A3330" stroke="{INK}" stroke-width="1.4"/>')
    o.append(f'<circle cx="{kx}" cy="{g - 90}" r="6" fill="#3A3330" stroke="{INK}" stroke-width="1.4"/>')
    o.append(f'<path d="M{kx - 50},{g - 64} q50,-28 100,0" fill="none" stroke="#B89B6A" stroke-width="2.4"/>')
    o.append(f'<path d="M{kx - 30},{g - 66} q12,-30 30,-32" fill="none" stroke="#B89B6A" stroke-width="2.4"/>')
    o.append(f'<path d="M{kx + 30},{g - 66} q-12,-30 -30,-32" fill="none" stroke="#B89B6A" stroke-width="2.4"/>')
    o.append(f'<path d="M{W - 46},{g - 40} h28 l-3,38 q-.5,2 -3,2 h-16 q-2.5,0 -3,-2 z" fill="#E9DFCF" stroke="{INK}" stroke-width="1.6"/>')
    o.append('</svg>')
    return ''.join(o)


def ja(s):
    return f'<span lang="ja">{s}</span>'


def steps_html(items, color):
    return ('<ol class="nh-steps">' + ''.join(
        f'<li style="--c:{c or color}"><p class="n">{n}</p><h3>{h}</h3><p class="q">{q}</p><p>{d}</p></li>'
        for n, h, q, d, c in items) + '</ol>')


def body_html(home, sul_href, beer_href, wine_href, whisky_href):
    o = []
    # 01 두 갈래
    o.append(sec('01', 'map', '누룩 하나, 두 갈래',
                 '니혼슈와 본격소주의 출발점은 같음. 쌀·보리·고구마의 녹말을 곰팡이 <b>코지(麹)</b>로 당으로 바꾸고 효모로 발효. '
                 '니혼슈는 그 술을 <b>걸러서</b> 마시고, 본격소주와 아와모리는 <b>한 번 증류</b>해서 마시는 술.'))
    o.append('<p class="nh-one">니혼슈 = 쌀과 쌀 코지와 물로 빚어 <em>거른</em> 술.<br>'
             '본격소주 = 곡물·고구마와 그 코지로 빚어 <em>단식 증류기로 한 번</em> 내린 술.<br>'
             '아와모리 = <em>흑국</em> 쌀 코지와 물만으로 빚어 한 번 내린 오키나와의 술.</p>')
    o.append(flow([
        ('니혼슈', SAKE, ['정미', '씻기 · 불리기 · 찌기', '코지 약 2일', '주모', '삼단 담금', '모로미 약 3주', ('짜서 거르기', True), '화입 · 저장', '물로 15~16%']),
        ('본격소주', SHO, ['코지', '1차 모로미: 코지 · 물 · 효모', '2차 모로미: 찐 고구마나 곡물 · 물, 약 2주', ('단식 증류 한 번', True), '저장 · 블렌드', '대개 25%']),
        ('아와모리', AWA, ['흑국 쌀 코지', '전량 코지 담금: 물 · 효모, 약 2주', ('단식 증류 한 번', True), '30~40%', '3년 이상이면 구스(古酒)']),
    ]))
    o.append(chart('도수의 범위: 빚은 술과 내린 술', strength_svg(), '니혼슈는 발효만으로, 소주와 아와모리는 증류로',
                   '니혼슈 수치는 주류종합연구소 「청주 2」, 원주가 20%를 넘는다는 서술은 국세청 코지 보고서. 상한은 주세법 제3조(청주 22% 미만, 단식 증류 소주 45% 이하). '
                   '아와모리는 관광청 다국어 해설과 JETRO, 본격소주 시판 도수는 국세청 구마모토 국세국과 정부 홍보.'))
    o.append('<div class="g2">'
             + box('병행복발효(並行複発酵)', '코지가 녹말을 당으로 바꾸는 일과 효모가 당을 알코올로 바꾸는 일이 <b>한 통 안에서 동시에</b> 진행. 국세청 보고서가 꼽는 니혼슈만의 방식. '
                   '그 결과 원주가 20%를 넘어 증류하지 않은 술 가운데 가장 높은 도수라는 것이 같은 보고서의 설명.')
             + box('증류는 단 한 번', '본격소주와 아와모리는 단식 증류기로 <b>한 번만</b> 증류. 원료의 향과 맛을 살리는 방법이라는 것이 정부 홍보와 관광청 해설의 설명. '
                   '위스키 몰트처럼 두세 번 거듭 증류하지 않음.') + '</div>')
    o.append('</section>')

    # 02 코지
    o.append(sec('02', 'koji', '코지: 세 가지 곰팡이',
                 '코지는 찐 쌀이나 보리에 누룩곰팡이를 피운 것. 효소로 녹말을 포도당으로 바꾸고 효모에게 영양을 공급. '
                 '니혼슈는 <b>황국</b>, 소주와 아와모리는 <b>흑국</b>과 <b>백국</b>이 주인공.'))
    o.append(chart('황국 · 흑국 · 백국', koji_svg(), '찐 쌀알 위에 핀 곰팡이의 모양을 그린 그림',
                   '학명은 국세청 코지 보고서와 지리적 표시 「류큐」 생산 기준.'))
    o.append(cards([
        dict(no='KI · 黄麹', name='황국', color=KI, soft=KI_S, line='Aspergillus oryzae',
             desc='니혼슈와 미림의 코지. 2006년 일본양조학회가 코지균을 「국균(国菌)」으로 인정. 예전 본토 소주도 이 균을 썼지만 모로미가 잡균에 오염되어 썩는 일(腐造)이 잦았음.'),
        dict(no='KURO · 黒麹', name='흑국', color=KURO, soft=KURO_S, line='Aspergillus luchuensis',
             desc='오키나와 아와모리의 코지. <b>구연산</b>을 많이 만들어 잡균을 막고 효소 힘도 강해 알코올 수율이 높음. 황국보다 느리게 자라지만 높은 온도에 강함. '
                  '1910년 가고시마 세무감독국에 부임한 가와치 겐이치로(河内源一郎)와 간베 겐스케(神戸健輔)가 고구마소주에 보급.'),
        dict(no='SHIRO · 白麹', name='백국', color=SHIRO, soft=SHIRO_S, line='A. luchuensis mut. kawachii',
             desc='1918년 가와치 겐이치로가 흑국을 보관하다 흰 균총을 우연히 발견. 검은 포자가 작업복과 곳간을 검게 물들이지 않아 널리 퍼짐. 오늘날에는 제품을 다양하게 하려고 흑국도 다시 사용.'),
    ], cols=3))
    o.append('<div class="g2">'
             + box('구연산이 하는 일', '소주용 코지는 구연산을 많이 만듦(후쿠오카 국세국). 흑국의 구연산은 잡균을 막고, 효소 힘도 강해 알코올 수율을 높인다는 것이 국세청 보고서의 설명. '
                   '그 전 황국을 쓰던 본토 소주는 모로미가 썩는 일이 잦았음.')
             + box('유네스코 「전통적 주조」(2024)', '2024년 12월 4일(현지) 유네스코 무형문화유산 등재 결정. 이름은 <i lang="en">Traditional knowledge and skills of sake-making with koji mold in Japan</i>. '
                   '도지와 구라비토가 코지균으로 빚는 기술로, 니혼슈·소주·아와모리·미림 등에 이어짐. 원형이 500년 이상 전에 확립되었다는 것이 국세청 설명.') + '</div>')
    o.append('</section>')

    # 03 니혼슈 만드는 순서
    o.append(sec('03', 'brew', '니혼슈를 빚는 여덟 단계',
                 '국세청 공정도의 흐름: 현미 → 정미 → 씻기·불리기·찌기 → 코지와 주모 → 모로미 → 짜서 거르기 → 여과·물 맞추기·저장·화입·병입. 숫자는 주류종합연구소 「청주 2」 기준.'))
    o.append(steps_html([
        ('01 · ' + ja('精米'), '정미', '쌀을 깎아 겉을 버림', '정미비율 70% 백미 1 kg에 현미 <b>1.4 kg 남짓</b>. 하쿠쓰루는 야마다니시키를 35%까지.', None),
        ('02 · ' + ja('洗米・浸漬・蒸米'), '씻기 · 불리기 · 찌기', '원료 처리', '물을 머금는 양을 시간으로 재는 <b>한정 흡수</b>, 오차 약 1% 이내.', None),
        ('03 · ' + ja('製麹'), '코지 만들기', '약 2일', '첫날 도코(床), 둘째 날 다나(棚). 보통 <b>43~45시간</b>에 완성.', KI),
        ('04 · ' + ja('酒母'), '주모', '효모를 키우는 밑술', '<b>젖산</b>으로 잡균을 막는 것이 핵심. 기모토 4주, 속양은 약 2주 단축.', None),
        ('05 · ' + ja('三段仕込み'), '삼단 담금', '나흘에 세 번', '첫날 소에(添), 둘째 날 쉬는 오도리(踊り), 셋째 날 나카(仲), 넷째 날 도메(留).', None),
        ('06 · ' + ja('もろみ'), '모로미', '10~18℃, 약 3주', '약 1주 뒤 왕성, 약 3주 뒤 잠잠. 마칠 때 알코올 <b>약 18~20%</b>.', None),
        ('07 · ' + ja('上槽'), '짜서 거르기', '술과 술지게미로', '낮은 온도, 지나친 압력과 <b>공기 접촉을 피하는</b> 공정. 법의 정의 「거른 것(こしたもの)」이 이 단계.', None),
        ('08 · ' + ja('火入れ・割水'), '화입 · 물 맞추기', '60~70℃, 보통 두 번', '저장 전과 병입 전후 두 번 가열 살균. 물을 더해 <b>15~16%</b>로.', None),
    ], SAKE))
    o.append(chart('주모의 세 가지 방식', table(['방식', '젖산은 어디서', '기간', '처음'], [
        [f'기모토 {ja("生酛")}', '젖산균이 스스로 늘어나며 만듦. 야마오로시(山卸) 작업 포함', ('약 4주', 'n'), '나라 쇼랴쿠지의 보다이센(菩提泉)이 젖산 발효를 먼저 하는 주모의 원형(국세청)'],
        [f'야마하이 {ja("山廃")}', '기모토와 같음. 야마오로시만 생략', ('기모토와 비슷', 'n'), '1909년 가기(嘉儀) 등이 고안'],
        [f'속양 {ja("速醸")}', '만들어 둔 양조용 젖산을 넣음', ('약 2주 짧음 (하쿠쓰루 약 10일)', 'n'), '1910년 에다 가마지로(江田鎌治郎) 고안. 지금의 주류'],
    ], minw=640), '기모토 계열은 젖산균이, 속양은 사람이 젖산을 준비',
        '기간은 주류종합연구소, 연도는 「생물공학」 96권 12호(2018) 「生酛の歴史と未来」, 쇼랴쿠지는 국세청 코지 보고서와 나라현 공업기술센터 보고. '
        '아라마사(新政)는 전 제품을 기모토 계열로 빚고 양조용 젖산을 쓰지 않음(일본양조협회 인터뷰).'))
    o.append('</section>')

    # 04 정미비율과 여덟 이름
    o.append(sec('04', 'grade', '정미비율과 여덟 가지 이름',
                 '라벨의 「긴조」 「준마이」는 1989년 11월 국세청 고시 제8호 「청주의 제법 품질 표시 기준」이 정한 <b>특정명칭(特定名称)</b>. 1990년 4월부터 적용. '
                 '가르는 기준은 두 가지: <b>얼마나 깎았나</b>(정미비율)와 <b>양조 알코올을 넣었나</b>.'))
    o.append(chart('정미비율: 남긴 쌀의 무게', polish_svg(), '현미 무게에 대한 백미 무게의 비율. 숫자가 작을수록 많이 깎은 쌀',
                   '그림의 크기는 무게에 비례하도록 지름을 세제곱근으로 줄임. 정의는 고시 원문, 35%는 하쿠쓰루 「일본주가 되기까지」.'))
    o.append(chart('특정명칭 여덟 가지', table(['정미비율', '쌀 · 쌀 코지만 (준마이 계열)', '양조 알코올을 더함 (백미 무게의 10% 이하)'], [
        ['50% 이하', f'<b>준마이 다이긴조</b> {ja("純米大吟醸酒")}', f'<b>다이긴조</b> {ja("大吟醸酒")}'],
        ['60% 이하', f'<b>준마이 긴조</b> {ja("純米吟醸酒")}', f'<b>긴조</b> {ja("吟醸酒")}'],
        ['60% 이하 또는 특별한 제조 방법', f'<b>도쿠베쓰 준마이</b> {ja("特別純米酒")}', f'<b>도쿠베쓰 혼조조</b> {ja("特別本醸造酒")}'],
        ['70% 이하', '없음', f'<b>혼조조</b> {ja("本醸造酒")}'],
        ['규정 없음', f'<b>준마이</b> {ja("純米酒")}', '없음'],
    ], cls='nh-grid', minw=600), '모두 코지 쌀 15% 이상, 농산물 검사 3등 이상의 현미',
        '긴조 계열은 「긴조즈쿠리(吟醸造り)」로 빚고 고유의 향과 맛이 있어야 함. 특별한 제조 방법으로 도쿠베쓰를 붙일 때는 그 설명을 라벨에 표시. '
        '양조 알코올은 녹말이나 당 원료를 발효·증류한 알코올로 합성 알코올이 아님(도쿄 국세국). 특정명칭이 아닌 술은 흔히 보통주로 부름.'))
    o.append('<div class="g2">'
             + box('2004년의 변화', '준마이에도 원래 「정미비율 70% 이하」 요건이 있었음. 2003년 개정으로 삭제, 2004년 1월 1일 시행. 그래서 지금 준마이의 정미비율은 <b>규정 없음</b>.')
             + box('급별 제도(1943~1992)', '특급·1급·2급처럼 세금 등급으로 술을 나누던 제도. 1943년 1~4급으로 시작해 전후 특급·1급·2급. 특정명칭 분류 도입에 따라 1992년 폐지(국세청 세무대학교 자료).') + '</div>')
    o.append(chart('라벨에 적을 수 있는 말', table(['표시', '뜻'], [
        [f'나마자케 {ja("生酒")}', '만든 뒤 한 번도 가열하지 않은 술'],
        [f'나마초조슈 {ja("生貯蔵酒")}', '가열하지 않고 저장했다가 출하 때 가열한 술'],
        [f'기잇폰 {ja("生一本")}', '한 제조장에서만 빚은 준마이'],
        [f'겐슈 {ja("原酒")}', '물을 더해 도수를 맞추지 않은 술. 1% 미만의 물 조정은 인정(도쿄 국세국)'],
        [f'다루자케 {ja("樽酒")}', '나무통에 저장해 나무 향이 밴 술'],
        ['저장 연수', '1년 이상 저장한 술에, 1년 미만은 버린 햇수'],
        ['쓸 수 없는 말', '「최고」 「제일」 「대표」처럼 업계 최상급을 뜻하는 말, 관공서 납품을 내세우는 말'],
    ], minw=480), '국세청 「청주의 제법 품질 표시 기준」 개요',
        '「고슈(古酒)」라는 낱말 자체의 법적 정의는 이 페이지를 만들 때 고시에서 찾지 못함. 고시에 있는 것은 저장 연수 표시 규정.'))
    o.append(blend([
        ('니혼슈(주세법)', '짜낸 원주에 물을 타 도수를 맞추는 것이 보통(대개 15~16%). 다른 제조장이나 다른 회사의 준마이를 섞으면 「기잇폰」 표시는 불가. 큰 회사가 작은 양조장의 술을 사서 섞어 자기 상표로 파는 거래도 널리 있음',
         '쌀·쌀 코지·물 말고 더할 수 있는 것은 알코올, 소주, 포도당 같은 당류, 유기산, 아미노산염, 청주. 이것들의 무게 합계가 쌀(코지 쌀 포함) 무게의 50% 이하'),
        ('특정명칭', '', '준마이는 쌀·쌀 코지·물만. 혼조조와 긴조는 양조 알코올을 백미 무게의 10% 이하. 당류·유기산은 특정명칭의 원료에 없음, 그런 술은 특정명칭 밖의 술'),
    ], '주세법 3조 7호와 시행령 2조(e-Gov 법령 데이터), 국세청 해석 통달, 「청주의 제법 품질 표시 기준」, 국세청 주조 공정도와 연구 자료, 도쿄 국세국 「お酒のABC」.'))
    o.append('</section>')

    # 05 쌀 · 물 · 효모
    o.append(sec('05', 'rice', '쌀 · 물 · 효모',
                 '술을 빚기 좋은 쌀이 <b>주조호적미(酒造好適米)</b>. 알이 크고 가운데 불투명한 <b>심백(心白)</b>이 있으며 무른 것이 보통(도쿄 국세국).'))
    o.append(chart('주조호적미의 품종 비중(2023년산)', share([('야마다니시키', 40, RICE), ('고햐쿠만고쿠', 20, '#D9B45A'), ('미야마니시키', 5, '#9C8A5A'), ('그 밖', 35, '#E8E2D2')]),
                   '%, 농림수산성', '생산이 많은 현은 효고, 니가타, 오카야마, 나가노, 아키타 순(2023년산 추계, 농림수산성 「aff」 2025년 2월호).'))
    o.append(cards([
        dict(no='1936 · 兵庫', name='야마다니시키(山田錦)', color=RICE, soft=RICE_S, line='효고현이 키운 술쌀',
             desc='야마다보(山田穂)와 단칸와타리부네(短稈渡船)를 교배, 1936년 이름이 붙어 효고현 장려 품종. 효고현 출하 약 1만 6,031톤으로 전국의 <b>57%</b>(2022년산).'),
        dict(no='1859 · 岡山', name='오마치(雄町)', color='#A46A2A', soft='#F8EDE0', line='여러 술쌀의 조상',
             desc='1859년 무렵 농부 기시모토 진조(岸本甚造)가 호키 다이센 참배 길에 이삭 두 개를 가져와 오카야마 오마치 마을에서 키움. '
                  '야마다니시키와 고햐쿠만고쿠의 조상(오카야마현).'),
        dict(no='1840 · 西宮', name='미야미즈(宮水)', color=WATER, soft='#E5F0F8', line='나다 술의 물',
             desc='1840년 니시노미야에서 발견된 우물물. 인(リン) 약 2.7 mg/L, 우물 깊이 4~5 m(국세청 보고서). 나다는 에도로 들어가는 술의 절반 안팎을 차지(고베시 자료).'),
    ], cols=3))
    o.append(chart('협회 효모: 향을 정하는 효모', table(['효모', '나온 곳', '일본양조협회의 설명'], [
        ['6호', '아라마사(新政, 아키타)', '담려(淡麗)한 술에 알맞음, 향은 약간 낮고 부드러움'],
        ['7호', '마스미(真澄, 나가노 스와) · 1946년', '화려한 향, 긴조와 보통 양조에 두루'],
        ['9호', '', '짧은 모로미로 화려한 향과 높은 긴조향'],
        ['10호', '', '저온 장기 모로미, 산이 적고 긴조향이 높음'],
    ], minw=520), '양조시험소가 고른 균주를 일본양조협회가 배포',
        '6호에서 10호까지는 공통 조상에서 나왔고 지금은 7호 계열이 주류(주류종합연구소). 가장 오래된 6호는 90년 가까이 쓰이는 중. '
        '6호 1930년, 9호 1953년이라는 연도는 잡지 기사에서만 보여 표에서 뺌. 7호 1946년은 미야사카 양조 공식 연혁.'))
    o.append('</section>')

    # 06 맛의 지표와 온도
    o.append(sec('06', 'taste', '맛을 읽는 숫자와 온도',
                 '라벨의 <b>니혼슈도(日本酒度)</b>는 비중으로 재는 단맛과 드라이함의 눈금. 더 정확하게 하려고 주류종합연구소가 포도당과 산도를 함께 보는 <b>감신(甘辛) 4단계</b>를 제안.'))
    o.append('<div class="g2">'
             + box('니혼슈도 = 1443 ÷ S − 1443', 'S는 15℃의 비중. 당이 많아 무거우면 마이너스(단맛 쪽), 가벼우면 플러스(드라이 쪽). '
                   '다만 산이 많으면 같은 니혼슈도라도 더 드라이하게 느낌. 「어디까지나 대략의 기준」이라는 것이 주류종합연구소의 단서.')
             + box('산도와 아미노산도', '산도는 술 10 mL를 0.1 N 수산화나트륨으로 중화할 때 든 mL 수. 아미노산도는 같은 술을 중화한 뒤 포르말린을 넣고 다시 적정한 mL 수(국세청 소정 분석법). '
                   '아미노산도와 감칠맛의 관계는 공식 문장으로 찾지 못해 적지 않음.') + '</div>')
    o.append(chart('감신 4단계', av_svg(), '주류종합연구소가 일본주조조합중앙회의 의뢰로 제안한 표시',
                   'G는 포도당(g/100 mL), A는 산도. 같은 자료가 1974년 사토 등의 감신·농담 방식을 흔히 보는 「니혼슈도 × 산도」 도표의 원형으로 소개.'))
    o.append(chart('온도마다 다른 이름', temp_svg(), '차게 셋, 데워서 여섯',
                   '도쿄 국세국 「일본주(청주)에 관한 것」. 데운 술의 온도는 「무렵(近辺)」으로 적힌 대략의 값, 도비키리칸만 55℃ 이상. 페이지 표기는 「熱燗」이 아닌 「あつ燗」.'))
    o.append('</section>')

    # 07 니혼슈의 지도
    brew_nl = numlist([(n, SHO, f'{name}', f'{co} · {pref}. {d}') for n, name, co, pref, lon, lat, d in BREW])
    o.append(sec('07', 'sakemap', '니혼슈의 지도',
                 '2024 주조연도에 실제로 청주를 빚은 곳은 <b>1,104곳</b>. 그해 제조량(20% 환산) 28만 5,636 kL 가운데 특정명칭주가 13만 535 kL로 <b>약 46%</b>(국세청 「청주의 제조 상황」).'))
    o.append(mapbox(sake_map(), side=brew_nl, below=legend([(t, c) for _, c, t in PROD_BINS] + [('이 페이지의 양조장', SHO)])
                    + '<p class="map-cap">현별 제조량 상위 10곳만 색칠(20% 환산, 2024 주조연도). 효고와 교토의 큰 몫은 나다(고베·니시노미야)와 후시미의 대형 양조장. '
                      '이에이(而今, 기야쇼 주조)는 미에현의 양조장이지만 소재 시를 확인하지 못해 지도에서 뺌.</p>'))
    o.append(chart('현별 제조량 상위 10곳', hbar([(n, v, SAKE if v >= 15000 else '#7891BC') for n, v in sorted(PROD.values(), key=lambda x: -x[1])], unit=' kL', lw='5.2em'),
                   '2024 주조연도, 20% 환산', '국세청 표에서 확인한 현만 비교. 모든 현을 다 맞춰 보지는 못함. 제조장 수는 니가타 77곳, 나가노 67곳, 효고 56곳. 효고는 일본 청주의 약 30%(고베 세관).'))
    gi_nl = numlist([(n, INK if k == 'pref' else (GI_C if k == 'local' else '#B98AAE'), f'{name}', f'{when} · {d}') for n, name, when, k, w, d in GI_SAKE])
    o.append(mapbox(gi_map(), side=gi_nl, below=legend([('현 전체가 범위', GI_C), ('2025년 10월 지정, 범위 미확인', GI_S)])
                    + '<p class="map-cap">국세청 「주류의 지리적 표시 일람」. 「니혼슈」라는 이름 자체가 2015년 12월 25일 일본 전체를 범위로 지정된 GI: 국내산 쌀과 쌀 코지로 일본 안에서 빚은 청주만 「日本酒」 표시 가능. '
                      '청주 GI는 이것까지 23건. 기후, 이가, 아키타, 후쿠시마(현 전체)라는 GI는 없음.</p>'))
    o.append('</section>')

    # 08 본격소주
    o.append(sec('08', 'shochu', '본격소주: 법이 정한 이름',
                 '일본 주세법은 소주를 증류기로 나눔. 연속식 증류기로 내린 술은 <b>연속식 증류 소주</b>(36% 미만), 그 밖의 증류기로 내린 술은 <b>단식 증류 소주</b>(45% 이하). '
                 '2006년 5월 1일 개정 전 이름은 각각 소주 갑류와 을류.'))
    o.append(box('본격소주의 코지(麹)란', '찐 쌀이나 보리, 고구마에 <b>누룩곰팡이(코지균)</b>를 피운 것. 곰팡이는 코지균, 그 균이 자란 곡물이 코지(일본 정부 홍보지). '
                 '술덧 속에서 코지의 효소가 녹말을 당으로 바꾸고, 같은 자리에서 효모가 그 당을 알코올로 바꿈(후쿠오카 국세국). '
                 '소주용 코지균은 <b>구연산</b>을 많이 만들어 잡균을 막음. 그래서 본격소주와 아와모리는 주로 <b>흑국</b>과 <b>백국</b>, 니혼슈는 <b>황국</b>. '
                 '백국 소주는 맛이 부드럽다는 평, 흑국은 제품을 다양하게 하려고 다시 쓰는 흐름(국세청 코지균 보고서). 곰팡이 세 가지의 그림은 <a href="#koji">02 코지</a>.'))
    o.append(chart('「본격소주」라고 적을 수 있는 원료', table(['구분', '원료', '본격소주 표시'], [
        ['イ', '곡류나 고구마 같은 서류(芋類), 그 코지, 물', '가능'],
        ['ロ', '곡류 코지와 물', '가능'],
        ['ハ', '청주 지게미와 물, 또는 지게미 · 쌀 · 쌀 코지 · 물', '가능'],
        ['ニ', '분밀하지 않은 설탕(흑당), 쌀 코지, 물', '가능. 다만 아마미(오시마 세무서 관할)에서만'],
        ['ホ', 'イ의 원료에 국세청장관이 지정한 물품을 더한 것. 지정 물품 무게가 곡류·서류와 그 코지의 무게를 넘지 않을 것', '가능. 지정 물품은 49가지(2006년 고시 제10호)'],
        ['ヘ', '그 밖의 단식 증류 소주(당류 등을 더할 수 있음)', '불가'],
    ], minw=600), '주세법 제3조 제10호 イ~ヘ',
        '조문은 국세청 표시 해설과 도쿄 국세국 해설, 조문 전재본으로 대조. e-Gov 원문은 이 페이지를 만들 때 열지 못함. JETRO는 지정 물품을 「약 50가지」로 소개.'))
    o.append('<div class="g2">'
             + box('섞으면 본격이 아님(2002)', '2002년 국세청 통달 개정: 을류와 갑류를 섞은 소주는 <b>섞은 양과 상관없이</b> 「본격소주」 표시 불가. 다만 「본격소주」라는 말이 언제 처음 쓰였는지는 확인하지 못함.')
             + box('흑당소주는 아마미에서만', '흑당을 단식 증류 소주 원료로 쓰는 일은 가고시마현 오시마 세무서 관할(아마미 제도)에서만 인정. 1953년 아마미가 본토에 복귀할 때 특례로 허가, 흑당과 쌀 코지를 함께 쓰는 것이 조건. '
                   '아마미 흑당소주 양조장 25곳 가운데 10곳이 아마미오시마(관광청 해설).') + '</div>')
    o.append(blend([
        ('단식 증류 소주', '그해 빚은 술을 그대로 팔지 않고 전년도부터 숙성한 원주와 섞어 출하(도쿄 국세국). 연속식(옛 갑류)과 섞으면 섞은 양과 상관없이 「본격소주」 표시 불가',
         '증류 뒤 설탕, 주석산·구연산, 정해진 착색료를 조금 더할 수 있음. 엑스분 2도 미만, 색이나 향을 입히는 정도는 안 됨. 이렇게 더한 술은 위 표의 ヘ, 곧 본격소주 아님'),
        ('아와모리', '', '흑국 쌀 코지와 물만. 물 말고 다른 물품을 더한 것은 아와모리가 아님'),
    ], '주세법 3조 10호 ヘ와 시행령 3조의2·4조의2(e-Gov 법령 데이터), 국세청 「주류 표시 설명 사항」(2026. 10.).'))
    o.append(steps_html([
        ('01', '코지', '쌀 · 보리 · 고구마', '흑국이나 백국 코지가 <b>구연산</b>을 만들어 잡균을 막음. 제국 약 2일(사쓰마).', SHO),
        ('02', '1차 모로미', '코지 · 물 · 효모', '니혼슈의 주모에 해당. 효모를 충분히 키우는 단계.', SHO),
        ('03', '2차 모로미', '약 2주', '큰 탱크로 옮겨 <b>찐 고구마나 곡물</b>과 물을 더함. 1903년 무렵 가고시마 시내에서 쓰이기 시작한 이차 담금.', SHO),
        ('04', '증류', '단식 증류 한 번', '상압이면 원료의 맛이 진하게, 감압이면 가볍게. 1960년대 후반 스테인리스 증류기, 1972년 무렵 감압 증류기 도입.', SHO),
    ], SHO))
    o.append(cards([
        dict(no='常圧', name='상압 증류', color=SHO, soft=SHO_S, line='예부터의 방법',
             desc='보통 기압에서 끓여 내림. 원료 본래의 풍미를 즐기는 방식. 고구마소주는 상압이 주류. 구마 소주는 전통적으로 나무 통 모양 증류기와 숯불로 상압 증류.'),
        dict(no='減圧', name='감압 증류', color='#C9A27E', soft='#FBF3EC', line='새로운 기법',
             desc='증류기 안 기압을 낮춰 낮은 온도에서 증류. 입에 닿는 맛이 가벼운 소주. 보리소주는 근래 감압 증류나 이온 교환 수지로 향을 가볍게 한 것이 주류(도쿄 국세국).'),
    ], cols=2))
    o.append('</section>')

    # 09 본격소주의 지도
    prod_nl = numlist([(n, MAT[m], name, f'{m} · {co}, {w}. {d}') for n, name, m, co, w, lon, lat, d in PRODUCTS])
    o.append(sec('09', 'shochumap', '본격소주의 지도',
                 '본격소주는 규슈의 술. 2018년도 국세청 조사(후쿠오카·구마모토 국세국 관내, 오키나와 제외)에서 출하량 1위는 <b>미야자키</b>, 양조장 수 1위는 <b>가고시마</b>(263곳 가운데 106곳).'))
    o.append(mapbox(kyushu_map(), side=prod_nl, below=legend([(t, c) for _, c, t in SHIP_BINS] + [('류큐(아와모리)', AWA_S), ('아마미 흑당소주', '#E7D7C8')])
                    + legend([(f'{m}', c) for m, c in MAT.items()])
                    + '<p class="map-cap">색은 2018년도 현별 과세 출하량. 굵은 테두리는 증류주의 지리적 표시 다섯 곳: 사쓰마(가고시마, 아마미 제외), 이키(나가사키현 이키시), 구마(구마모토현 구마군과 히토요시시), 류큐(오키나와현), '
                      '도쿄시마자케(이즈 제도 8개 정촌). 번호 색은 원료. 아와모리 양조장 소재지는 확인하지 못해 번호를 붙이지 않음.</p>'))
    o.append('<div class="g2">'
             + chart('원료별 출하 비중(2018년도)', share([('고구마', 53.7, MAT['고구마']), ('보리', 38.2, MAT['보리']), ('쌀', 3.9, MAT['쌀']), ('흑당', 2.0, MAT['흑당']), ('메밀', 1.8, MAT['메밀']), ('그 밖', 0.5, '#D8D2C4')], d=1),
                     '%, 오키나와 아와모리 제외', '국세청 「단식 증류 소주 제조업의 개황」(2018년도 조사).')
             + chart('현별 과세 출하량(2018년도)', hbar([(n, v, SHO if v >= 80000 else '#E0A27E') for n, v in sorted(SHIP.values(), key=lambda x: -x[1])], unit=' kL', lw='5.2em'),
                     '같은 조사', '미야자키 13만 8,558 kL로 37.9%. 미야자키가 가고시마를 처음 앞선 것은 2014 주조연도 고구마소주 출하라는 보도(J-CAST, 2015).') + '</div>')
    o.append(chart('증류주의 지리적 표시 다섯 곳', table(['이름', '지정', '정해진 것'], [
        ['이키(壱岐)', '1995.6.30', '곡류는 보리만, 코지는 쌀 코지만, 코지와 보리 약 1 : 2. 이키시 안의 물. 「보리소주 발상지」'],
        ['구마(球磨)', '1995.6.30', '국내산 쌀과 쌀 코지만. 구마군 · 히토요시시 안의 물(구마강 수계의 연수)'],
        ['류큐(琉球)', '1995.6.30', '흑국 쌀 코지와 물만, 전량 코지 담금. 오키나와현 안에서 발효 · 증류 · 저장. 3년 이상이면 구스'],
        ['사쓰마(薩摩)', '2005.12.22', '가고시마(아마미 제외)에서 거둔 고구마만. 코지는 쌀이나 가고시마산 고구마. 현 안의 물'],
        ['도쿄시마자케(東京島酒)', '2024.3.13', '코지는 <b>보리만</b>, 원주와 제품은 상온 저장. 1853년 하치조지마 유배인 단소 쇼에몬(丹宗庄右衛門)이 고구마소주 증류법을 전함'],
    ], minw=560), '국세청 「주류의 지리적 표시 일람」과 각 생산 기준', 'JETRO는 이키 · 구마 · 사쓰마 · 류큐를 WTO의 지리적 표시 대상으로 서술.'))
    o.append('</section>')

    # 10 아와모리
    o.append(sec('10', 'awamori', '아와모리와 구스(古酒)',
                 '아와모리는 <b>흑국 쌀 코지와 물만으로</b> 전량을 한 번에 담가 한 번 증류한 오키나와의 술(JETRO). 쌀은 대부분 알이 긴 <b>인디카 타이 쌀</b>. 왜 타이 쌀인지는 확인한 자료에 설명이 없음.'))
    o.append(chart('시쓰기(仕次ぎ): 오래된 술을 이어 가는 법', shitsugi_svg(), '오래된 술을 마신 만큼 다음 해의 술을 차례로 채워 넣는 방식(JETRO)',
                   '지금 남아 있는 가장 오래된 구스는 150년 된 것으로 전해짐(JETRO). 전쟁 전에는 약 200년 된 것도 있었고 류큐 왕국은 슈리성에 구스를 두고 책봉사 접대에 사용(관광청 해설).'))
    o.append('<div class="g2">'
             + box('구스라는 이름의 규칙', '3년 이상 저장한 아와모리가 구스(古酒). 공정경쟁규약 개정으로 2013년 10월 10일부터 <b>전량(100%)</b>이 3년 이상이어야 구스 표시, 2015년 8월 1일 완전 적용. '
                   '전에는 3년 이상 술이 절반을 넘으면 가능. 섞은 술의 연수 표시는 <b>가장 어린 술</b> 기준(류큐신보, 관광청 해설).')
             + box('어디서 왔나: 정설과 다른 설', '국세청 도쿄 국세국은 15세기 중엽 시암(지금의 타이)에서 전해졌다는 것을 정설로 소개. 관광청 해설은 타이 기원설이 한때 유력했지만 중국 푸젠성을 지목하는 연구도 있어 기원은 완전히 밝혀지지 않았다고 설명. '
                   '「아와모리」라는 이름은 1671년 류큐 국왕이 에도 막부에 보낸 헌상품 목록에 처음 등장(JETRO).') + '</div>')
    o.append(cards([
        dict(no='STEP', name='빚기', color=AWA, soft=AWA_S, line='전량 코지 담금',
             desc='쌀 전부를 흑국 코지로 만들고 물과 효모를 더해 약 2주 발효. 소주처럼 찐 원료를 나중에 더하지 않음.'),
        dict(no='STILL', name='내리기', color=AWA, soft=AWA_S, line='한 번, 약 50%',
             desc='보통 한 번만 증류. 증류 직후 약 50%, 저장 전 약 30~40%로 조정(관광청 해설). 일반 제품 30~40%(JETRO).'),
        dict(no='NOW', name='오늘의 아와모리', color=AWA, soft=AWA_S, line='46곳과 조합 1곳',
             desc='JETRO 기준 양조장 46곳과 협동조합 1곳. 물 · 얼음 · 탄산 · 뜨거운 물에 타서 마심.'),
    ], cols=3))
    o.append('</section>')

    # 11 숫자
    o.append(sec('11', 'numbers', '숫자로 보는 흐름',
                 '일본 안에서 청주는 반세기 동안 4분의 1 아래로 줄었고, 본격소주는 2000년대에 정점을 찍은 뒤 내려오는 중. 대신 청주는 <b>수출</b>이 커지는 중.'))
    o.append(chart('과세 수량의 변화', volume_svg(), '청주와 단식 증류 소주, 천 kL',
                   '국세청 「주류의 시오리」 2025 과세 수량 추이(5년 간격 표라 사이 연도는 점선)와 농림수산성 자료. 소비량에서 청주의 몫은 1970년 약 31.3%, 1989년 약 15.7%, 2023년 약 5.0%(표 수치로 계산). '
                   '소주 전체 출하가 청주를 앞선 해는 2003년(JETRO). 청주가 1973년에 가장 많았다는 이야기는 연도별 표를 확인하지 못해 그리지 않음.'))
    o.append('<div class="g2">'
             + chart('청주 수출액', hbar([(str(y), v / 100, SAKE if y != 2022 else '#1E3358') for y, v in
                                     [(2016, 15581), (2019, 23412), (2020, 24141), (2021, 40178), (2022, 47489), (2023, 41063), (2024, 43456), (2025, 45879)]], unit='억 엔', lw='3.4em'),
                     '억 엔', '국세청 「주류의 시오리」 2026. 최고는 2022년 474.9억 엔. 2025년 458.8억 엔, 수량 3만 3,549 kL, 수출처 81개 나라·지역으로 최다.')
             + chart('2025년 수출처 상위 5곳', table(['나라 · 지역', '금액(백만 엔)', '수량(kL)'], [
                 ['중국', ('13,304', 'n'), ('6,660', 'n')],
                 ['미국', ('11,045', 'n'), ('7,720', 'n')],
                 ['홍콩', ('4,824', 'n'), ('2,030', 'n')],
                 ['<mark>한국</mark>', ('<mark>4,395</mark>', 'n'), ('<mark>5,483</mark>', 'n')],
                 ['대만', ('2,698', 'n'), ('3,035', 'n')],
             ], minw=320), '고베 세관', '2025년 금액 1위가 미국에서 중국으로 바뀜. 한국은 금액 4위, 수량 3위로 한 병의 값이 낮은 시장. 국세청과 업계 집계의 증가율은 5.6%와 5.5%로 조금 다름.') + '</div>')
    o.append('</section>')

    # 12 마시는 법
    o.append(sec('12', 'drink', '마시는 법',
                 '니혼슈는 온도로, 본격소주는 무엇을 얼마나 타느냐로 맛이 바뀜. 가고시마에서는 저녁 반주를 「다레야메(だれやめ)」라 부르고 오유와리를 권함(정부 홍보).'))
    o.append(chart('본격소주에 타는 비율', mix_svg(), '소주 : 뜨거운 물(또는 탄산수)',
                   '6 : 4가 주류였지만 요즘은 더 묽게 마시는 사람이 늘었다는 것이 「소주의 과학」(현대비즈니스 발췌)의 설명, 4 : 6은 한 양조장의 평소 방식(사라이). '
                   '도수 계산은 @DIME. 마시기 좋은 온도 40~45℃. 2025년 구마모토 국세국 감평회에 탄산와리 부문이 새로 생겼고 출품 다수가 25% 소주 1 : 2(완성 8%대).'))
    o.append(table(['마시는 법', '어떻게'], [
        ['오유와리 ' + ja('お湯割り'), '<b>뜨거운 물을 먼저</b>, 소주를 나중에. 대류로 저절로 섞임. 물 온도는 자료마다 75~85℃로 다름'],
        ['마에와리 ' + ja('前割り'), '전날 좋아하는 비율로 타서 하룻밤 재움. 놀랄 만큼 부드러워진다는 것이 가고시마현 홍보지의 설명'],
        ['구로조카 ' + ja('黒ぢょか'), '마에와리를 데우는 검은 질그릇 주전자. 「데워서 즐기는」 가고시마의 음주 문화'],
        ['미즈와리 ' + ja('水割り'), '얼음 → 소주 → 몇 번 젓고 → 물은 마지막'],
        ['록 ' + ja('ロック'), '도수 높은 원주를 천천히. 원료의 풍미를 즐기는 방법(JETRO)'],
        ['니혼슈 칸자케 ' + ja('燗酒'), '30℃ 히나타칸부터 55℃ 이상 도비키리칸까지 다섯 칸 간격의 이름(06 구역)'],
    ], minw=480))
    o.append('</section>')

    # 13 연표
    o.append(sec('13', 'history', '연표', '같은 코지에서 갈라진 두 술의 역사를 한 줄로.'))
    o.append(timeline([
        ('나라 시대', '조슈시(造酒司)', '시대 후반, 조정에 술 빚는 관청'),
        ('무로마치', '쇼랴쿠지의 보다이센', '젖산 발효를 먼저 하는 주모의 원형. 본격적인 술집(酒屋) 등장'),
        ('15세기', '류큐의 증류 술', '15세기 중엽 전래가 정설(도쿄 국세국), 15세기 말까지 생산 시작(관광청)'),
        ('1671', '「아와모리」라는 이름', '류큐 국왕의 헌상품 목록에 처음'),
        ('1730', '다루카이센(樽廻船)', '술만 싣는 배가 나다의 술을 에도로'),
        ('1840', '미야미즈 발견', '니시노미야의 물'),
        ('1853', '하치조지마의 고구마소주', '유배인 단소 쇼에몬이 증류법을 전함'),
        ('1886', '「나다고고」라는 이름', '주조조합에서'),
        ('1903', '이차 담금', '이 무렵 가고시마 시내에서, 코지와 물로 먼저 효모를 키우는 방식'),
        ('1904', '양조시험소', '대장성 양조시험소 설립. 지금의 주류종합연구소'),
        ('1907 · 1911', '품평회와 신주감평회', '전국 청주 품평회, 전국 신주 감평회 시작'),
        ('1909 · 1910', '야마하이와 속양', '주모를 짧고 안정되게'),
        ('1910', '흑국을 고구마소주에', '가와치 겐이치로와 간베 겐스케'),
        ('1918', '백국 발견', '흑국을 보관하다 흰 균총'),
        ('1936', '야마다니시키', '이름이 붙고 효고현 장려 품종'),
        ('1943', '급별 제도', '1992년 폐지'),
        ('1946', '협회 7호 효모', '마스미의 곳간에서'),
        ('1953', '아마미 흑당소주', '본토 복귀 때 특례'),
        ('1972', '감압 증류', '이 무렵 도입. 가벼운 소주의 시작'),
        ('1973', '보리 100%와 메밀', '니카이도의 보리 100% 소주, 10월 운카이의 메밀 소주'),
        ('1975', '청주 과세 수량 174만 7천 kL', '5년 간격 표에서 가장 많은 해'),
        ('1979', '이이치코', '산와슈루이, 오이타 우사'),
        ('1987', '11월 1일', '본격소주 · 아와모리의 날'),
        ('1989 · 1990', '특정명칭', '고시 제8호, 이듬해 4월 적용'),
        ('1995', '이키 · 구마 · 류큐 GI', '같은 날 지정. 양조시험소는 히가시히로시마로'),
        ('1998', '구로키리시마', '기리시마 주조, 미야자키 미야코노조'),
        ('2004', '준마이 정미 요건 삭제', '1월 1일 시행'),
        ('2005', '하쿠산 · 사쓰마 GI', '12월 22일 같은 날'),
        ('2006', '국균 · 소주 이름 변경', '코지균이 국균으로, 소주 갑·을류가 연속식·단식으로'),
        ('2007', '단식 소주 최고', '과세 수량 56만 9천 kL'),
        ('2015', 'GI 「니혼슈」', '12월 25일. 아와모리 구스 100% 규칙 완전 적용(8월 1일)'),
        ('2022', '청주 수출 최고', '474.9억 엔'),
        ('2024', '유네스코 「전통적 주조」', '12월 4일(현지). 도쿄시마자케 GI(3월)'),
        ('2025', '수출처 81곳', '교토 · 돗토리 · 후쿠오카 청주 GI(10월)'),
    ], SAKE))
    o.append('</section>')

    # 14 이어지는 이야기
    o.append(sec('14', 'next', '이어지는 이야기', '니혼슈는 「술이란 무엇인가」 나무의 곡식 줄기에 달린 발효주, 본격소주와 아와모리는 그 술을 내린 증류주.'))
    o.append(f'<div class="nh-next"><a href="{sul_href}" style="--c:#9A4A22"><p class="k">01 · 주제의 뿌리</p><h3>술이란 무엇인가</h3>'
             '<p>당화, 발효, 증류, 숙성. 니혼슈와 소주가 달린 나무 전체.</p></a>'
             f'<a href="{beer_href}" style="--c:#A8701A"><p class="k">같은 곡식 줄기의 발효주</p><h3>맥주저장창고</h3>'
             '<p>코지 대신 맥아의 효소로 당을 만드는 술.</p></a>'
             f'<a href="{whisky_href}" style="--c:#8A5A1E"><p class="k">곡물을 내린 또 하나의 술</p><h3>위스키의 풍미</h3>'
             '<p>한 번이 아니라 두세 번 증류하고 나무통에서 익히는 술.</p></a></div>')
    o.append('</section>')
    return ''.join(o)


SOURCES = [   # (제목, 주소) — 열어 읽은 자료만 적는다. 니혼슈 조사와 소주 조사의 출처에서 겹치는 것 제외.
    ('「清酒の製法品質表示基準」の概要｜国税庁', 'https://www.nta.go.jp/taxes/sake/hyoji/seishu/gaiyo/02.htm'),
    ('酒税法における酒類の分類及び定義（国税庁 Q&A）', 'https://www.nta.go.jp/taxes/sake/qa/01/01.pdf'),
    ('酒税法第3条（Wikibooks, 조문 전재）', 'https://ja.wikibooks.org/wiki/%E9%85%92%E7%A8%8E%E6%B3%95%E7%AC%AC3%E6%9D%A1'),
    ('酒税法（昭和28年法律第6号, 제정 당시）｜衆議院', 'https://www.shugiin.go.jp/internet/itdb_housei.nsf/html/houritsu/01519530228006.htm'),
    ('お酒の地理的表示（GI）パンフレット｜国税庁', 'https://www.nta.go.jp/publication/pamph/sake/gi.pdf'),
    ('酒のしおり 2025 地理的表示（2025年6月末現在）｜国税庁', 'https://www.nta.go.jp/taxes/sake/shiori-gaikyo/shiori/2025/pdf/0017-5.pdf'),
    ('酒類の地理的表示一覧｜国税庁', 'https://www.nta.go.jp/taxes/sake/hyoji/chiri/ichiran.htm'),
    ('日本酒（清酒）に関するもの｜東京国税局', 'https://www.nta.go.jp/about/organization/tokyo/sake/abc/abc-sake.htm'),
    ('清酒の製法品質表示基準を定める件（国税庁告示第8号）｜国税庁', 'https://www.nta.go.jp/law/kokuji/891122/02.htm'),
    ('酒のしおり 2022 清酒製造工程図｜国税庁', 'https://www.nta.go.jp/taxes/sake/shiori-gaikyo/shiori/2022/pdf/010.pdf'),
    ('「日本の伝統的なこうじ菌を使った酒造り」調査報告（2021年7月）｜国税庁', 'https://WWW.NTA.GO.JP/taxes/sake/koujikin/pdf/0021012-102_01.pdf'),
    ('同 調査報告「2 日本酒の歴史」｜国税庁', 'https://WWW.NTA.GO.JP/taxes/sake/koujikin/pdf/0021012-102_03.pdf'),
    ('国税庁所定分析法（日本酒度・酸度・アミノ酸度）｜国税庁', 'https://www.nta.go.jp/law/tsutatsu/kobetsu/sonota/070622/pdf/kokuzeityo-syoteibunsekihou.pdf'),
    ('火入れによる清酒の品質変化｜広島県', 'https://www.pref.hiroshima.lg.jp/soshiki/26/foodfaq10-5.html'),
    ('4 醸造試験所の創設（税務大学校 租税史料）｜国税庁', 'https://www.nta.go.jp/about/organization/ntc/sozei/tokubetsu/h21shiryoukan/05.htm'),
    ('4. 戦後の酒と酒税（税務大学校 租税史料特別展示）｜国税庁', 'https://www.nta.go.jp/about/organization/ntc/sozei/tokubetsu/h22shiryoukan/05.htm'),
    ('お酒のはなし【特集：清酒２】（改訂版）｜酒類総合研究所', 'https://www.nrib.go.jp/sake/story/pdf/SeishuNo02.pdf'),
    ('お酒のはなし【特集：清酒１】｜酒類総合研究所', 'https://www.nrib.go.jp/sake/story/pdf/SeishuNo01.pdf'),
    ('酒販サポートニュース なんでもQ&A（日本酒度, 平成19年12月）｜酒類総合研究所', 'https://www.nrib.go.jp/sake/distributor/pdf/syu16.pdf'),
    ('清酒の甘辛区分表示について｜酒類総合研究所', 'https://www.nrib.go.jp/data/pdf/nrt/2005_1.pdf'),
    ('エヌリブ No.35「清酒酵母のなぞを探る」（2019）｜酒類総合研究所', 'https://www.nrib.go.jp/sake/nrib/pdf/NRIBNo35.pdf'),
    ('きょうかい酵母（清酒用）製品一覧｜日本醸造協会', 'https://www.jozo.or.jp/y62mxwe7/wp-content/pdf_uploads/yeast_seisyu_202608.pdf'),
    ('山田翼「生酛の歴史と未来」生物工学 96巻12号（2018）', 'https://www.sbj.or.jp/wp-content/uploads/file/sbj/9612/9612_yomoyama.pdf'),
    ('清酒の製造状況等について（令和6酒造年度分, 2026年1月）｜国税庁', 'https://www.nta.go.jp/taxes/sake/shiori-gaikyo/seizojokyo/2024/pdf/001.pdf'),
    ('酒のしおり 2025「7 酒類課税数量の推移（国税局分及び税関分の合計）」｜国税庁', 'https://www.nta.go.jp/taxes/sake/shiori-gaikyo/shiori/2025/pdf/0013-1.pdf'),
    ('酒のしおり 2025「8 酒類課税数量の推移（国税局分）」｜国税庁', 'https://www.nta.go.jp/taxes/sake/shiori-gaikyo/shiori/2025/pdf/0013-3.pdf'),
    ('酒のしおり 2025「12 酒類販売（消費）数量の推移」｜国税庁', 'https://www.nta.go.jp/taxes/sake/shiori-gaikyo/shiori/2025/pdf/0014-1.pdf'),
    ('酒のしおり 2025「14 酒類等製造免許場数の推移」｜国税庁', 'https://www.nta.go.jp/taxes/sake/shiori-gaikyo/shiori/2025/pdf/0015-1.pdf'),
    ('最近の日本産酒類の輸出動向について（2025年分）｜国税庁', 'https://www.nta.go.jp/taxes/sake/yushutsu/pdf/0026002-066.pdf'),
    ('酒のしおり 2026「最近の清酒の輸出動向」｜国税庁', 'https://www.nta.go.jp/taxes/sake/shiori-gaikyo/shiori/2026/pdf/36.pdf'),
    ('日本酒の輸出（2026年1月 トピックス）｜神戸税関', 'https://www.customs.go.jp/kobe/boueki/topix/r08/2026_1nihonshu.pdf'),
    ('日本酒輸出（日本酒造組合中央会まとめ）｜nippon.com Japan Data', 'https://www.nippon.com/ja/japan-data/h02706/'),
    ('酒類別の課税数量の推移（審議会資料）｜国税庁', 'https://www.nta.go.jp/about/council/sake/011219/shiryo/pdf/03.pdf'),
    ('兵庫の酒米｜兵庫県', 'https://web.pref.hyogo.lg.jp/nk12/af11_000000025.html'),
    ('おかやまの米｜岡山県', 'https://www.pref.okayama.lg.jp/page/detail-16018.html'),
    ('おいしい日本酒は、おいしいお米から（aff 2025年2月号）｜農林水産省', 'https://www.maff.go.jp/j/pr/aff/2502/spe1_02.html'),
    ('令和7年産米の農産物検査結果（速報値, 令和8年1月30日）｜農林水産省', 'https://www.maff.go.jp/j/seisan/syoryu/kensa/kome/attach/pdf/index-95.pdf'),
    ('「伝統的酒造り」のユネスコ無形文化遺産代表一覧表登録｜文化庁', 'https://www.bunka.go.jp/koho_hodo_oshirase/hodohappyo/94142301.html'),
    ('ユネスコ無形文化遺産登録「伝統的酒造り」｜国税庁', 'https://www.nta.go.jp/traditional_sake_making/index.htm'),
    ('日本酒・焼酎の国家戦略推進：「ENJOY JAPANESE KOKUSHU（國酒を楽しもう）」プロジェクトの立ち上げについて｜内閣官房 国家戦略室', 'https://www.cas.go.jp/jp/seisaku/npu/policy04/pdf/20120511/kokushu.pdf'),
    ('灘の酒造業（特集）｜神戸市', 'https://www.city.kobe.lg.jp/documents/60534/tokusyu-nadanosyuzogyo.pdf'),
    ('プロトプラスト融合による正暦寺酵母の改良（2000）｜奈良県工業技術センター', 'https://www.pref.nara.jp/secure/85036/www.pref.nara.jp_niit_publication_reseach_report_h12_08.pdf'),
    ('会社概要｜株式会社 獺祭', 'https://dassai.com/corp/'),
    ('「世界のDASSAI」へ！旭酒造から獺祭への社名変更…｜Walkerplus', 'https://www.walkerplus.com/article/1241606/'),
    ('沿革｜朝日酒造', 'https://www.asahi-shuzo.co.jp/company/history/'),
    ('会社概要｜八海山', 'https://www.hakkaisan.co.jp/company/about/'),
    ('月桂冠の創業｜月桂冠', 'https://www.gekkeikan.co.jp/enjoy/kyotofushimi/fushimi/fushimi03.html'),
    ('会社概要｜菊正宗酒造', 'https://www.kikumasamune.co.jp/profile/info.html'),
    ('会社概要｜白鶴酒造', 'https://www.hakutsuru.co.jp/corporate/gaiyo.html'),
    ('日本酒ができるまで｜白鶴酒造', 'https://www.hakutsuru.co.jp/enjoy/detail/20210622085005.html'),
    ('黒龍 二二〇｜黒龍酒造', 'https://www.kokuryu.co.jp/220th_anniversary'),
    ('真澄 蔵元 歴史｜宮坂醸造', 'https://www.masumi.co.jp/about/history/'),
    ('東北酒蔵マップ掲載酒類製造者一覧（清酒, 令和7年11月1日現在）｜仙台国税局', 'https://www.nta.go.jp/about/organization/sendai/sake/sakagura/seizo_ichiran/pdf/57_ja_01.pdf'),
    ('山形県 酒蔵マップ｜仙台国税局', 'https://www.nta.go.jp/about/organization/sendai/sake/sakagura/pdf/jpn/06_yas_j.pdf'),
    ('福井県酒造マップ｜金沢国税局', 'https://www.nta.go.jp/about/organization/kanazawa/sake/sakemap/pdf/jp_fukui.pdf'),
    ('三重県 酒蔵マップ｜名古屋国税局', 'https://www.nta.go.jp/about/organization/nagoya/sake/sakagura/pdf/21.pdf'),
    ('めっけもん（特産品）｜会津坂下町', 'https://www.town.aizubange.fukushima.jp/soshiki/29/329.html'),
    ('磯自慢酒造（公式）', 'https://www.isojiman-sake.jp/'),
    ('新政酒造株式会社 佐藤祐輔（いいかも）｜日本醸造協会', 'https://www.jozo.or.jp/iikamo/%E6%96%B0%E6%94%BF%E9%85%92%E9%80%A0%E6%A0%AA%E5%BC%8F%E4%BC%9A%E7%A4%BE%E4%BD%90%E8%97%A4%E7%A5%90%E8%BC%94/'),
    ('酵母の旅（잡지 기사 PDF, president.co.jp 게시）', 'https://www.president.co.jp/fileadmin/res/dan/pickup/koubonotabi/koubonotabi.pdf'),
    ('藤原朋子「山廃酛から分離した乳酸菌とその性質」（2011）｜広島県立総合技術研究所 食品工業技術センター', 'https://www.pref.hiroshima.lg.jp/uploaded/attachment/383573.pdf'),
    ('국세청 東京国税局「お酒のABC 焼酎」', 'https://www.nta.go.jp/about/organization/tokyo/sake/abc/abc-shochu.htm'),
    ('국세청 GI「薩摩」生産基準', 'https://www.nta.go.jp/taxes/sake/hyoji/chiri/180223_besshi04.htm'),
    ('국세청 GI「壱岐」生産基準', 'https://www.nta.go.jp/taxes/sake/hyoji/chiri/180223_besshi01.htm'),
    ('국세청 GI「球磨」生産基準', 'https://www.nta.go.jp/taxes/sake/hyoji/chiri/180223_besshi02.htm'),
    ('국세청 GI「琉球」生産基準', 'https://www.nta.go.jp/taxes/sake/hyoji/chiri/180223_besshi03.htm'),
    ('국세청 GI「東京島酒」生産基準', 'https://www.nta.go.jp/taxes/sake/hyoji/chiri/240313_tokyo_besshi01.htm'),
    ('국세청「酒のしおり」2025 (酒類の品目定義)', 'https://www.nta.go.jp/taxes/sake/shiori-gaikyo/shiori/2025/pdf/0009.pdf'),
    ('국세청「酒のしおり」2009', 'https://WWW.NTA.GO.JP/taxes/sake/shiori-gaikyo/shiori/2009/pdf/02.pdf'),
    ('국세청 酒税法等解釈通達 改正 新旧対照表(平成14年)', 'https://www.nta.go.jp/law/tsutatsu/kihon/sake/kaisei/021031/pdf/01.pdf'),
    ('東京税関「酒類の表示」', 'https://www.customs.go.jp/tokyo/sodan/sakerui_10.pdf'),
    ('국세청「酒のしおり」2017 (表示 例外表示·指定物品)', 'https://www.nta.go.jp/taxes/sake/shiori-gaikyo/shiori/2017/pdf/009.pdf'),
    ('국세청 法令解釈通達 改正 新旧対照表(平成18年, 第3条)', 'https://www.nta.go.jp/law/tsutatsu/kihon/sake/kaisei/060331/pdf/5014-03.pdf'),
    ('국세청「酒税法等の改正のあらまし（平成18年4月）」製造者向け', 'https://www.nta.go.jp/taxes/sake/senmonjoho/kaisei/aramashi2006/manufacture.pdf'),
    ('국세청 告示第9号(平成18年4月28日)', 'https://www.nta.go.jp/law/kokuji/060428/03.htm'),
    ('특허청 地域団体商標「奄美黒糖焼酎」', 'https://www.jpo.go.jp/system/trademark/gaiyo/chidan/shoukai/ichiran/5202680.html'),
    ('국토교통성 観光庁 多言語解説「黒糖焼酎」', 'https://www.mlit.go.jp/tagengo-db/R2-00860.html'),
    ('琉球新報「泡盛「古酒」表示 100％へ変更 完全適用15年8月」(2013.10.11)', 'https://ryukyushimpo.jp/news/prentry-213651.html'),
    ('국토교통성 多言語解説「沖縄の宝、古酒」', 'https://www.mlit.go.jp/tagengo-db/R1-01306.html'),
    ('국토교통성 多言語解説「泡盛の由来」', 'https://www.mlit.go.jp/tagengo-db/R1-01303.html'),
    ('국토교통성 多言語解説「泡盛の製造工程」', 'https://www.mlit.go.jp/tagengo-db/R1-01305.html'),
    ('JETRO「日本産食材ピックアップ 泡盛」', 'https://www.jetro.go.jp/industry/foods/item/pickup/awamori.html'),
    ('JETRO「日本産食材ピックアップ 本格焼酎」', 'https://www.jetro.go.jp/industry/foods/item/pickup/shochu.html'),
    ('국세청 福岡国税局 焼酎の製造法', 'https://www.nta.go.jp/about/organization/fukuoka/sake/seizouhou/pdf/03.pdf'),
    ('e-Gov 법령 데이터, 酒税法(3조 7호 청주, 10호 단식 증류 소주)', 'https://laws.e-gov.go.jp/api/1/lawdata/328AC0000000006'),
    ('e-Gov 법령 데이터, 酒税法施行令(2조 청주 원료, 3조의2·4조의2 소주에 더하는 물품)', 'https://laws.e-gov.go.jp/api/1/lawdata/337CO0000000097'),
    ('국세청 법령 해석 통달, 청주 원료 50% 판정', 'https://www.nta.go.jp/law/tsutatsu/kihon/sake/2-02.htm'),
    ('국세청 「청주의 제법 품질 표시 기준」 고시 본문', 'https://www.nta.go.jp/taxes/sake/hyoji/seishu/kokuji891122/03.htm'),
    ('국세청 酒のしおり 2022 제조 공정도(割水)', 'https://WWW.NTA.GO.JP/taxes/sake/shiori-gaikyo/shiori/2022/pdf/009.pdf'),
    ('국세청 「酒類の表示に関する説明事項」(본격소주·아와모리 표시)', 'https://www.nta.go.jp/taxes/sake/qa/11/pdf/022.pdf'),
    ('국세청 こうじ菌 자료「焼酎・泡盛の歴史」', 'https://WWW.NTA.GO.JP/taxes/sake/koujikin/pdf/0021012-102_04.pdf'),
    ('鹿児島県 広報誌(河内源一郎 관련)', 'https://www.pref.kagoshima.jp/aa02/kohokocho/kouhoushi/kohosi/gurakago/documents/26519_20120802144741-1.pdf'),
    ('국세청「単式蒸留焼酎製造業の概況（平成30年度調査分）」', 'https://www.nta.go.jp/taxes/sake/shiori-gaikyo/shochu/h30/pdf/gaiyo.pdf'),
    ('J-CAST ニュース「「焼酎王国」鹿児島が初の首位転落で大騒ぎ」(2015.9.22, 2차 출처)', 'https://www.j-cast.com/2015/09/22245679.html'),
    ('국세청 熊本国税局 特産品焼酎 免許 관련', 'https://www.nta.go.jp/about/organization/kumamoto/sake/tokusan/index.htm'),
    ('농림수산성 자료(焼酎 統計)', 'https://www.maff.go.jp/j/seisan/tokusan/imo/attach/pdf/r7shiryo-15.pdf'),
    ('국세청「酒のしおり」2025 酒類課税数量の推移', 'https://www.nta.go.jp/taxes/sake/shiori-gaikyo/shiori/2025/pdf/0013.pdf'),
    ('JETRO 宮崎 식품 카탈로그 霧島酒造', 'https://www.jetro.go.jp/ext_images/jetro/japan/miyazaki/miyazaki_network_food/catalog/ad_kirishima_jp.pdf'),
    ('グルメWatch(黒霧島 기사, 2차 출처)', 'https://gourmet.watch.impress.co.jp/docs/news/1346341.html'),
    ('ウォーカープラス「“下町のナポレオン”ってどういう意味?」(2차 출처)', 'https://www.walkerplus.com/article/1178405/'),
    ('雲海酒造 공식 沿革', 'https://www.unkai.co.jp/company/history'),
    ('3rd-in pedia「雲海酒造」(2차 출처)', 'https://pedia.3rd-in.co.jp/wiki/%E9%9B%B2%E6%B5%B7%E9%85%92%E9%80%A0'),
    ('JETRO 大分 酒蔵 소개「二階堂酒造」', 'https://www.jetro.go.jp/jetro/japan/oita/industry/brewery/nikaido_shuzou.html'),
    ('九州経済産業局 사례「高橋酒造」', 'https://www.kyushu.meti.go.jp/jirei/btoc/pdf/takahashi_1.pdf'),
    ('국세청 熊本国税局 大分県 酒蔵マップ', 'https://www.nta.go.jp/about/organization/kumamoto/sake/sakagura/pdf/oita/jp.pdf'),
    ('국세청 熊本国税局 鹿児島県 酒蔵マップ', 'https://www.nta.go.jp/about/organization/kumamoto/sake/sakagura/pdf/kagoshima/jp.pdf'),
    ('All About(3M 기사, 2차 출처)', 'https://allabout.co.jp/gm/gc/197588/'),
    ('黒木本店 공식 焼酎 페이지', 'https://www.kurokihonten.co.jp/shochu'),
    ('국세청 沖縄国税事務所 酒造所マップ', 'https://www.nta.go.jp/about/organization/okinawa/sake/sakagura/pdf/12190206_2.pdf'),
    ('鹿児島県 広報誌(飲み方)', 'https://www.pref.kagoshima.jp/aa02/kohokocho/kouhoushi/kohosi/gurakago/documents/41800_20141002102344-1.pdf'),
    ('鹿児島県 広報誌(焼酎文化·条例)', 'https://www.pref.kagoshima.jp/aa02/kohokocho/kouhoushi/kohosi/gurakago/documents/41800_20141002102315-1.pdf'),
    ('サライ.jp「焼酎蔵元の“ふだん”の飲み方」(2026.10.14, 2차 출처)', 'https://serai.jp/gourmet/1283786'),
    ('現代ビジネス(ブルーバックス『焼酎の科学』발췌, 鮫島吉廣·高峯和則, 2023.1.3)', 'https://gendai.media/articles/-/103665'),
    ('@DIME(お湯割り, 2020.12.12, 2차 출처)', 'https://dime.jp/genre/1040078/'),
    ('정부홍보 Highlighting Japan 2025년 3월(薩摩焼酎)', 'https://www.gov-online.go.jp/hlj/ja/march_2025/march_2025-05.html'),
    ('alic(農畜産業振興機構) かんしょ 자료', 'https://alic.go.jp/content/001296636.pdf'),
    ('alic「坂井健吉とコガネセンガン」(2010)', 'https://alic.go.jp/starch/japan/arekore/201002-01.html'),
    ('국토교통성 観光庁 多言語解説(球磨焼酎)', 'https://www.mlit.go.jp/tagengo-db/common/001653526.pdf'),
    ('국세청 熊本国税局「令和7年酒類鑑評会の結果」', 'https://www.nta.go.jp/about/organization/kumamoto/sake/kanpyo/r07/01.htm'),
    ('@DIME(焼酎の度数, 2023.3.10, 2차 출처)', 'https://dime.jp/genre/1554288/'),
    ('黒木本店 공식 톱 페이지(창업 明治18年)', 'https://www.kurokihonten.co.jp/'),
    ('Natural Earth: 지도의 현 경계(퍼블릭 도메인)', 'https://www.naturalearthdata.com/'),
]

TOC = [('map', '두 갈래', PC), ('koji', '코지', KI), ('brew', '빚는 순서', SAKE), ('grade', '정미비율 · 여덟 이름', '#4D689A'),
       ('rice', '쌀 · 물 · 효모', RICE), ('taste', '맛과 온도', '#A4402A'), ('sakemap', '니혼슈 지도', GI_C), ('shochu', '본격소주', SHO),
       ('shochumap', '소주 지도', '#B65E33'), ('awamori', '아와모리', AWA), ('numbers', '숫자', INK2), ('drink', '마시는 법', '#C97A0A'),
       ('history', '연표', INK), ('next', '이어지는 이야기', INK)]

CSS = r'''
.nh-one{margin:0 0 18px;padding:18px 22px;border-radius:14px;background:var(--ps);border:1px solid var(--pl);border-left:6px solid var(--pc);color:var(--ink);font-family:var(--serif);font-weight:800;font-size:clamp(1rem,1.7vw,1.14rem);letter-spacing:-.02em;line-height:1.65}
.nh-one em{font-style:normal;color:var(--pc)}
.nh-svg{display:block;width:100%;height:auto}
.nh-map{display:block;width:100%;height:auto}
.nh-steps{list-style:none;margin:16px 0;padding:0;display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:10px}
.nh-steps li{min-width:0;background:#fff;border:1px solid var(--rule);border-top:6px solid var(--c);border-radius:14px;padding:12px 13px 14px}
.nh-steps .n{margin:0;font-family:var(--mono);font-size:.72rem;font-weight:700;letter-spacing:.06em;color:var(--c)}
.nh-steps h3{margin:2px 0 0;font-family:var(--serif);font-weight:900;font-size:1.15rem;letter-spacing:-.03em;color:var(--c)}
.nh-steps .q{margin:2px 0 8px;font-size:.8rem;font-weight:700;color:var(--ink)}
.nh-steps p{margin:0;font-size:.84rem;line-height:1.55;color:var(--ink-2)}
.nh-steps p b{color:var(--ink)}
.nh-grid td{vertical-align:middle}
.nh-grid td span[lang=ja],.cmp span[lang=ja]{display:block;font-size:.78rem;font-weight:500;color:var(--ink-3)}
.nh-steps span[lang=ja]{font-weight:500}
.cmp mark{background:#FDE7A6;padding:0 3px;border-radius:3px}
.map-cap{margin:10px 0 0;font-size:.82rem;line-height:1.6;color:var(--ink-2)}
.nh-next{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px}
.nh-next a{display:block;background:#fff;border:1px solid var(--rule);border-left:8px solid var(--c);border-radius:16px;padding:18px 22px 20px;text-decoration:none;color:inherit;min-width:0}
.nh-next a:hover,.nh-next a:focus-visible{border-color:var(--c);outline:none;box-shadow:0 10px 26px rgba(23,25,27,.08)}
.nh-next .k{margin:0;font-family:var(--mono);font-size:.72rem;font-weight:700;letter-spacing:.12em;color:var(--c)}
.nh-next h3{margin:4px 0 6px;font-family:var(--serif);font-weight:900;font-size:1.3rem;letter-spacing:-.03em}
.nh-next p{margin:0;font-size:.88rem;color:var(--ink-2)}
@media (max-width:900px){.nh-steps{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media (max-width:760px){.nh-next{grid-template-columns:minmax(0,1fr)}}
@media (max-width:420px){.nh-steps{grid-template-columns:minmax(0,1fr)}}
'''


def build(home='../index.html', sul_href='../sul/index.html', beer_href='https://skda0228.github.io/beer/', wine_href='../wine/index.html',
          whisky_href='../whisky/index.html', baijiu_href=None):
    search = ('니혼슈와 본격소주. 욧빠라테 주제. 일본주(청주)와 본격소주, 아와모리: 주세법의 정의(청주 22% 미만, 단식 증류 소주 45% 이하), 코지 세 가지(황국, 흑국, 백국)와 구연산, '
              '니혼슈를 빚는 여덟 단계(정미, 코지, 주모, 삼단 담금, 모로미, 상조, 화입), 기모토·야마하이·속양, 정미비율과 특정명칭 여덟 가지(준마이, 긴조, 다이긴조, 혼조조), '
              '야마다니시키, 오마치, 미야미즈, 협회 효모, 니혼슈도와 감신 4단계, 온도 이름, 현별 제조량 지도와 양조장, 청주 지리적 표시 23건, '
              '본격소주 표시 규칙과 흑당소주, 이차 담금, 상압·감압 증류, 규슈 출하량 지도와 대표 소주, 증류주 지리적 표시 다섯 곳, 아와모리와 구스(古酒), 시쓰기, '
              '과세 수량 추이와 청주 수출, 오유와리와 마에와리, 연표.')
    facts = [('22', '%', '청주의 상한(미만)'), ('45', '%', '단식 증류 소주의 상한'), ('8', '가지', '특정명칭'), ('28', '건', '지리적 표시(청주 23 · 증류주 5)')]
    facts_h = ''.join(f'<div><dt>{a}<small>{b}</small></dt><dd>{c}</dd></div>' for a, b, c in facts)
    toc_h = ''.join(f'<a href="#{i}"><i style="--c:{c}"></i>{t}</a>' for i, t, c in TOC)
    src_h = ''.join(f'<li><a href="{u}">{t}</a></li>' for t, u in SOURCES)
    src_sec = (f'<section class="sec" id="sources"><div class="sec-h"><span class="no">출처</span><h2>수치와 사실의 근거</h2></div>'
               f'<p class="sec-lead">국세청과 국세국, 주류종합연구소, 농림수산성, 관광청, 현청, 양조장 공식 자료를 우선. 기사와 2차 자료에서 가져온 내용은 본문에 매체 이름을 함께 표시. '
               f'출처끼리 다른 수치는 범위로 표시하거나 빼고, 확인하지 못한 것은 본문에 그렇게 적음.</p>'
               f'<ol class="src">{src_h}</ol></section>')
    return f'''<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="utf-8">
<title>니혼슈와 본격소주 — 욧빠라테</title>
<meta name="claude:search" content="{search}">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="description" content="{search}">
{FONTS}
<style>{BASE_CSS}{CSS}</style>
</head>
<body style="--pc:{PC};--ps:{PS};--pl:{PL};--mark:{MARK};--acc:{PC}">
<!-- 이 파일은 src/build.py가 생성. 내용은 src/nihonshu.py에서 수정. -->
<div class="sitebar"><div class="sitebar-in">
<a class="sb-home" href="{home}" title="욧빠라테 첫 화면으로"><i></i>SK YOPPALATTE LAB</a>
<div class="sb-right"><nav class="sb-nav" aria-label="바로가기"><a href="{sul_href}">술이란 무엇인가</a><a href="{beer_href}">맥주저장창고</a><a href="{wine_href}">와인의 세계</a><a href="{whisky_href}">위스키의 풍미</a><a href="index.html" aria-current="page">니혼슈·본격소주</a>{f'<a href="{baijiu_href}">바이주</a>' if baijiu_href else ''}</nav>
<a class="sb-cmp" href="{home}"><span aria-hidden="true">←</span> <span class="yo" style="color:#C2452D">욧</span>빠라테</a></div>
</div></div>
<div class="wrap">
<header class="phero">
<div><p class="ph-kicker"><a href="{home}"><span class="yo" style="color:#C2452D">욧</span>빠라테</a> · 주제 05</p><h1><em>니혼슈</em>와 본격소주</h1>
<p class="sub">같은 <b>코지</b>에서 출발해 한쪽은 걸러 마시고 한쪽은 한 번 내려 마시는 일본의 두 술. 법의 정의, 곰팡이 세 가지, 빚는 순서, 라벨의 이름, 쌀과 물과 효모, 산지 지도, 숫자와 마시는 법까지 따라가는 페이지.</p></div>
<dl class="ph-facts">{facts_h}</dl>
</header>
<nav class="toc" aria-label="이 페이지 차례">{toc_h}</nav>
{body_html(home, sul_href, beer_href, wine_href, whisky_href)}
{src_sec}
<footer class="sitefoot"><span><b>SK YOPPALATTE LAB</b> 제작 · {STAMP} 작성</span>
<span>술병 · 잔 · 코지 · 항아리 · 지도는 직접 그린 그래픽(지도 경계는 Natural Earth). 어느 회사의 로고도 사용하지 않음.</span></footer>
</div>
</body>
</html>
'''


if __name__ == '__main__':
    import sys
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(HERE), 'nihonshu.html')
    html = build()
    open(out, 'w', encoding='utf-8').write(html)
    print(out, f'{len(html.encode()) / 1024:.1f} KB')
