"""아르헨티나 — 주별 지도, 고도, 비그늘과 물, 품종, 산지, 라벨."""
from lib import *

C = CINFO['argentina']['c']
CS_ = CINFO['argentina']['soft']
NO, CU, PA, AT = '#C8501A', '#7B1E3A', '#1F7A8C', '#6B5B95'
NO_S, CU_S, PA_S = '#FBEDE4', SOFT[RED], CINFO['usa']['soft']


def province_map():
    m = GEO['argentina']
    fills = {'Mendoza': CU, 'San Juan': '#A8475F', 'La Rioja': '#DDA9B5',
             'Salta': '#D9793F', 'Catamarca': '#E8AE8A', 'Jujuy': '#F3D9C6', 'Tucumán': '#F3D9C6',
             'Neuquén': '#5FA5B3', 'Río Negro': '#5FA5B3', 'La Pampa': '#C2DDE2', 'Chubut': '#C2DDE2',
             'Buenos Aires': '#E3E0EE'}
    fills = {k: tint(c, .55) for k, c in fills.items()}
    lab = [  # 지도 키, 이름, 옮김, 글자 크기, 글자색
        ('Mendoza', '멘도사', (2, 22), 13, INK), ('San Juan', '산후안', (-2, -8), 11.5, INK), ('La Rioja', '라 리오하', (8, 4), 10.5, INK),
        ('Catamarca', '카타마르카', (4, -2), 10.5, INK), ('Neuquén', '네우켄', (-6, 14), 10.5, INK), ('Río Negro', '리오 네그로', (14, 10), 10.5, INK),
        ('La Pampa', '라 팜파', (2, 0), 10, INK2), ('Chubut', '추부트', (4, 0), 10, INK2), ('Buenos Aires', '부에노스아이레스', (-17, 0), 10, INK2),
        ('Jujuy', '후후이', (-2, -4), 9.5, INK2), ('Tucumán', '투쿠만', (10, 4), 9.5, INK2),
    ]
    ex = []
    for k, ko, (dx, dy), sz, col in lab:
        x, y = m['admin'][k]['c']
        ex.append(T(x + dx, y + dy, ko, sz, 700, col, 'middle', col != '#fff'))
    ex.append(T(232, 122, '살타', 10.5, 700, INK, 'middle'))
    ex.append(T(*pt('argentina', -72.4, -30.2), '칠레', 11, 500, INK3, 'middle', False))
    ex.append(T(*pt('argentina', -72.9, -36.6), '태평양', 10.5, 500, '#7FA3B5', 'start', False))
    x, y = pt('argentina', -70.72, -30.2)
    ex.append(T(x, y, '안데스산맥', 10, 500, INK3, 'middle', True, SANS, f'transform="rotate(-82 {x:.1f} {y:.1f})"'))
    for yy, s, col in ((150, 'NORTE · 북부', NO), (300, 'CUYO · 쿠요', CU), (706, 'PATAGONIA · 파타고니아', PA)):
        ex.append(T(322, yy, s, 10.5, 700, col, 'end', True, MONO))
    P = [  # 번호, 색, 좌표, 옮김
        (1, NO, (-65.98, -26.07), 12, 4), (2, CU, (-67.50, -29.16), 12, -6), (3, CU, (-68.53, -31.53), 14, 4),
        (4, CU, (-68.87, -33.04), 12, -4), (5, CU, (-69.15, -33.62), -12, 6), (6, CU, (-68.33, -34.62), 12, 4),
        (7, PA, (-68.30, -38.63), -8, -12), (8, PA, (-67.58, -39.03), 14, 2),
    ]
    dots = ''.join('<circle cx="%.1f" cy="%.1f" r="2.6" fill="#fff" stroke="%s" stroke-width="1.4"/>' % (*pt('argentina', *ll), INK) for _, _, ll, _, _ in P)
    svg = gmap('argentina', admin=fills, admin_stroke='#fff', marks=[(n, INK, ll, dx, dy) for n, _, ll, dx, dy in P], extra=''.join(ex) + dots,
               aria='아르헨티나 와인 산지 지도. 포도밭은 서쪽 안데스 기슭을 따라 북부, 쿠요, 파타고니아로 이어지고 멘도사주에 71% 집중.')
    grp = lambda t, c, rows: f'<div class="grp-b"><h3 class="grp" style="--c:{c}">{t}</h3>' + numlist(rows) + '</div>'
    side = ('<div class="grp-cols">'
            + grp('북부 (Norte)', NO, [(1, NO, '카파야테 · 칼차키 계곡', '살타 · 토론테스, 고지대 말벡')])
            + grp('쿠요 (Cuyo)', CU, [(2, CU, '파마티나 계곡', '라 리오하 · 토론테스'), (3, CU, '툴룸 · 페데르날 계곡', '산후안 · 시라, 말벡'),
                                     (4, CU, '루한 데 쿠요 · 마이푸', '멘도사 · 오래된 말벡 밭'), (5, CU, '우코 밸리', '멘도사 · 고지대 말벡, 샤르도네'),
                                     (6, CU, '산 라파엘', '멘도사 남부')])
            + grp('파타고니아 (Patagonia)', PA, [(7, PA, '산 파트리시오 델 차냐르', '네우켄 · 피노 누아, 말벡'), (8, PA, '알토 바예', '리오 네그로 · 피노 누아, 메를로')])
            + '</div>')
    bars = hbar([('멘도사', 142785, CU), ('산후안', 39684, '#A8475F'), ('라 리오하', 7010, '#C98392'), ('살타', 3700, '#D9793F'), ('카타마르카', 2694, '#E0996F'),
                 ('네우켄', 1499, '#5FA5B3'), ('리오 네그로', 1287, '#5FA5B3'), ('그 밖의 13개 주', 1287, '#BDB8AB')], lw='8.5em', fmt=lambda v: f'{v:,}')
    side += '<div style="margin-top:6px"></div>' + chart('주별 포도밭', bars, '2024년 말 · ha', '전체 199,946 ha 가운데 멘도사가 71.4%, 산후안이 19.8%. 두 주를 더하면 91%. 아르헨티나 포도주청(INV) 연보.')
    return mapbox(svg, side, cls='tall',
                  below='<p class="note">색은 세 권역. 짙을수록 포도밭이 넓음. 부에노스아이레스주에는 대서양 연안의 작은 산지가 있음. 번호 위치는 대략의 표시.</p>')


def rain_shadow():
    w, h = 820, 340
    B = '#4F7F96'
    o = [f'<svg class="scroll" viewBox="0 0 {w} {h}" role="img" aria-label="안데스 비그늘 단면. 태평양의 습한 바람이 칠레 쪽에 비와 눈을 뿌리고, 마른 바람이 아르헨티나 쪽으로 내려옴. 눈 녹은 물이 강과 수로로 포도밭에 닿음.">',
         f'<rect width="{w}" height="{h}" fill="#FBFAF6"/>',
         f'<defs><marker id="rs-a" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 Z" fill="{B}"/></marker>'
         '<marker id="rs-b" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 Z" fill="#C8501A"/></marker></defs>']
    base = 276
    o.append(f'<path d="M0,{base - 12} q12,-6 24,0 t24,0 t24,0 t24,0 V{base + 34} H0 Z" fill="#CFE0EA"/>')
    # 땅: 칠레 쪽 → 봉우리 → 아르헨티나 쪽 완만한 기슭
    o.append(f'<path d="M86,{base + 34} V{base - 14} C110,{base - 22} 126,{base - 44} 146,{base - 46} C166,{base - 46} 176,{base - 24} 200,{base - 26} '
             f'L236,{base - 34} C262,{base - 60} 280,{base - 150} 306,{base - 196} L326,{base - 232} L346,{base - 204} L368,{base - 240} L392,{base - 190} '
             f'C412,{base - 160} 428,{base - 140} 452,{base - 126} L560,{base - 92} L660,{base - 70} L{w},{base - 52} V{base + 34} Z" fill="#E6DFCF"/>')
    for pts in ((312, 208, 326, 232, 338, 214, 331, 209, 325, 216, 319, 207), (354, 216, 368, 240, 381, 214, 374, 210, 368, 218, 361, 210)):
        o.append('<path d="M' + ' L'.join(f'{pts[i]},{base - pts[i + 1]}' for i in range(0, 12, 2)) + ' Z" fill="#fff"/>')
    # 구름과 비
    for cx, cy, s in ((176, 84, 1.0), (236, 66, 1.15), (286, 92, .9)):
        o.append(f'<g fill="#D5DEE4"><ellipse cx="{cx}" cy="{cy}" rx="{30 * s:.0f}" ry="{13 * s:.0f}"/><ellipse cx="{cx - 16 * s:.0f}" cy="{cy + 5}" rx="{18 * s:.0f}" ry="{10 * s:.0f}"/>'
                 f'<ellipse cx="{cx + 17 * s:.0f}" cy="{cy + 5}" rx="{20 * s:.0f}" ry="{10 * s:.0f}"/></g>')
    for x0 in range(158, 300, 13):
        o.append(f'<line x1="{x0}" y1="{112 + (x0 % 3) * 3}" x2="{x0 - 5}" y2="{128 + (x0 % 3) * 3}" stroke="{B}" stroke-width="1.4" stroke-linecap="round"/>')
    o.append(f'<path d="M30,{base - 44} C70,{base - 80} 96,{base - 150} 140,{base - 180}" fill="none" stroke="{B}" stroke-width="1.6" stroke-dasharray="4 3" marker-end="url(#rs-a)"/>')
    o.append(T(18, base - 22, '습한 바닷바람', 11.5, 700, B, 'start'))
    o.append(T(232, 40, '비와 눈은 칠레 쪽과 봉우리에 내림', 11.5, 700, B, 'middle'))
    # 마른 바람
    o.append(f'<path d="M402,{base - 226} C460,{base - 226} 500,{base - 180} 548,{base - 136}" fill="none" stroke="#C8501A" stroke-width="1.8" stroke-dasharray="5 3" marker-end="url(#rs-b)"/>')
    o.append(T(486, base - 222, '존다: 산을 넘어 내려오는', 11.5, 700, '#C8501A', 'start'))
    o.append(T(486, base - 207, '뜨겁고 마른 바람', 11.5, 700, '#C8501A', 'start'))
    # 눈 녹은 물
    o.append(f'<path d="M384,{base - 200} C404,{base - 168} 424,{base - 142} 452,{base - 128} L560,{base - 94} L660,{base - 72} L790,{base - 56}" fill="none" stroke="#5E9BB8" stroke-width="2.6" stroke-linecap="round"/>')
    o.append(T(440, base - 150, '눈 녹은 물', 11, 700, '#3F7C99', 'start'))
    # 포도밭 띠
    for xa, ya, xb, yb, nm, alt in ((462, 123, 552, 95, '우코 밸리', '950~1,700 m'), (572, 90, 652, 72, '루한 데 쿠요', '950~1,050 m'), (676, 67, 800, 54, '멘도사 동부', '800 m 아래')):
        o.append(f'<line x1="{xa}" y1="{base - ya + 6}" x2="{xb}" y2="{base - yb + 6}" stroke="{CU}" stroke-width="7" stroke-linecap="round"/>')
        xm = (xa + xb) / 2
        o.append(T(xm, base - yb + 34, nm, 12, 700, INK, 'middle', False))
        o.append(T(xm, base - yb + 48, alt, 10.5, 700, INK2, 'middle', False, MONO))
    # 해
    o.append('<g stroke="#D9A52B" stroke-width="2" stroke-linecap="round"><circle cx="738" cy="64" r="15" fill="#F2C94C" stroke="none"/>'
             + ''.join(f'<line x1="{738 + 21 * cx_:.1f}" y1="{64 + 21 * sy_:.1f}" x2="{738 + 28 * cx_:.1f}" y2="{64 + 28 * sy_:.1f}"/>'
                       for cx_, sy_ in ((1, 0), (.707, .707), (0, 1), (-.707, .707), (-1, 0), (-.707, -.707), (0, -1), (.707, -.707))) + '</g>')
    o.append(T(738, 112, '비는 연 230 mm쯤', 11.5, 700, INK2, 'middle'))
    o.append(T(738, 127, '맑은 날이 많음', 11, 500, INK2, 'middle'))
    o.append(T(44, base + 8, '태평양', 12.5, 700, B, 'middle', False))
    o.append(T(160, base + 8, '칠레', 12.5, 700, INK2, 'middle', False))
    o.append(T(346, base - 252, '안데스산맥', 13, 700, INK2, 'middle', False))
    o.append(T(640, base + 22, '아르헨티나 멘도사', 12.5, 700, INK2, 'middle', False))
    o.append(T(8, 18, '서', 12, 700, INK3, 'start', False))
    o.append(T(w - 8, 18, '동', 12, 700, INK3, 'end', False))
    o.append('</svg>')
    return ''.join(o)


def build():
    b = []
    tile = lambda d, n, t: f'<div class="tile"><b>{d}</b><strong>{n}</strong><p>{t}</p></div>'

    # 01 지도
    b.append(sec('01', 'map', '안데스 기슭을 따라 2,000 km', '포도밭은 나라 서쪽 끝, 안데스산맥의 동쪽 기슭에 남북으로 분포. 북쪽 살타에서 남쪽 파타고니아까지 세 권역으로 구분.'))
    b.append(province_map())
    trade = hbar([('칠레 · 생산', 840, CINFO['chile']['c']), ('칠레 · 수출', 710, '#D98A97'), ('아르헨티나 · 생산', 1080, C), ('아르헨티나 · 수출', 190, '#93BEDD'),
                  ('아르헨티나 · 국내 소비', 750, '#5E9FCE')], lw='11em', fmt=lambda v: f'{v:,}')
    b.append(chart('안데스 너머 이웃과 정반대', trade, '2025 · 만 hl',
                   '칠레는 만든 와인의 대부분을 수출하고, 아르헨티나는 대부분을 나라 안에서 소비. OIV 2025.'))
    b.append('</section>')

    # 02 고도
    b.append(sec('02', 'altitude', '세계에서 가장 높은 포도밭',
                 '아르헨티나 와인을 설명하는 첫 낱말은 고도. 멘도사의 포도밭은 대부분 해발 600 m 위에 있고, 살타에는 3,000 m가 넘는 밭도 있음.'))
    rows = [('리오 네그로 · 파타고니아', 215, 285, PA, '약 250 m'), ('멘도사 동부', 600, 800, '#B56A7C', '800 m 아래'), ('마이푸 · 멘도사', 900, 930, CU, '900~930 m'),
            ('루한 데 쿠요 · 멘도사', 950, 1050, CU, '950~1,050 m'), ('우코 밸리 · 멘도사', 950, 1700, CU, '950~1,700 m'),
            ('카파야테 · 살타', 1660, 1706, NO, '1,683 m'), ('칼차키 계곡 · 살타', 1600, 3111, NO, '1,600~3,111 m')]
    b.append(chart('산지별 포도밭 고도', ranges(rows, 0, 3400, [0, 500, 1000, 1500, 2000, 2500, 3000], refs=[(1947, '한라산 1,947 m'), (2744, '백두산 2,744 m')],
                                         w=820, lw=178, rh=32, tickfmt=lambda t: f'{t:,}', aria='아르헨티나 산지별 포도밭 고도. 살타의 칼차키 계곡은 해발 3,111 m까지 올라감.'),
                   '해발 m', '우코 밸리의 높은 밭은 한라산 꼭대기와 비슷한 높이이고, 살타에서 가장 높은 밭은 백두산보다 높음. '
                   '프랑스 보르도의 포도밭은 대부분 해발 100 m 아래. 고도 수치는 The Wine Society 산지 안내 기준.'))
    b.append('<div class="g3">' + tile('TEMPERATURE · 기온', '높을수록 서늘함', '100 m 오를 때마다 기온이 0.6℃쯤 하강. 위도가 낮아 더운 곳인데도 포도가 천천히 익음.')
             + tile('DAY & NIGHT · 일교차', '더운 낮과 찬 밤', '낮에 당이 오르고, 찬 밤이 산도를 지킴. 진하면서도 신선한 맛이 여기서 비롯.')
             + tile('SUNLIGHT · 햇빛', '강한 자외선', '포도 껍질이 두꺼워짐. 색이 짙고 타닌이 많은 와인이 됨.') + '</div>')
    b.append('</section>')

    # 03 비그늘
    b.append(sec('03', 'desert', '사막에서 키우는 포도', '안데스가 태평양의 비구름을 차단. 산 너머 아르헨티나 쪽은 비가 거의 오지 않는 사막이고, 포도밭은 눈 녹은 물에 의존.'))
    b.append(chart('안데스의 비그늘', rain_shadow(), '서쪽 태평양에서 동쪽 멘도사까지', '높이와 거리는 과장한 그림. 칠레 쪽 단면은 칠레 페이지 참고.'))
    b.append('<div class="g4">' + tile('RAIN · 비', '연 230 mm쯤', '멘도사의 강수량. 포도나무에 필요하다는 700 mm의 3분의 1.')
             + tile('WATER · 물', '안데스의 눈 녹은 물', '강물을 수로로 끌어 밭에 공급. 사막 속 오아시스 농업.')
             + tile('WIND · 바람', '존다(Zonda)', '안데스를 넘어 내려오는 뜨겁고 마른 바람. 꽃 필 무렵에 불면 수확 감소.')
             + tile('HAIL · 우박', '여름 우박', '피해가 잦음. 좋은 밭에는 그물 설치.') + '</div>')
    b.append(box('건조해서 얻는 것', '비가 적고 공기가 말라 곰팡이병이 적음. 농약을 덜 쓸 수 있어 유기농 재배에 유리.'))
    b.append('</section>')

    # 04 품종
    b.append(sec('04', 'grapes', '말벡의 나라', '프랑스 남서부에서 건너온 말벡이 아르헨티나의 간판으로 정착. 넷 중 하나가 말벡.'))
    gr = [('말벡', 23.5, RED), ('세레사', 11.9, ROSE, '분홍 품종 · 값싼 와인과 포도즙'), ('보나르다', 8.4, RED), ('카베르네 소비뇽', 6.4, RED), ('크리오야 그란데', 5.8, ROSE, '분홍 품종')]
    b.append('<div class="g2">'
             + chart('가장 넓게 심은 다섯 품종', hbar(gr, unit='%', d=1, lw='9.5em', maxv=25), '2024년 말 · 전체 포도밭에서 차지하는 비율',
                     '말벡은 47,064 ha. 세레사와 크리오야 그란데는 스페인 식민지 시대 포도의 후손으로, 껍질이 분홍빛.')
             + '<div>'
             + chart('양조용 품종의 색', share([('적포도', 60.7, RED), ('분홍 포도', 22.2, ROSE), ('청포도', 17.1, WHITE)], d=1), '2024년 말 · %',
                     '분홍 포도가 5분의 1 이상. 다른 나라에서는 보기 드문 구성.')
             + chart('말벡은 어디에 있나', share([('멘도사', 84.7, CU), ('그 밖의 주', 15.3, '#D8D3C6')], d=1), '2024년 말 · %', '말벡 포도밭 47,064 ha 가운데 39,856 ha가 멘도사주.')
             + '</div></div>')
    b.append(cards([
        dict(no='RED · 간판 품종', name='말벡', color=RED, soft=SOFT[RED], line='프랑스 카오르에서 온 품종',
             spec=[('맛', '자두·검은 과일, 부드러운 타닌'), ('산지', '루한 데 쿠요, 우코 밸리')],
             desc='1853년 프랑스 농학자 미셸 푸제가 멘도사에 들여왔다고 전함. 프랑스 보르도에서는 서리와 병에 약해 밀려났지만, 건조하고 햇빛이 강한 멘도사에서는 잘 익음.'),
        dict(no='WHITE · 토착 품종', name='토론테스', color=WHITE, soft=SOFT[WHITE], line='아르헨티나에서 태어난 청포도',
             spec=[('맛', '꽃과 머스캣 향, 드라이'), ('산지', '카파야테, 라 리오하')],
             desc='알렉산드리아 머스캣과 식민지 시대 포도 크리오야 치카가 자연 교배로 탄생. 향은 달콤하지만 맛은 드라이. 고지대 살타산이 유명.'),
        dict(no='RED · 둘째 적포도', name='보나르다', color='#9A3B55', soft=SOFT[RED], line='이름과 달리 이탈리아 품종이 아님',
             spec=[('맛', '붉은 과일, 가볍고 부드러움'), ('산지', '멘도사 동부')],
             desc='캘리포니아에서 샤르보노라 부르는 품종과 동일. 이탈리아 피에몬테의 보나르다와는 다른 포도. 편하게 마시는 레드에 많이 사용.'),
    ]))
    b.append('</section>')

    # 05 산지
    b.append(sec('05', 'regions', '주요 산지', '북쪽에서 남쪽 순서. 지도의 번호와 동일.'))
    b.append(cards([
        dict(no='1 · NORTE', name='카파야테', color=NO, soft=NO_S, line='살타 칼차키 계곡',
             spec=[('품종', '토론테스, 말벡, 카베르네 소비뇽'), ('고도', '1,683 m')],
             desc='남위 26도의 고지대. 위도는 낮지만 높이 덕에 서늘함. 향이 짙은 토론테스와 색이 진한 레드 생산. 계곡 위쪽에는 3,000 m가 넘는 밭도 있음.',
             wines_title='대표 와인 · 칼차키 계곡',
             wines=[('콜로메 알투라 막시마', 'Bodega Colomé Altura Máxima', '카파야테가 아닌 몰리노스 소재, 1831년 설립 · 밭 해발 3,111 m')]),
        dict(no='3 · CUYO', name='산후안', color=CU, soft=CU_S, line='둘째로 넓은 주',
             spec=[('품종', '시라, 말벡, 세레사'), ('이름난 곳', '툴룸, 페데르날')],
             desc='멘도사보다 덥고 건조. 낮은 계곡에서는 대량 생산용 포도를, 높은 페데르날 계곡에서는 고급 레드를 재배.'),
        dict(no='4 · CUYO', name='루한 데 쿠요', color=CU, soft=CU_S, line='아르헨티나의 첫 DOC',
             spec=[('품종', '말벡'), ('고도', '950~1,050 m')],
             desc='멘도사 시 바로 남쪽. 수령이 높은 말벡 밭이 많아 말벡의 본고장으로 꼽힘. 이웃 마이푸와 함께 멘도사강 유역을 구성.',
             wines=[('니콜라스 카테나 사파타', 'Nicolás Catena Zapata', '카테나 사파타의 레드 · 첫 빈티지 1997은 카베르네 소비뇽 95%, 말벡 5%. 카베르네는 950 m의 라 피라미데 밭'),
                    ('비냐 코보스', 'Viña Cobos', '폴 홉스가 1998년 설립 · 말벡 중심, 브라마레(Bramare) 제품군')]),
        dict(no='5 · CUYO', name='우코 밸리', color=CU, soft=CU_S, line='멘도사에서 가장 높은 산지',
             spec=[('품종', '말벡, 카베르네 프랑, 샤르도네'), ('고도', '950~1,700 m')],
             desc='투풍가토, 투누얀, 산 카를로스 세 군으로 구성. 1990년대부터 본격 개발. 괄타야리, 파라헤 알타미라 같은 마을 이름이 라벨에 자주 등장.',
             wines=[('그란 에네미고 괄타야리', 'Gran Enemigo Gualtallary', '투풍가토 괄타야리 1,470 m · 카베르네 프랑 85%(2022년산)'),
                    ('아드리아나 빈야드', 'Catena Zapata Adrianna Vineyard', '투풍가토 괄타야리 알토 · 니콜라스 카테나 사파타가 심은 해발 약 1,500 m의 밭'),
                    ('핀카 피에드라 인피니타', 'Zuccardi Finca Piedra Infinita', '알타미라의 말벡 · 주카르디 바예 데 우코는 2019~2021년 「세계 최고의 포도밭」 1위'),
                    ('살렌테인', 'Bodegas Salentein', '밭 해발 1,050~1,700 m · 1996년 시작, 누미나(Numina) 등')]),
        dict(no='6 · CUYO', name='산 라파엘', color=CU, soft=CU_S, line='멘도사 남부',
             spec=[('품종', '말벡, 카베르네 소비뇽'), ('등급', 'DOC')],
             desc='멘도사 시에서 남쪽으로 200 km쯤 떨어진 곳. 루한 데 쿠요와 함께 DOC를 가진 두 곳 가운데 하나.'),
        dict(no='7 · 8 · PATAGONIA', name='네우켄 · 리오 네그로', color=PA, soft=PA_S, line='낮고 서늘한 남쪽',
             spec=[('품종', '피노 누아, 메를로, 말벡'), ('고도', '약 250 m')],
             desc='남위 39도 부근. 고도가 아니라 위도 덕에 서늘함. 바람이 세고 건조. 피노 누아와 산뜻한 말벡 생산.'),
    ]))
    b.append('</section>')

    # 06 라벨
    b.append(sec('06', 'labels', '라벨 읽기', '품종 이름을 가장 크게 표기. 숙성 용어에는 스페인처럼 법이 정한 최소 기간이 있음.'))
    ag = stackrows([('Reserva · 레드', [(12, RED)], '12개월'), ('Reserva · 화이트·로제', [(6, WHITE)], '6개월'),
                    ('Gran Reserva · 레드', [(24, RED)], '24개월'), ('Gran Reserva · 화이트·로제', [(12, WHITE)], '12개월')], 24, lw='13em')
    b.append('<div class="g2">'
             + chart('라벨에 적으려면', hbar([('품종', 85, C), ('빈티지', 85, C)], unit='%', maxv=100, lw='5em'), '그 포도가 최소 몇 %인가',
                     '품종을 둘이나 셋 적을 때는 그 품종들을 합쳐 85% 이상이어야 하고, 비율이 높은 순서로 표기.')
             + chart('Reserva와 Gran Reserva', ag, '최소 숙성 기간',
                     '포도도 더 많이 써야 함. 와인 100 L에 Reserva는 135 kg, Gran Reserva는 140 kg 이상. 이웃 칠레의 Reserva에는 숙성 기간 규정이 없음.')
             + '</div>')
    b.append(chart('산지 표시의 세 단계', pyramid([('DOC', '통제 원산지 명칭 · 루한 데 쿠요, 산 라파엘 두 곳뿐', CU), ('IG', '지리적 표시 · 주, 군, 마을 단위. 대부분의 고급 와인이 여기에 해당', C),
                                          ('IP', '원산지 표시 · 일상 와인', '#93BEDD')], w=640, aria='아르헨티나 산지 표시 세 단계: DOC, IG, IP'),
                   '1999년 법 25.163호', '유럽과 달리 DOC가 품질의 꼭대기라는 뜻은 약함. 우코 밸리의 이름난 와인들은 대부분 IG로 출시.'))
    b.append('</section>')

    return page(
        key='argentina', title='아르헨티나 와인 — 와인의 세계',
        search='아르헨티나 와인 산지 지도, 멘도사·살타·파타고니아의 포도밭 고도, 안데스 비그늘과 눈 녹은 물, 말벡·토론테스·보나르다, Reserva 숙성 규정과 DOC·IG를 그림으로 정리.',
        kicker=kicker('argentina'), h1='안데스 고지대의 말벡<br><em>아르헨티나</em>',
        sub='안데스 동쪽 기슭의 사막에 자리한 포도밭. 비는 거의 오지 않고 해는 강함. '
            '<b>얼마나 높은 곳에서 키웠는가</b>가 와인의 성격을 좌우.',
        facts=[('1,080', '만 hl', '2025년 생산량. 남미 최대.'), ('20.0', '만 ha', '포도밭(2024년 말). <b>멘도사주에 71%</b>.'),
               ('23.5', '%', '말벡이 차지하는 포도밭.'), ('3,111', 'm', '살타 칼차키 계곡의 포도밭이 올라가는 해발 고도.')],
        toc=[('map', '산지 지도', C), ('altitude', '고도', NO), ('desert', '비그늘과 물', PA), ('grapes', '품종', RED), ('regions', '주요 산지', CU), ('labels', '라벨', INK3)],
        body=''.join(b),
        sources=[
            ('OIV, State of the World Wine Sector in 2025: 생산·소비·수출', 'https://www.oiv.int/sites/default/files/2026-05/OIV-State_of_the_World_Wine_Sector_in_2025.pdf'),
            ('INV(아르헨티나 포도주청), Informe Anual de Superficie 2024: 주별·품종별 면적', 'https://argentina.gob.ar/sites/default/files/2018/10/anuario_superficie_2024.pdf'),
            ('INV, 와인 라벨 표시 요건(결의 C.60/2012, C.11/2011): 품종·빈티지 85%, Reserva·Gran Reserva',
             'https://www.argentina.gob.ar/sites/default/files/exigencias_para_el_etiquetado_de_productos_vinicos_0.pdf'),
            ('The Wine Society, The ultimate guide to Argentine wine: 산지별 고도와 강수량', 'https://www.thewinesociety.com/discover/explore/regional-guides/the-ultimate-guide-to-argentine-wine'),
            ('Wines of Argentina: 권역 구분과 품종', 'https://www.winesofargentina.org/'),
            ('Bodega Colomé: 1831년 설립, 몰리노스 소재', 'https://www.bodegacolome.com/'),
            ('Bodega Colomé, Viñedos: 밭별 해발 고도', 'https://bodegacolome.com/vinedos/'),
            ("The World's Best Vineyards(the50.com), Bodega Colomé: 칼차키 계곡", 'https://www.the50.com/vineyards/best-in-the-world/the-list/bodega-colome.html'),
            ('El Enemigo Wines: 그란 에네미고 괄타야리의 산지·고도·품종', 'http://www.enemigowines.com/'),
            ("The World's Best Vineyards(the50.com), Viña Cobos: 1998년 루한 데 쿠요 설립, 제품군", 'https://www.the50.com/vineyards/best-in-the-world/the-list/31-40/vina-cobos.html'),
            ('Catena Zapata: 아드리아나 빈야드 이야기(괄타야리 알토, 약 1,500 m)', 'https://catenazapata.com/the-story-of-the-adrianna-vineyard/'),
            ('Decanter: 니콜라스 카테나 사파타 1997(첫 빈티지, 품종 비율, 라 피라미데 밭)', 'https://www.decanter.com/learn/wine-legend-nicolas-catena-zapata-1997-400204'),
            ("The World's Best Vineyards(the50.com), Zuccardi Valle de Uco: 2019·2020·2021년 1위, 피에드라 인피니타", 'https://www.the50.com/vineyards/best-in-the-world/awards/hall-of-fame/Zuccardi-Valle-de-Uco'),
            ("The World's Best Vineyards(the50.com), Bodegas Salentein: 우코 밸리, 밭 고도", 'https://www.the50.com/vineyards/best-in-the-world/the-list/11-20/bodegas-salentein.html'),
        ],
        pager=country_pager('argentina'))
