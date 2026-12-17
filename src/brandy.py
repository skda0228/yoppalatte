"""욧빠라테 주제 10 — 브랜디와 코냑.
브랜디는 과실을 발효·증류한 술의 큰 이름, 코냑은 그 안의 한 산지 이름. 법이 말하는 브랜디(EU·미국·한국), 코냑 산지와 크뤼,
샤랑트식 두 번 증류, 나이 이름(VS·VSOP·XO), 아르마냑과 칼바도스, 세계의 브랜디(헤레스, 피스코, 그라파, 과일 증류주),
역사, 숫자와 중국 관세, 마시는 법과 칵테일로 정리.
그림은 모두 여기서 직접 그린 SVG. 프랑스 지도는 geo.json(와인의 세계와 같은 좌표). brandy/index.html 자리에 놓인다."""
from lib import blend
from lib import INK, INK2, INK3, RULE, SANS, MONO, SERIF, sec, chart, box, table, cards, numlist, mapbox, timeline, hbar, tint, gmap, pt
import chap
from chap import tx, halo, ot, one, rules, key, nextcards, recipes

PC, PS, PL, MARK = '#B4601E', '#FBF1E7', '#EED5BC', '#F5E1CC'     # 이 페이지의 색: 코냑의 호박색
COG, COG_S = '#B4601E', '#FBF1E7'        # 코냑
ARM, ARM_S = '#8A3F63', '#F6E9EF'        # 아르마냑
CAL, CAL_S = '#4E8A3A', '#EAF3E5'        # 칼바도스(사과)
JER, JER_S = '#A8862B', '#F7F1DE'        # 헤레스
PIS, PIS_S = '#2E7C8E', '#E5F1F4'        # 피스코
MARC, MARC_S = '#6B5B95', '#EEEBF5'      # 포도 찌꺼기 증류주
LAW = '#5B6B7A'
OAK = '#8C5A2B'


# ── 01 큰 이름과 작은 이름 ─────────────────────────────
def nest_svg():
    W, H = 900, 330
    o = [f'<svg class="ch-svg" viewBox="0 0 {W} {H}" role="img" aria-label="브랜디는 과실을 발효해 증류한 술의 큰 이름. 그 안에 포도주로 만든 것(코냑, 아르마냑, 브랜디 데 헤레스, 피스코), '
         f'포도 찌꺼기로 만든 것(그라파, 마르, 오루호), 다른 과일로 만든 것(칼바도스, 키르슈, 슬리보비츠, 팔린카)이 있음. 코냑은 포도주 브랜디 가운데 한 산지의 이름.">']
    o.append(f'<rect x="8" y="8" width="884" height="314" rx="22" fill="{tint(PC, .07)}" stroke="{PC}" stroke-width="2"/>')
    o.append(tx(30, 42, '브랜디', 24, 900, PC, 'start', SERIF))
    o.append(tx(122, 42, '과실(포도·사과·체리 …)을 발효해 증류한 술. 미국 법·한국 법·사전의 큰 이름', 12, 600, INK2))
    cols = [(26, 330, '포도주로', '와인 브랜디', COG, [('코냑', COG, True), ('아르마냑', ARM, False), ('브랜디 데 헤레스', JER, False), ('피스코', PIS, False)]),
            (372, 232, '포도 찌꺼기로', '포마스 브랜디', MARC, [('그라파', MARC, False), ('마르', MARC, False), ('오루호 · 치푸로', MARC, False)]),
            (620, 254, '다른 과일로', '과일 브랜디', CAL, [('칼바도스 (사과·배)', CAL, False), ('키르슈 (체리)', '#A23B4B', False), ('슬리보비츠 (자두)', '#5E4C8A', False), ('팔린카', '#B07A1E', False)])]
    for x, w, a, b, c, items in cols:
        o.append(f'<rect x="{x}" y="62" width="{w}" height="246" rx="16" fill="#fff" stroke="{c}" stroke-width="1.6"/>')
        o.append(tx(x + 16, 90, a, 16, 800, c, 'start', SERIF))
        o.append(tx(x + 16, 110, b, 11.5, 600, INK3))
        for i, (n, cc, hi) in enumerate(items):
            y = 126 + i * 44
            fill = tint(cc, .2 if hi else .1)
            o.append(f'<rect x="{x + 14}" y="{y}" width="{w - 28}" height="34" rx="17" fill="{fill}" stroke="{cc}" stroke-width="{2.2 if hi else 1.2}"/>')
            o.append(tx(x + 30, y + 22, n, 14 if hi else 13, 900 if hi else 700, cc, 'start', SERIF if hi else SANS))
            if hi:
                o.append(tx(x + w - 30, y + 22, '샤랑트의 한 산지', 11, 700, cc, 'end'))
    o.append('</svg>')
    return ''.join(o)


# ── 03 프랑스 지도 ─────────────────────────────────────
SPOTS = [  # 번호, 이름, 원어, 경도, 위도, 덧말, 색, (dx, dy)
    (1, '코냑', 'Cognac', -0.33, 45.69, '샤랑트·샤랑트마리팀 등 · 와인 증류주', COG, (0, 0)),
    (2, '아르마냑', 'Armagnac', 0.10, 43.86, '제르·랑드·로테가론 · 와인 증류주', ARM, (0, 0)),
    (3, '칼바도스', 'Calvados', 0.23, 49.15, '노르망디 등 · 사과·배 증류주', CAL, (0, 0)),
    (4, '마르 드 샹파뉴', 'Marc de Champagne', 4.0, 49.05, '포도 찌꺼기 증류주', MARC, (0, 0)),
    (5, '마르 드 부르고뉴', 'Marc de Bourgogne', 4.80, 47.05, '포도 찌꺼기 증류주', MARC, (0, 0)),
    (6, '키르슈 달자스', "Kirsch d'Alsace", 7.33, 48.30, '체리 증류주', '#A23B4B', (0, 0)),
]


def france_map():
    extra = []
    for n, nm, _o, lon, lat, _d, c, (dx, dy) in SPOTS:
        x, y = pt('france', lon, lat)
        extra.append(f'<circle cx="{x + dx:.1f}" cy="{y + dy:.1f}" r="12" fill="{c}" stroke="#fff" stroke-width="2.6"/>'
                     f'<text x="{x + dx:.1f}" y="{y + dy + 4.6:.1f}" font-family="{MONO}" font-size="13" font-weight="700" fill="#fff" text-anchor="middle">{n}</text>')
    x, y = pt('france', 2.35, 48.86)
    extra.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="2.6" fill="{INK2}"/>')
    return gmap('france', regions=[('cognac', COG, .55)], cls='ch-map',
                labels=[(2.35, 48.70, '파리', dict(size=12, weight=600, fill=INK2, anchor='middle')),
                        (-4.4, 46.3, '대서양', dict(size=13, weight=600, fill='#7FA3B5', halo=False)),
                        (-1.55, 45.30, '코냑 산지', dict(size=14, weight=800, fill=COG, anchor='end')),
                        (0.75, 43.45, '아르마냑', dict(size=14, weight=800, fill=ARM, anchor='start')),
                        (0.70, 49.55, '칼바도스', dict(size=14, weight=800, fill=CAL, anchor='start'))],
                extra=''.join(extra),
                aria='프랑스의 브랜디 산지. 서쪽 샤랑트의 코냑, 남서쪽 가스코뉴의 아르마냑, 북서쪽 노르망디의 칼바도스, 동북쪽 샹파뉴·부르고뉴의 마르, 알자스의 키르슈.')


def spot_list():
    return numlist([(n, c, f'{nm}{ot(o, "fr")}', d) for n, nm, o, _x, _y, d, c, _p in SPOTS])


# ── 04 만드는 법 ───────────────────────────────────────
def still_svg():
    W, H = 900, 300
    steps_ = [('수확', '9월 중순~10월 중순', '위니 블랑 약 98%', '#7E8B3A'), ('와인', '약 9% (7~12%)', '보당·이산화황 금지', '#A08A3A'),
              ('1차 증류', '브루이 28~32%', '첫 번째 “쇼프”', '#B97A2A'), ('2차 증류', '본 쇼프 70~72%', '법 상한 73.7%', COG),
              ('참나무통', '2년 이상', '트롱세 · 리무쟁', OAK), ('병입', '40% 이상', '물로 희석, 캐러멜 허용', '#6E4A28')]
    o = [f'<svg class="ch-svg" viewBox="0 0 {W} {H}" role="img" aria-label="코냑 만드는 순서. 9월 중순에서 10월 중순 수확, 약 9%의 시큼한 와인, 샤랑트식 단식 증류기로 두 번 증류해 '
         f'첫 번째는 28~32%의 브루이, 두 번째는 70~72%(법 상한 73.7%), 3월 31일까지 증류를 마치고 참나무통에서 2년 이상, 물로 희석해 40% 이상으로 병입.">']
    bw, gap = 138, 13
    for i, (a, b, c, col) in enumerate(steps_):
        x = 8 + i * (bw + gap)
        o.append(f'<rect x="{x}" y="34" width="{bw}" height="112" rx="16" fill="{tint(col, .13)}" stroke="{col}" stroke-width="1.8"/>')
        o.append(tx(x + bw / 2, 24, f'0{i + 1}', 11, 700, col, 'middle', MONO))
        o.append(tx(x + bw / 2, 76, a, 17, 800, col, 'middle', SERIF))
        o.append(tx(x + bw / 2, 103, b, 12, 700, INK, 'middle'))
        o.append(tx(x + bw / 2, 125, c, 11, 600, INK2, 'middle'))
        if i:
            o.append(f'<path d="M{x - gap + 2},90 h{gap - 5}" stroke="{INK3}" stroke-width="2"/>')
    # 두 번 증류를 묶는 띠
    x2 = 8 + 2 * (bw + gap)
    o.append(f'<path d="M{x2 + 6},154 v10 h{2 * bw + gap - 12} v-10" fill="none" stroke="{COG}" stroke-width="2"/>')
    o.append(tx(x2 + bw + gap / 2, 184, '샤랑트식 구리 단식 증류기, 직화 · 3월 31일까지', 12, 800, COG, 'middle'))
    o.append(f'<rect x="8" y="206" width="{6 * bw + 5 * gap}" height="80" rx="14" fill="#fff" stroke="{RULE}" stroke-width="1.4" stroke-dasharray="5 4"/>')
    o.append(tx(28, 236, '아르마냑은 대부분 한 번', 15, 800, ARM, 'start', SERIF))
    o.append(tx(28, 262, '아르마냑식 연속 증류기(구리, 단 15개 이하)로 52~72.4%. 2012년 수치로 증류용 와인의 95%가 이 방식. 두 번 증류(65~72.4%)도 허용.', 11.5, 600, INK2))
    o.append('</svg>')
    return ''.join(o)


# ── 05 나이 이름 ───────────────────────────────────────
LADDER = [  # 이름, 색, [(해, 이름)]
    ('코냑', COG, [(2, 'VS'), (4, 'VSOP'), (6, 'Napoléon'), (10, 'XO'), (14, 'XXO')]),
    ('아르마냑', ARM, [(0, 'Blanche'), (1, 'VS'), (4, 'VSOP'), (6, 'Napoléon'), (10, 'XO')]),
    ('칼바도스', CAL, [(2, 'VS'), (3, 'Vieux'), (4, 'VSOP'), (6, 'XO')]),
    ('브랜디 데 헤레스', JER, [(0.5, 'Solera'), (1, 'Reserva'), (3, 'Gran Reserva')]),
]


def ladder_svg():
    W, H = 900, 380
    x0, x1, yrs = 190, 870, 15
    X = lambda v: x0 + v * (x1 - x0) / yrs
    o = [f'<svg class="ch-svg" viewBox="0 0 {W} {H}" role="img" aria-label="나이 이름의 최소 햇수. 코냑 VS 2년, VSOP 4년, 나폴레옹 6년, XO 10년, XXO 14년. 아르마냑 블랑슈는 숙성 없음, VS 1년, VSOP 4년, 나폴레옹 6년, XO 10년. '
         f'칼바도스 VS 2년, 비외 3년, VSOP 4년, XO 6년. 브랜디 데 헤레스 솔레라 평균 6개월 넘게, 레세르바 1년, 그란 레세르바 3년. 가장 어린 원액 기준(헤레스는 평균).">']
    for v in range(0, yrs + 1):
        o.append(f'<line x1="{X(v):.1f}" y1="30" x2="{X(v):.1f}" y2="{H - 40}" stroke="{RULE}" stroke-width="{1.2 if v % 5 == 0 else .6}"/>')
        if v % 2 == 0 or v == 15:
            o.append(tx(X(v), H - 20, f'{v}년', 11, 600, INK3, 'middle', MONO))
    for i, (nm, c, pts_) in enumerate(LADDER):
        y = 78 + i * 78
        o.append(tx(20, y + 5, nm, 15, 800, c, 'start', SERIF))
        o.append(f'<line x1="{X(0):.1f}" y1="{y}" x2="{X(pts_[-1][0]):.1f}" y2="{y}" stroke="{tint(c, .45)}" stroke-width="4" stroke-linecap="round"/>')
        for j, (v, lab) in enumerate(pts_):
            x = X(v)
            o.append(f'<circle cx="{x:.1f}" cy="{y}" r="7" fill="#fff" stroke="{c}" stroke-width="3"/>')
            ly = y - 15 if j % 2 == 0 else y + 26
            o.append(halo(x, ly, lab, 12.5, 800, c, 'middle'))
    o.append(f'<path d="M{X(6):.1f},52 C{X(7):.1f},40 {X(9):.1f},40 {X(10) - 8:.1f},52" fill="none" stroke="{INK2}" stroke-width="1.4" stroke-dasharray="4 3" marker-end="url(#ar)"/>')
    o.append(f'<defs><marker id="ar" viewBox="0 0 8 8" refX="6" refY="4" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="{INK2}"/></marker></defs>')
    o.append(tx(X(8), 34, '2018. 4. 1. XO 6년 → 10년', 11.5, 800, INK2, 'middle'))
    o.append('</svg>')
    return ''.join(o)


# ── 첫 화면 그림 ───────────────────────────────────────
def br_art(W=640, H=300):
    """튤립 잔, 참나무통, 포도송이, 사과. 직접 그린 그림."""
    o = [f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="호박색 코냑을 담은 튤립 잔과 위로 날아가는 김, 참나무통, 청포도 송이와 사과 그림">']
    o.append(f'<line x1="10" y1="262" x2="{W - 10}" y2="262" stroke="#6E4A28" stroke-width="2"/>')
    # 참나무통
    bx, by, bw_, bh = 40, 120, 190, 142
    o.append(f'<path d="M{bx + 12},{by} h{bw_ - 24} q16,{bh / 2} 0,{bh} h-{bw_ - 24} q-16,-{bh / 2} 0,-{bh} z" fill="#E7C9A2" stroke="{OAK}" stroke-width="2.2"/>')
    for k in (0.18, 0.5, 0.82):
        yy = by + bh * k
        o.append(f'<path d="M{bx + 5},{yy:.0f} h{bw_ - 10}" stroke="#7A5634" stroke-width="{5 if k != .5 else 3}"/>')
    for k in range(1, 6):
        xx = bx + 12 + (bw_ - 24) * k / 6
        o.append(f'<path d="M{xx:.0f},{by + 4} q{(k - 3) * 2},{bh / 2 - 4} 0,{bh - 8}" stroke="#C9A277" stroke-width="1.2" fill="none"/>')
    o.append(f'<ellipse cx="{bx + bw_ / 2}" cy="{by + bh / 2}" rx="7" ry="5" fill="#7A5634"/>')
    # 포도송이
    gx, gy = 300, 196
    for r_, row in enumerate([(-3, -1, 1, 3), (-2, 0, 2), (-1, 1), (0,)]):
        for c_ in row:
            o.append(f'<circle cx="{gx + c_ * 8.5}" cy="{gy + r_ * 14}" r="9" fill="#D8DE9A" stroke="#8C9A3E" stroke-width="1.3"/>')
    o.append(f'<path d="M{gx},{gy - 12} q2,-16 12,-22" stroke="#7A6A3A" stroke-width="2.4" fill="none"/>')
    o.append(f'<path d="M{gx + 6},{gy - 22} q18,-10 26,6 q-16,4 -26,-6 z" fill="#9DB45A" stroke="#6E8A3A" stroke-width="1.2"/>')
    # 사과
    ax, ay = 352, 246
    o.append(f'<path d="M{ax - 4},{ay - 14} q-22,-6 -20,12 q4,18 22,14 q18,4 22,-14 q2,-18 -20,-12 z" fill="#E28A6A" stroke="#A8452E" stroke-width="1.6"/>')
    o.append(f'<path d="M{ax - 2},{ay - 14} q0,-8 5,-12" stroke="#6E4A28" stroke-width="2" fill="none"/>')
    # 튤립 잔
    tx_, ty = 470, 70
    o.append(f'<path d="M{tx_ - 34},{ty} q-10,52 8,84 q14,18 26,18 q12,0 26,-18 q18,-32 8,-84 z" fill="#FFFDF9" stroke="{PC}" stroke-width="2.2"/>')
    o.append(f'<path d="M{tx_ - 37},{ty + 70} q4,26 13,32 q14,18 24,18 q10,0 24,-18 q9,-6 13,-32 z" fill="#D9822B" opacity=".9"/>')
    o.append(f'<path d="M{tx_ - 37},{ty + 70} h74" stroke="#B4601E" stroke-width="1.6"/>')
    o.append(f'<path d="M{tx_},{ty + 102} v86" stroke="{PC}" stroke-width="3"/>')
    o.append(f'<ellipse cx="{tx_}" cy="{ty + 188}" rx="42" ry="6" fill="#FFFDF9" stroke="{PC}" stroke-width="2"/>')
    o.append(f'<path d="M{tx_ - 22},{ty + 20} q-6,30 0,56" stroke="#fff" stroke-width="5" stroke-linecap="round" opacity=".9"/>')
    # 증기(천사의 몫)
    for k, (dx, dy) in enumerate(((-6, -12), (10, -28), (-2, -46))):
        o.append(f'<path d="M{tx_ + dx},{ty + dy} q8,-6 0,-12 q-8,-6 0,-12" stroke="{tint(PC, .55)}" stroke-width="2" fill="none" stroke-linecap="round"/>')
    o.append('</svg>')
    return ''.join(o)


CSS = r'''
.br-two{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:16px}
@media (max-width:760px){.br-two{grid-template-columns:minmax(0,1fr)}}
'''


def body_html(sul_href, whisky_href, nihonshu_href, vodka_href, wine_href):
    o = []
    # 01 큰 이름과 작은 이름
    o.append(sec('01', 'what', '브랜디와 코냑: 큰 이름과 작은 이름',
                 '<b>브랜디</b>는 과실을 발효해 증류한 술 전체, <b>코냑</b>은 그 가운데 프랑스 샤랑트 한 산지의 이름. 그래서 “모든 코냑은 브랜디, 모든 브랜디가 코냑은 아님”.'))
    o.append(one('브랜디 = <em>과실의 증류주</em>. 포도주가 으뜸이지만 사과·체리·자두도 브랜디.<br>'
                 '코냑 = 정해진 땅의 포도주를 <em>두 번 증류</em>해 <em>참나무통</em>에서 2년 이상 재운 브랜디.'))
    o.append(chart('브랜디 안의 이름들', nest_svg(), '직접 그린 그림. 굵은 칸이 코냑',
                   '미국 연방 규정 27 CFR 5.145(브랜디 분류와 코냑·아르마냑·칼바도스·피스코 종류), 한국 주세법 별표, 메리엄웹스터 사전. 칸 안의 이름은 EU 지리적 표시 목록(규정 110/2008 부속서 III)에서 고름.'))
    o.append(cards([
        dict(no='1650', name='브랜디', color=PC, soft=PS, line='네덜란드 말 brandewijn에서',
             spec=[('뜻', '“태운(증류한) 포도주”'), ('영어 첫 기록', '1650년'), ('사전 정의', '포도주나 발효 과즙을 증류한 술')],
             desc='메리엄웹스터: brandy는 brandywine의 줄임, 중세 네덜란드 말 brant(증류한) + wijn(포도주). 코냑 사양서도 네덜란드 상인의 “brandwijn”, 곧 “태운 포도주”를 기원으로 적음.'),
        dict(no='1751', name='코냑', color=COG, soft=COG_S, line='샤랑트의 도시 이름에서',
             spec=[('영어 첫 기록', '1751년'), ('사전 정의', '샤랑트·샤랑트마리팀의 화이트와인 브랜디'), ('미국 법', '코냑 지역에서만 증류한 포도 브랜디')],
             desc='법적 이름은 「코냑」, 「오드비 드 코냑」, 「오드비 데 샤랑트」. 2025년 2월 20일 장관령으로 승인된 사양서가 지금의 규칙.'),
        dict(no='EU', name='EU에서는 형제', color=LAW, soft='#EEF1F4', line='코냑은 “와인 증류주”, 브랜디는 옆 칸',
             spec=[('4번', '와인 증류주: 코냑, 아르마냑'), ('5번', '브랜디: 헤레스, 이탈리아, 독일'), ('33번', '“체리 브랜디”는 리큐르 이름')],
             desc='EU 법에서만 두 낱말이 겹치지 않음. 코냑 사양서는 자기 범주를 규정 (EU) 2019/787 부속서 I의 4번 「와인 증류주」로 밝힘.'),
    ], cols=3))
    o.append('</section>')

    # 02 법이 말하는 브랜디
    o.append(sec('02', 'law', '법이 말하는 브랜디',
                 '미국과 한국 법은 <b>브랜디를 큰 분류</b>로 두고, EU 법은 <b>와인 증류주와 브랜디를 따로</b> 둠. 숙성 문턱도 EU 브랜디 6개월~1년, 미국 포도 브랜디 2년, 한국은 “나무통 저장”만.'))
    o.append(chart('네 가지 정의', table(
        ['', 'EU 와인 증류주(4번)', 'EU 브랜디(5번)', '미국 브랜디', '한국 브랜디'],
        [['근거', '규정 (EU) 2019/787 부속서 I', '같은 규정', '27 CFR 5.145', '주세법 별표 3. 다.'],
         ['원료', '포도주', '와인 증류주 + 고도 와인 증류액(알코올의 50%까지)', '과실의 발효즙·술덧·포도주, 그 찌꺼기', '과실주(과실주지게미 포함)'],
         ['증류 도수', '86% 미만', '덧넣는 증류액 94.8% 미만', '95% 미만', ''],
         ['숙성', '의무 없음', '1,000 L 이상 참나무 1년, 미만은 6개월', '포도 브랜디는 참나무 2년 미만이면 “미숙성” 표시', '나무통에 넣어 저장'],
         ['최소 도수', ('37.5%', 'n'), ('36%', 'n'), ('40%(병입)', 'n'), ''],
         ['단맛 상한', '1 L에 20 g', '1 L에 35 g', '', ''],
         ['코냑은', '여기에 속함', '아님', '포도 브랜디의 한 종류', '따로 분류 없음']], minw=780),
        '빈 칸은 해당 문서에 따로 정하지 않았거나 이번에 확인하지 못한 값',
        'EU는 영국 정부 법령 사이트의 채택본과 EUR-Lex 조문(이후 개정은 확인하지 않음). 미국은 eCFR 현행 조문. 한국은 국가법령정보센터 별표 첨부 파일(개정일 표시 없음, 법률 제20618호 2025. 1. 1. 시행본인지는 확인하지 못함). '
        '한국 별표의 브랜디는 불휘발분 2도 미만.'))
    o.append(rules([
        ('EU: 가장 어린 원액이 나이', '숙성 표시는 섞인 원액 가운데 가장 어린 것 기준. 색은 캐러멜만, 단맛은 “맛을 둥글게 하는” 만큼만.'),
        ('EU: 과일은 다른 범주', '포도 찌꺼기는 6번 「포도 찌꺼기 증류주」, 과일은 9번 「과일 증류주」, 사과주·배주는 10번. 모두 37.5% 이상.'),
        ('미국: 이름이 곧 종류', '코냑·아르마냑·칼바도스·피스코를 브랜디의 “종류”로 적음. 사과 브랜디는 “애플잭”이라 불러도 됨.'),
        ('한국: 과실주를 증류', '주세법 별표의 브랜디는 과실주(과실주지게미 포함)를 증류해 나무통에 넣어 저장한 것. 최소 숙성 기간은 정하지 않음.'),
    ]))
    o.append(blend([
        ('EU 브랜디 · 와인 증류주', '“블렌드”는 같은 범주의 증류주끼리, 만드는 법·증류기·숙성 기간·산지의 작은 차이만 있는 술을 합치는 것. 나이 표시는 가장 어린 원액 기준',
         '향료 금지(전통 제법은 예외). 캐러멜은 색을 맞추는 데만. 단맛은 맛을 둥글게 하는 만큼만, 와인 증류주 1 L에 20 g, 브랜디 35 g 이하'),
        ('코냑', '나이와 성격이 다른 원액의 아상블라주(assemblage)가 코냑 만들기의 본래 방법',
         '캐러멜 E150a, 설탕과 태운 설탕(꿀·포도즙은 목록에 없음), 참나무 조각을 뜨거운 물에 우린 부아제. 셋이 술을 흐리게 하는 정도를 합쳐 4% vol 이하'),
        ('한국', '', '시행령 별표 1은 브랜디에 주정(물 탄 주정 포함)을 섞고 당분·산분·조미료·향료·색소를 더하는 것을 허용'),
    ], 'EU 규정 2019/787(관보 원문의 3조 11항·7조·13조 6항, 부속서 4번·5번), 코냑 AOC 사양서(2025) B.10°, 주세법 시행령 별표 1(2024. 2. 29. 개정).'))
    o.append('</section>')

    # 03 코냑 산지
    o.append(sec('03', 'cognac', '코냑 산지와 여섯 크뤼',
                 '대서양 가까운 <b>샤랑트·샤랑트마리팀</b>과 도르도뉴·되세브르 일부. 1909년 구역이 정해지고 1936년 원산지 통제 명칭(AOC), 1938년 여섯 크뤼가 그어짐.'))
    o.append(chart('프랑스의 브랜디 산지', mapbox(france_map(), side=spot_list()),
                   '색칠한 곳은 코냑 산지(와인의 세계 지도와 같은 범위). 번호는 이 페이지에 나오는 이름',
                   '산지 모양은 대략의 표시, 4~6의 점은 이름의 고장에 찍은 그림용 위치. 지리적 표시 이름은 규정 110/2008 부속서 III(2019. 3. 20. 판). 아르마냑의 범위는 사양서, 칼바도스는 프랑스 국립원산지품질연구소(INAO)의 상품 안내.'))
    o.append(chart('여섯 크뤼', table(
        ['크뤼', '특징(BNIC 설명)', '포도밭 넓이 ①', '포도밭 넓이 ②'],
        [['그랑드 샹파뉴', '가장 이름난 코냑, 통 숙성에 특히 알맞음', ('13,200 ha 넘게', 'n'), ('13,450 ha', 'n')],
         ['프티트 샹파뉴', '그랑드 샹파뉴와 같은 흙', ('15,200 ha 넘게', 'n'), ('15,870 ha', 'n')],
         ['보르드리', '향이 아주 짙고 샹파뉴보다 빨리 익음', ('4,000 ha', 'n'), ('4,070 ha', 'n')],
         ['팽 부아', '구조가 덜 단단하고 빨리 익음', ('31,200 ha', 'n'), ('33,670 ha', 'n')],
         ['봉 부아', '쥐라기·백악기 지층이 섞인 고르지 않은 곳', ('9,300 ha', 'n'), ('12,260 ha', 'n')],
         ['부아 오르디네르 · 부아 아 테루아', '바닷가와 두 섬, 대서양의 영향', ('1,000 ha 못 됨', 'n'), ('1,530 ha', 'n')]], minw=640),
        '①은 코냑 관광청(날짜 없음), ②는 디퍼즈 가이드(2016). 코냑 사무국(BNIC) 쪽 크뤼 넓이는 찾지 못함',
        '특징은 BNIC 크뤼 안내. 크뤼의 바탕은 지질학자 앙리 코캉(1813~1881)의 1860년 무렵 흙 연구. “핀 샹파뉴”는 그랑드·프티트 샹파뉴를 섞되 그랑드 샹파뉴가 50% 이상. '
        '산지 전체는 86,182 ha(BNIC, 2023), 프랑스 농식품청(FranceAgriMer)은 생산 중 88,337 ha(2024 자료), 사양서 본문은 “약 75,000 ha”로 자료마다 다름.'))
    o.append(cards([
        dict(no='UGNI BLANC', name='위니 블랑', color='#7E8B3A', soft='#F1F3E3', line='코냑 포도밭의 약 98%',
             spec=[('주 품종', '콜롱바르, 폴 블랑슈, 몽티, 세미용, 위니 블랑'), ('폴리냥', '심은 포도의 10%까지')],
             desc='필록세라 뒤 다시 심으면서 병에 강한 위니 블랑이 옛 품종을 대신함(BNIC). 1헥타르에 와인 160 hL까지.'),
        dict(no='9 %', name='시큼하고 묽은 와인', color='#A08A3A', soft='#F6F1DE', line='증류를 위한 와인',
             spec=[('도수', '7~12%, 보통 약 9%'), ('금지', '보당, 발효 중 이산화황')],
             desc='마시는 와인으로는 맞지 않는 낮은 도수와 높은 산도가 증류에는 장점(BNIC). 설탕도 아황산도 넣지 않음.'),
        dict(no='OAK', name='참나무만', color=OAK, soft='#F4EADF', line='끊김 없이 참나무 그릇에서',
             spec=[('나무', '결 고운 트롱세, 결 굵은 리무쟁'), ('곰팡이', '저장고 벽의 토룰라 콤프니아켄시스')],
             desc='병에 담은 뒤에는 더 늙지 않음(BNIC). 숙성 중인 재고는 병으로 쳐서 20억 병(2023).'),
    ], cols=3))
    o.append('</section>')

    # 04 만드는 법
    o.append(sec('04', 'make', '만드는 법: 샤랑트식 두 번 증류',
                 '코냑은 <b>구리 단식 증류기로 두 번</b>. 첫 번째로 <b>브루이</b>(28~32%)를, 두 번째 <b>본 쇼프</b>로 70~72%의 새 원액을 얻음. 증류는 이듬해 3월 31일까지.'))
    o.append(chart('코냑이 되기까지', still_svg(), '직접 그린 흐름도',
                   '증류기·도수 상한·기한·숙성·병입 도수는 코냑 사양서(2025)와 아르마냑 사양서(2025). 브루이와 본 쇼프의 도수는 디캔터(2022), 사양서에는 없음. 수확 시기와 와인 도수 약 9%는 BNIC 생산 안내.'))
    o.append(rules([
        ('증류기의 크기', '두 번째 증류용 솥은 30 hL 이하, 한 번에 25 hL까지(5% 허용). 140 hL까지의 큰 솥은 첫 번째 증류에만.'),
        ('머리와 꼬리', '처음과 끝 부분은 잘라 내 다시 증류할 수 있음(BNIC). 산지에 증류기가 3,000대 가까이(2023).'),
        ('넣어도 되는 것', '캐러멜 E150a로 색 맞춤, 단맛, 참나무 조각을 뜨거운 물에 우린 “부아제”. 셋을 합쳐 4% vol 이하의 “흐림” 안에서.'),
        ('물로 낮추기', '증류수를 조금씩 더해 원하는 도수로(BNIC). 팔 때는 40% 이상.'),
    ]))
    o.append('</section>')

    # 05 나이 이름
    o.append(sec('05', 'age', 'VS, VSOP, XO: 나이를 읽는 법',
                 '라벨의 이름은 섞인 원액 가운데 <b>가장 어린 것</b>의 나이. 코냑은 VS 2년, VSOP 4년, 나폴레옹 6년, <b>XO 10년</b>, XXO 14년.'))
    o.append(chart('네 브랜디의 나이 사다리', ladder_svg(), '점 하나가 최소 햇수 하나. 헤레스는 솔레라의 평균 나이',
                   '코냑은 사양서의 콩트 2·4·6·10과 XXO 14년. 아르마냑은 아르마냑 사무국(BNIA) 안내(사양서 본문에서 나이 이름은 찾지 못함), 블랑슈는 사양서. 칼바도스는 사양서의 표. 헤레스는 지리적 표시 사양서(2024).'))
    o.append(chart('코냑의 나이 이름', table(
        ['콩트', '최소', '라벨 이름'],
        [['2', ('2년', 'n'), 'VS, Very Special, ★★★, Sélection, De Luxe'],
         ['4', ('4년', 'n'), 'VSOP, Réserve, Vieux, Rare, Royal'],
         ['6', ('6년', 'n'), 'Napoléon, Très Vieille Réserve, Très Vieux, Héritage'],
         ['10', ('10년', 'n'), 'XO, Hors d’âge, Extra, Ancestral, Ancêtre'],
         ['—', ('14년', 'n'), 'XXO, Extra Extra Old']], minw=520),
        '“콩트”는 증류한 해부터 세는 나이 셈',
        '코냑 사양서(2025). 디퍼즈 가이드: 콩트 00은 증류부터 다음 3월 31일까지, 콩트 0은 4월 1일부터, 그 뒤 1년마다 하나씩(사양서에서는 이 정의를 찾지 못함). 한 해 수확만 쓴 빈티지 코냑도 허용.'))
    o.append(box('XO가 6년에서 10년으로', '2018년 4월 1일부터 XO의 최소 나이가 6년에서 10년으로 올라감. 이야기는 2011년에 처음 나왔고, 6~9년짜리 XO는 2019년 3월 31일까지 팔 수 있었음. 나폴레옹은 6년 그대로(더 드링크스 비즈니스 2018). '
                 '아르마냑도 같은 날 XO를 10년으로 올림.'))
    o.append(box('천사의 몫', '통 속에서 해마다 날아가는 코냑을 “천사의 몫(la part des anges)”이라 부름. BNIC는 한 해 3,270만 병, INAO는 “2,000만 병 넘게”, 사양서는 “수백만 병”으로 자료마다 다름. '
                 '해마다 몇 퍼센트인지는 판매점 한 곳(2~6%)에서만 봄. 흔히 말하는 2~3%는 확인하지 못함. 같은 이름의 BNIC 자선 경매는 2006년부터.'))
    o.append('</section>')

    # 06 아르마냑과 칼바도스
    o.append(sec('06', 'france', '프랑스의 다른 두 브랜디',
                 '남서쪽 가스코뉴의 <b>아르마냑</b>은 연속 증류기 한 번, 북서쪽 노르망디의 <b>칼바도스</b>는 사과와 배. 둘 다 코냑보다 훨씬 작음.'))
    o.append(cards([
        dict(no='1310', name='아르마냑', color=ARM, soft=ARM_S, line='한 번 증류, 빈티지의 전통',
             spec=[('산지', '제르 245, 랑드 29, 로테가론 18 코뮌'), ('구역', '바 아르마냑, 테나레즈, 오 아르마냑'), ('품종', '열 가지(바코 블랑, 위니 블랑, 콜롱바르, 폴 블랑슈 …)'),
                   ('숙성', '참나무 1년 이상, 40% 이상')],
             desc='1310년 오즈의 수도원장 비탈 뒤푸르가 “불타는 물의 40가지 효능”을 씀. 1814년 오슈에서 연속 증류기 특허. 숙성하지 않은 “블랑슈 아르마냑”은 2005년 인정. 해 표시(빈티지)는 오랜 관습.'),
        dict(no='1553', name='칼바도스', color=CAL, soft=CAL_S, line='사과주와 배주의 증류주',
             spec=[('칼바도스', '단식·연속 둘 다, 참나무 2년 이상'), ('페이 도주', '단식 두 번만, 배 30%까지'), ('동프롱테', '배 30% 이상, 연속만, 3년 이상'),
                   ('도수', '증류 72% 이하, 병입 40% 이상')],
             desc='1553년 질 드 구베르빌의 일기에 사과주 증류가 나옴. 1942년 페이 도주가 사과주 증류주 첫 AOC, 1984년 “칼바도스” 하나의 이름 아래로, 동프롱테는 1997년.'),
    ], cols=2))
    o.append('<div class="br-two">' + chart('세 브랜디의 크기', hbar([
        ('코냑', 166, COG, '2024 출하'), ('칼바도스', 8, CAL, '한 해 생산'), ('아르마냑', 2.7, ARM, '2023 판매')], unit='', fmt=lambda v: f'{v:g}'),
        '단위 100만 병. 세 숫자는 기준이 서로 다름',
        '코냑은 더 스피리츠 비즈니스(2025. 2. 7.)가 옮긴 BNIC 수치, 칼바도스는 칼바도스 사무국(IDAC) 보도 자료(2019 파일, 날짜 없음), 아르마냑은 BNIA 설명회(르 주르날 뒤 제르, 2024. 5. 10.)의 프랑스 114만 + 수출 156만 병.')
             + chart('칼바도스 세 AOC의 몫', hbar([
                 ('칼바도스', 70, CAL), ('칼바도스 페이 도주', 29, tint(CAL, .75)), ('칼바도스 동프롱테', 1, tint(CAL, .5))], unit='%'),
                 '전체 생산에서 차지하는 몫', 'IDAC 보도 자료의 그림에서 읽은 순서. 칼바도스 AOC의 약 70%는 IDAC 안내 페이지에도 있음. 생산자 300곳 넘게, 사과밭 7,500 ha.') + '</div>')
    o.append('</section>')

    # 07 세계의 브랜디
    o.append(sec('07', 'world', '세계의 브랜디',
                 '스페인 헤레스의 <b>솔레라 브랜디</b>, 페루와 칠레가 이름을 다투는 <b>피스코</b>, 포도 찌꺼기의 <b>그라파와 마르</b>, 체리·자두·살구의 <b>과일 브랜디</b>.'))
    o.append(cards([
        dict(no='JEREZ', name='브랜디 데 헤레스', color=JER, soft=JER_S, line='셰리 통과 솔레라',
             spec=[('숙성 땅', '헤레스, 엘 푸에르토 데 산타 마리아, 산루카르'), ('통', '셰리로 길들인 1,000 L 미만 참나무'), ('나이', '솔레라 6개월 넘게, 레세르바 1년, 그란 레세르바 3년(평균)'),
                   ('도수', '36% 이상')],
             desc='EU 범주는 “브랜디”(5번). 70% 미만의 “올란다스”와 86~94.8%의 와인 증류액을 씀. 2026년 1월 EU 관보에 “솔레라 12·15·18·30년”과 12년 넘는 “아냐다”가 새로 실림(비네투르 보도).'),
        dict(no='PISCO', name='피스코', color=PIS, soft=PIS_S, line='두 나라의 같은 이름',
             spec=[('페루', '여덟 품종, 물·설탕 금지, 두 번 증류 금지, 38~48%'), ('칠레', '아타카마·코킴보, 30·35·40·43도 네 등급(2000년 공포 법령)'), ('미국 법', '“페루나 칠레에서 증류”')],
             desc='페루는 1990년 12월 12일 첫 원산지 명칭으로, 유리·스테인리스 그릇에서 3개월 이상 쉼(나무 없음). 칠레는 60일 이상, 나무 숙성 표시도 허용. 서로의 시장에서는 상대 제품이 “포도 증류주”로 팔림.'),
        dict(no='MARC', name='그라파와 마르', color=MARC, soft=MARC_S, line='포도를 짜고 남은 찌꺼기로',
             spec=[('EU 6번', '찌꺼기째 첫 증류, 86% 미만, 37.5% 이상'), ('이름', '그라파(이탈리아), 마르(프랑스), 오루호(스페인), 치푸로(그리스), 지바니아(키프로스)')],
             desc='그라파 디 바롤로, 그라파 베네타, 마르 드 샹파뉴, 마르 드 부르고뉴 등이 EU 지리적 표시. 미국은 “포마스 브랜디”, 포도로 만든 것은 “그라파”라 적을 수 있음.'),
        dict(no='FRUIT', name='과일 브랜디', color='#A23B4B', soft='#F7E8EA', line='EU에서는 “과일 증류주”',
             spec=[('짧은 이름', '키르슈(체리), 슬리보비츠·크베치(자두), 오브스틀러'), ('윌리엄스', '배 증류주에만'), ('도수', '37.5% 이상, 단맛 1 L에 18 g까지')],
             desc='슈바르츠발트 키르슈바서, 키르슈 달자스, 슬라본스카 실리보비차, 헝가리 팔린카(오스트리아 네 주의 살구 증류주도) 등이 지리적 표시. 영어 사전의 “오드비”는 투명한 과일 브랜디.'),
    ], cols=2))
    o.append(box('“코냑”이라는 이름을 내려놓는 아르메니아', '2021년 6월 10일 예레반에서 통과된 합의로 아르메니아 브랜디는 2032년까지 “코냑”이라는 이름을 쓰지 않기로 함. EU는 300만 유로를 지원(RFE/RL 2021). '
                 '중국은 2009년 코냑을 첫 외국 지리적 표시로 인정(BNIC).'))
    o.append('</section>')

    # 08 역사
    o.append(sec('08', 'history', '코냑의 역사',
                 '네덜란드 상인이 와인을 오래 두려고 증류한 데서 출발. 17세기 초 두 번 증류, 18세기의 상사들, 1860년 영국과의 통상 조약, <b>필록세라</b>로 무너진 포도밭.'))
    o.append(timeline([
        ('15~16세기', '네덜란드 상인의 “brandwijn”', '샤랑트 와인을 보관하려고 증류. BNIC는 증류가 15세기에, 사양서는 16세기에 들어왔다고 적음.'),
        ('17세기 초', '두 번 증류', '사양서: 이때 두 번 증류가 나타남.'),
        ('1643', '첫 코냑 상사 오지에', '이어 마르텔 1715, 레미 마르탱 1724, 들라맹 1759, 하인 1763, 헤네시 1765, 오타르 1795(BNIC).'),
        ('1799 → 1879', '수출 13배', '약 36,000 hL에서 478,000 hL 넘게. 1808년 나폴레옹의 대륙 봉쇄로 한때 무너짐. 19세기 중반부터 통 대신 병으로 수출.'),
        ('1860', '프랑스·영국 통상 조약', '1월 23일 조약. 같은 무렵 코캉의 흙 연구가 크뤼의 바탕이 됨.'),
        ('1875 무렵', '필록세라', '1877년 282,667 ha이던 포도밭이 1893~1895년 4만여 ha로. 다시 심으며 위니 블랑으로.'),
        ('1909~1938', '구역, AOC, 크뤼', '1909. 5. 1. 생산 구역, 1936년 원산지 통제 명칭, 1938. 1. 13. 크뤼의 경계.'),
        ('1946', '코냑 사무국(BNIC)', '해방 뒤 전국 코냑 동업 사무국이 세워짐.'),
        ('2018', 'XO 10년', '4월 1일부터 코냑과 아르마냑의 XO 최소 나이 10년.'),
        ('2025', '중국의 반덤핑 관세', '7월 5일부터 5년, 27.7~34.9%. 출하는 1억 4,100만 병으로 줄어듦.'),
    ], COG))
    o.append(box('브랜드의 해', '마르텔 코르동 블루 1912년(퀸 메리호에서 대접), 레미 마르탱 VSOP 핀 샹파뉴 1927년, XO 1981년(회사 누리집). 쿠르부아지에의 해는 BNIC 1843년, 바인페어 1828년으로 엇갈림. '
                 '큰 네 회사가 세계 코냑 판매의 약 85%(디캔터 2022, 한 자료).'))
    o.append('</section>')

    # 09 숫자
    o.append(sec('09', 'numbers', '숫자로 보는 코냑',
                 '2021년 2억 2,320만 병으로 기록을 세운 뒤 <b>4년 만에 1억 4,100만 병</b>. 미국 수요가 식고, 중국이 EU 브랜디에 반덤핑 관세를 매김. 그래도 <b>97%를 프랑스 밖에서</b> 마심(2024, 금액).'))
    o.append('<div class="br-two">' + chart('코냑 출하량', hbar([
        ('2021', 223.2, COG, '기록'), ('2022', 212.5, COG), ('2023', 0, tint(COG, .4), '−21.1% (병 수 미공개)'), ('2024', 166, tint(COG, .8)), ('2025', 141, tint(COG, .65), '−15.1%')],
        unit='', maxv=240, fmt=lambda v: f'{v:g}' if v else ''),
        '단위 100만 병', '2021 더 스피리츠 비즈니스(2022. 1. 20.), 2022 BNIC 보도 자료, 2023·2024 더 스피리츠 비즈니스(2025. 2. 7.), 2025 저스트 드링크스(2026. 3. 5.). 2024년은 수출만 치면 1억 6,130만 병(BNIC).')
             + chart('2025년 구역별 출하', hbar([
                 ('북미(NAFTA)', 56.9, COG, '7억 3,730만 유로'), ('극동', 37.7, ARM, '8억 6,110만 유로'), ('유럽', 28.2, LAW, '3억 5,950만 유로')], unit='', fmt=lambda v: f'{v:g}'),
                 '단위 100만 병. 덧말은 금액', '저스트 드링크스(2026. 3. 5.). 물량은 미국, 금액은 중국이 1위. 영국 730만 병, 프랑스 350만 병. 등급별로는 VS −16.2%, VSOP −11.5%, XO 이상 −23.2%.') + '</div>')
    o.append(chart('코냑 수출 물량 가운데 미국의 몫', hbar([
        ('2022', 53, COG), ('2023', 35, tint(COG, .6)), ('2024', 41, tint(COG, .8))], unit='%', maxv=60),
        '그래도 물량 1위 시장', '프랑스 농식품청 증류주 자료(2026). 2022년 미국 1억 1,130만 병, 중국 2,960만 병(BNIC). 코냑은 프랑스 증류주 수출 물량의 4분의 1 남짓, 금액의 약 3분의 2.'))
    o.append(box('중국의 EU 브랜디 반덤핑 관세', '2024년 1월 조사 시작, 10월 최대 39%의 임시 조치, 2025년 7월 4일 최종 판정으로 7월 5일부터 5년 동안 27.7~34.9%(200 L 미만 용기). '
                 '최저 가격을 지키기로 약속한 업계 단체와 회사(페르노리카, 레미 쿠앵트로 등)는 관세를 면함. 업계는 EU의 중국 전기차 관세에 휘말린 “부수적 피해”라 부름(RTE, 차이나 데일리, 저스트 드링크스 2025).'))
    o.append('</section>')

    # 10 마시는 법
    o.append(sec('10', 'drink', '마시는 법과 칵테일',
                 'BNIC는 <b>튤립 잔에 그대로</b>를 권하지만, 세계에서 팔리는 코냑의 <b>80% 가까이가 칵테일</b>로 마셔짐. 미국에서는 칵테일과 힙합이 코냑의 이야기와 함께함.'))
    o.append(rules([
        ('튤립 잔', '아래가 넓고 위가 좁아 향을 모아 돌림(마르텔). BNIC도 튤립이나 굽 달린 잔에 그대로를 권함.'),
        ('발룬 잔', '큰 볼을 손으로 감싸 천천히 데우면 향이 피어남(마르텔).'),
        ('텀블러', '얼음과 섞을 거리를 넉넉히 넣는 잔. 온 더 록과 칵테일용(마르텔).'),
        ('보고, 맡고, 마시기', '잔을 살살 돌려 향을 깨우고, 한 모금 뒤 음식 한 입, 다시 한 모금(BNIC).'),
    ]))
    o.append(recipes([
        ('사이드카', 'Sidecar', '코냑 50 mL, 트리플 섹 20 mL, 레몬즙 20 mL, 셰이크', '1922년의 두 책은 런던 벅스 클럽의 바텐더 맥개리를, 1948년 엠버리는 1차 대전 때 파리를 기원으로 적음(디퍼즈 가이드). IBA 공식 칵테일.'),
        ('사제락', 'Sazerac', '코냑 50 mL, 압생트 10 mL, 각설탕, 페이쇼 비터스 2대시', '페이쇼의 약국 1834년, 사제락 드 포르주 코냑의 미국 광고 1839년. 필록세라로 코냑이 귀해진 1885년부터 라이 위스키로(사제락사). IBA는 “남북 전쟁 뒤”로 적음.'),
        ('알렉산더', 'Alexander', '코냑 30 mL, 갈색 크렘 드 카카오 30 mL, 크림 30 mL, 육두구', 'IBA 공식 칵테일. 기원과 만든 해는 확인하지 못함.'),
        ('피스코 사워', 'Pisco Sour', '피스코를 바탕으로 한 사워(분량은 이번에 읽지 않음)', '리마에 온 미국인 빅터 모리스의 바(1916. 4. 1. 개업)가 이름난 곳. 1903년 이전의 페루 레시피도 있음(디퍼즈 가이드). 칠레 법령도 피스코 사워를 정의.'),
    ]))
    o.append(box('코냑과 미국 힙합', '“흑인 병사가 프랑스에서 코냑을 알게 됐다”는 이야기는 신화이고, 아프리카계 미국인과 코냑의 인연은 100년이 넘는다는 연구(럿거스대 학자, 더 컨버세이션 2023). '
                 '겨냥한 광고는 1980년대 초부터. 1994년 나스의 가사, 2001년 버스타 라임스의 「Pass the Courvoisier」가 판매를 끌어올렸다는 보도(NPR 2009).'))
    o.append('</section>')

    # 11 이어서
    o.append(sec('11', 'next', '이어지는 이야기', f'{chap.YO}의 다른 주제와 이어지는 곳.'))
    o.append(nextcards([
        (sul_href, '01 · 술이란 무엇인가', '과일의 증류주', '거꾸로 선 나무에서 과일 줄기의 증류주. 와인을 증류하면 브랜디.', '#9A4A22'),
        (wine_href, '03 · 와인의 세계', '코냑의 원료 와인', '와인의 세계 프랑스 지도에서 “브랜디용 · 위니 블랑”으로 표시한 산지가 코냑.', '#7B1E3A'),
        (whisky_href, '04 · 위스키의 풍미', '참나무통의 형제', '곡물을 증류해 참나무통에서 재우는 위스키. 같은 통 숙성, 다른 원료.', '#9A5B2E'),
        (vodka_href, '09 · 보드카 전쟁', '통 숙성의 반대쪽 끝', '거의 숙성하지 않고 맑게 거르는 보드카. 통에서 나이를 먹는 브랜디와 반대쪽.', '#34598A'),
    ]))
    o.append('</section>')
    return ''.join(o)


SOURCES = [
    ('규정 (EU) 2019/787(EUR-Lex, 조문)', 'https://eur-lex.europa.eu/eli/reg/2019/787/oj/eng'),
    ('규정 (EU) 2019/787 부속서, 채택본(영국 정부 법령 사이트)', 'https://legislation.gov.uk/eur/2019/787/annexes/adopted'),
    ('규정 (EC) No 110/2008 부속서 III, 2019. 3. 20. 판', 'https://legislation.gov.uk/eur/2008/110/annex/III/2019-03-20'),
    ('미국 연방 규정 27 CFR 5.145 브랜디(eCFR)', 'https://www.ecfr.gov/current/title-27/chapter-I/subchapter-A/part-5/subpart-I/section-5.145'),
    ('국가법령정보센터, 주세법 [별표] 주류의 종류별 세부 내용', 'https://www.law.go.kr/LSW/flDownload.do?flSeq=136122141'),
    ('국가법령정보센터, 주세법 시행령 [별표 1]', 'https://www.law.go.kr/LSW/flDownload.do?flSeq=159647705'),
    ('코냑 AOC 사양서(2025. 2. 20. 장관령, 농업부 공보)', 'https://info.agriculture.gouv.fr/boagri/document_administratif-284a164d-0a60-4ccf-90c0-80c0ee8c2b5d/telechargement'),
    ('아르마냑 AOC 사양서(2025. 3. 27. 장관령, 농업부 공보)', 'https://info.agriculture.gouv.fr/boagri/document_administratif-22aec213-de3a-450a-b4bb-5d17b539e5a9/telechargement'),
    ('칼바도스 AOC 사양서(2021. 12. 17. 장관령, IDAC)', 'https://www.idac-aoc.fr/images/cdc/CDC_Calvados.pdf'),
    ('INAO, 코냑 핀 샹파뉴', 'https://www.inao.gouv.fr/node/39534/printable/pdf'),
    ('INAO, 칼바도스', 'https://www.inao.gouv.fr/node/6896/printable/pdf'),
    ('INAO, 칼바도스 페이 도주', 'https://www.inao.gouv.fr/node/6199/printable/pdf'),
    ('INAO, 칼바도스 동프롱테', 'https://www.inao.gouv.fr/node/6200/printable/pdf'),
    ('INAO 상품 검색(코냑)', 'https://www.inao.gouv.fr/en/product-search?page=216'),
    ('코냑 지리적 표시 기술 문서(호주 외교통상부 게시)', 'https://www.dfat.gov.au/sites/default/files/42s.docx'),
    ('프랑스 농식품청, 증류주 자료 2026', 'https://www.franceagrimer.fr/sites/default/files/2026-02/09_FICHE_FILIERE_SPIRITUEUX_2026.pdf'),
    ('브랜디 데 헤레스 지리적 표시 사양서(2024)', 'https://brandydejerez.es/wp-content/uploads/2024/12/Pliego-Brandy-de-Jerez-2024.03.26.pdf'),
    ('칠레 피스코 원산지 명칭 규정, 법령 제521호(SAG)', 'https://www.sag.cl/sites/default/files/decreto_ndeg_521.pdf'),
    ('같은 법령(WIPO Lex)', 'https://www.wipo.int/wipolex/es/text/489592'),
    ('WIPO Lex 기록 16352', 'https://www.wipo.int/wipolex/es/legislation/details/16352'),
    ('BNIC, Cognac in figures', 'https://cognac.fr/en/cognac-in-figures'),
    ('BNIC, A protected origin', 'https://www.cognac.fr/en/discover/a-unique-spirit/a-protected-origin/'),
    ('BNIC, Cognac crus', 'https://www.cognac.fr/en/discover/the-cognac-region/cognac-crus/'),
    ('BNIC, History of Cognac', 'https://www.cognac.fr/en/history-of-cognac/'),
    ('BNIC, Origin and production process', 'https://www.cognac.fr/en/discover/expertise/production/'),
    ('BNIC, How to taste Cognac', 'https://www.cognac.fr/en/tasting/the-art-of-tasting/how-to-taste-cognac/'),
    ('BNIC, La Part des Anges', 'https://www.cognac.fr/en/la-part-des-anges/la-part-des-anges/'),
    ('BNIC 보도 자료, 2022년 출하(2023. 1. 17.)', 'https://www.cognac.fr/en/press/cognac-after-a-few-exceptional-years-shipments-returned-to-normal-in-2022-and-growth-prospects-have-been-confirmed/'),
    ('코냑 관광청, The vineyards', 'https://destination-cognac.com/en/wine-tourism/the-vineyards'),
    ('BNIA, Hors d’Age and XO', 'https://www.armagnac.fr/learn-hors-d-age-and-xo'),
    ('BNIA, Understanding a label(2016. 1. 18.)', 'http://www.armagnac.fr/en/magazine/understanding-a-label/456/0/4'),
    ('IDAC, Three appellations, three terroirs', 'https://www.idac-aoc.fr/en/les-calvados/three-appellations-three-terroirs.html'),
    ('IDAC 보도 자료', 'https://www.idac-aoc.fr/images/espace-presse/dossiers-presse/DP_IDAC_2019.pdf'),
    ('ADEX, 피스코 기술 요건(2009. 4. 3.)', 'https://boletines.exportemos.pe/recursos/boletin/Pisco.pdf'),
    ('Martell, 역사', 'https://www.martell.com/en-us/the-house/history/'),
    ('Martell, 코냑 내는 법', 'https://www.martell.com/en/news/expertise-cognac/cognac-how-to-serve-cognac-properly/'),
    ('Rémy Cointreau, 레미 마르탱', 'https://www.remy-cointreau.com/en/brands/remy-martin/'),
    ('Sazerac Company, Our story', 'https://sazerac.com/our-company/our-story.html'),
    ('IBA, Sidecar', 'https://iba-world.com/iba-cocktail/sidecar/'),
    ('IBA, Sazerac', 'https://iba-world.com/iba-cocktail/sazerac/'),
    ('IBA, Alexander', 'https://iba-world.com/iba-cocktail/alexander/'),
    ('La Maison du Whisky(판매점), 코냑 생산', 'https://www.whisky.fr/en/menu/blog/articles-cognac/cognac-production'),
    ('메리엄웹스터, brandy', 'https://www.merriam-webster.com/dictionary/Brandy'),
    ('메리엄웹스터, cognac', 'https://merriam-webster.com/dictionary/cognac'),
    ('메리엄웹스터, eau-de-vie', 'https://www.merriam-webster.com/dictionary/eau-de-vie'),
    ('Decanter, The complete guide to Cognac(2022. 2. 8.)', 'https://www.decanter.com/spirits/decanters-complete-guide-to-cognac-441636/'),
    ('Difford’s Guide, Cognac region & sub regions', 'https://www.diffordsguide.com/encyclopedia/998/bws/cognac-region-and-sub-regions'),
    ('Difford’s Guide, Cognac quality & age classifications', 'https://www.diffordsguide.com/encyclopedia/1001/bws/cognac-quality-age-classifications'),
    ('Difford’s Guide, Sidecar', 'https://www.diffordsguide.com/cocktails/recipe/4791/sidecar-classic-spec'),
    ('Difford’s Guide, Pisco Sour', 'https://www.diffordsguide.com/cocktails/recipe/1563/pisco-sour'),
    ('The Drinks Business, XO 10년(2018. 1. 12.)', 'https://www.thedrinksbusiness.com/2018/01/xo-classification-rises-to-10-year-minimum/'),
    ('The Drinks Business, 아르마냑 XO 10년(2018. 4.)', 'https://www.thedrinksbusiness.com/2018/04/armagnac-xo-age-requirement-increased-to-10-years/'),
    ('The Spirits Business, 2024년 코냑 수출(2025. 2. 7.)', 'https://www.thespiritsbusiness.com/?p=865635'),
    ('The Spirits Business, 2021년 코냑 판매(2022. 1. 20.)', 'https://www.thespiritsbusiness.com/2022/01/cognac-sales-jump-31-in-2021'),
    ('Just Drinks, 2025년 코냑 수출(2026. 3. 5.)', 'https://www.just-drinks.com/newsletters/cognac-export-slide-2025'),
    ('Just Drinks, 중국의 EU 브랜디 관세(2025. 7. 4.)', 'https://www.just-drinks.com/news/china-confirms-duties-on-eu-brandy-some-companies-exempt/'),
    ('RTE, 중국 브랜디 관세(2025. 7. 4.)', 'https://www.rte.ie/news/business/2025/0704/1521834-china-brandy-duties'),
    ('China Daily, EU 브랜디 최종 판정(2025. 7. 4.)', 'https://www.chinadaily.com.cn/a/202507/04/WS6867a7bba31000e9a573a3e6.html'),
    ('RFE/RL, 아르메니아 브랜디와 “코냑”(2021. 6. 21.)', 'https://www.rferl.org/a/armenian-brandy-cognac/31314620.html'),
    ('JancisRobinson.com, 피스코 전쟁(2019. 3. 19.)', 'https://www.jancisrobinson.com/articles/pisco-war-no-end-in-sight'),
    ('El Peruano, 원산지 명칭 피스코(2026. 7. 27.)', 'https://elperuano.pe/noticia/301155-el-mejor-brindis-patrio-tiene-respaldo-legal-compra-pisco-con-denominacion-de-origen'),
    ('Andina, 피스코 포도 품종(2021. 7. 25.)', 'https://andina.pe/ingles/noticia-dia-nacional-del-pisco-conoce-los-tipos-uva-dan-vida-a-nuestro-destilado-bandera-854758.aspx'),
    ('Vinetur, 브랜디 데 헤레스 새 나이 이름(2026. 1. 14.)', 'https://www.vinetur.com/2026011494759/la-union-europea-unifica-el-grado-alcoholico-minimo-del-cava-y-regula-nuevas-categorias-de-brandy-de-jerez.html'),
    ('Le Journal du Gers, BNIA 설명회(2024. 5. 10.)', 'https://www.lejournaldugers.fr/article/75518-eauze-le-bnia-fait-le-point-sur-la-production-et-la-vente-darmagnac.pdf'),
    ('VinePair, 코냑의 네 큰 상사(2022. 3. 8.)', 'https://vinepair.com/articles/four-major-cognac-houses/'),
    ('NPR, 코냑과 랩 음악(2009. 1. 2.)', 'https://www.npr.org/2009/01/02/98943891/french-cognac-makers-get-a-boost-from-rap-music'),
    ('The Conversation, From Black GIs to Puff Daddy(2023. 7. 12.)', 'https://theconversation.com/from-black-gis-to-puff-daddy-how-african-americans-fell-in-love-with-cognac-208244'),
]

TOC = [('what', '큰 이름·작은 이름', PC), ('law', '법의 정의', LAW), ('cognac', '코냑 산지', COG), ('make', '두 번 증류', '#B97A2A'), ('age', '나이 이름', OAK),
       ('france', '아르마냑·칼바도스', ARM), ('world', '세계의 브랜디', PIS), ('history', '역사', COG), ('numbers', '숫자', LAW), ('drink', '칵테일', CAL),
       ('next', '이어서', INK2), ('sources', '출처', INK3)]

SEARCH = ('욧빠라테(SK YOPPALATTE LAB)의 열 번째 주제 브랜디와 코냑. brandy, cognac, brandewijn, 와인 증류주, EU 규정 2019/787 4번·5번 범주, 미국 27 CFR 5.145, 한국 주세법 브랜디, '
          '코냑 AOC, 샤랑트, 그랑드 샹파뉴, 프티트 샹파뉴, 보르드리, 팽 부아, 봉 부아, 위니 블랑, 샤랑트식 단식 증류기, 브루이, 본 쇼프, 73.7%, 3월 31일, 트롱세·리무쟁 참나무, '
          'VS, VSOP, 나폴레옹, XO 10년, XXO, 콩트, 천사의 몫, 아르마냑, 블랑슈, 칼바도스, 페이 도주, 동프롱테, 브랜디 데 헤레스 솔레라, 피스코 페루 칠레, 그라파, 마르, 키르슈, 슬리보비츠, 팔린카, '
          '오지에, 마르텔, 레미 마르탱, 헤네시, 쿠르부아지에, 필록세라, 중국 반덤핑 관세, 아르메니아 코냑, 사이드카, 사제락, 알렉산더, 피스코 사워, 튤립 잔.')


def build(home='../index.html', sul_href='../sul/index.html', whisky_href='../whisky/index.html', nihonshu_href='../nihonshu/index.html',
          vodka_href='../vodka/index.html', wine_href='../wine/index.html'):
    facts = [('2', '년', '코냑의 최소 숙성(VS), XO는 10년'), ('73.7', '%', '코냑 증류의 상한 도수, 두 번 증류'),
             ('98', '%', '코냑 포도밭의 위니 블랑'), ('141', '백만 병', '2025년 코냑 출하, 2021년보다 37% 적음')]
    return chap.page(key='brandy', no='10', title='브랜디와 코냑: 과실의 증류주', h1='브랜디와 <em>코냑</em>',
                     sub='브랜디는 과실을 발효해 증류한 술의 큰 이름, 코냑은 그 가운데 <b>프랑스 샤랑트</b>의 이름. 법이 말하는 브랜디, 코냑의 크뤼와 두 번 증류, VS·VSOP·XO 읽는 법, '
                         '아르마냑과 칼바도스, 헤레스·피스코·그라파, 역사와 숫자, 칵테일까지 정리.',
                     facts=facts, toc=TOC, body=body_html(sul_href, whisky_href, nihonshu_href, vodka_href, wine_href), sources=SOURCES,
                     src_lead='모두 직접 열어 본 자료. EU·미국·한국의 법령과 프랑스·스페인·칠레의 원산지 사양서를 먼저, 동업 단체(BNIC, BNIA, IDAC)와 회사, 사전과 언론은 그렇다고 밝혀 적음. '
                              '자료끼리 수치가 다른 곳은 둘 다 적음.',
                     search=SEARCH, colors=(PC, PS, PL, MARK), css=CSS)


def door(href):
    return chap.door(href, no='10', tag='BRANDY', title='브랜디와 코냑',
                     desc='모든 코냑은 브랜디, 모든 브랜디가 코냑은 아님. <b>샤랑트의 두 번 증류</b>와 참나무통, VS·VSOP·XO 읽는 법, 아르마냑과 칼바도스, 피스코와 그라파까지 정리.',
                     facts=[('2', '년', '코냑 최소 숙성'), ('73.7', '%', '증류 상한'), ('98', '%', '위니 블랑')],
                     keyline='튤립 잔과 참나무통, 청포도와 사과.', keys=[('코냑', COG), ('아르마냑', ARM), ('칼바도스', CAL)],
                     go='브랜디와 코냑으로', art=br_art(), colors=(PC, PS, PL))


ART_WORDS = ('포도', '참나무통')

NEXT = (PC, '과일 줄기 · 와인을 증류한 술', '브랜디와 코냑', '과실의 증류주 브랜디와 그 안의 코냑. 샤랑트의 두 번 증류, VS·VSOP·XO, 아르마냑과 칼바도스, 피스코와 그라파.')


if __name__ == '__main__':
    import os, sys
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(chap.HERE, '..', 'brandy', 'index.html')
    html = build()
    with open(out, 'w', encoding='utf-8') as f:
        f.write(html)
    print(out, f'{len(html.encode()) / 1024:.0f} KB')
