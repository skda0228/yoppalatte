"""욧빠라테 주제 09 — 보드카 전쟁.
언론이 "보드카 전쟁"이라 부른 EU 정의 싸움(2005~2008)을 줄기로, 보드카 벨트와 와인 벨트, 법이 말하는 보드카(EU·미국·폴란드·한국),
만드는 법, 근거 없는 세 이야기(폴란드-소련 재판, 이시도르 수도사, 멘델레예프 40도), 국가의 술 러시아, 상표와 제재의 싸움, 숫자, 칵테일로 정리.
그림은 모두 여기서 직접 그린 SVG. 지도 좌표는 more_geo.json(Natural Earth, 퍼블릭 도메인). vodka/index.html 자리에 놓인다."""
from lib import blend
from lib import INK, INK2, INK3, RULE, SANS, MONO, SERIF, sec, chart, box, table, cards, numlist, mapbox, timeline, hbar, tint
import chap
from chap import tx, halo, ot, one, rules, key, nextcards, recipes, P, basemap, dot

PC, PS, PL, MARK = '#34598A', '#EBF0F8', '#C8D6EA', '#D4E0F1'     # 이 페이지의 색: 서늘한 청색
BELT, BELT_S = '#2C7387', '#E3F0F3'      # 보드카 벨트(제한하자는 쪽)
LIB, LIB_S = '#9A3B52', '#F6E7EB'        # 영국이 이끈 쪽(그대로 두자는 쪽)
RUS, RUS_S = '#5B4F8E', '#ECEAF5'        # 러시아·소련
GRAIN = '#A9812A'                        # 곡물·감자
LAW = '#5B6B7A'
POLC = '#B5453A'                         # 폴란드


# ── 02 지도 ────────────────────────────────────────────
GIS = [  # 번호, 이름, 나라, 경도, 위도, 덧말, (dx, dy, 정렬)
    (1, 'Polska Wódka', '폴란드', 19.4, 52.0, '보드카, 가향 보드카 둘 다', (16, 5, 'start')),
    (2, 'Svensk Vodka', '스웨덴', 15.0, 59.6, '스웨덴 보드카', (-16, 5, 'end')),
    (3, 'Suomalainen Vodka', '핀란드', 25.5, 62.4, '핀란드 보드카', (16, 5, 'start')),
    (4, 'Estonian vodka', '에스토니아', 25.6, 58.7, '에스토니아 보드카', (16, -6, 'start')),
    (5, 'Originali lietuviška degtinė', '리투아니아', 23.9, 55.3, '리투아니아 보드카, 가향도', (16, 10, 'start')),
    (6, 'Żubrówka 지역 이름', '폴란드 북포들라시에', 23.2, 53.1, '들소풀 추출물을 넣은 허브 보드카', (16, 14, 'start')),
]


def belt_map():
    fills = {k: tint(BELT, .55) for k in ('POL', 'FIN', 'SWE', 'EST', 'LVA', 'LTU')}
    fills['DEU'] = tint(BELT, .22)
    fills.update({k: tint(LIB, .45) for k in ('GBR', 'IRL', 'NLD', 'FRA')})
    fills.update({k: tint(LIB, .16) for k in ('AUT', 'HUN', 'ITA', 'ESP')})
    fills.update({k: tint(RUS, .16) for k in ('RUS', 'UKR', 'BLR')})
    W, H, base = basemap('europe', fills=fills, base='#F3F1EA', stroke='#C9C3B4')
    o = [f'<svg class="ch-map" viewBox="0 0 {W} {H}" role="img" aria-label="2005~2008 EU 보드카 정의 싸움의 두 편. 보드카를 감자·곡물로만 만들자는 쪽은 폴란드, 핀란드, 스웨덴, 발트 세 나라(한 자료는 독일도), '
         f'그대로 두자는 쪽은 영국이 이끌고 아일랜드, 네덜란드, 프랑스 등(자료마다 다름). 러시아, 우크라이나, 벨라루스는 EU 밖. 번호는 EU 보드카 지리적 표시.">']
    o.append(base)
    for x, y, s, c, an in [(468, 200, '보드카 벨트', BELT, 'middle'), (172, 470, '영국이 이끈 쪽', LIB, 'middle'), (780, 470, 'EU 밖', RUS, 'middle')]:
        o.append(halo(x, y, s, 22, 900, c, an, SERIF))
    o.append(halo(338, 500, '독일(한 자료만)', 13, 700, BELT, 'middle'))
    o.append(halo(125, 770, '연하게: 한 자료만 꼽은 나라', 13, 700, LIB, 'middle'))
    for n, nm, _c, lon, lat, _d, (dx, dy, an) in GIS:
        x, y = P('europe', lon, lat)
        o.append(dot(x, y, n, BELT, 12))
    o.append('</svg>')
    return ''.join(o)


def gi_list():
    return numlist([(n, BELT, nm, f'{c} · {d}') for n, nm, c, _x, _y, d, _p in GIS])


# ── 03 2008년의 타협 ───────────────────────────────────
def routes_svg():
    W, H = 900, 270
    o = [f'<svg class="ch-svg" viewBox="0 0 {W} {H}" role="img" aria-label="2008년 EU 규칙의 두 길. 감자나 곡물, 또는 둘로만 만들면 그냥 보드카. 그 밖의 농산물(당밀, 사과, 포도 등)로 만들면 보드카라 부를 수는 있지만 '
         f'같은 시야에 무엇으로 만들었는지 표시해야 함.">']
    rows = [(26, '감자 · 곡물', '또는 둘 다', GRAIN, '보드카', '그대로', BELT),
            (148, '그 밖의 농산물', '당밀 · 사과 · 포도 · 사탕무 …', LIB, '보드카', '+ “produced from …” 원료 표시', LIB)]
    for y, a, b, c, n, lab, lc in rows:
        o.append(f'<rect x="20" y="{y}" width="260" height="96" rx="16" fill="{tint(c, .14)}" stroke="{c}" stroke-width="1.8"/>')
        o.append(tx(150, y + 44, a, 18, 800, c, 'middle', SERIF))
        o.append(tx(150, y + 70, b, 11.5, 600, INK2, 'middle'))
        o.append(f'<path d="M282,{y + 48} H500" stroke="{INK3}" stroke-width="2"/><path d="M496,{y + 42} l10,6 l-10,6 z" fill="{INK3}"/>')
        o.append(tx(392, y + 40, '발효 · 증류', 11, 700, INK3, 'middle'))
        # 병
        bx = 540
        o.append(f'<path d="M{bx + 14},{y + 6} h18 v18 q14,8 14,24 v42 q0,6 -6,6 h-48 q-6,0 -6,-6 v-42 q0,-16 14,-24 z" fill="#F4F7FA" stroke="{PC}" stroke-width="1.6"/>')
        o.append(f'<rect x="{bx + 2}" y="{y + 50}" width="42" height="22" rx="3" fill="#fff" stroke="{PC}" stroke-width="1"/>')
        o.append(tx(bx + 23, y + 65, n, 10, 800, PC, 'middle'))
        o.append(tx(620, y + 44, n, 18, 900, PC, 'start', SERIF))
        o.append(tx(620, y + 70, lab, 12.5, 700, lc))
    o.append(tx(450, 262, '규정 (EC) No 110/2008, 지금은 (EU) 2019/787 부속서 I 15번. 원료 표시는 법적 이름과 같은 시야에.', 11, 600, INK3, 'middle'))
    o.append('</svg>')
    return ''.join(o)


# ── 04 한국 법: 숯 한 겹 ─────────────────────────────────
def korea_svg():
    W, H = 900, 250
    o = [f'<svg class="ch-svg" viewBox="0 0 {W} {H}" role="img" aria-label="한국 주세법에서 주정을 물로 희석하면 소주, 자작나무숯으로 여과해 무색 투명하게 만들면 일반증류주(보드카 쪽)로 갈림.">']
    o.append(f'<rect x="20" y="78" width="230" height="92" rx="16" fill="{tint(PC, .12)}" stroke="{PC}" stroke-width="1.8"/>')
    o.append(tx(135, 116, '주정', 20, 900, PC, 'middle', SERIF))
    o.append(tx(135, 142, '알코올분 85도 이상으로 증류', 11.5, 600, INK2, 'middle'))
    for y, a, b, c, lab in [(24, '소주', '“주정 또는 곡물주정을 물로 희석한 것”', '#3F7590', '물로 희석'),
                            (146, '일반증류주', '“자작나무숯으로 여과하여 무색·투명하게 제성한 것”', BELT, '자작나무숯 여과')]:
        o.append(f'<path d="M252,124 C330,124 330,{y + 40} 410,{y + 40}" fill="none" stroke="{c}" stroke-width="2.2"/>')
        o.append(tx(330, y + 30 if y < 100 else y + 62, lab, 12, 800, c, 'middle'))
        o.append(f'<rect x="412" y="{y}" width="468" height="80" rx="16" fill="{tint(c, .12)}" stroke="{c}" stroke-width="1.8"/>')
        o.append(tx(432, y + 34, a, 18, 900, c, 'start', SERIF))
        o.append(tx(432, y + 60, b, 11.5, 600, INK2))
    o.append(tx(450, 244, '주세법 [별표] 주류의 종류별 세부 내용. 별표에는 “보드카”라는 낱말이 없음. 소주 정의는 자작나무숯으로 여과한 것을 뺌.', 11, 600, INK3, 'middle'))
    o.append('</svg>')
    return ''.join(o)


# ── 05 만드는 법 ───────────────────────────────────────
def make_svg():
    W, H = 900, 240
    steps_ = [('원료', '곡물 · 감자 · 당밀 · 포도 …', GRAIN), ('발효', '효모로 술덧', '#8A7A4A'), ('연속식 증류', '95~97%까지', PC),
              ('여과', '숯 · 은 · 석영 …', BELT), ('희석', '물로 40% 안팎', '#3F7590')]
    o = [f'<svg class="ch-svg" viewBox="0 0 {W} {H}" role="img" aria-label="보드카 만드는 순서. 원료, 발효, 연속식 증류로 95~97%, 숯 등으로 여과, 물로 희석해 40% 안팎. 나무통 숙성은 없음.">']
    bw, gap = 160, 14
    for i, (a, b, c) in enumerate(steps_):
        x = 14 + i * (bw + gap)
        o.append(f'<rect x="{x}" y="40" width="{bw}" height="96" rx="16" fill="{tint(c, .14)}" stroke="{c}" stroke-width="1.8"/>')
        o.append(tx(x + bw / 2, 26, f'0{i + 1}', 11, 700, c, 'middle', MONO))
        o.append(tx(x + bw / 2, 84, a, 17, 800, c, 'middle', SERIF))
        o.append(tx(x + bw / 2, 110, b, 11.5, 600, INK2, 'middle'))
        if i:
            o.append(f'<path d="M{x - gap + 2},88 h{gap - 6}" stroke="{INK3}" stroke-width="2"/>')
    o.append(f'<rect x="14" y="160" width="{5 * bw + 4 * gap}" height="54" rx="14" fill="#fff" stroke="{RULE}" stroke-width="1.4" stroke-dasharray="5 4"/>')
    o.append(tx(14 + (5 * bw + 4 * gap) / 2, 186, '나무통 숙성 없음', 15, 800, LIB, 'middle', SERIF))
    o.append(tx(14 + (5 * bw + 4 * gap) / 2, 205, '미국: 나무통에 숙성·보관 금지. EU: 색을 넣을 수 없음.', 11.5, 600, INK2, 'middle'))
    o.append('</svg>')
    return ''.join(o)


# ── 첫 화면 그림 ───────────────────────────────────────
def vd_art(W=640, H=300):
    """서리 낀 병, 작은 잔 두 개, 호밀 이삭, 감자. 직접 그린 그림."""
    o = [f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="서리 낀 투명한 보드카 병, 작은 잔 두 개, 호밀 이삭과 감자 그림">']
    o.append(f'<line x1="10" y1="262" x2="{W - 10}" y2="262" stroke="#41587A" stroke-width="2"/>')
    # 호밀 이삭
    for k, x in enumerate((70, 96, 122)):
        o.append(f'<path d="M{x},262 q{-6 + k * 6},-90 {-2 + k * 4},-170" fill="none" stroke="#B4914A" stroke-width="2.4"/>')
        for j in range(7):
            yy = 104 + j * 13 - k * 4
            xx = x - 2 + k * 2 + (j * .4)
            o.append(f'<ellipse cx="{xx - 6:.1f}" cy="{yy}" rx="5" ry="8" transform="rotate(-25 {xx - 6:.1f} {yy})" fill="#DDBB6E" stroke="#A9812A" stroke-width="1"/>')
            o.append(f'<ellipse cx="{xx + 6:.1f}" cy="{yy + 5}" rx="5" ry="8" transform="rotate(25 {xx + 6:.1f} {yy + 5})" fill="#E6C77E" stroke="#A9812A" stroke-width="1"/>')
    # 감자
    for cx, cy, rx in ((180, 244, 30), (226, 250, 22)):
        o.append(f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{rx * .62:.0f}" fill="#D7B585" stroke="#8E6B3E" stroke-width="1.6"/>')
        o.append(f'<circle cx="{cx - rx / 3:.0f}" cy="{cy - 4}" r="1.8" fill="#8E6B3E"/><circle cx="{cx + rx / 3:.0f}" cy="{cy + 3}" r="1.8" fill="#8E6B3E"/>')
    # 병
    bx = 330
    o.append(f'<path d="M{bx - 16},38 h32 v50 q34,16 34,56 v108 q0,10 -10,10 h-80 q-10,0 -10,-10 v-108 q0,-40 34,-56 z" fill="#EEF4FA" stroke="{PC}" stroke-width="2.2"/>')
    o.append(f'<rect x="{bx - 18}" y="26" width="36" height="18" rx="4" fill="{PC}"/>')
    o.append(f'<path d="M{bx - 40},120 q-8,40 -4,120" stroke="#fff" stroke-width="8" stroke-linecap="round" opacity=".9"/>')
    for i in range(14):
        o.append(f'<circle cx="{bx - 38 + (i * 37) % 76}" cy="{132 + (i * 53) % 110}" r="{1.2 + (i % 3) * .6:.1f}" fill="#fff" opacity=".9"/>')
    o.append(f'<rect x="{bx - 34}" y="160" width="68" height="46" rx="4" fill="#fff" stroke="{PC}" stroke-width="1.2"/>')
    o.append(f'<line x1="{bx - 24}" y1="176" x2="{bx + 24}" y2="176" stroke="{PC}" stroke-width="3"/>')
    o.append(f'<line x1="{bx - 18}" y1="190" x2="{bx + 18}" y2="190" stroke="{tint(PC, .5)}" stroke-width="2"/>')
    # 잔 두 개
    for gx in (470, 540):
        o.append(f'<path d="M{gx - 22},196 h44 l-6,62 q-16,6 -32,0 z" fill="#F7FAFD" stroke="{PC}" stroke-width="1.8"/>')
        o.append(f'<path d="M{gx - 19},214 h38 l-4,40 q-15,5 -30,0 z" fill="#E1ECF6"/>')
    o.append('</svg>')
    return ''.join(o)


CSS = r'''
.vd-two{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:16px}
@media (max-width:760px){.vd-two{grid-template-columns:minmax(0,1fr)}}
.vd-q{margin:0 0 18px;padding:14px 18px;border-left:4px solid var(--c);background:var(--s);border-radius:0 12px 12px 0;font-family:var(--serif);font-size:16.5px;line-height:1.65;color:var(--ink)}
.vd-q small{display:block;margin-top:6px;font-family:var(--sans);font-size:12.5px;color:var(--ink-3)}
'''


def quote(text, who, c=BELT, s=BELT_S):
    return f'<blockquote class="vd-q" style="--c:{c};--s:{s}">{text}<small>{who}</small></blockquote>'


def body_html(sul_href, jeontongju_href, rum_href, whisky_href):
    o = []
    # 01 보드카 전쟁이라는 말
    o.append(sec('01', 'wars', '“보드카 전쟁”이라 불린 싸움',
                 '언론이 실제로 <b>“보드카 전쟁(vodka war)”</b>이라 부른 일은 2005~2008년 EU의 <b>보드카 정의 싸움</b>. 폴란드와 소련의 “보드카 재판”은 그렇게 불렸지만 없던 일로 밝혀졌고, '
                 '상표와 무역의 다툼은 이 페이지가 같은 이름 아래 묶은 것.'))
    o.append(one('보드카 전쟁 = “무엇으로 만들어야 <em>보드카</em>인가”를 두고 <em>보드카 벨트</em>와 나머지 유럽이 부딪친 싸움.<br>'
                 '결과는 2008년의 타협: 무엇으로 만들어도 보드카, 다만 감자·곡물이 아니면 <em>원료를 표시</em>.'))
    o.append(cards([
        dict(no='2005 – 2008', name='EU 정의 싸움', color=BELT, soft=BELT_S, line='“보드카 전쟁”이라 불린 바로 그 일',
             spec=[('쟁점', '원료를 감자·곡물로 제한할지'), ('결과', '제한 없음 + 원료 표시'), ('표결', '유럽의회 찬성 522')],
             desc='아이리시 타임스(2007), BeverageDaily(2006), NBC 뉴스(2006)가 모두 “vodka war”라는 말로 보도. 03 구역에서 자세히.'),
        dict(no='1977 – 1982', name='폴란드와 소련의 “재판”', color=RUS, soft=RUS_S, line='이름만 있고 사건은 없음',
             spec=[('이야기', '국제 중재가 1982년 소련 손을 들어 줌'), ('근거', '재판 기록 없음')],
             desc='역사가 마크 슈라드(Vodka Politics)는 이 “이른바 소련-폴란드 보드카 전쟁”의 재판이 열린 적이 없다고 밝힘. 06 구역에서 자세히.'),
        dict(no='1972 – 2022', name='상표와 무역의 다툼', color=LIB, soft=LIB_S, line='이 페이지가 묶은 이름',
             spec=[('상표', '스미르노프, 스톨리치나야'), ('무역', '펩시 물물교환, 2022년 수입 금지')],
             desc='사건은 법원과 정부 문서로 확인되지만, 이번에 읽은 자료에서는 “보드카 전쟁”이라는 이름이 붙지 않음. 08 구역에서 자세히.'),
    ], cols=3))
    o.append('</section>')

    # 02 보드카 벨트
    o.append(sec('02', 'belt', '보드카 벨트와 와인 벨트',
                 '감자·곡물로만 만들자는 쪽은 <b>폴란드, 핀란드, 스웨덴, 발트 세 나라</b>. 그대로 두자는 쪽은 <b>영국</b>이 이끌고, 포도·사탕무·당밀로 보드카를 만드는 나라들이 함께함.'))
    o.append(quote('“보드카 벨트와 와인 벨트의 싸움이고, 그 사이에 맥주 벨트가 있다. 결정은 맥주 벨트가 한다.”',
                   '핀란드 유럽의회 의원 라세 레흐티넨, 아이리시 타임스(2007. 6. 20.)에 인용된 말을 옮김'))
    o.append(chart('두 편과 보드카 지리적 표시', mapbox(belt_map(), side=gi_list()),
                   '색: 진하게는 두 자료 이상이 꼽은 나라, 연하게는 한 자료만 꼽은 나라. 번호는 EU에 등록된 보드카 지리적 표시',
                   '편 가르기는 아이리시 타임스(2007), BeverageDaily(2006·2007), NBC(2006), RFE/RL(2007)이 서로 다르게 적어, 두 자료 이상이 겹치는 나라만 진하게 칠함. 영국 쪽은 “포도·사탕무·당밀을 쓰는 나라들”로 보는 것이 가장 안전한 표현. '
                   '지리적 표시는 규정 (EC) No 110/2008 부속서 III(2020. 1. 31. 판)의 목록. 점의 위치는 그림용.'))
    o.append(chart('두 편의 말', table(
        ['', '감자·곡물로만(보드카 벨트)', '그대로 두자(영국이 이끈 쪽)'],
        [['원하는 것', '위스키·진처럼 원료를 정해 둔 정의', '포도·사탕무·감귤류도 허용하던 20년 가까운 규칙 유지'],
         ['근거', 'EU 보드카 생산의 약 70%, 소비의 65%가 이 나라들(그쪽 의원들의 주장)', '소비자 조사에서 원료를 댈 수 있는 사람은 1%(유럽보드카연맹 주장)'],
         ['한마디', '“보드카가 알코올 쓰레기통이 되길 원치 않는다”(알렉산더 스투브, 핀란드)', '“폴란드 밖 소비자는 원료를 모르고, 더 중요하게는 신경 쓰지 않는다”(크리스 스콧윌슨, 연맹 변호사)'],
         ['걱정', '보드카의 역사와 품질', '자체 상표 보드카가 “순수 백색 증류주”로 바뀔 수 있음, 미국과 무역 분쟁']], minw=640),
        '인용은 기사에 실린 말을 옮긴 것',
        '아이리시 타임스(2007. 6. 20.), BeverageDaily(2006. 6. 28., 2007. 6. 20.), NBC 뉴스(2006). 유럽보드카연맹(EVA)은 스웨덴이 1958년, 핀란드가 1965년에야 첫 “보드카”를 냈고 스미르노프는 1952년부터 영국에서 생산했다고 반박.'))
    o.append('</section>')

    # 03 EU 정의 싸움
    o.append(sec('03', 'eu', 'EU 정의 싸움의 경과',
                 '2005년 12월 집행위원회 안에서 시작해 2008년 5월 20일 적용까지. 마지막 표결의 결론은 <b>“원료는 자유, 표시는 의무”</b>.'))
    o.append(timeline([
        ('2005. 12.', '집행위원회 증류주 규정안', '절차 번호 2005/0028(COD). 집행위 안은 기존 규칙(농산물 유래 에틸알코올이면 보드카)을 대체로 유지.'),
        ('2006. 6.', '“보드카 전쟁이 EU를 가르다”', '폴란드가 스웨덴·핀란드·발트·독일과 함께 감자·곡물만을 주장. 영국·아일랜드·네덜란드는 유럽보드카연맹 편(BeverageDaily).'),
        ('2006 하반기', '핀란드 의장국의 중재', '피셔 보엘 농업 집행위원은 “Polish Vodka” 같은 지역 이름을 타협안으로 제시(NBC).'),
        ('2007. 1. 30.', '환경위원회 수정안', '보고자 호르스트 슈넬하르트(독일). 감자·곡물·당밀이 아니면 판매 이름과 “같은 시야”에 “○○로 만듦” 표시.'),
        ('2007. 6. 18.', '의회 로비의 보드카 한 잔', '표결 전날 밤 폴란드 쪽이 의회 로비에서 의원과 직원에게 보드카를 무료로 돌림(아이리시 타임스).'),
        ('2007. 6. 19.', '유럽의회 본회의', '찬성 522, 반대 148, 기권 15. 전통 보드카는 곡물이나 감자로만(당밀은 아님), 다른 원료는 표시하면 허용. 표시 크기는 정하지 않음.'),
        ('2008. 1. 15.', '규정 (EC) No 110/2008', '이사회는 가중다수결로 채택, 폴란드와 스웨덴 반대, 리투아니아 기권. 2008. 2. 20. 발효, 5. 20. 적용.'),
        ('2013. 1. 13.', '폴란드의 답', '자국 지리적 표시 “Polska Wódka”를 폴란드산 호밀·밀·보리·귀리·트리티케일·감자로만, 모든 공정은 폴란드에서로 좁힘.'),
        ('2019', '규정 (EU) 2019/787', '새 증류주 규정에도 2008년의 타협을 그대로 둠.'),
    ], BELT))
    o.append('<div class="vd-two">' + chart('2007. 6. 19. 유럽의회 표결', hbar([
        ('찬성', 522, BELT), ('반대', 148, LIB), ('기권', 15, INK3)], unit='표'),
        '1독회 본회의, 이사회와 합의한 타협안', '유럽의회 입법관측소(OEIL). BeverageDaily는 반대를 128로 적었으나 의회 기록을 따름.')
             + chart('보드카 벨트의 몫(주장)', hbar([('EU 보드카 생산', 70, BELT), ('EU 보드카 소비', 65, tint(BELT, .7))], unit='%'),
                     '폴란드·핀란드·스웨덴·발트 의원들이 댄 수치', '아이리시 타임스(2007. 6. 20.). 통계 원표는 확인하지 못함.') + '</div>')
    o.append(chart('2008년의 타협: 두 갈래 길', routes_svg(), '직접 그린 그림',
                   '규정 (EC) No 110/2008 부속서 II 15번과 (EU) 2019/787 부속서 I 15번(영국 정부 법령 사이트의 채택본). Agence Europe(2007. 6. 20.)은 원료 표시의 예로 당밀·사과·포도를 듦. '
                   '디아지오의 시락(Cîroc)은 프랑스 포도로 만드는 보드카(아이리시 타임스).'))
    o.append(box('미국과 세계무역기구', '영국은 제한이 생기면 세계무역기구(WTO) 분쟁이 될 수 있다고 경고했고, 유럽보드카연맹은 미국이 EU 보드카를 5억 유로어치 산다는 숫자를 내세움(BeverageDaily 2006). '
                 '디아지오 쪽은 메이플 시럽이나 옥수수로 만든 미국 보드카가 막히면 미국이 보복할 수 있다고 함(NBC). 표결 뒤 스투브 의원은 “잔이 반은 찼다”고 평가.'))
    o.append('</section>')

    # 04 법이 말하는 보드카
    o.append(sec('04', 'law', '법이 말하는 보드카',
                 '보드카는 <b>원료보다 증류와 처리</b>로 정의되는 술. 원료의 맛을 “골라서 줄이는” 증류와 숯 여과가 핵심이고, 나라마다 도수의 문턱이 다름.'))
    o.append(chart('네 곳의 정의', table(
        ['', 'EU', '미국', '폴란드 “Polska Wódka”', '한국'],
        [['근거', '규정 (EU) 2019/787 부속서 I 15번', '27 CFR 5.142', '2006년 증류주법 제38조(2013. 1. 13. 시행 개정)', '주세법 별표'],
         ['원료', '감자·곡물 또는 그 밖의 농산물', '어떤 재료든(중성 증류주)', '폴란드산 호밀·밀·보리·귀리·트리티케일·감자', '주정 등 알코올이 든 재료'],
         ['증류', '원료와 발효 부산물의 특성을 골라서 줄이도록', '95% 이상으로', '농업 증류액 88% 이상(명세서)', '증류 후 자작나무숯 여과, 무색·투명'],
         ['최소 도수', ('37.5%', 'n'), ('40%', 'n'), ('37.5~55%', 'n'), ''],
         ['단맛', '1 L에 8 g 이하', '1 L에 설탕 2 g, 구연산 1 g까지', '', ''],
         ['색과 통', '색을 넣을 수 없음', '나무통 숙성·보관 금지', '', ''],
         ['이름 표시', '감자·곡물이 아니면 “produced from …”', '“숯 여과” 표시에는 숯 양 기준', '모든 공정 폴란드', '“보드카”라는 낱말 없음(일반증류주)']], minw=760),
        '빈 칸은 해당 문서에 따로 정하지 않았거나 이번에 확인하지 못한 값',
        'EU는 영국 정부 법령 사이트의 채택본, 미국은 코넬 법률정보원(LII)이 옮긴 현행 조문(eCFR은 열리지 않음), 폴란드는 의회(Sejm) 법령 PDF와 영국 정부가 게시한 지리적 표시 명세서. '
        'EU 메탄올 상한은 순수 알코올 1 hL당 10 g.'))
    o.append(box('미국, 2020년에 “무색무취” 조항을 지움', '예전 미국 규정은 보드카를 “뚜렷한 특성, 향, 맛, 색이 없는” 술로 정의. 주류담배세무역국(TTB)은 2020. 4. 2. 최종 규칙에서 이 문구가 '
                 '“더는 소비자의 기대를 반영하지 않는다”며 삭제(2020. 5. 4. 시행). 대신 설탕 1 L당 2 g, 구연산 1 g까지 처리를 명문화.'))
    o.append(box('“러시아 보드카”는 러시아의 원산지 명칭', '러시아는 “Русская водка”(러시아 보드카)를 특허청(로스파텐트) 원산지 명칭으로 등록. 지역은 “러시아 연방 국경보다 좁지 않음”, 권리자는 여러 곳. '
                 '이번에 읽은 자료(IP 워치 2012)에는 EU나 국제 보호 이야기가 없음.'))
    o.append(chart('한국 법에서 소주와 보드카를 가르는 것', korea_svg(), '숯 한 겹의 차이',
                   '주세법 [별표] 주류의 종류별 세부 내용(국가법령정보센터 첨부 파일, 개정일 표시 없음). 식품안전나라는 일반증류주를 “고량주, 럼, 진, 보드카, 데킬라 등”으로 설명. '
                   '희석식 소주와 보드카가 둘 다 고도로 정제한 주정에 물을 타는 술이라는 비교는 이 페이지의 정리.'))
    o.append(blend([
        ('EU', '', '향은 원료를 발효·증류한 액에 원래 있는 천연 향만. 색은 넣을 수 없음. 단맛은 맛을 둥글게 하는 만큼, 1 L에 8 g 이하'),
        ('미국', '', '설탕 1 L에 2 g, 구연산 1 g까지 처리 허용. 나무통 숙성·보관 금지'),
    ], 'EU 규정 2019/787 부속서 I 15번(채택본), 미국 27 CFR 5.142. 보드카는 숙성 기간을 정하지 않는 술이라 나이를 맞추려 섞는 규칙도 없음.'))
    o.append('</section>')

    # 05 만드는 법
    o.append(sec('05', 'make', '만드는 법: 맛을 덜어 내는 증류',
                 '보드카는 증류로 <b>맛을 지우는</b> 쪽에 가까운 술. 그래도 법은 숯·처리로 생기는 “특별한 관능적 특성”을 인정함.'))
    o.append(chart('보드카가 되기까지', make_svg(), '직접 그린 흐름도',
                   '원료와 증류 도수, 희석 도수는 슈라드의 옥스퍼드 증류주·칵테일 사전 「vodka」 항목. 95~97%는 공비(共沸) 한계. 여과 재료는 같은 항목과 디퍼즈 가이드.'))
    o.append(cards([
        dict(no='RAW', name='원료', color=GRAIN, soft='#F7F0DE', line='전통은 호밀·밀·감자·사탕무 당밀',
             spec=[('나중에', '옥수수, 쌀, 과일, 수수, 콩, 설탕, 우유까지'), ('포도', '시락, 키프로스·헝가리·불가리아')],
             desc='슈라드 사전 항목. 무역지는 약 96%로 증류하면 원료의 맛 대부분이 사라진다고 설명(BeverageDaily 2006).'),
        dict(no='FILTER', name='여과', color=BELT, soft=BELT_S, line='숯, 은, 석영 …',
             spec=[('가장 흔함', '자작나무 숯'), ('냉각 여과', '-2 ℃ ~ -12 ℃')],
             desc='러시아는 1780년 테오도르 로비츠를 숯 여과의 발명자로 꼽지만 스웨덴과 폴란드도 같은 주장(디퍼즈 가이드). 숯은 “은은한 단 스모키함”을 준다는 시음평도 있음.'),
        dict(no='POLUGAR', name='폴루가르', color=RUS, soft=RUS_S, line='단식 증류기로 만들던 옛 러시아 술',
             spec=[('1895년 뒤', '정류(精溜) 주정이 표준'), ('지금', '되살리는 움직임')],
             desc='국가 독점이 다시 시작된 뒤 단식 증류 폴루가르는 금지됐고 근래 복원(슈라드 사전 항목). “불에 태운 포도주”가 그 조상.'),
    ], cols=3))
    o.append('</section>')

    # 06 세 가지 이야기
    o.append(sec('06', 'myths', '근거 없는 세 이야기',
                 '보드카의 기원과 40도에 관한 가장 유명한 이야기 셋은 모두 <b>근거를 찾을 수 없는 이야기</b>. 학자들이 어디서 나왔는지까지 추적해 둠.'))
    o.append(cards([
        dict(no='1977 – 1982', name='폴란드 대 소련, 보드카 재판', color=RUS, soft=RUS_S, line='“1982년 중재 재판소가 소련 손을 들어 줬다”',
             spec=[('출처', '포흘료프킨 『보드카의 역사』'), ('사실', '그런 재판 기록 없음')],
             desc='슈라드: 헤이그 평화궁의 국제 재판소는 “그런 사건을 다룬 적이 없음”. 전 소련 수출 관료들도 그런 연구를 맡긴 적이 없다고 확인. 슈라드는 책의 상당 부분이 “완전한 날조”라고 평가.'),
        dict(no='1430년대', name='크렘린의 수도사 이시도르', color=PC, soft=PS, line='“추도프 수도원에서 첫 러시아 보드카”',
             spec=[('출처', '같은 책'), ('사실', '문서 근거 전혀 없음')],
             desc='슈라드: 이 이야기에는 “사실 근거나 기록이 전혀 없음”. 누가 보드카를 처음 만들었는지는 “영영 모를 수도 있음”.'),
        dict(no='1865 · 1894', name='멘델레예프의 40도', color=LIB, soft=LIB_S, line='“주기율표의 화학자가 40도를 정했다”',
             spec=[('박사 논문', '알코올과 물의 결합(1865)'), ('사실', '40도가 최적이라는 주장 없음')],
             desc='물리학자 실체프(Physics Today 2019): 논문 어디에도 40도가 최적이라는 말이 없음. 이 이야기는 20세기 초에 생겼고 텔레비전과 책으로 퍼짐. 40도를 누가 언제 정했는지는 확인되지 않음.'),
    ], cols=3))
    o.append(box('기원은 아직 모름', '증류는 12세기 연금술사의 약에서 출발해 1290년 무렵부터 제노바 상인의 길을 따라 북쪽으로 전해졌을 것으로 봄. 1250년대 자작나무 껍질 문서에 “보드카”가 있다는 주장은 고고학자와 언어학자가 부정(슈라드). '
                 '러시아와 폴란드의 주장이 엇갈리고 “확정적 증거는 없음”(아이리시 타임스 2005).'))
    o.append('</section>')

    # 07 국가의 술
    o.append(sec('07', 'state', '두 나라의 보드카 역사',
                 '폴란드에서는 1405년 법원 문서에 <i>wódka</i>가 처음 나오고, 러시아에서는 보드카가 수백 년 동안 <b>국가 재정의 기둥</b>.'))
    o.append('<div class="vd-two">' + chart('폴란드', timeline([
        ('1405', '“wódka”의 첫 기록', '법원 문서(Akta Grodzkie i Ziemskie). 아마 증류한 약을 가리킴.'),
        ('1454', '그단스크의 증류기', '보드카 증류기가 문서에 등장.'),
        ('1528', '“gorzałka”', '무르멜리우스 사전에 처음. 오래도록 증류주를 부르던 주된 말.'),
        ('1534', '팔리미에시의 책', '약초와 보드카에 관한 책 출간.'),
        ('1580년대', '포즈난에 증류소 49곳', '그전에 크라쿠프에서 대규모 생산.'),
        ('19세기 초', '감자 보드카', '감자로도 만들기 시작.'),
    ], POLC), '', '폴란드 지리적 표시 명세서(업계가 쓴 역사)와 슈라드 사전 항목. 1405년 문서의 지역(산도미에시)은 확인하지 못함.')
             + chart('러시아', timeline([
                 ('16세기 초', '“불에 태운 포도주”', '모스크바에 아쿠아 비테가 자리 잡음. 대사 헤르베르슈타인이 식사 첫머리에 마시는 귀족을 기록.'),
                 ('1552', '국영 술집 카박', '카잔 정복 뒤 이반 4세가 도입. 1649년 법전은 카박 밖 매매를 금지.'),
                 ('1863', '징세 청부 폐지', '소비세로 바꿈.'),
                 ('1894', '비테의 국가 독점', '1896년부터 여러 지방에서 시행.'),
                 ('1914', '금주령', '전쟁 동원과 함께. 니콜라이 2세는 “영원히” 국영 판매를 없애겠다는 전보.'),
                 ('1925', '독점 부활', '스탈린 때 국가 보드카 독점 재개.'),
                 ('1985 · 1992', '절주 운동과 독점 폐지', '고르바초프의 절주 운동이 재정을 줄임. 1992년 5월 독점 폐지.'),
             ], RUS), '', '허릴리 「주류 독점」(러시아사 백과사전), 슈라드(옥스퍼드 사전, TIME 2021). 국가 독점의 시작을 1472년(이반 3세)으로 보는 기사도 있어 자료가 엇갈림.') + '</div>')
    o.append(chart('러시아 국가 수입 가운데 보드카', hbar([
        ('1724년', 11, tint(RUS, .55)), ('1795년', 30, tint(RUS, .8)), ('1914년 무렵', 33, RUS, '“3분의 1”')], unit='%', maxv=40),
        '제국 재정을 떠받친 술', '허릴리 「주류 독점」. 1914년의 3분의 1은 허릴리와 슈라드(TIME)의 표현. 소련 시기는 4분의 1이었다는 슈라드의 설명(모스크바 타임스 2014).'))
    o.append('</section>')

    # 08 상표와 제재
    o.append(sec('08', 'brands', '상표와 제재의 싸움',
                 '혁명 뒤 해외로 나간 이름(스미르노프), 냉전의 물물교환(펩시와 스톨리치나야), 소련 상표의 주인 다툼, 2022년의 수입 금지.'))
    o.append(cards([
        dict(no='1867 → 1933', name='스미르노프에서 스미르노프로', color=PC, soft=PS, line='Smirnov → Smirnoff',
             spec=[('1886', '알렉산드르 3세 궁정 납품'), ('1933', '이름을 미국 쿠네트에게'), ('1938', '휴블라인이 인수'), ('2006', '알파은행·디아지오 합작으로 소송 끝')],
             desc='표트르 스미르노프는 연속식 증류기를 먼저 쓴 사람 중 하나. 혁명 뒤 아들 블라디미르가 프랑스에서 철자를 Smirnoff로. 2025년에도 세계 1위 보드카 상표.'),
        dict(no='1972 · 1989', name='펩시와 스톨리치나야', color=LIB, soft=LIB_S, line='콜라를 주고 보드카를 받음',
             spec=[('1972', '같은 값의 펩시와 소련 보드카 교환'), ('1989', '최대 85척, 약 26억 달러 선박 거래')],
             desc='펩시는 잠수함 17척 등 고철 군함을 사들였지만 직접 넘겨받지 않음. “펩시가 세계 6위 해군”은 인터넷 전설로, “사실상 거짓”(포린 폴리시).'),
        dict(no='2016 · 2021', name='스톨리치나야의 주인', color=RUS, soft=RUS_S, line='러시아 국영기업 대 SPI 그룹',
             spec=[('2016', '미 제2순회항소법원, 러시아 쪽 소송 자격 인정'), ('2021', '헤이그 법원, 13개국 중 6개국은 러시아 쪽')],
             desc='헤이그 법원은 나라마다 그 나라 법으로 판단. 영국·아일랜드·키프로스·스웨덴·이탈리아·체코는 FKP, 스위스·프랑스·폴란드 등 7개국은 SPI 쪽.'),
        dict(no='2022', name='수입 금지와 “Stoli”', color=BELT, soft=BELT_S, line='전쟁과 함께 바뀐 진열대',
             spec=[('미국', '행정명령 14068, 러시아산 주류 수입 금지'), ('EU', '5차 제재, 보드카 포함 55억 유로어치'), ('상표', '스톨리치나야 → Stoli')],
             desc='라트비아에서 만드는 스톨리는 침공에 대한 “직접적 대응”으로 이름을 바꿈(NPR). 유타·뉴햄프셔 주는 주류 매장에서 러시아산을 뺌.'),
    ], cols=2))
    o.append(chart('큰 거래들', table(
        ['해', '거래', '금액'],
        [['2004', '바카디가 그레이 구스 인수(프랑스에서 증류·병입)', '약 20억 달러(업계 추정)'],
         ['2008', '스웨덴 정부가 V&S(앱솔루트)를 페르노리카에 매각', '56.9억 유로(부채 포함)'],
         ['2019', '티토스, 미국에서 가장 많이 팔린 증류주가 됨', '물량 20% 넘게 성장']], minw=520),
        '앱솔루트는 1979년 뉴올리언스 박람회에서 출시, 약병 모양 병',
        'NBC 뉴스(2004), 페르노리카·V&S 보도자료(2008. 7. 24.)와 CNBC(56.3억 유로), 더 스피리츠 비즈니스(2020. 1. 14.), 앱솔루트 회사 누리집.'))
    o.append('</section>')

    # 09 숫자
    o.append(sec('09', 'numbers', '숫자로 보는 보드카',
                 '세계에서 가장 많이 팔린 보드카는 <b>스미르노프</b>. 2위 앱솔루트의 두 배 가까움. 미국에서는 이번에 읽은 네 갈래 가운데 <b>매출 1위</b>.'))
    o.append(chart('가장 많이 팔린 보드카(2025)', hbar([
        ('스미르노프', 23.4, PC, '디아지오'), ('앱솔루트', 12.3, PC, '페르노리카'), ('호르티챠', 11.7, BELT, '글로벌 스피리츠'), ('모로샤', 11.2, BELT, '글로벌 스피리츠'),
        ('흘리브니 다르', 10.5, BELT, '바야데라'), ('주브루프카', 9.2, POLC, '마스펙스'), ('매직 모먼츠', 8.2, GRAIN, '라디코 카이탄'), ('프셰니치나 슬료자', 6.1, BELT, '글로벌 스피리츠'),
        ('뉴 암스테르담', 4.95, PC, '갤로'), ('아르한겔스카야', 4.9, RUS, '노바베브')], unit='', fmt=lambda v: f'{v:g}'),
        '단위 100만 상자(9 L 상자). 덧말은 회사', '더 스피리츠 비즈니스 「Brand Champions 2026」(2026. 6. 10.). 보드카 전체는 2025년 +0.08%로 제자리(유로모니터). 티토스는 이 목록에 없고, 기사는 이유를 밝히지 않음.'))
    o.append('<div class="vd-two">' + chart('미국 증류주 매출(2025)', hbar([
        ('보드카', 7009, PC), ('테킬라·메스칼', 6441, '#17806D'), ('아메리칸 위스키', 5129, '#9A5B2E'), ('칵테일·RTD', 3839, INK3)], unit='', fmt=lambda v: f'{v:,}'),
        '단위 100만 달러. 이번에 읽은 네 갈래만', '미국증류주협회(DISCUS) 2025 지원 표(2026. 2.). 보드카는 물량 7,251만 상자로 전체의 22.8%(계산). 다른 갈래는 읽지 않아 “가장 크다”고 쓰지 않음.')
             + chart('보드카를 가장 많이 마신 나라(2012)', hbar([
                 ('러시아', 1370, RUS), ('미국', 622.8, PC), ('폴란드', 281.2, '#B5453A'), ('우크라이나', 242.5, BELT), ('벨라루스', 147.9, RUS)], unit='', fmt=lambda v: f'{v:,}'),
                 '단위 100만 L. 오래된 자료', '유로모니터 2012, 더 스피리츠 비즈니스(2014. 1. 30.) 인용. 이보다 새로운 나라별 순위는 찾지 못함.') + '</div>')
    o.append('</section>')

    # 10 마시는 법
    o.append(sec('10', 'drink', '마시는 법과 칵테일',
                 '러시아에서는 식사 첫머리의 술, 미국에서는 <b>칵테일의 바탕</b>. 1950년대 미국에서 보드카를 키운 것은 모스크바 뮬과 블러디 메리.'))
    o.append(recipes([
        ('모스크바 뮬', 'Moscow Mule', '보드카 60 mL, 라임즙 15 mL, 진저비어 90 mL, 구리 머그', '1941년 로스앤젤레스 칵 앤 불 바에서 나왔다는 설(뉴욕이 먼저라는 설도). 스미르노프를 팔던 존 마틴과 진저비어를 만들던 잭 모건.'),
        ('블러디 메리', 'Bloody Mary', '보드카, 토마토 주스, 양념', '보드카와 토마토 주스와 이름이 함께 나온 첫 기록은 1939년 11월 뉴욕 21 클럽. 페티오와 제셀의 원조 주장은 “당시 증거 없음”(원드리치).'),
        ('보드카 마티니', 'Vodka Martini', '보드카, 베르무트', '1962년 영화 『닥터 노』에서 숀 코너리의 마티니가 스미르노프(슈라드).'),
        ('에스프레소 마티니', 'Espresso Martini', '보드카, 에스프레소', '런던의 바텐더 딕 브래드셀이 만든 칵테일로 소개됨(더 스피리츠 비즈니스). 만든 해는 확인하지 못함.'),
    ]))
    o.append(rules([
        ('약방에서 시작', '16~17세기 약국에서 팔던 약(앱솔루트의 약병 모양 병의 배경), 16세기부터 사교의 술(아이리시 타임스 2005).'),
        ('식사의 첫 잔', '1510~1520년대 모스크바를 찾은 헤르베르슈타인이 귀족들이 식사 첫머리에 마시는 모습을 기록(슈라드).'),
        ('향을 더한 보드카', 'EU 지리적 표시인 폴란드 북포들라시에의 들소풀 허브 보드카, 주브루프카는 2025년 920만 상자.'),
        ('칵테일 목록', '슈라드가 꼽은 보드카 칵테일: 마티니, 블러디 메리, 스크루드라이버, 코스모폴리탄, 모스크바 뮬, 블랙·화이트 러시안, 보드카 토닉.'),
    ]))
    o.append('</section>')

    # 11 이어서
    o.append(sec('11', 'next', '이어지는 이야기', f'{chap.YO}의 다른 주제와 이어지는 곳.'))
    o.append(nextcards([
        (sul_href, '01 · 술이란 무엇인가', '증류주의 가지', '거꾸로 선 나무에서 곡식·감자의 증류주. 보드카는 원료보다 증류가 이름을 정하는 술.', '#9A4A22'),
        (jeontongju_href, '08 · 한국 전통주', '희석식 소주와 주정', '주정을 물로 희석한 소주와 자작나무숯으로 거른 보드카. 한국 법은 숯 한 겹으로 둘을 가름.', '#8C5A24'),
        (whisky_href, '04 · 위스키의 풍미', '원료를 정한 증류주', '보드카 벨트가 본보기로 든 위스키의 정의. 통 숙성이 맛을 만드는 반대쪽 끝.', '#9A5B2E'),
        (rum_href, '07 · 열대의 술', '당밀의 증류주', '보드카 전쟁에서 빠진 원료 당밀. 럼은 그 당밀의 맛을 살리는 술.', '#17806D'),
    ]))
    o.append('</section>')
    return ''.join(o)


SOURCES = [
    ('규정 (EU) 2019/787 부속서, 채택본(영국 정부 법령 사이트)', 'https://legislation.gov.uk/eur/2019/787/annexes/adopted'),
    ('규정 (EU) 2019/787(EUR-Lex, 조문)', 'https://eur-lex.europa.eu/eli/reg/2019/787/oj/eng'),
    ('규정 (EC) No 110/2008 채택본 PDF', 'https://www.legislation.gov.uk/eur/2008/110/pdfs/eur_20080110_adopted_en.pdf'),
    ('규정 (EC) No 110/2008 부속서 III, 2020. 1. 31. 판', 'https://legislation.gov.uk/eur/2008/110/annex/III/2020-01-31'),
    ('유럽의회 입법관측소, 환경위원회안(2007. 1. 30.)', 'https://oeil.europarl.europa.eu/oeil/en/document-summary?id=981316'),
    ('유럽의회 입법관측소, 본회의 채택(2007. 6. 19.)', 'https://oeil.europarl.europa.eu/oeil/en/document-summary?id=1000469'),
    ('유럽의회 입법관측소, 최종 법률(2008. 1. 15.)', 'https://oeil.europarl.europa.eu/oeil/en/document-summary?id=1027544'),
    ('미국 연방관보, TTB 최종 규칙(2020. 4. 2.)', 'https://www.govinfo.gov/content/pkg/FR-2020-04-02/html/2020-05939.htm'),
    ('TTB, 최종 규칙 공지(2020. 4. 1.)', 'https://www.ttb.gov/public-information/news/alcohol-beverage-labeling-and-advertising-regulations-final-rule'),
    ('코넬 법률정보원, 27 CFR 5.142', 'https://www.law.cornell.edu/cfr/text/27/5.142'),
    ('미국 연방관보, 행정명령 14068(2022. 3. 15.)', 'https://www.govinfo.gov/content/pkg/FR-2022-03-15/html/2022-05554.htm'),
    ('유럽연합 집행위원회, 5차 대러 제재(2022. 4. 8.)', 'https://enlargement.ec.europa.eu/news/ukraine-eu-agrees-fifth-package-restrictive-measures-against-russia-2022-04-08_en'),
    ('폴란드 의회, 2006년 증류주법 통합본(Dz.U. 2013 poz. 144)', 'https://api.sejm.gov.pl/eli/acts/DU/2013/144/text/T/D20130144L.pdf'),
    ('“Polska Wódka / Polish Vodka” 명세서(영국 정부 게시)', 'https://assets.publishing.service.gov.uk/media/6777d0bbd484a03c2f50c8f1/Polska_W%C3%B3dka_Polish_Vodka_product_specification.pdf'),
    ('헤이그 지방법원, 스톨리치나야·모스콥스카야 판결 보도(2021. 6. 16.)', 'https://www.rechtspraak.nl/organisatie-en-contact/organisatie/rechtbanken/rechtbank-den-haag/nieuws/2021/06/russian-state-owned-company-fkp-proprietor-of-vodka-brands-stolichnaya-and-moskovskaya-in-six-european-countries'),
    ('국가법령정보센터, 주세법 [별표] 주류의 종류별 세부 내용', 'https://www.law.go.kr/LSW/flDownload.do?flSeq=136122141'),
    ('식품안전나라, 주류 분류', 'https://www.foodsafetykorea.go.kr/portal/healthyfoodlife/alType.do'),
    ('Mark L. Schrad, “vodka”, The Oxford Companion to Spirits & Cocktails', 'https://www.spiritsanddistilling.com/dictionary/acref-9780199311132-e-1199'),
    ('Jason Horn, “Smirnoff”, Oxford Companion', 'https://www.spiritsanddistilling.com/dictionary/acref-9780199311132-e-181'),
    ('Paul Clarke, “The Moscow Mule”, Oxford Companion', 'https://www.spiritsanddistilling.com/dictionary/acref-9780199311132-e-371'),
    ('David Wondrich, “The Bloody Mary”, Oxford Companion', 'https://spiritsanddistilling.com/dictionary/acref-9780199311132-e-258'),
    ('Mark Schrad, Vodka Politics 발췌, Salon(2013. 8. 24.)', 'https://www.salon.com/2013/08/24/murder_intrigue_and_the_mysterious_origins_of_vodka'),
    ('Mark Lawrence Schrad, TIME(2021. 7. 20.)', 'https://time.com/6082058/russian-revolution-vodka/'),
    ('Patricia Herlihy, “Alcohol Monopoly”, Encyclopedia of Russian History', 'https://encyclopedia.com/history/encyclopedias-almanacs-transcripts-and-maps/alcohol-monopoly'),
    ('Vladimir Shiltsev, “Dmitri Mendeleev and the science of vodka”, Physics Today(2019)', 'https://physicstoday.aip.org/news/dmitri-mendeleev-and-the-science-of-vodka'),
    ('Paul Musgrave, Foreign Policy, 펩시 해군 이야기(2021)', 'https://foreignpolicy.com/2021/11/27/pepsi-navy-soviet-ussr'),
    ('The Irish Times, “Poles vanquished in ‘vodka war’”(2007. 6. 20.)', 'https://www.irishtimes.com/news/poles-vanquished-in-vodka-war-as-meps-vote-for-status-quo-1.1211200'),
    ('The Irish Times, “Where does vodka come from”(2005. 8. 6.)', 'https://www.irishtimes.com/life-and-style/where-does-vodka-come-from-1.477379'),
    ('NBC News, “Spirited ‘vodka war’ erupts in Europe”(2006)', 'https://www.nbcnews.com/id/wbna14063073'),
    ('NBC News, 바카디의 그레이 구스 인수(2004)', 'https://www.nbcnews.com/id/wbna5256874'),
    ('RFE/RL(2007. 6. 19.)', 'https://rferl.org/a/1077213.html'),
    ('Agence Europe(2007. 6. 20.)', 'https://agenceurope.eu/en/bulletin/article/9449/14/compromise-on-labelling-of-spirit-drinks'),
    ('CNBC, 페르노리카의 앱솔루트 인수(2008)', 'https://www.cnbc.com/id/23872666'),
    ('NPR, 스톨리치나야의 “Stoli” 개명(2022)', 'https://www.npr.org/2022/03/07/1085053999/stolichnaya-vodka-stoli-ukraine-russia'),
    ('The Moscow Times, Tartakovsky “The National Drink”(2006)', 'https://www.themoscowtimes.com/2006/04/17/the-national-drink-a205572'),
    ('The Moscow Times, Eremeeva “Russia and Vodka”(2018)', 'https://www.themoscowtimes.com/2018/07/20/russia-and-vodka-a-history-primer-a62258/pdf'),
    ('The Moscow Times / EurasiaNet, Weitz(2014)', 'https://www.themoscowtimes.com/2014/08/26/in-russia-vodka-and-autocracy-are-historically-linked-a38755'),
    ('The Moscow Times, How Pyotr Smirnov became the king of vodka', 'https://www.themoscowtimes.com/archive/how-pyotr-smirnov-became-the-king-of-vodka'),
    ('The Moscow Times, 스톨리치나야 상표 항소심(2016)', 'https://www.themoscowtimes.com/archive/us-court-revives-russian-claim-to-stolichnaya-vodka-trademarks'),
    ('Intellectual Property Watch, Daria Kim(2012)', 'https://kait2.ip-watch.org/?p=23113'),
    ('BeverageDaily, “Vodka war splits EU”(2006. 6. 28.)', 'https://www.beveragedaily.com/Article/2006/06/28/Vodka-war-splits-EU/'),
    ('BeverageDaily, “EU welcomes vodka vote compromise”(2007. 6. 20.)', 'https://www.beveragedaily.com/Article/2007/06/20/EU-welcomes-vodka-vote-compromise'),
    ('The Spirits Business, 보드카 Brand Champions 2026(2026. 6. 10.)', 'https://www.thespiritsbusiness.com/?p=914117'),
    ('The Spirits Business, 티토스가 스미르노프를 앞섬(2020. 1. 14.)', 'https://www.thespiritsbusiness.com/2020/01/titos-overtakes-smirnoff-as-top-selling-spirit-in-us/'),
    ('The Spirits Business, 세계 최대 보드카 시장(2014. 1. 30.)', 'https://www.thespiritsbusiness.com/2014/01/worlds-largest-vodka-markets/'),
    ('The Spirits Business, 딕 브래드셀(2016. 2. 29.)', 'https://www.thespiritsbusiness.com/?p=65900'),
    ('미국증류주협회(DISCUS), 2025 지원 표(2026. 2.)', 'https://distilledspirits.org/wp-content/uploads/2026/02/Support-tables-2025-2.5.2026-1.pdf'),
    ('페르노리카·V&S 보도자료(2008. 7. 24.)', 'https://news.cision.com/v-s-group/r/pernod-ricard-s-completed-acquisition-of-v-s,c369369'),
    ('앱솔루트 회사, 병과 상표 이야기', 'https://theabsolutcompany.com/legacy/post/lo-smith-english/the-story-of-the-absolut-bottle-and-brand/'),
    ('Difford’s Guide, 보드카 여과', 'https://www.diffordsguide.com/g/1171/vodka/vodka-production-filtration'),
]

TOC = [('wars', '보드카 전쟁', PC), ('belt', '보드카 벨트', BELT), ('eu', 'EU 싸움', LIB), ('law', '법의 정의', LAW), ('make', '만드는 법', GRAIN),
       ('myths', '세 이야기', RUS), ('state', '역사', '#B5453A'), ('brands', '상표·제재', LIB), ('numbers', '숫자', PC), ('drink', '칵테일', BELT),
       ('next', '이어서', INK2), ('sources', '출처', INK3)]

SEARCH = ('욧빠라테(SK YOPPALATTE LAB)의 아홉 번째 주제 보드카 전쟁. vodka war, EU 보드카 정의 싸움 2005~2008, 보드카 벨트와 와인 벨트, 폴란드, 핀란드, 스웨덴, 발트, 영국, 유럽보드카연맹, '
          '유럽의회 표결 522, 규정 110/2008과 2019/787, produced from 원료 표시, Polska Wódka 지리적 표시, 미국 27 CFR 5.142, 2020년 무색무취 조항 삭제, 한국 주세법 일반증류주 자작나무숯 여과와 희석식 소주, '
          '연속식 증류 95%, 숯 여과, 폴루가르, 포흘료프킨, 폴란드-소련 보드카 재판, 이시도르 수도사, 멘델레예프 40도 신화, 카박, 비테의 독점, 1914년 금주령, 스미르노프(Smirnoff), '
          '펩시와 스톨리치나야, Stoli, 앱솔루트, 그레이 구스, 티토스, 2022년 러시아 보드카 수입 금지, 모스크바 뮬, 블러디 메리.')


def build(home='../index.html', sul_href='../sul/index.html', jeontongju_href='../jeontongju/index.html', rum_href='../rum/index.html', whisky_href='../whisky/index.html'):
    facts = [('522', '표', '2007년 유럽의회 찬성, 원료는 자유·표시는 의무'), ('37.5', '%', 'EU 보드카의 최소 도수(미국은 40%)'),
             ('1405', '년', '폴란드 문서에 “wódka”가 처음 나온 해'), ('23.4', '백만 상자', '세계 1위 스미르노프의 2025년 판매')]
    return chap.page(key='vodka', no='09', title='보드카 전쟁: 무엇으로 만들어야 보드카인가', h1='보드카 <em>전쟁</em>',
                     sub='무엇으로 만들어야 보드카인가. 2005~2008년 유럽은 이 질문으로 <b>“보드카 전쟁”</b>을 치름. 보드카 벨트와 영국이 이끈 쪽의 싸움, 법마다 다른 보드카의 정의, '
                         '맛을 덜어 내는 증류, 근거 없는 세 이야기, 국가의 술 러시아, 상표와 제재의 싸움, 칵테일까지 정리.',
                     facts=facts, toc=TOC, body=body_html(sul_href, jeontongju_href, rum_href, whisky_href), sources=SOURCES,
                     src_lead='모두 직접 열어 본 자료. EU·미국·폴란드·한국의 법령과 유럽의회 기록을 먼저, 학술 사전과 언론, 업계 자료는 그렇다고 밝혀 적음. '
                              '기사 속 인용은 기사가 옮긴 말을 다시 우리말로 옮긴 것.',
                     search=SEARCH, colors=(PC, PS, PL, MARK), css=CSS)


def door(href):
    return chap.door(href, no='09', tag='VODKA', title='보드카 전쟁',
                     desc='무엇으로 만들어야 보드카인가. <b>EU의 보드카 정의 싸움</b>과 보드카 벨트, 법마다 다른 정의, 맛을 덜어 내는 증류, 근거 없는 세 이야기, 상표와 제재의 싸움까지 정리.',
                     facts=[('522', '표', '2007년 유럽의회 찬성'), ('37.5', '%', 'EU 최소 도수'), ('1405', '년', '폴란드 첫 기록')],
                     keyline='서리 낀 병, 작은 잔 두 개, 호밀 이삭과 감자.', keys=[('보드카 벨트', BELT), ('영국이 이끈 쪽', LIB), ('러시아', RUS)],
                     go='보드카 전쟁으로', art=vd_art(), colors=(PC, PS, PL))


ART_WORDS = ('호밀', '감자')

NEXT = (PC, '감자·곡식 줄기 · 원료보다 증류가 정하는 술', '보드카 전쟁', 'EU의 보드카 정의 싸움과 보드카 벨트, 법마다 다른 정의, 근거 없는 세 이야기, 상표와 제재의 싸움.')


if __name__ == '__main__':
    import os, sys
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(chap.HERE, '..', 'vodka', 'index.html')
    html = build()
    with open(out, 'w', encoding='utf-8') as f:
        f.write(html)
    print(out, f'{len(html.encode()) / 1024:.0f} KB')
