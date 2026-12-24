"""욧빠라테 주제 07 — 열대의 술: 럼과 테킬라.
'열대'라는 말이 두 술에 맞는지(위도와 기후)부터 확인하고, 사탕수수와 용설란, 럼과 테킬라·메스칼의 규칙과 만드는 법,
산지 지도, 역사, 숫자, 마시는 법으로 정리. 그림은 모두 여기서 직접 그린 SVG.
지도 좌표는 make_more_geo.py가 만든 more_geo.json(Natural Earth, 퍼블릭 도메인). rum/index.html 자리에 놓인다."""
import parts
from lib import blend
from lib import INK, INK2, INK3, RULE, SANS, MONO, SERIF, sec, chart, box, table, cards, numlist, mapbox, timeline, hbar, tint
import math
import chap
from chap import tx, halo, ot, one, steps, rules, key, nextcards, recipes, spans, P, basemap, dot

PC, PS, PL, MARK = '#17806D', '#E6F4F0', '#BFE3D9', '#C9EBE0'      # 이 페이지의 색: 열대의 청록
RUM, RUM_S = '#A8551E', '#FBEEE3'          # 사탕수수·럼: 당밀의 호박색
AGV, AGV_S = '#3D7FA3', '#E5F0F6'          # 푸른 용설란·테킬라
MEZ, MEZ_S = '#7A6A3A', '#F3EFE2'          # 메스칼: 연기
CANE = '#6E9A3A'
BAND = '#FFF6D6'

TROPIC = 23.43611   # 북회귀선(WorldAtlas)


# ── 01 열대 지도 ──────────────────────────────────────
RUM_PLACES = [  # 번호, 이름, 경도, 위도(그림 위치), 덧말, 글자 위치(dx, dy, 정렬)
    (1, '쿠바', -79.4, 21.9, '당밀·연속식 증류, 두 단계 숙성(원산지 표시)', (12, 2, 'start')),
    (2, '자메이카', -77.3, 18.1, '구리 단식 증류기, 2024년부터 숙성도 자메이카 안에서만', (-14, 18, 'end')),
    (3, '푸에르토리코', -66.4, 18.2, '피냐 콜라다의 섬(1954)', (0, -14, 'middle')),
    (4, '바베이도스', -59.55, 13.15, '“킬데빌” 기록(1647), 마운트 게이(1703)', (14, 4, 'start')),
    (5, '마르티니크', -61.0, 14.65, '사탕수수 즙 럼, AOC(1996)', (14, -2, 'start')),
    (6, '가이아나', -58.6, 6.0, '데메라라 럼, EU 지리적 표시(2021)', (14, 4, 'start')),
    (7, '베네수엘라', -66.0, 8.0, '오크통 2년 이상(원산지 명칭 2003)', (0, 22, 'middle')),
    (8, '브라질', -47.5, -12.0, '카샤사: 사탕수수 즙, 38~48%', (0, 22, 'middle')),
]
TEQ_STATES = ['MEX:Jalisco', 'MEX:Michoacán', 'MEX:Guanajuato', 'MEX:Nayarit', 'MEX:Tamaulipas']


def tropics_map():
    W, H, base = basemap('tropics', admin_fills={**{k: tint(AGV, .55) for k in TEQ_STATES}, 'MEX:Oaxaca': tint(MEZ, .5)},
                         admin_base=None, base='#F1EEE4', stroke='#CDC6B5')
    o = [f'<svg class="ch-map" viewBox="0 0 {W} {H}" role="img" aria-label="북회귀선과 남회귀선 사이 열대에 놓인 카리브해의 럼 산지와 멕시코의 테킬라 원산지 다섯 주, 메스칼의 오악사카 지도">']
    _, yN = P('tropics', 0, TROPIC)
    _, yS = P('tropics', 0, -TROPIC)
    _, yE = P('tropics', 0, 0)
    o.append(base)
    o.append(f'<rect x="0" y="{yN:.1f}" width="{W}" height="{yS - yN:.1f}" fill="#F2C94C" opacity=".12"/>')
    for y, lab in ((yN, '북회귀선 23°26′N'), (yS, '남회귀선'), (yE, '적도')):
        o.append(f'<line x1="0" y1="{y:.1f}" x2="{W}" y2="{y:.1f}" stroke="#C7962B" stroke-width="{1.6 if y != yE else 1}" stroke-dasharray="{"7 5" if y != yE else "2 4"}"/>')
        o.append(halo(W - 10, y - 6, lab, 17.4, 700, '#9A6F12', 'end'))
    o.append(halo(W - 10, (yN + yE) / 2 + 4, '열대: 두 회귀선 사이', 18.8, 800, '#9A6F12', 'end'))
    # 테킬라
    for nm, lon, lat, dx, dy in (('테킬라 마을 1,193 m', -103.84, 20.88, 14, -18), ('아란다스 2,064 m', -102.35, 20.70, 14, 34)):
        x, y = P('tropics', lon, lat)
        o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="7" fill="#fff" stroke="{AGV}" stroke-width="3.4"/>')
        o.append(halo(x + dx, y + dy, nm, 16.7, 700, AGV, 'start'))
    x, y = P('tropics', -110.5, 27.4)
    o.append(halo(x, y, '테킬라 원산지', 20.3, 800, AGV, 'middle'))
    o.append(halo(x, y + 23, '다섯 주의 181개 시·군', 16.7, 600, INK2, 'middle'))
    x, y = P('tropics', -96.6, 16.0)
    o.append(halo(x + 4, y + 42, '오악사카: 메스칼의 90%', 16.7, 700, MEZ, 'middle'))
    for n, nm, lon, lat, _d, (dx, dy, an) in RUM_PLACES:
        x, y = P('tropics', lon, lat)
        o.append(dot(x, y, n, RUM, 13))
        o.append(halo(x + dx * 1.45, y + dy * 1.45 + (4 if dy < 0 else 6), nm, 17.4, 800, RUM, an))
    o.append('</svg>')
    return ''.join(o)


def alt_svg():
    """해발 높이로 본 사탕수수와 용설란의 자리."""
    W, H, L, R, T, B = 760, 330, 70, 300, 24, 40
    mx = 2600
    Y = lambda m: T + (1 - m / mx) * (H - T - B)
    o = [f'<svg class="ch-svg" viewBox="0 0 {W} {H}" role="img" aria-label="해발 높이. 사탕수수는 보통 해발 0에서 1,600 m, 푸른 용설란은 1,000에서 2,200~2,400 m가 알맞음. 테킬라 마을 1,193 m, 아토토닐코 엘 알토 1,604 m, 아란다스 2,064 m.">']
    for m in range(0, 2601, 500):
        o.append(f'<line x1="{L}" y1="{Y(m):.1f}" x2="{W - R + 160}" y2="{Y(m):.1f}" stroke="{RULE}"/>')
        o.append(tx(L - 8, Y(m) + 4, f'{m:,} m', 10.5, 500, INK3, 'end', MONO))
    # 두 띠
    bx1, bx2 = L + 20, L + 150
    o.append(f'<rect x="{bx1}" y="{Y(1600):.1f}" width="110" height="{Y(0) - Y(1600):.1f}" rx="8" fill="{tint(CANE, .4)}" stroke="{CANE}" stroke-width="1.5"/>')
    o.append(tx(bx1 + 55, Y(1600) - 22, '사탕수수', 13, 800, '#4E7426', 'middle'))
    o.append(tx(bx1 + 55, Y(1600) - 8, '보통 0~1,600 m', 10.5, 600, INK2, 'middle'))
    o.append(f'<rect x="{bx2}" y="{Y(2400):.1f}" width="110" height="{Y(1000) - Y(2400):.1f}" rx="8" fill="{tint(AGV, .35)}" stroke="{AGV}" stroke-width="1.5"/>')
    o.append(f'<rect x="{bx2}" y="{Y(2400):.1f}" width="110" height="{Y(2200) - Y(2400):.1f}" rx="8" fill="{tint(AGV, .18)}"/>')
    o.append(tx(bx2 + 55, Y(2400) - 22, '푸른 용설란', 13, 800, AGV, 'middle'))
    o.append(tx(bx2 + 55, Y(2400) - 8, '1,000~2,200(2,400) m', 10.5, 600, INK2, 'middle'))
    # 마을
    towns = [('테킬라 마을', 1193, '연평균 20.5℃ · 793 mm', '1월 평균 최저 6.4℃'),
             ('아토토닐코 엘 알토', 1604, '연평균 19.2℃ · 709 mm', ''),
             ('아란다스', 2064, '연평균 17.7℃ · 694 mm', '1월 평균 최저 3.6℃')]
    x0 = W - R + 10
    for nm, m, a, b in towns:
        y = Y(m)
        o.append(f'<line x1="{bx2 + 110}" y1="{y:.1f}" x2="{x0 - 6}" y2="{y:.1f}" stroke="{AGV}" stroke-dasharray="3 3"/>')
        o.append(f'<circle cx="{x0}" cy="{y:.1f}" r="5.5" fill="#fff" stroke="{AGV}" stroke-width="2.6"/>')
        o.append(tx(x0 + 12, y - 2, f'{nm} {m:,} m', 12.5, 800, INK))
        o.append(tx(x0 + 12, y + 13, a + (f' · {b}' if b else ''), 10.5, 500, INK2))
    o.append(tx(L, H - 12, '해수면', 10.5, 600, INK3))
    o.append('</svg>')
    return ''.join(o)


# ── 럼 만드는 법 ────────────────────────────────────────
def rum_flow_svg():
    return parts.stages([('사탕수수', '사탕수수', CANE, '베어 즙을 짬', ''),
                         ('당밀·즙', '항아리', RUM, '설탕 만들고 남은 당밀이 대부분', '설탕 공장의 부산물. 마르티니크 AOC·카샤사는 즙만'),
                         ('발효', '발효', '#C08A1E', '하루~2주', ''),
                         ('증류', '증류기', '#8A5A44', '단식(구리 솥) 또는 연속식(탑)', '단식: 1회차 20%대 → 2회차 70% 넘게'),
                         ('숙성·병', '오크', '#6B4A2F', '나무통. 색은 캐러멜만(EU)', '증발: 연 6%(스코틀랜드 3%). 다른 자료: 10% 넘게 대 1~2%')])


def teq_flow_svg():
    return parts.stages([('재배', '용설란', CANE, '6~8년', ''),
                         ('지마', '피냐', '#5E8C4E', '잎을 쳐내고 심(피냐)만', '피냐 평균 32 kg(10~100 kg). 1 L에 피냐 약 7 kg(100% 용설란)'),
                         ('굽기', '가마', '#B4622D', '벽돌 가마 24~48시간, 압력솥 약 7시간', '익히면 이눌린이 당으로'),
                         ('짜기·발효', '발효', '#C08A1E', '돌바퀴 또는 롤러, 24~96시간', ''),
                         ('두 번 증류', '증류기', '#8A5A44', '20~25% → 55~75%', '적어도 두 번 증류'),
                         ('숙성', '오크', AGV, '오크통', '블랑코는 2개월 미만')])


def rum_art(W=640, H=300):
    """사탕수수, 푸른 용설란, 럼 병과 작은 잔. 직접 그린 그림."""
    o = [f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="사탕수수 줄기와 푸른 용설란, 럼 병과 카바이토 잔 그림">']
    o.append(f'<rect x="0" y="0" width="{W}" height="120" fill="{BAND}" opacity=".7"/>')
    o.append(f'<line x1="0" y1="120" x2="{W}" y2="120" stroke="#C7962B" stroke-width="1.6" stroke-dasharray="7 5"/>')
    o.append(f'<line x1="10" y1="262" x2="{W - 10}" y2="262" stroke="#4A3A28" stroke-width="2"/>')
    # 사탕수수
    for i, (x, h) in enumerate(((60, 210), (84, 236), (108, 196))):
        top = 262 - h
        o.append(f'<rect x="{x - 5}" y="{top}" width="10" height="{h}" rx="4" fill="#A8C46A" stroke="#5E7E2E" stroke-width="1.4"/>')
        for k in range(1, h // 34 + 1):
            o.append(f'<line x1="{x - 5}" y1="{262 - k * 34}" x2="{x + 5}" y2="{262 - k * 34}" stroke="#5E7E2E" stroke-width="2"/>')
        o.append(f'<path d="M{x},{top + 6} q-34,-10 -52,18 M{x},{top + 4} q30,-18 56,6 M{x},{top + 30} q-30,4 -44,34" fill="none" stroke="#6E9A3A" stroke-width="5" stroke-linecap="round"/>')
    # 용설란
    cx, cy = 250, 258
    for ang, ln in ((-80, 120), (-62, 118), (-98, 118), (-45, 104), (-115, 104), (-28, 84), (-132, 84), (-12, 60), (-148, 60)):
        a = math.radians(ang)
        ex, ey = cx + math.cos(a) * ln, cy + math.sin(a) * ln
        nx, ny = math.cos(a + math.pi / 2) * 9, math.sin(a + math.pi / 2) * 9
        o.append(f'<path d="M{cx + nx:.1f},{cy + ny:.1f} Q{(cx + ex) / 2 + nx:.1f},{(cy + ey) / 2 + ny:.1f} {ex:.1f},{ey:.1f} '
                 f'Q{(cx + ex) / 2 - nx:.1f},{(cy + ey) / 2 - ny:.1f} {cx - nx:.1f},{cy - ny:.1f} Z" fill="#8FB7C9" stroke="{AGV}" stroke-width="1.4"/>')
    o.append(f'<ellipse cx="{cx}" cy="{cy - 2}" rx="30" ry="14" fill="#D9C27A" stroke="#8A7330" stroke-width="1.4"/>')
    # 럼 병
    bx = 420
    o.append(f'<path d="M{bx - 10},110 h20 v34 q22,12 22,40 v68 q0,10 -10,10 h-44 q-10,0 -10,-10 v-68 q0,-28 22,-40 z" fill="#C98A4B" stroke="#6E3E22" stroke-width="1.8"/>')
    o.append(f'<rect x="{bx - 11}" y="100" width="22" height="12" rx="3" fill="#6E3E22"/>')
    o.append(f'<rect x="{bx - 24}" y="196" width="48" height="36" rx="4" fill="#FBF6EC" stroke="#6E3E22" stroke-width="1"/>')
    o.append(f'<path d="M{bx - 30},170 q30,-10 60,0" fill="none" stroke="#FBE3C4" stroke-width="3" opacity=".7"/>')
    # 잔(카바이토)
    gx = 540
    o.append(f'<path d="M{gx - 16},196 h32 l-4,62 q-.5,4 -5,4 h-14 q-4.5,0 -5,-4 z" fill="#fff" stroke="{INK}" stroke-width="1.6"/>')
    o.append(f'<path d="M{gx - 14},212 h28 l-3.2,44 q-.5,4 -5,4 h-12 q-4.5,0 -5,-4 z" fill="#F3E7C4"/>')
    o.append(f'<path d="M{gx - 16},196 h32 l-4,62 q-.5,4 -5,4 h-14 q-4.5,0 -5,-4 z" fill="none" stroke="{INK}" stroke-width="1.6"/>')
    o.append(f'<path d="M{gx + 22},244 a14,14 0 1,0 28,0 z" fill="#B9D47A" stroke="#5E7E2E" stroke-width="1.4"/>')
    o.append('</svg>')
    return ''.join(o)


CSS = r'''
.rm-two{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:16px}
@media (max-width:760px){.rm-two{grid-template-columns:minmax(0,1fr)}}
'''


def body_html(sul_href, baijiu_href, wine_href):
    o = []
    # 01 열대라는 말이 맞나
    o.append(sec('01', 'tropics', '“열대의 술”이라는 말이 맞나',
                 '럼과 테킬라의 산지는 모두 <b>북회귀선(북위 23°26′) 남쪽</b>. 위도로는 둘 다 열대. '
                 '하지만 기후로 보면 이야기가 갈림. 럼의 사탕수수는 덥고 비 많은 저지대의 풀, 테킬라의 용설란은 <b>해발 1,200~2,000 m 고원</b>의 마른 땅에서 자라는 다육식물.'))
    o.append(one('럼 = <em>사탕수수</em>(열대의 풀)의 당밀이나 즙을 발효해 증류한 술. 산지도, 통 속 숙성도 대개 열대의 더위.<br>'
                 '테킬라 = 멕시코의 <em>푸른 용설란</em>을 구워 짠 즙을 발효해 두 번 증류한 술. 위도는 열대, 땅은 <em>선선한 고원</em>.'))
    o.append(chart('두 회귀선 사이의 두 술', mapbox(tropics_map(), side=numlist(
        [(n, RUM, nm, d) for n, nm, _x, _y, d, _p in RUM_PLACES] + [('T', AGV, '테킬라 원산지', '할리스코 등 다섯 주'), ('M', MEZ, '메스칼', '오악사카가 생산의 90.51%(2023)')])),
        '노란 띠가 열대. 번호는 이 페이지에 나오는 럼 산지, 파란 주는 테킬라 원산지, 갈색 주는 오악사카',
        '북회귀선 위도는 WorldAtlas, 테킬라·아란다스의 좌표와 해발은 할리스코 주 통계지리정보원(IIEG) 2026년 시·군 자료. '
        '원산지 다섯 주와 181개 시·군은 테킬라 규제위원회(CRT). 섬과 나라의 위치는 그림용이며 위도 숫자는 출처로 확인하지 않음.'))
    o.append(chart('해발로 보면 다른 땅', alt_svg(), '세로축은 해발 높이. 막대는 각 작물이 보통 자라는 높이',
                   '사탕수수 “해발 0~1,600 m”는 FAO 작물 정보(Ecocrop), 용설란 “1,000~2,200(2,400) m”는 멕시코 국립농림축산연구소(INIFAP) 학술지 2023년 논문. '
                   '마을 기온과 강수는 IIEG의 1995~2025년 평년값. IIEG는 테킬라 마을의 기후를 “반온난 온대(semicálido templado)”로 분류.'))
    o.append(chart('기후로 놓고 보면', table(
        ['', '사탕수수(럼)', '푸른 용설란(테킬라)'],
        [['식물', 'FAO: “큰 여러해살이 <b>열대 풀</b>”', '물을 아끼는 CAM 다육식물, 추위에 약함(UC Davis)'],
         ['알맞은 기온', '하루 평균 22~30℃(FAO)', '“온대에서 반온난까지”(INIFAP)'],
         ['물', '생육에 1,500~2,500 mm(FAO)', '500 mm 아래면 수확이 나쁨, 1,000 mm 넘으면 배수 좋은 땅이 필요(INIFAP)'],
         ['상업 재배 띠', '북위 35°~남위 35°(FAO)', '테킬라는 법으로 정한 멕시코 다섯 주 안'],
         ['통 속 숙성', '더위 때문에 해마다 더 많이 증발(아래 03)', '고원의 선선한 밤, 1월 평균 최저 3~6℃(IIEG)']], minw=560),
        '같은 위도라도 해발과 비가 다름',
        'CRT는 원산지 기후를 “주로 온대, 비는 보통(Primarily temperate climates with moderate rainfall)”이라고 설명. 테킬라를 “열대의 술”이라고 부른 공식 자료는 찾지 못함. '
        'EU 법이 “농업(agricultural) 럼”을 프랑스 해외 영토와 마데이라(포르투갈)에 허락하듯, 럼도 열대 밖에서 만드는 곳이 있음.'))
    o.append('<div class="g2">' + box('그래서 이 페이지의 이름은',
                                      '「열대의 술」로 두되, 테킬라의 “열대”는 <b>위도</b>의 뜻. 럼은 기후로도 열대의 술, 테킬라는 열대 위도의 <b>고원</b> 술. '
                                      '“덥고 습한 사탕수수 해안 대 마르고 선선한 용설란 고원”이라는 대비가 정확한 그림.')
             + box('표기', '이 사이트는 <b>테킬라</b>로 적음. 잡지 기사에는 데낄라, 떼킬라 같은 표기도 함께 쓰임(GQ 코리아 2024). '
                   '표준국어대사전 표기는 이번에 열어 확인하지 못함.') + '</div>')
    o.append('</section>')

    # 02 두 식물
    o.append(sec('02', 'plants', '사탕수수와 용설란', '럼과 테킬라의 차이는 결국 <b>당을 어디에 모아 두는 식물이냐</b>의 차이.'))
    o.append(cards([
        dict(no='SUGARCANE', name='사탕수수 ' + ot('Saccharum officinarum', 'la'), color='#5E7E2E', soft='#EEF4E2', line='줄기에 당을 모으는 열대의 풀',
             spec=[('고향', '아시아, 아마 뉴기니'), ('카리브해 도착', '1493년 콜럼버스'), ('세계 생산', '19억 t 넘게(2022)'), ('럼의 원료', '당밀이 대부분')],
             desc='줄기를 베어 즙을 짜고, 그 즙을 졸여 설탕을 만든 뒤 남는 끈적한 시럽이 당밀. 대부분의 럼은 이 당밀로, 일부는 즙 그대로 빚음. 고향과 생산량은 FAO, 1493년은 Difford’s와 내셔널 지오그래픽.'),
        dict(no='BLUE AGAVE', name='푸른 용설란 ' + ot('Agave tequilana Weber var. azul', 'la'), color=AGV, soft=AGV_S, line='심(피냐)에 당의 원료를 모으는 다육식물',
             spec=[('키우는 기간', '6~8년(SIAP)'), ('피냐 무게', '평균 32 kg'), ('테킬라에 쓰는 종', '이 한 종만'), ('메스칼', '어느 용설란이든 가능')],
             desc='잎 가운데 심에 이눌린을 모음. 구우면 이눌린이 당으로 바뀜. 수확은 칼(코아)로 잎을 쳐내 심만 캐는 “지마(jima)”. 종 규정은 NOM-006과 CRT, 메스칼은 NOM-070.'),
    ], cols=2))
    o.append(chart('세계 사탕수수 생산의 나라별 비중', hbar([
        ('브라질', 38, '#5E7E2E'), ('인도', 23, '#7E9E4E'), ('중국', 5, '#9DB873'), ('파키스탄', 5, '#9DB873'), ('태국', 5, '#9DB873'), ('그 밖', 24, '#C9D6AE')],
        unit='%'), '2022년, 전체 19억 t 넘게', 'FAO 농업 생산 통계 2000~2022(FAOSTAT 분석 보고서 79). “그 밖”은 100에서 다섯 나라를 뺀 값.'))
    o.append('</section>')

    # 03 럼 만드는 법
    o.append(sec('03', 'rum-make', '럼 만드는 법', '법이 정하는 것은 <b>원료(사탕수수)와 도수</b> 정도. 발효 시간, 증류기, 숙성은 산지와 회사마다 크게 다름.'))
    o.append(chart('사탕수수에서 한 병까지', rum_flow_svg(), '직접 그린 흐름도',
                   '“대부분의 럼은 당밀로” “발효는 24시간에서 2주까지” “1회차 20%대, 2회차 70% 넘게” “더운 곳 연 6%, 스코틀랜드 3%”는 Difford’s Guide. '
                   '“열대 10% 넘게, 스코틀랜드 1~2%”는 VinePair(2019), 스코틀랜드 약 2%는 글렌리벳. 증발량은 자료마다 달라 범위로만 봄.'))
    o.append(cards([
        dict(no='POT STILL', name='단식 증류기', color='#8A5A44', soft='#F4EBE6', line='구리 솥에서 한 번에 한 솥씩',
             spec=[('1회차', '20%대 초반'), ('2회차', '보통 70% 넘게')], desc='향이 짙은 무거운 럼. 자메이카 원산지 표시는 단식 증류기를 구리로 정함(Cocktail Wonk가 옮긴 2018년 규정).'),
        dict(no='COLUMN STILL', name='연속식 증류기', color='#5B6B7A', soft='#ECEFF2', line='탑 안에서 끊이지 않고',
             spec=[('발명', '1826 스타인, 1831 코피 특허'), ('쿠바 도입', '1889')], desc='가볍고 깨끗한 럼. 쿠바와 마르티니크 AOC가 연속식을 씀(마르티니크는 받는 도수 65~75%).'),
        dict(no='CASK', name='나무통 숙성', color='#6B4A2F', soft='#F1EAE2', line='흔히 버번을 담았던 미국 오크통',
             spec=[('색', '캐러멜로 맞추는 일이 흔함'), ('숯 여과', '숙성 색을 빼기도')], desc='3년 묵힌 럼도 숯 여과로 투명하게 병입 가능(Difford’s). 럼의 “라이트·헤비”는 향 성분이 적고 많음을 가리키는 말.'),
    ], cols=3))
    o.append('</section>')

    # 과거와 현재
    o.append(sec('04', 'rum-now', '럼의 과거와 현재', '「럼은 설탕 찌꺼기의 술」이라는 말은 지금도 반쯤 사실. 예전 럼은 <b>설탕을 만들고 남은 것</b>으로 빚었고, 지금도 열에 아홉은 <b>당밀</b>. 달라진 것은 당밀이 농장의 남는 것에서 <b>사 오는 원료</b>가 된 점, 그리고 처음부터 럼을 위해 짠 사탕수수 즙의 럼이 늘어나는 점.'))
    pad = 'style="padding-left:14px;width:20%"'
    o.append('<div class="tbl-wrap"><table class="cmp show" style="table-layout:fixed;width:100%"><thead><tr>' + f'<th {pad}>무엇이</th><th style="width:40%">17~18세기</th><th style="width:40%">지금</th></tr></thead><tbody>'
             + ''.join(f'<tr><th scope="row" {pad}>{x}</th><td>{y}</td><td>{z}</td></tr>' for x, y, z in [
                 ('원료', '설탕 솥에서 걷어 낸 거품, 17세기 말부터 당밀', '90% 이상 당밀, 나머지는 즙과 시럽'),
                 ('당밀', '설탕 농장의 남는 것', '사 오는 원료. 바베이도스와 자메이카도 수입'),
                 ('증류', '단식으로 두 번. 1657년 책에 기록', '단식 두 번 또는 연속식 탑'),
                 ('초류·후류', '따로 잘라 냈다는 기록은 찾지 못함', '처음과 끝을 빼고 가운데만 술로'),
                 ('증류기', '납 관을 쓴 곳도 있어 납 중독', '구리 솥과 탑')]) + '</tbody></table></div>')
    o.append('<p class="note">당밀의 몫은 매체마다 90~99%(럼포터 90%, 펀치 99%). 공식 통계는 찾지 못함</p>')
    o.append(box('처음부터 럼을 위한 사탕수수', '마르티니크의 농업 럼과 아이티의 바르방쿠르는 막 짜낸 즙만 사용. 바베이도스의 세인트 니컬러스 애비는 직접 기른 사탕수수의 시럽으로, 마운트 게이는 사탕수수를 심고 설탕을 덜 뽑는 제당소를 지어 럼에 알맞은 당밀을 직접 만드는 길을 준비. '
                 '설탕 산업이 줄고 당밀 값이 오른 것이 까닭(Rum Wonk). 2021년에 쓴 글이라 그 뒤의 일은 확인하지 못함.'))
    o.append(box('옛 럼은 머리가 아팠을까', '<b>두 번 증류</b> 리건의 1657년 책은 첫 증류의 약한 술을 솥에 다시 넣어 센 술을 얻는다고 적음. 1707년 슬론도 같은 순서를 적음. 다만 초류와 후류를 따로 잘라 냈는지는 이번에 읽은 옛 기록에 나오지 않음.<br>'
                 '<b>옛 평</b> 슬론은 럼에서 탄내가 난다고 했고, 로즈메리를 넣거나 항아리째 땅에 묻어 냄새를 뺐다고 적음.<br>'
                 '<b>머리와 배</b> 두통을 적은 옛 기록은 찾지 못함. 기록에 남은 것은 배앓이와 납 중독. 프랭클린은 1768년 편지에서 납으로 만든 증류 관의 피해가 커 뉴잉글랜드가 법으로 금지했다고 적음.<br>'
                 '<b>숙취</b> 향 성분이 많은 버번이 보드카보다 숙취가 심했다는 실험은 있음(2010). 초류와 후류에는 그런 성분이 몰리므로, 덜 잘라 낸 술이 더 괴로웠으리라는 것은 추정.'))
    o.append('</section>')

    # 04 럼의 규칙
    o.append(sec('04', 'rum-law', '럼의 규칙: 어디서 무엇으로',
                 'EU와 미국은 럼을 <b>원료와 도수</b>로만 정의하고 산지는 묻지 않음. 산지의 이름을 지키는 것은 나라별 원산지 표시.'))
    o.append(chart('법이 정한 럼', table(
        ['', '원료', '증류 도수', '병 도수', '그 밖'],
        [['EU (2019/787)', '당밀·시럽 또는 사탕수수 즙', ('96% 미만', 'n'), ('37.5% 이상', 'n'), '향료 금지, 색은 캐러멜만, 단맛 리터당 20 g 이하'],
         ['미국 (27 CFR 5.147)', '즙, 시럽, 당밀 등 사탕수수 부산물', ('95% 미만', 'n'), ('40% 이상', 'n'), '카샤사를 럼의 한 종류로 둠'],
         ['마르티니크 AOC', '사탕수수 즙만(당밀 금지)', ('65~75%', 'n'), ('40% 이상', 'n'), '발효 120시간 이내, 연속식'],
         ['쿠바 원산지', '쿠바산 사탕수수의 당밀만', '연속식 증류탑', ('37.5~41%', 'n'), '두 단계 이상 숙성, 2단계는 180~250 L 흰 오크통'],
         ['베네수엘라 원산지', '당밀', '', '', '150 L 이상 오크통에서 2년 이상(2003)'],
         ['카샤사(브라질)', '사탕수수 즙을 발효한 술덧', '', ('38~48%', 'n'), '브라질에서 만든 것만의 이름']], minw=720),
        '숫자는 각 법령과 원산지 규정 원문',
        'EU는 레지슬레이션 영국판의 2019/787 부속서 I(채택 당시 본), 미국은 eCFR, 마르티니크는 INAO 규정(2020년 개정안), 쿠바는 EU에 낸 규정서, 베네수엘라는 지식재산청(SAPI) 2019 목록, 카샤사는 브라질 농업부(MAPA). '
        '흰 럼·골드·다크 같은 색 이름은 EU와 미국 법에 분류로 나오지 않음.'))
    o.append(chart('같은 “숙성” 이름, 다른 기간', spans([
        ('마르티니크 블랑', '탱크에서 쉬게', 0, 1.5, tint(CANE, .9), '6주 이상', False),
        ('마르티니크 나무통', 'élevé sous bois', 12, 12, '#B98A55', '12개월 이상', True),
        ('마르티니크 VO', '650 L 미만 오크통', 36, 36, RUM, '3년 이상', True),
        ('마르티니크 VSOP', '', 48, 48, RUM, '4년 이상', True),
        ('마르티니크 XO', '', 72, 72, '#7A3A14', '6년 이상', True),
        ('베네수엘라', '원산지 명칭', 24, 24, '#8A5A44', '2년 이상', True),
        ('데메라라', '올드 / 캐스크 에이지드', 24, 36, '#6B4A2F', '2년 / 3년 이상', False),
    ], 0, 84, (0, 12, 24, 36, 48, 60, 72, 84), W=760, LW=190, RW=170, tickfmt=lambda t: f'{t // 12}년' if t else '0',
        aria='럼 숙성 이름별 최소 기간. 마르티니크 블랑 6주, 나무통 12개월, VO 3년, VSOP 4년, XO 6년, 베네수엘라 2년, 데메라라 올드 2년과 캐스크 에이지드 3년.'),
        '끝이 흐린 막대는 하한만 있는 값', '데메라라의 등급은 Cocktail Wonk가 옮긴 EU 등록 규정 요약(2021). 스페셜 리저브 12년, 그랜드 스페셜 리저브 25년도 있음.'))
    o.append(blend([
        ('EU 럼', '라벨에 숙성 기간을 적으면 섞인 원액 가운데 가장 어린 것 기준',
         '알코올을 더 넣을 수 없음. 향료 금지. 캐러멜은 색을 맞추는 데만. 단맛은 맛을 둥글게 하는 만큼, 1 L에 20 g 이하. 지리적 표시 럼에 “traditionnel”을 붙이려면 단맛도 금지'),
    ], 'EU 규정 2019/787 부속서 I 1번과 13조 6항(관보 원문).'))
    o.append('</section>')

    # 05 산지
    o.append(sec('05', 'rum-place', '럼의 산지와 이름', '같은 럼이라도 산지마다 <b>원료, 증류기, 숙성 규칙</b>이 다름. 지도의 번호 순서.'))
    o.append(cards([
        dict(no='01 · CUBA', name='쿠바 ' + ot('Ron Cubano', 'es'), color=RUM, soft=RUM_S, line='당밀, 연속식, 두 단계 숙성',
             spec=[('원료', '쿠바산 당밀만'), ('도수', '37.5~41%'), ('보호', '2010 원산지 결정')],
             desc='공기가 덥고 일교차가 작다는 점(1년의 90%가 20~35℃)을 규정서에 적어 둠.'),
        dict(no='02 · JAMAICA', name='자메이카 ' + ot('Jamaica Rum', 'en'), color='#7A3A14', soft='#F6E7DC', line='구리 단식 증류기의 무거운 럼',
             spec=[('등록', '2016-12-01'), ('물', '석회암 지하수'), ('2024 개정', '숙성도 자메이카 안에서만')],
             desc='증류 뒤 물과 색소 말고는 넣지 않는다는 소비세법 조항. 2024년 판결로 통은 250 L까지.'),
        dict(no='05 · MARTINIQUE', name='마르티니크 ' + ot('Rhum agricole', 'fr'), color=CANE, soft='#EEF4E2', line='사탕수수 즙으로 만든 “농업 럼”',
             spec=[('AOC', '1996'), ('발효', '120시간 이내'), ('VO·VSOP·XO', '3·4·6년')],
             desc='당밀 럼(industriel)과 구분해 즙 럼을 agricole이라 부름. EU는 이 말을 프랑스 해외 영토와 마데이라의 원산지 럼에만 허락.'),
        dict(no='06 · GUYANA', name='데메라라 ' + ot('Demerara Rum', 'en'), color='#6B4A2F', soft='#F1EAE2', line='가이아나 데메라라 해안 평야',
             spec=[('EU 등록', '2021'), ('등급', '2·3·12·25년')],
             desc='원료 당밀은 가이아나산이 아니어도 됨. 1732년 포트 모란트의 나무 단식 증류기가 남아 있다는 설명(Cocktail Wonk).'),
        dict(no='07 · VENEZUELA', name='베네수엘라 ' + ot('Ron de Venezuela', 'es'), color='#8A5A44', soft='#F4EBE6', line='오크통 2년이 최소',
             spec=[('원산지 명칭', '2003-08-15'), ('통', '150 L 이상')], desc='2019년부터 “통제(Controlada)” 원산지 명칭.'),
        dict(no='08 · BRAZIL', name='카샤사 ' + ot('Cachaça', 'pt'), color='#5E7E2E', soft='#EEF4E2', line='브라질의 사탕수수 즙 증류주',
             spec=[('도수', '38~48%'), ('등록 업체', '951곳(2018)'), ('구리 증류', '“알람비크 카샤사”')],
             desc='브라질 법은 럼이라는 말을 쓰지 않고 따로 이름을 둠. 미국 법은 럼의 한 종류로 분류.'),
    ], cols=3))
    o.append('<p class="note">영국식(rum), 스페인식(ron), 프랑스식(rhum)으로 셋을 나누는 말은 흔히 쓰이지만 이를 정한 공식 자료는 찾지 못해 분류로 쓰지 않음. '
             '바베이도스, 과들루프, 도미니카공화국, 과테말라의 규칙은 이번에 원문을 열지 못함.</p>')
    o.append('</section>')

    # 06 역사
    o.append(sec('06', 'rum-history', '럼의 역사: 설탕 섬과 바다', '설탕 농장의 부산물에서 시작해 해군의 배급 술이 된 이야기.'))
    o.append(timeline([
        ('1493', '사탕수수, 카리브해에', '콜럼버스가 남긴 정착민이 히스파니올라 섬에 심음(Difford’s).'),
        ('1647', '“킬데빌(kill-devil)”', '바베이도스를 기록한 리처드 리건이 남긴 목을 태우는 술의 이름(내셔널 지오그래픽).'),
        ('1651 무렵', '“럼불리온(Rumbullion)”', '바베이도스 기록에 “킬데빌이라고도 함”. 1650년대 중반 “럼”으로 줄었다는 설명(옥스퍼드 컴패니언). 말의 뿌리는 확실하지 않음.'),
        ('1655 무렵', '영국 해군의 럼', '선원 한 사람에 하루 1파인트가 보통의 배급(왕립 그리니치 박물관). 1731년 서인도 함대의 공식 배급으로 인정.'),
        ('1703', '마운트 게이', '바베이도스, 회사가 가진 가장 오래된 땅 문서의 해(회사 설명).'),
        ('1740', '그로그(grog)', '8월 21일 버넌 제독의 명령 349호로 럼에 물을 타서 배급. 제독의 별명 “올드 그로그램”에서 온 이름(Difford’s).'),
        ('1862', '바카디', '2월 4일 쿠바 산티아고데쿠바에서 창업, 박쥐 상징(회사 설명). 1960년 쿠바 자산 몰수.'),
        ('1898 · 1900', '다이키리, 쿠바 리브레', '회사의 설명에 따른 두 칵테일의 시작.'),
        ('1954', '피냐 콜라다', '푸에르토리코 산후안 카리브 힐튼의 바텐더 라몬 마레로. 1978년 푸에르토리코의 공식 음료(ABC 뉴스).'),
        ('1970', '블랙 토트 데이', '7월 31일 영국 해군의 하루 럼 배급이 끝난 날.'),
        ('1996 ~ 2024', '원산지의 시대', '마르티니크 AOC(1996), 베네수엘라(2003), 쿠바(2010), 자메이카(2016), 데메라라·마데이라(2021), 자메이카 개정(2024).'),
    ], RUM))
    o.append('</section>')

    # 07 테킬라의 규칙
    o.append(sec('07', 'teq-law', '테킬라의 규칙', '테킬라는 멕시코 공식 규격 <b>NOM-006-SCFI-2012</b>와 원산지 명칭(1974)이 정한 술. 원료 비율로 둘, 숙성으로 다섯으로 나눔.'))
    o.append(cards([
        dict(no='100% DE AGAVE', name='100% 용설란', color=AGV, soft=AGV_S, line='푸른 용설란의 당만',
             spec=[('다른 당', '넣지 않음'), ('병입', '생산자의 원산지 안 공장에서')],
             desc='라벨에 “100% de agave”. 원산지 밖으로 통째로 실어 내 병에 담을 수 없음.'),
        dict(no='TEQUILA', name='테킬라(믹스토)', color='#7FA3B8', soft='#EEF3F6', line='용설란 당 51% 이상',
             spec=[('다른 당', '49%까지'), ('미국 법', '용설란 51% 이상, 40% 이상')],
             desc='규격의 이름은 그냥 “Tequila”. 흔히 믹스토라고 부름. 2025년 수출의 약 3분의 1이 이쪽(아래 10).'),
    ], cols=2))
    o.append(chart('숙성으로 나눈 다섯 이름', parts.band([dict(n=n, s=s, c=c, t=t, e=e, d=f'<p>{d}</p>') for (n, s, t, e, d), c in zip([
        ('블랑코', '블랑코', '블랑코, 플라타', 'Blanco, Plata', '<b>2개월 미만</b>까지 나무에 둘 수 있음'), ('레포사도', '레포사도', '레포사도', 'Reposado', '<b>2개월 이상</b>'),
        ('아녜호', '아녜호', '아녜호', 'Añejo', '<b>1년 이상</b>, 600 L 이하 통'), ('엑스트라 아녜호', '엑스트라', '엑스트라 아녜호', 'Extra añejo', '<b>3년 이상</b>, 600 L 이하 통')],
        parts.ramp('#EFF3F1', '#DDBB97', 4, '#F3E9D2'))], '← 짧게', '길게 →', ((1, '2개월'), (2, '1년'), (3, '3년')), aria='테킬라의 숙성 등급')
        + '<p class="memo">다섯째 이름 <b>호벤(오로)</b>은 블랑코에 숙성 테킬라를 섞은 것이라 띠 밖</p>',
        '통에 둔 기간. 도수는 모두 35~55%',
        'NOM-006-SCFI-2012(2012년 10월 29일 서명). 엑스트라 아녜호는 2005년 규격에 처음 들어간 등급(Difford’s는 2006년 3월 시행이라고 설명). 숯으로 색을 뺀 “크리스탈리노”는 규격의 등급이 아님.'))
    o.append(chart('원산지 181개 시·군, 주별', hbar([
        ('할리스코', 125, AGV), ('미초아칸', 30, '#6E9BB8'), ('타마울리파스', 11, '#8FB3C9'), ('나야리트', 8, '#8FB3C9'), ('과나후아토', 7, '#8FB3C9')], unit='곳'),
        '테킬라 원산지에 든 시·군(municipio) 수',
        '주별 수는 CRT가 2011년 세계지식재산기구(WIPO) 회의에서 발표한 자료, 합계 181은 CRT 누리집. 원산지 명칭은 1974년 12월 9일 관보 공고, CRT는 1994년 설립.'))
    o.append(blend([
        ('테킬라', '레포사도에 아녜호나 엑스트라 아녜호를 섞으면 레포사도, 아녜호에 엑스트라 아녜호를 섞으면 아녜호. 섞으면 <b>더 어린 등급</b>의 이름. 호벤은 블랑코에 숙성 테킬라를 섞은 것',
         '맛을 부드럽게 하는 “아보카도(abocado)”: 캐러멜 색, 천연 참나무 추출물, 글리세린, 설탕 시럽 가운데 하나 이상, 병입 전 무게의 1% 이하. 블랑코는 아보카도 없이 희석용 물만'),
        ('100% 용설란', '', '아보카도를 막는 문구는 규격에서 찾지 못함(이 페이지의 읽기). 규격은 “100% 용설란” 따로 정한 곳 말고는 두 범주에 같은 정의를 씀'),
    ], 'NOM-006-SCFI-2012(멕시코 관보 DOF) 4.1, 4.36, 6.1.1.1. 보건부가 허용한 색·향·감미료를 쓸 때의 당 상한 75 g/L 같은 별도 조항도 있음.'))
    o.append('</section>')

    # 08 테킬라 만드는 법
    o.append(sec('08', 'teq-make', '테킬라 만드는 법', '규격은 굽는 방식이나 짜는 방식을 정하지 않음. 아래 숫자는 전문 자료(Difford’s Guide) 기준.'))
    o.append(chart('용설란 밭에서 한 병까지', teq_flow_svg(), '직접 그린 흐름도',
                   '재배 6~8년과 지마의 뜻은 멕시코 농림수산정보청(SIAP) 2023. 피냐 무게, 리터당 7 kg, 굽는 시간, 발효 시간, “적어도 두 번” 증류와 그 도수는 Difford’s(공식 규격에는 이 과정 규정이 없음).'))
    o.append(chart('계곡과 고원', table(
        ['', '계곡(바예스)', '고원(로스 알토스)'],
        [['대표 마을', '테킬라, 아마티탄', '아란다스'],
         ['해발', '1,193 m(테킬라)', '2,064 m(아란다스)'],
         ['평년 기온 · 비', '20.5℃ · 793 mm', '17.7℃ · 694 mm'],
         ['잡지가 말하는 맛', '더 따뜻하고 광물·풀 향, 후추 같은 맛', '선선한 밤과 붉은 흙, 당이 높고 감귤·과일 향']], minw=520),
        '기온과 강수는 IIEG, 맛 설명은 여행 매체(Matador Network 2025)의 평',
        'IIEG는 아토토닐코 엘 알토(1,604 m)를 고원이 아닌 시에네가 지역으로 분류. 계곡 지역이 할리스코 생산의 18~25%라는 값은 INIFAP 논문.'))
    o.append('<div class="g2">' + box('유네스코 세계유산',
                                      '「용설란 경관과 테킬라의 옛 산업 시설」(2006). <b>34,658 ha</b>, 마그달레나·테킬라·아마티탄·엘 아레날의 네 시·군. '
                                      '용설란을 2,000년 넘게 발효 음료와 천에, 16세기부터 테킬라에 써 왔다는 설명.')
             + box('라벨의 NOM 번호', '테킬라 라벨에는 공식 인증 표시와 함께 <b>허가 생산자의 등록 번호</b>를 적어야 함(규격 11.1). '
                   '어느 생산자가 만들었는지 보여 주는 번호.') + '</div>')
    o.append('</section>')

    # 09 메스칼
    o.append(sec('09', 'mezcal', '메스칼: 용설란 증류주의 큰 집',
                 '메스칼은 <b>어느 용설란이든</b> 쓸 수 있는 멕시코 증류주. 땅에 판 화덕에서 구워 연기 향이 나는 것이 많음.'))
    o.append(chart('메스칼의 세 갈래(NOM-070-SCFI-2016)', table(
        ['', '굽기', '짜기', '증류'],
        [['메스칼', '땅 화덕, 벽돌 가마, 압력솥', '—', '—'],
         ['메스칼 아르테사날', '땅 화덕 또는 벽돌 가마', '나무망치, 돌바퀴(타호나), 롤러 등', '직화, 구리 솥 또는 흙 항아리'],
         ['메스칼 안세스트랄', '땅 화덕만', '나무망치, 돌바퀴 등', '직화, 흙 항아리만']], minw=560),
        '도수 35~55%. 숙성 이름은 블랑코(호벤), 유리병 12개월 넘게, 레포사도 2~12개월, 아녜호 12개월 넘게',
        '“—”는 이 표에 옮기지 않은 칸. 병 속 벌레(구사노)는 메스칼 규격의 “아보카도 콘(Abocado con)” 갈래에 재료 예로 적힌 것. 테킬라 규격에는 이런 갈래가 없음. 원산지 명칭은 1994년 11월 28일 관보.'))
    o.append('<div class="rm-two">' + chart('메스칼 생산(2023)', hbar([
        ('오악사카', 90.51, MEZ), ('그 밖의 주', 9.49, tint(MEZ, .5))], unit='%', d=2), '생산량 1,224만 L(전년보다 13.6% 줄어듦)',
        '메스칼 규제위원회(COMERCAM) 2024년 통계 보고서. 아르테사날 93.71%, 블랑코 97.37%, 에스파딘 용설란 86.31%.')
             + chart('메스칼에 쓴 용설란(2023)', hbar([('에스파딘', 86.31, MEZ), ('그 밖(토발라, 쿠이셰 등)', 13.69, tint(MEZ, .5))], unit='%', d=2),
                     '에스파딘은 Agave angustifolia', '2025년은 690만 L로 40% 가까이 줄었다는 보고(Mezcalistas가 읽은 COMERCAM 연례 보고서).') + '</div>')
    o.append('</section>')

    # 10 숫자
    o.append(sec('10', 'numbers', '숫자로 보는 흐름', '테킬라는 30년 사이 생산이 다섯 배 넘게, 럼은 아시아 브랜드가 맨 앞.'))
    o.append(chart('테킬라 생산량', hbar([
        ('1994', 104, tint(AGV, .6)), ('2022(최고)', 621.39, AGV), ('2025, CRT 사무총장', 583, AGV, 'CNIT 보고서는 496'),
        ('2026년 1~6월', 302.1, tint(AGV, .6))], unit='백만 L', d=1, fmt=lambda v: f'{v:,.1f}'.rstrip('0').rstrip('.')),
        '단위 백만 리터. 기관 발표를 옮긴 기사와 대학 자료',
        '1994·2025는 CRT 사무총장 발언(Líder Empresarial 2026-08-20), 2022는 과달라하라 대학 자료가 옮긴 CRT 값, 2026년 상반기는 CRT 회장 기자회견(EFE). '
        '2025년 값은 같은 매체의 2월 기사(전국테킬라산업회의소, CNIT)와 엇갈림. 2025년 수출 약 4억 800만 L, 그중 약 82%가 미국행.'))
    o.append(chart('세계에서 가장 많이 팔린 럼 브랜드', hbar([
        ('탄두아이', 23.8, RUM, '필리핀'), ('바카디', 19.7, RUM), ('캡틴 모건', 11.5, RUM), ('맥도웰스 럼', 6.1, RUM, '인도'), ('아바나 클럽', 3.3, RUM), ('론 바르셀로', 2.2, RUM)],
        unit='', d=1), '2024년 판매량, 단위 백만 상자(9 L 상자)',
        'The Spirits Business, Brand Champions 2025. Drinks International 2026년 목록도 탄두아이 2,320만 상자로 1위. 브랜드의 나라는 이 목록의 설명.'))
    o.append('</section>')

    # 11 마시는 법
    o.append(sec('11', 'drink', '마시는 법과 칵테일', '국제바텐더협회(IBA)의 공식 칵테일 목록에 럼과 테킬라가 많음. 아래는 그 목록의 재료.'))
    o.append(recipes([
        ('모히토', 'Mojito', '흰 쿠바 럼 45 ml, 라임 즙 20 ml, 민트 6줄기, 흰 설탕 2작은술, 탄산수', 'IBA 현대 고전'),
        ('다이키리', 'Daiquiri', '흰 쿠바 럼 60 ml, 라임 즙 20 ml, 고운 설탕 2바스푼. 흔들어 차게 한 잔에', 'IBA 잊을 수 없는 고전'),
        ('피냐 콜라다', 'Piña Colada', '흰 럼 50 ml, 코코넛 크림 30 ml, 파인애플 즙 50 ml. 얼음과 갈아서', '1978년 푸에르토리코 공식 음료'),
        ('쿠바 리브레', 'Cuba Libre', '흰 럼 50 ml, 콜라 120 ml, 라임 즙 10 ml', '하이볼 잔, 얼음 위에'),
        ('카이피리냐', 'Caipirinha', '카샤사 60 ml, 라임 1개, 흰 설탕 4작은술. 잔에서 으깸', '럼으로 바꾸면 카이피리시마'),
        ('다크 앤 스토미', 'Dark ’n’ Stormy', '고슬링스 럼 60 ml, 진저비어 100 ml. 럼을 위에 띄움', 'IBA 새 시대'),
        ('마르가리타', 'Margarita', '100% 용설란 테킬라 50 ml, 트리플 섹 20 ml, 라임 즙 15 ml. 잔 가장자리 반만 소금(선택)', 'IBA 현대 고전'),
        ('팔로마', 'Paloma', '100% 용설란 테킬라 50 ml, 라임 즙 5 ml, 소금 한 꼬집, 핑크 자몽 소다 100 ml', 'IBA 새 시대'),
        ('테킬라 선라이즈', 'Tequila Sunrise', '테킬라 45 ml, 오렌지 즙 90 ml, 그레나딘 15 ml. 젓지 않음', 'IBA 현대 고전'),
    ]))
    o.append(rules([
        ('카바이토', '테킬라를 그대로 마실 때 흔히 쓰는 2온스(약 60 ml)짜리 좁은 잔(디캔터).'),
        ('상온, 소금과 라임 없이', '디캔터는 테킬라를 마시는 가장 전통적인 방법을 상온에 과일 조각이나 소금 없이 마시는 것으로 설명. 소금과 라임 습관의 기원은 출처로 확인하지 못함.'),
        ('상그리타', '어떤 지역에서는 같은 크기의 잔에 테킬라와 상그리타를 따라 번갈아 홀짝임(디캔터).'),
        ('그로그', '럼에 물을 탄 영국 해군의 배급 술. 1740년 명령에서 시작(Difford’s).'),
    ]))
    o.append('</section>')

    # 12 이어지는 이야기
    o.append(sec('12', 'next', '이어지는 이야기', f'{chap.YO}의 다른 주제와 이어지는 곳.'))
    o.append(nextcards([
        (sul_href, '01 · 술이란 무엇인가', '풀 줄기의 술', '거꾸로 선 나무의 “풀” 줄기 아래 사탕수수의 럼과 용설란의 테킬라·메스칼.', '#9A4A22'),
        (wine_href, '03 · 와인의 세계', '과일 줄기의 발효주', '당이 처음부터 들어 있는 포도. 사탕수수 즙처럼 짜서 바로 발효하는 술.', '#7B1E3A'),
        (baijiu_href, '06 · 바이주?백주?빼갈?', '곡물 증류주의 다른 길', '곡으로 당을 만들어 고체로 발효하는 중국의 증류주. 원료에서 당을 얻는 방법을 비교하기 좋은 짝.', '#A3352B'),
    ]))
    o.append('</section>')
    return ''.join(o)


SOURCES = [
    ('WorldAtlas, Tropic of Cancer', 'https://www.worldatlas.com/geography/tropic-of-cancer.html'),
    ('IIEG 할리스코, 시·군 자료 2026: 테킬라', 'https://iieg.jalisco.gob.mx/acervo/portal/cuadernillos/2026/94_tequila_cuadernillo_municipal_2026.pdf'),
    ('IIEG 할리스코, 시·군 자료 2026: 아란다스', 'https://iieg.jalisco.gob.mx/acervo/portal/cuadernillos/2026/8_arandas_cuadernillo_municipal_2026.pdf'),
    ('IIEG 할리스코, 시·군 자료 2026: 아토토닐코 엘 알토', 'https://iieg.jalisco.gob.mx/acervo/portal/cuadernillos/2026/13_atotonilco_el_alto_cuadernillo_municipal_2026.pdf'),
    ('CRT 테킬라 규제위원회, 원산지 명칭', 'https://www.crt.org.mx/?p=4721'),
    ('CRT, 「Tequila, el único arte que se puede beber」', 'https://www.crt.org.mx/descargas/Libro/TequilaElUnicoArteQueSePuedeBeber-EBOOK.pdf'),
    ('CRT, WIPO 지리적 표시 심포지엄 발표(리마 2011)', 'https://www.wipo.int/edocs/mdocs/geoind/es/wipo_geo_lim_11/wipo_geo_lim_11_16.pdf'),
    ('Tena-Meza 등 2023, Revista Mexicana de Ciencias Agrícolas 14(3) (INIFAP)', 'https://cienciasagricolas.inifap.gob.mx/index.php/agricolas/article/download/3085/5846?inline=1'),
    ('SIAP, 테킬라 용설란 개요 2023', 'https://www.gob.mx/cms/uploads/attachment/file/838414/agave_tequilero_monografi_a_2023.pdf'),
    ('UC Davis, 캘리포니아 용설란 선택과 재배 지침(2023)', 'https://watermanagement.ucdavis.edu/application/files/5616/9263/8368/Guidelines_for_selection_and_production_of_Agave_in_California_V5.pdf'),
    ('FAO Ecocrop, Saccharum officinarum', 'https://ecocrop.apps.fao.org/ecocrop/srv/en/cropView?id=1884'),
    ('FAO Land & Water, 사탕수수 작물 정보', 'https://www.fao.org/land-water/databases-software/crop-information/sugarcane/en/'),
    ('FAO, 농업 생산 통계 2000~2022(분석 보고서 79)', 'https://www.fao.org/3/cc9205en/cc9205en.pdf'),
    ('EU 규정 2019/787 부속서(채택 당시 본)', 'https://legislation.gov.uk/eur/2019/787/annexes/adopted'),
    ('EU 규정 2019/787 관보 원문(부속서 I 1번, 13조 6항)', 'https://eur-lex.europa.eu/eli/reg/2019/787/oj/eng'),
    ('EU 규정 2019/787 (EUR-Lex)', 'https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:32019R0787'),
    ('미국 27 CFR 5.147 럼', 'https://www.ecfr.gov/current/title-27/chapter-I/subchapter-A/part-5/subpart-I/section-5.147'),
    ('미국 27 CFR 5.148 용설란 증류주', 'https://www.ecfr.gov/current/title-27/chapter-I/subchapter-A/part-5/subpart-I/section-5.148'),
    ('INAO, AOC 「Rhum de la Martinique」 규정(2020 개정안)', 'https://extranet.inao.gouv.fr/fichier/CDCaoc-RhumdelaMartinique-cn200903.pdf'),
    ('쿠바 원산지 규정서(PGI-CU-2768, INAO 사본)', 'https://extranet.inao.gouv.fr/fichier/COMNAT-EDV-20230607-Pliego-de-condiciones-Cuba-PGI-CU-2768.pdf'),
    ('자메이카 지식재산청, WIPO 발표(2023)', 'https://www.wipo.int/edocs/mdocs/sct/en/wipo_geo_tbs_23/wipo_geo_tbs_23_panel_4_2.pdf'),
    ('Cocktail Wonk 2018, 자메이카 럼 지리적 표시', 'https://cocktailwonk.com/2018/08/unabridged-jamaican-rum-geographical-indication.html'),
    ('Jamaica Gleaner 2024-10-09, 숙성은 자메이카 안에서만', 'http://past.jamaica-gleaner.com/article/business/20241009/new-gi-rum-rules-bar-ageing-outside-jamaica'),
    ('가이아나 공보처 2021, 데메라라 럼 EU 등록', 'https://dpi.gov.gy/eu-registers-demerara-rum-registered-as-geographical-indication/'),
    ('Cocktail Wonk 2021, 데메라라 럼 지리적 표시', 'https://cocktailwonk.com/?p=8030'),
    ('베네수엘라 지식재산청(SAPI), 원산지 명칭 목록 2019', 'https://sapi.gob.ve/wp-content/uploads/2020/09/CatalogoDOC_SAPI_2019.pdf'),
    ('마데이라 지역 법령 18/2021/M(IVBAM)', 'https://ivbam.madeira.gov.pt/assets/front/ivbam/legislation/spiritsDrinks/Decreto-Legislativo-Regional-no-18-de-2021-M.pdf'),
    ('브라질 농업부, 카샤사 등록 자료(2019)', 'https://www.gov.br/agricultura/pt-br/assuntos/inspecao/produtos-vegetal/arquivos/anuario-cachaca-web.pdf/@@download/file'),
    ('브라질 농업부, 고시 539/2022 질의응답', 'https://www.gov.br/agricultura/pt-br/assuntos/inspecao/produtos-vegetal/dipov-1/duvidas-da-inspecao-vegetal/faq-portaria-mapa-539_2022-aguardente-de-cana-e-cachaca.pdf'),
    ('WIRSPA(M. Pietrek), 카리브 럼 지리적 표시 개관', 'https://internationalipcooperation.eu/sites/default/files/caripi-docs/2021-07/Presentation_Caribbean%20Rum%20GI%20Overview_M.P.pdf'),
    ('NOM-006-SCFI-2012 테킬라 규격(관보)', 'https://dof.gob.mx/nota_detalle_popup.php?codigo=5282165'),
    ('NOM-006-SCFI-2005 테킬라 규격(관보)', 'https://dof.gob.mx/nota_detalle_popup.php?codigo=2105899'),
    ('NOM-070-SCFI-2016 메스칼 규격(관보)', 'https://dof.gob.mx/nota_detalle_popup.php?codigo=5472787'),
    ('WIPO Lex MX083, 메스칼 원산지 명칭 결정', 'https://www.wipo.int/wipolex/en/legislation/details/9317'),
    ('유네스코 세계유산, 용설란 경관과 테킬라의 옛 산업 시설', 'https://whc.unesco.org/en/list/1209/'),
    ('COMERCAM, 2024년 통계 보고서(distilnews.fr 사본)', 'https://distilnews.fr/content/files/2024/07/publico_informe_2024.pdf'),
    ('Mezcalistas 2026, 2025년 메스칼 보고서', 'https://www.mezcalistas.com/?p=90698'),
    ('Líder Empresarial 2026-08-20, 테킬라 104에서 583백만 L', 'https://www.liderempresarial.com/tequila-de-104-a-583-millones-de-litros-asi-crecio-la-industria-mexicana/'),
    ('Líder Empresarial 2026-02-20, 2025년 테킬라 생산(CNIT)', 'https://www.liderempresarial.com/cuanto-tequila-se-produjo-en-2025-cnit/'),
    ('과달라하라 대학 CUCEA, 테킬라의 날 자료(2025)', 'https://economiajalisco.cucea.udg.mx/wp-content/uploads/2025/07/Mercado-laboral-y-dia-del-tequila-24-de-julio.pdf'),
    ('EFE(ABC Color) 2026-07-27, 2026년 상반기 테킬라', 'https://www.abc.com.py/internacionales/2026/07/27/mexico-produce-302-millones-de-litros-de-tequila-y-busca-nuevos-mercados-en-otros-paises/'),
    ('The Spirits Business 2025, 럼 브랜드 순위', 'https://www.thespiritsbusiness.com/2025/07/top-10-best-selling-rum-brand-champions-2025/'),
    ('Drinks International 2026, 럼 밀리어네어 클럽', 'https://drinksint.com/news/fullstory.php/aid/12337/The_Millionaires_92_Club_2026:_the_world_92s_bestselling_rum_brands.html'),
    ('Difford’s Guide, 럼 만드는 법', 'https://www.diffordsguide.com/bws/1257/rum/production'),
    ('Difford’s Guide, 럼의 역사', 'https://www.diffordsguide.com/bws/1257/rum/history'),
    ('Difford’s Guide, 럼의 스타일', 'https://www.diffordsguide.com/bws/1257/rum/styles'),
    ('Difford’s Guide, 해군 럼', 'https://www.diffordsguide.com/encyclopedia/191/bws/navy-rum-the-rum-that-fuelled-the-british-navy'),
    ('Difford’s Guide, 테킬라 만드는 법', 'https://www.diffordsguide.com/g/1084/tequila/how-is-tequila-made'),
    ('Difford’s Guide, 테킬라 등급', 'https://www.diffordsguide.com/g/1084/tequila/classifications'),
    ('VinePair 2019, 럼 라벨과 숙성 규칙', 'https://vinepair.com/articles/rum-labels-age-regulations/'),
    ('The Glenlivet, 천사의 몫', 'https://www.theglenlivet.com/en/our-community/articles/angels-share-meaning/'),
    ('내셔널 지오그래픽 2015, 럼', 'https://www.nationalgeographic.com/culture/article/rum-the-spirit-that-fueled-a-revolution'),
    ('OUPblog 2010, 럼이라는 말의 역사', 'https://blog.oup.com/?p=11546'),
    ('옥스퍼드 컴패니언(Spirits & Cocktails), rum 항목', 'https://www.spiritsanddistilling.com/dictionary/acref-9780199311132-e-1170'),
    ('왕립 그리니치 박물관, 넬슨의 피', 'https://www.rmg.co.uk/stories/maritime-history/curatorial/rum-deal-origins-nelsons-blood'),
    ('레미 쿠앵트로, 마운트 게이', 'https://www.remy-cointreau.com/en/brands/mount-gay/'),
    ('바카디, 우리의 역사', 'https://bacardilimited.com/our-heritage'),
    ('ABC 뉴스 2021, 피냐 콜라다', 'https://abcnews.com/food/story/easy-recipe-recreate-original-pina-colada-official-drink-78757998'),
    ('Matador Network 2025, 테킬라의 지역', 'https://matadornetwork.com/read/tequila-states/'),
    ('디캔터, 테킬라 알아보기', 'https://www.decanter.com/spirits/learn-about-tequila-403851/'),
    ('GQ 코리아 2024, 데킬라', 'https://www.gqkorea.co.kr/?p=272850'),
    ('IBA 모히토', 'https://iba-world.com/iba-cocktail/mojito'),
    ('IBA 다이키리', 'https://iba-world.com/daiquiri/'),
    ('IBA 피냐 콜라다', 'https://iba-world.com/iba-cocktail/pina-colada'),
    ('IBA 쿠바 리브레', 'https://iba-world.com/iba-cocktail/cuba-libre/'),
    ('IBA 카이피리냐', 'https://iba-world.com/iba-cocktail/caipirinha/'),
    ('IBA 다크 앤 스토미', 'https://iba-world.com/iba-cocktail/dark-n-stormy/'),
    ('IBA 마르가리타', 'https://iba-world.com/iba-cocktail/margarita/'),
    ('IBA 팔로마', 'https://iba-world.com/?p=282'),
    ('IBA 테킬라 선라이즈', 'https://iba-world.com/iba-cocktail/tequila-sunrise/'),
    ('Rumporter, 당밀의 모든 것', 'https://rumporter.com/en/molasses-in-all-its-states/'),
    ('Punch, 사탕수수 즙의 럼 1%', 'https://punchdrink.com/articles/meet-rhums-one-percent/'),
    ('Rum Wonk, 럼 원료의 공급', 'https://www.rumwonk.com/p/rum-trends-strengthening-the-source-supply-chain'),
    ('Got Rum?, 리건의 책에 적힌 바베이도스의 증류', 'https://gotrum.com/the-rum-university/rum-in-history/a-tale-of-rum-4-barbados'),
    ('The Pirate Surgeon’s Journal, 슬론(1707)과 올드믹슨(1708)의 럼', 'https://piratesurgeon.com/pages/surgeon_pages/booze10.html'),
    ('미국 국립문서보관소, 프랭클린의 1768년 편지', 'https://founders.archives.gov/documents/Franklin/01-15-02-0029'),
    ('PubMed, 버번과 보드카의 숙취 실험(2010)', 'https://pubmed.ncbi.nlm.nih.gov/20028364/'),
    ('Everglow Spirits, 럼의 초류와 후류', 'https://everglowspirits.com/the-spirit-of-the-tropics-an-introduction-to-the-art-of-rum-distillation/'),
    ('Natural Earth (지도 경계, 퍼블릭 도메인)', 'https://www.naturalearthdata.com/'),
]

TOC = [('tropics', '열대인가', PC), ('plants', '두 식물', CANE), ('rum-make', '럼 만들기', RUM), ('rum-now', '과거와 현재', '#A8551E'), ('rum-law', '럼의 규칙', '#8A5A44'),
       ('rum-place', '럼 산지', '#7A3A14'), ('rum-history', '럼의 역사', '#6B4A2F'), ('teq-law', '테킬라 규칙', AGV), ('teq-make', '테킬라 만들기', '#5E8C4E'),
       ('mezcal', '메스칼', MEZ), ('numbers', '숫자', '#5B6B7A'), ('drink', '마시는 법', '#C2577A'), ('next', '이어서', INK2), ('sources', '출처', INK3)]

SEARCH = ('욧빠라테(SK YOPPALATTE LAB)의 일곱 번째 주제 열대의 술, 럼과 테킬라(데킬라). 열대라는 말이 맞는지 위도와 기후로 확인, 북회귀선, '
          '사탕수수와 푸른 용설란, 당밀과 사탕수수 즙, 단식·연속식 증류, 럼의 법(EU·미국), 마르티니크 농업 럼 AOC, 자메이카, 쿠바, 데메라라, 베네수엘라, 카샤사, '
          '영국 해군 럼과 그로그, 테킬라 규격 NOM-006 100% 용설란과 믹스토, 블랑코·레포사도·아녜호·엑스트라 아녜호, 원산지 181개 시·군, 메스칼, 생산량, 럼 브랜드, 모히토·다이키리·마르가리타.')


def build(home='../index.html', sul_href='../sul/index.html', baijiu_href='../baijiu/index.html', wine_href='../wine/index.html'):
    facts = [('23°26′', 'N', '북회귀선, 두 술의 산지는 그 남쪽'), ('1,193', 'm', '테킬라 마을의 해발'), ('51', '%', '테킬라의 최소 용설란 당'), ('181', '곳', '테킬라 원산지 시·군')]
    return chap.page(key='rum', no='07', title='열대의 술: 럼과 테킬라', h1='<em>열대</em>의 술',
                     sub='사탕수수의 <b>럼</b>과 용설란의 <b>테킬라</b>. 둘 다 북회귀선 남쪽의 술이지만 하나는 덥고 습한 해안, 하나는 마르고 선선한 고원의 술. '
                         '“열대”라는 말이 어디까지 맞는지부터 확인하고, 식물과 만드는 법, 규칙, 산지, 역사, 숫자, 마시는 법으로 정리.',
                     facts=facts, toc=TOC, body=body_html(sul_href, baijiu_href, wine_href), sources=SOURCES,
                     src_lead='모두 직접 열어 본 자료. 법령·규제기관 자료를 먼저, 회사와 전문 매체의 설명은 그렇다고 밝혀 적음. 자료끼리 엇갈리는 값은 둘 다 적거나 싣지 않음.',
                     search=SEARCH, colors=(PC, PS, PL, MARK), css=CSS)


if __name__ == '__main__':
    import os, sys
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(chap.HERE, '..', 'rum', 'index.html')
    html = build()
    with open(out, 'w', encoding='utf-8') as f:
        f.write(html)
    print(out, f'{len(html.encode()) / 1024:.0f} KB')


def door(href):
    return chap.door(href, no='07', tag='RUM · TEQUILA', title='열대의 술',
                     desc='사탕수수의 <b>럼</b>과 용설란의 <b>테킬라</b>. 북회귀선 남쪽 두 술의 식물, 만드는 법, 법이 정한 이름, 산지 지도, 해군의 럼 역사, 메스칼, 숫자와 칵테일까지 정리. “열대”라는 말이 어디까지 맞는지부터 확인.',
                     facts=[('23°26′', 'N', '북회귀선'), ('51', '%', '테킬라의 최소 용설란 당'), ('181', '곳', '테킬라 원산지 시·군')],
                     keyline='사탕수수, 푸른 용설란, 럼 병과 카바이토 잔.', keys=[('럼', RUM), ('테킬라', AGV), ('메스칼', MEZ)],
                     go='열대의 술로', art=rum_art(), colors=(PC, PS, PL))


ART_WORDS = ('사탕수수', '용설란')   # 첫 화면 바닥글의 그림 목록에 더할 낱말

# 술이란 무엇인가 08 구역의 카드: (색, 작은 머리, 제목, 설명)
NEXT = (PC, '풀 줄기 · 사탕수수와 용설란의 증류주', '열대의 술', '사탕수수의 럼과 용설란의 테킬라·메스칼. 열대라는 말이 맞는지, 법이 정한 이름, 산지와 역사.')
