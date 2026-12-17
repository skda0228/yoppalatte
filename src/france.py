"""프랑스 — 산지 지도, 등급 제도, 보르도·부르고뉴·샹파뉴."""
from lib import *

C = CINFO['france']['c']
MERLOT = '#A3475C'


def region_map():
    R = [  # 번호, id, 이름, 색, 덧말, 점 옮김
        (1, 'champagne', '샹파뉴', SPARK, '스파클링 · 샤르도네, 피노 누아, 뫼니에'),
        (2, 'alsace', '알자스', WHITE, '화이트 · 리슬링, 게뷔르츠트라미너'),
        (3, 'loire', '루아르', WHITE, '화이트 중심 · 슈냉 블랑, 소비뇽 블랑, 카베르네 프랑'),
        (4, 'chablis', '샤블리', WHITE, '화이트 · 샤르도네'),
        (5, 'bourgogne', '부르고뉴', RED, '레드와 화이트 · 피노 누아, 샤르도네'),
        (6, 'beaujolais', '보졸레', RED, '레드 · 가메'),
        (7, 'jura', '쥐라', WHITE, '화이트 · 사바냉(뱅 존)'),
        (8, 'savoie', '사부아', WHITE, '화이트 · 자케르'),
        (9, 'bordeaux', '보르도', RED, '레드 · 카베르네 소비뇽, 메를로'),
        (10, 'cognac', '코냑', FORT, '브랜디용 · 위니 블랑'),
        (11, 'sudouest', '남서부', RED, '레드 · 말벡(카오르), 타나(마디랑)'),
        (12, 'rhone_n', '론 북부', RED, '레드 · 시라'),
        (13, 'rhone_s', '론 남부', RED, '레드 · 그르나슈 블렌드'),
        (14, 'languedoc', '랑그도크', RED, '레드 중심 · 가장 넓은 산지'),
        (15, 'roussillon', '루시용', RED, '레드, 주정강화 스위트'),
        (16, 'provence', '프로방스', ROSE, '로제 89%'),
        (17, 'corse', '코르스(코르시카)', ROSE, '로제와 레드 · 니엘루초'),
    ]
    off = {'chablis': (-17, 3), 'bourgogne': (-13, 0), 'beaujolais': (-14, 2), 'jura': (13, -2), 'savoie': (15, 0), 'rhone_n': (-13, 0),
           'alsace': (13, 0)}
    # 남서부(11)는 흩어진 여덟 조각. 번호는 가운데 조각에 한 번만 두고 나머지는 화살표로 연결.
    P = lambda lon, lat: pt('france', lon, lat)
    km = GEO['france']['proj']['pxkm']
    SW = {'gas': (0.25, 43.85, 34, 18), 'berg': (0.50, 44.82, 20, 14), 'cah': (1.20, 44.47, 18, 12), 'gai': (1.90, 43.92, 16, 13),
          'mad': (-0.05, 43.55, 14, 11), 'jur': (-0.42, 43.25, 12, 9), 'buz': (0.30, 44.38, 13, 9), 'iro': (-1.28, 43.18, 7, 6)}

    def edge(k, ux, uy, pad=1.5):
        """조각 k의 중심에서 (ux,uy) 방향으로 가장자리까지의 거리(px)."""
        _, _, a, b = SW[k]
        a, b = a * km, b * km
        return 1 / math.sqrt((ux / a) ** 2 + (uy / b) ** 2) + pad

    def arrow(a, b, from_badge=False):
        (x1, y1), (x2, y2) = P(*SW[a][:2]), P(*SW[b][:2])
        d = math.hypot(x2 - x1, y2 - y1)
        ux, uy = (x2 - x1) / d, (y2 - y1) / d
        s0 = 10.5 if from_badge else edge(a, ux, uy)
        s1 = d - edge(b, ux, uy, 2)
        sx, sy, ex, ey = x1 + ux * s0, y1 + uy * s0, x1 + ux * s1, y1 + uy * s1
        hx, hy = ex - ux * 5.2, ey - uy * 5.2
        head = f'M{ex:.1f},{ey:.1f} L{hx - uy * 2.7:.1f},{hy + ux * 2.7:.1f} L{hx + uy * 2.7:.1f},{hy - ux * 2.7:.1f} Z'
        return (f'<path d="M{sx:.1f},{sy:.1f} L{hx:.1f},{hy:.1f}" stroke="#fff" stroke-width="3.2" stroke-linecap="round" opacity=".9"/>'
                f'<path d="M{sx:.1f},{sy:.1f} L{hx:.1f},{hy:.1f}" stroke="{INK}" stroke-width="1.2" stroke-linecap="round"/>'
                f'<path d="{head}" fill="{INK}" stroke="#fff" stroke-width=".5"/>')

    arrows = ''.join([arrow('gas', 'buz', True), arrow('buz', 'berg'), arrow('gas', 'cah', True), arrow('gas', 'gai', True),
                      arrow('gas', 'mad', True), arrow('mad', 'jur'), arrow('jur', 'iro')])
    svg = gmap('france', regions=[(i, c) for _, i, _, c, _ in R],
               marks=[(n, INK, (0.25, 43.85) if i == 'sudouest' else (3.95, 49.10) if i == 'champagne' else i, *off.get(i, (0, 0)))
                      for n, i, *_ in R] + [(3, INK, (2.75, 47.25)), (1, INK, (4.50, 48.15))],
               labels=[(2.35, 48.86, '파리', dict(size=10.5, weight=500, fill=INK2, anchor='middle')),
                       (-4.6, 46.2, '대서양', dict(size=11, weight=500, fill='#7FA3B5', halo=False)),
                       (4.2, 42.55, '지중해', dict(size=11, weight=500, fill='#7FA3B5', halo=False))],
               extra='<circle cx="%.1f" cy="%.1f" r="2.2" fill="%s"/>' % (*pt('france', 2.35, 48.6), INK2) + arrows,
               aria='프랑스 와인 산지 지도. 북쪽은 스파클링과 화이트, 남쪽은 레드와 로제가 중심. 색칠한 곳마다 번호 표시.')
    side = numlist([(n, c, name, sub) for n, _, name, c, sub in R])
    leg = legend([('레드 중심', RED), ('화이트 중심', WHITE), ('로제 중심', ROSE), ('스파클링', SPARK), ('브랜디용', FORT)])
    return mapbox(svg, side, below=leg + '<p class="note">색은 그 산지에서 가장 많이 만드는 종류. 산지 모양과 위치는 대략의 표시. '
                  '같은 번호가 여러 번 나오는 곳은 떨어져 있어도 한 산지. 1의 아래쪽은 샹파뉴 남부 코트 데 바르, 3의 오른쪽은 루아르 상류 상세르 일대, '
                  '11 남서부는 흩어진 여덟 곳이라 번호에서 화살표로 연결.</p>')


def famous_map():
    """이름난 와인의 자리. 번호는 옆 목록과 짝."""
    F = [  # 번호, 색, 산지, 와인, 구역 id, 자리(들), 점 옮김
        (1, RED, '보르도 좌안', '1855년 1등급 다섯: 라피트 로칠드, 라투르, 마고, 오브리옹, 무통 로칠드', 'bordeaux', [(-0.75, 45.20)], (-7, -2)),
        (2, MERLOT, '보르도 우안', '페트뤼스, 르 팽, 피자크, 파비, 슈발 블랑, 오존, 앙젤뤼스', 'bordeaux', [(-0.18, 44.92)], (9, -1)),
        (3, SWEET, '소테른', '샤토 디켐', 'bordeaux', [(-0.34, 44.53)], (-1, 8)),
        (4, RED, '부르고뉴 코트 드 뉘', '로마네 콩티, 라 타슈, 클로 드 부조', 'bourgogne', [(4.95, 47.17)], (0, 0)),
        (5, WHITE, '샤블리', '그랑 크뤼 레 클로', 'bourgogne', [(3.80, 47.81)], (0, 0)),
        (6, SPARK, '샹파뉴', '동 페리뇽, 크리스탈, 크뤼그, 살롱, 볼랭제', 'champagne', [(4.00, 49.12)], (0, 0)),
        (7, RED, '론 북부', '에르미타주 라 샤펠, 기갈 코트 로티, 샤브, 샤푸티에', 'regions', [(4.84, 45.07)], (0, 0)),
        (8, RED, '론 남부', '샤토 라야스, 샤토 드 보카스텔, 비유 텔레그라프, 타벨', 'regions', [(4.83, 44.06)], (0, 0)),
        (9, WHITE, '루아르', '쿨레 드 세랑(사브니에르), 도멘 위에(부브레)', 'regions', [(-0.65, 47.38), (0.80, 47.41)], (0, 0)),
        (10, WHITE, '알자스', '트림바크 클로 생트 윈', 'regions', [(7.31, 48.18)], (0, 0)),
        (11, RED, '보졸레', '조르주 뒤뵈프 보졸레 누보', 'regions', [(4.74, 46.19)], (0, 0)),
        (12, WHITE, '쥐라', '샤토 샬롱의 뱅 존', 'regions', [(5.63, 46.75)], (0, 0)),
        (13, RED, '프로방스 방돌', '도멘 탕피에', 'regions', [(5.75, 43.14)], (0, 0)),
        (14, RED, '랑그도크', '마스 드 도마스 가삭', 'regions', [(3.59, 43.68)], (0, 0)),
        (15, RED, '남서부 마디랑', '샤토 몽튀스, 샤토 부스카세', 'regions', [(-0.05, 43.55)], (0, 0)),
        (16, ROSE, '코르스', '도멘 콩트 아바투치', 'regions', [(8.90, 41.75)], (0, 0)),
    ]
    tint = [('champagne', SPARK), ('alsace', WHITE), ('loire', WHITE), ('chablis', WHITE), ('bourgogne', RED), ('beaujolais', RED), ('jura', WHITE),
            ('savoie', WHITE), ('bordeaux', RED), ('cognac', FORT), ('sudouest', RED), ('rhone_n', RED), ('rhone_s', RED), ('languedoc', RED),
            ('roussillon', RED), ('provence', ROSE), ('corse', ROSE)]
    svg = gmap('france', regions=[(i, c, .26) for i, c in tint],
               marks=[(n, c, at, *off) for n, c, _, _, _, ats, off in F for at in ats],
               labels=[(2.35, 48.86, '파리', dict(size=10.5, weight=500, fill=INK2, anchor='middle')),
                       (-4.6, 46.2, '대서양', dict(size=11, weight=500, fill='#7FA3B5', halo=False)),
                       (4.2, 42.55, '지중해', dict(size=11, weight=500, fill='#7FA3B5', halo=False))],
               extra='<circle cx="%.1f" cy="%.1f" r="2.2" fill="%s"/>' % (*pt('france', 2.35, 48.6), INK2),
               aria='프랑스의 이름난 와인이 나는 곳을 번호로 표시한 지도. 보르도에 셋, 부르고뉴에 둘, 론에 둘.')
    side = numlist([(n, c, f'<a href="#{sid}">{name}</a>', w) for n, c, name, w, sid, _, _ in F])
    leg = legend([('레드', RED), ('화이트', WHITE), ('스파클링', SPARK), ('스위트', SWEET), ('로제', ROSE)])
    return mapbox(svg, side, below=leg + '<p class="note">번호의 색은 그 와인의 종류. 옅은 바탕색은 01 지도의 산지. 자리는 대략의 표시. '
                  '9 루아르는 서로 떨어진 두 곳.</p>')


def bordeaux_map():
    w, h = 620, 400
    o = [f'<svg viewBox="0 0 {w} {h}" role="img" aria-label="보르도 개략도. 지롱드강 왼쪽이 좌안, 도르도뉴강 오른쪽이 우안.">',
         f'<rect width="{w}" height="{h}" fill="#FBFAF6"/>',
         f'<path d="M0,0 H70 C58,120 50,250 40,{h} H0 Z" fill="#EDF3F5"/>',
         T(14, 210, '대서양', 11, 500, '#7FA3B5', 'start', False, SANS, 'transform="rotate(-84 14 210)"')]
    # 산지 덩어리
    blob = lambda d, c, op=.8: f'<path d="{d}" fill="{c}" fill-opacity="{op}"/>'
    o.append(blob('M104,37 C150,72 210,122 257,162 C256,180 246,190 233,192 C180,150 125,104 80,67 C82,52 92,40 104,37 Z', RED))  # 메도크
    o.append(blob('M262,214 C292,236 318,262 340,292 C316,306 286,286 262,258 C246,240 244,224 262,214 Z', RED))     # 그라브
    o.append(blob('M346,300 C364,312 380,328 388,346 C370,356 348,342 336,322 C332,310 336,302 346,300 Z', SWEET))  # 소테른
    o.append(blob('M420,112 C460,96 516,104 540,132 C528,156 470,160 428,150 C408,140 408,122 420,112 Z', MERLOT))   # 생테밀리옹·포므롤
    o.append(blob('M226,62 C262,66 298,100 310,138 C290,150 262,128 236,100 C222,84 216,68 226,62 Z', MERLOT, .45))   # 블라이·부르
    o.append(blob('M330,196 C380,182 450,180 520,188 C500,232 440,270 396,300 C372,270 346,236 330,196 Z', WHITE, .55))  # 앙트르 되 메르
    # 강
    riv = f'stroke="#8DB4C6" fill="none" stroke-linecap="round" stroke-linejoin="round"'
    o.append(f'<path d="M92,10 C150,60 220,120 296,176" {riv} stroke-width="20"/>')
    o.append(f'<path d="M296,176 C318,214 356,268 420,340 C440,362 470,384 500,396" {riv} stroke-width="8"/>')
    o.append(f'<path d="M296,176 C360,166 440,170 520,172 C560,172 590,166 616,160" {riv} stroke-width="8"/>')
    o.append(T(150, 61, '지롱드강', 10.5, 700, '#fff', 'middle', False, SANS, 'transform="rotate(39 150 57)"'))
    o.append(T(452, 366, '가론강', 10.5, 500, '#4F7F96', 'start'))
    o.append(T(566, 156, '도르도뉴강', 10.5, 500, '#4F7F96', 'middle'))
    # 도시
    o.append(f'<circle cx="294" cy="214" r="4.5" fill="{INK}" stroke="#fff" stroke-width="1.5"/>' + T(282, 206, '보르도 시', 11, 700, INK, 'end'))
    # 이름
    o.append(T(118, 178, '메도크', 15, 700, RED, 'middle'))
    for n, x, y in (('생테스테프', 127.9, 70.1), ('포이약', 162.6, 98.3), ('생쥘리앵', 195.2, 124.9), ('마고', 229.9, 153.1)):
        o.append(f'<circle cx="{x}" cy="{y}" r="3.4" fill="#fff" stroke="{INK}" stroke-width="1.4"/>')
        o.append(T(x - 9, y + 13, n, 10.5, 700, INK, 'end'))
    o.append(T(250, 292, '그라브 · 페삭 레오냥', 12.5, 700, RED, 'end'))
    o.append(T(328, 372, '소테른 · 바르사크', 12.5, 700, '#9A5B05', 'end'))
    o.append(T(480, 96, '생테밀리옹 · 포므롤', 13.5, 700, '#8A2E46', 'middle'))
    o.append(T(300, 60, '블라이 · 부르', 11.5, 700, '#8A2E46', 'start'))
    o.append(T(430, 232, '앙트르 되 메르', 12.5, 700, '#7A5F10', 'middle'))
    # 좌안·우안
    o.append(f'<rect x="22" y="232" width="150" height="50" rx="10" fill="{tint(RED, .14)}" stroke="{RED}" stroke-width="1.6"/>')
    o.append(T(97, 252, '좌안', 14, 700, RED, 'middle', False) + T(97, 271, '자갈 · 카베르네 소비뇽', 11, 500, INK, 'middle', False))
    o.append(f'<rect x="452" y="18" width="156" height="50" rx="10" fill="{tint(MERLOT, .14)}" stroke="{MERLOT}" stroke-width="1.6"/>')
    o.append(T(530, 38, '우안', 14, 700, MERLOT, 'middle', False) + T(530, 57, '점토·석회 · 메를로', 11, 500, INK, 'middle', False))
    o.append('</svg>')
    return ''.join(o)


def cote_dor():
    """부르고뉴 그랑 크뤼 33개의 자리(북에서 남으로)."""
    rows = [('샤블리', '', [WHITE]), None,
            ('주브레 샹베르탱', '코트 드 뉘', [RED] * 9), ('모레 생드니', '', [RED] * 4), ('샹볼 뮈지니', '', [RED] * 2),
            ('부조', '', [RED]), ('플라제 에셰조', '', [RED] * 2), ('본 로마네', '', [RED] * 6), None,
            ('코르통 언덕', '코트 드 본', [RED, WHITE, WHITE]), ('몽라셰 일대', '', [WHITE] * 5)]
    w, rh, lw = 560, 27, 214
    h = sum(rh if r else 12 for r in rows) + 34
    o = [f'<svg viewBox="0 0 {w} {h}" role="img" aria-label="부르고뉴 그랑 크뤼 33개가 있는 마을. 코트 드 뉘에 24개 집중.">',
         T(4, 12, '북', 10.5, 700, INK3, 'start', False, MONO), T(4, h - 22, '남', 10.5, 700, INK3, 'start', False, MONO),
         f'<path d="M10,20 V{h - 38}" stroke="{INK3}" stroke-width="1.2"/><path d="M6,{h - 44} L10,{h - 36} L14,{h - 44}" fill="none" stroke="{INK3}" stroke-width="1.2"/>']
    y = 6
    for r in rows:
        if r is None:
            y += 12
            continue
        name, grp, dots = r
        if grp:
            o.append(T(28, y + rh / 2 + 4, grp, 10.5, 700, INK3, 'start', False, MONO))
        o.append(T(lw - 12, y + rh / 2 + 4.5, name, 12.5, 700, INK, 'end', False))
        for i, c in enumerate(dots):
            o.append(f'<circle cx="{lw + 10 + i * 24}" cy="{y + rh / 2}" r="8.5" fill="{c}"/>')
        o.append(T(lw + 10 + len(dots) * 24 + 2, y + rh / 2 + 4.5, str(len(dots)), 12, 700, INK2, 'start', False, MONO))
        y += rh
    yl = h - 8
    o.append(f'<circle cx="{lw + 10}" cy="{yl - 4}" r="6" fill="{RED}"/>' + T(lw + 22, yl, '레드(피노 누아)', 11, 500, INK2, 'start', False))
    o.append(f'<circle cx="{lw + 130}" cy="{yl - 4}" r="6" fill="{WHITE}"/>' + T(lw + 142, yl, '화이트(샤르도네)', 11, 500, INK2, 'start', False))
    o.append('</svg>')
    return ''.join(o)


def build():
    b = []
    # 01 지도
    b.append(sec('01', 'map', '산지 지도',
                 '프랑스 라벨은 품종보다 산지 이름을 크게 표기. 산지마다 심을 수 있는 품종과 만드는 방식이 법으로 정해져 있어, '
                 '이름만으로 스타일을 알 수 있기 때문. 먼저 어디에 무엇이 있는지부터 확인.'))
    b.append(region_map())
    bassin = [('랑그도크·루시용', 20.7), ('론·프로방스', 11.3), ('보르도', 11.2), ('루아르', 5.5), ('부르고뉴·보졸레·사부아·쥐라', 5.2),
              ('남서부', 4.3), ('샹파뉴', 3.2), ('알자스', 1.6), ('코르스', 0.6)]
    b.append('<div class="g2">'
             + chart('산지 권역별 포도밭', hbar([(n, v, C) for n, v in bassin], d=1, lw='13em'), '2024 · 만 ha',
                     '프랑스 농수산물청(FranceAgriMer)의 권역 구분. 코냑을 만드는 샤랑트 지방은 이 목록에서 제외.')
             + chart('포도밭은 무엇을 위해 쓰이나', share([('AOP', 55, C), ('IGP', 27, '#7E93CF'), ('코냑·아르마냑 증류용', 13, FORT), ('산지 표시 없는 와인', 5, '#B9BEC4')]),
                     '2024 · 면적 %',
                     '전체 76만 7천 ha 가운데 절반 이상이 가장 엄격한 AOP 밭. 8분의 1은 와인이 아니라 브랜디용. '
                     '가장 넓게 심은 품종도 코냑용 청포도 위니 블랑(약 10만 ha)이고, 그다음이 메를로(약 9만 ha). '
                     '보르도 좌안의 주력 카베르네 소비뇽은 약 3만 7천 ha로 여섯 번째.')
             + '</div></section>')

    # 02 등급
    b.append(sec('02', 'aoc', '같은 AOC, 서로 다른 등급',
                 'AOC(유럽연합 표기로 AOP)는 산지 이름을 쓸 자격. 그 안에서 무엇에 등급을 매기는지는 산지마다 다름. '
                 '보르도는 <b>샤토</b>(생산자), 부르고뉴와 알자스는 <b>밭</b>, 샹파뉴는 <b>마을</b>에 등급 부여.'))
    b.append(table(['산지', '등급을 매기는 대상', '최상위 등급', '개수', '바뀌는가'], [
        ['<a href="#bordeaux">보르도 메도크</a>', '샤토(생산자)', 'Premier Grand Cru Classé', ('61개 샤토 중 5개', 'n'), '1855년 이후 한 번(1973년)'],
        ['보르도 생테밀리옹', '샤토(생산자)', 'Premier Grand Cru Classé A', ('85개 샤토 중 2개', 'n'), '약 10년마다 다시 심사(최근 2022년)'],
        ['<a href="#bourgogne">부르고뉴</a>', '밭(클리마)', 'Grand Cru', ('33개', 'n'), '밭에 붙으므로 주인이 바뀌어도 그대로'],
        ['<a href="#champagne">샹파뉴</a>', '마을(크뤼)', 'Grand Cru', ('319개 마을 중 17개', 'n'), '마을 단위'],
        ['알자스', '밭', 'Alsace Grand Cru', ('51개', 'n'), '밭 단위'],
    ]))
    b.append(box('산지마다 다른 그랑 크뤼의 뜻',
                 '부르고뉴의 Grand Cru는 최상위 밭이지만, 생테밀리옹의 Saint-Émilion Grand Cru는 등급이 아니라 산지 이름(AOC). '
                 '생테밀리옹에서 등급을 받은 와인은 Grand Cru <b>Classé</b>로 표기.'))
    b.append('</section>')

    # 03 보르도
    b.append(sec('03', 'bordeaux', '보르도: 강이 가르는 두 스타일',
                 '지롱드강과 가론강의 왼쪽(좌안)은 자갈밭이라 늦게 익는 카베르네 소비뇽에 적합. 도르도뉴강의 오른쪽(우안)은 점토와 석회암이라 메를로가 중심. '
                 '보르도 와인은 대부분 여러 품종의 블렌딩.'))
    b.append('<div class="g2">'
             + chart('보르도 개략도', bordeaux_map(), '방위와 위치를 단순하게 그린 그림',
                     '좌안의 네 마을(생테스테프·포이약·생쥘리앵·마고)에 1855년 등급 샤토가 집중. 소테른은 귀부 포도로 만드는 스위트 와인 산지.')
             + '<div>'
             + chart('무엇을 심었나', '<div class="sh-row" style="--lw:5em"><b>적포도</b><div>'
                     + share([('메를로', 66, MERLOT), ('카베르네 소비뇽', 22.5, RED), ('카베르네 프랑', 9.5, '#C58796'), ('그 밖', 2, '#B9BEC4')], d=1)
                     + '</div></div><div class="sh-row" style="--lw:5em"><b>청포도</b><div>'
                     + share([('소비뇽 블랑', 45, WHITE), ('세미용', 42, '#D8BC62'), ('뮈스카델', 5, '#E9D9A2'), ('그 밖', 8, '#B9BEC4')])
                     + '</div></div>', '품종별 면적 %',
                     '지롱드주 포도밭 9만 1,500 ha. 생산량의 83%가 레드, AOC는 65개. 좌안이 유명해도 보르도 전체에서는 메를로가 3분의 2.')
             + chart('1855년 등급', dotrows([('1등급', 5, RED, 'Premiers Crus'), ('2등급', 14, '#93344D'), ('3등급', 14, '#A9566B'), ('4등급', 10, '#BE7C8C'),
                                         ('5등급', 18, '#D2A3AE'), ('소테른 특1등급', 1, SWEET, 'Premier Cru Supérieur'), ('소테른 1등급', 11, '#D99A3D'),
                                         ('소테른 2등급', 15, '#E8BD7C')]), '메도크 레드 61개 · 소테른 27개',
                     '파리 만국박람회에 맞춰 당시 거래 가격 순으로 지정. 그 뒤 바뀐 것은 1973년 샤토 무통 로칠드가 2등급에서 1등급으로 오른 일뿐.')
             + '</div></div>')
    bdx = ('<div class="g2">'
           + f'<div style="--fc:{RED};--fs:{SOFT[RED]}">' + winelist([
               ('샤토 라피트 로칠드', 'Château Lafite Rothschild', '포이약'),
               ('샤토 라투르', 'Château Latour', '포이약'),
               ('샤토 마고', 'Château Margaux', '마고. 마을과 샤토의 이름이 같음'),
               ('샤토 오브리옹', 'Château Haut-Brion', '페삭. 다섯 가운데 홀로 메도크 밖 그라브의 샤토. 그라브 등급에도 포함'),
               ('샤토 무통 로칠드', 'Château Mouton Rothschild', '포이약. 1973년 2등급에서 1등급으로 승격'),
           ], '좌안 · 1855년 1등급 다섯 샤토') + '</div>'
           + f'<div><div style="--fc:{MERLOT};--fs:{SOFT[RED]}">' + winelist([
               ('페트뤼스', 'Pétrus', '포므롤. 무엑스 가문 소유, 메를로 중심. 포므롤은 공식 등급이 없는 산지'),
               ('르 팽', 'Le Pin', '포므롤. 자크 티앵퐁의 2.7 ha 밭, 첫 빈티지 1979년'),
               ('샤토 피자크 · 샤토 파비', 'Château Figeac · Château Pavie', '생테밀리옹. 2022년 등급의 최상위 프르미에 그랑 크뤼 클라세 A'),
               ('샤토 슈발 블랑 · 샤토 오존 · 샤토 앙젤뤼스', 'Cheval Blanc · Ausone · Angélus', '생테밀리옹. 2022년 등급에는 불참'),
           ], '우안 · 포므롤과 생테밀리옹') + '</div>'
           + f'<div style="--fc:{SWEET};--fs:{SOFT[SWEET]}">' + winelist([
               ("샤토 디켐", "Château d'Yquem", '1855년 소테른 등급에서 하나뿐인 특1등급(Premier Cru Supérieur)'),
           ], '소테른 · 스위트 와인') + '</div></div></div>')
    b.append(chart('보르도의 이름난 와인', bdx, '좌안 · 우안 · 소테른',
                   '좌안은 1855년 등급, 생테밀리옹은 약 10년마다 다시 매기는 자체 등급, 포므롤은 등급 없음. 같은 보르도라도 이름값이 정해지는 방식이 서로 다름. '
                   '페트뤼스와 르 팽은 전문지 Decanter 기사로 확인.'))
    b.append(box('샤토는 성이 아님', '보르도에서 샤토(Château)는 포도밭과 양조장을 가진 생산자를 가리키는 말. 등급은 밭이 아니라 샤토에 붙기 때문에, 샤토가 밭을 사고팔아도 등급은 그대로.'))
    b.append('</section>')

    # 04 부르고뉴
    b.append(sec('04', 'bourgogne', '부르고뉴: 밭에 매긴 등급',
                 '레드는 피노 누아, 화이트는 샤르도네 한 품종으로 양조. 그래서 차이를 만드는 것은 품종이 아니라 밭. '
                 '부르고뉴는 밭을 1,247개의 클리마(climat)로 잘게 나누고 네 단계로 등급 부여.'))
    pyr = pyramid([('그랑 크뤼 · 33개 AOC', '생산량의 1%. 밭 이름만 표기.', RED),
                   ('프르미에 크뤼', '마을 안에서 따로 지정한 밭.', '#A14A60'),
                   ('마을 · 44개 AOC', '프르미에 크뤼와 합쳐 46%.', '#C58796'),
                   ('광역 · 7개 AOC', 'Bourgogne로 시작. 53%.', '#E3C3CB')], w=500, tier=54, aria='부르고뉴 등급 4단계')
    b.append('<div class="g2">'
             + chart('부르고뉴의 네 단계', pyr, 'AOC 84개 · %는 생산량 비중', '위로 갈수록 밭이 좁아짐. 프르미에 크뤼는 마을 이름 뒤에 밭 이름을 붙여 표기. 같은 밭도 생산자에 따라 맛이 달라, 부르고뉴는 밭 이름과 생산자 이름을 함께 확인.')
             + chart('그랑 크뤼 33개는 어디에 있나', cote_dor(), '마을별 개수',
                     '33개 가운데 24개가 코트 드 뉘의 여섯 마을에 있고 거의 모두 레드. 화이트 그랑 크뤼는 샤블리와 코트 드 본에 위치.')
             + '</div>')
    b.append('<div class="g2">'
             + chart('품종', share([('샤르도네', 57, WHITE), ('피노 누아', 34, RED), ('알리고테', 6, '#D8BC62'), ('그 밖', 3, '#B9BEC4')]), '면적 %')
             + chart('만드는 와인', share([('화이트', 61, WHITE), ('레드·로제', 27, RED), ('크레망(스파클링)', 12, SPARK)]), '생산량 %',
                     '피노 누아로 유명하지만 부르고뉴 와인의 61%는 화이트. 포도밭은 3만 2,300 ha로 보르도의 3분의 1.')
             + '</div>')
    b.append(flow([('북 → 남', C, ['샤블리', ('코트 드 뉘', 1), ('코트 드 본', 1), '코트 샬로네즈', '마코네', '보졸레(가메)'])]))
    b.append('<p class="note">강조한 두 구역을 합쳐 코트 도르(황금 언덕)라 부름. 보졸레는 행정상 부르고뉴와 묶이지만 품종이 가메로 달라 따로 분류.</p>')
    brg = ('<div class="g2">'
           + f'<div style="--fc:{RED};--fs:{SOFT[RED]}">' + winelist([
               ('로마네 콩티', 'Romanée-Conti', '본 로마네의 그랑 크뤼. 1.81 ha 전체를 도멘 드 라 로마네 콩티(DRC)가 단독 소유. 한 해 약 4,000~8,000병'),
               ('라 타슈', 'La Tâche', '같은 도멘이 단독 소유한 6.06 ha 그랑 크뤼'),
               ('클로 드 부조', 'Clos de Vougeot', '담장을 두른 약 50 ha 그랑 크뤼. 시토 수도원이 일군 밭을 지금은 80여 소유주가 나눠 가짐'),
           ], '코트 드 뉘의 그랑 크뤼') + '</div>'
           + f'<div style="--fc:{WHITE};--fs:{SOFT[WHITE]}">' + winelist([
               ('샤블리 그랑 크뤼 레 클로', 'Chablis Grand Cru Les Clos', '샤블리 그랑 크뤼의 일곱 클리마 가운데 가장 넓은 26 ha. 샤르도네'),
               ('오스피스 드 본 경매', 'Hospices de Beaune', '60 ha 도멘의 와인을 해마다 11월 셋째 일요일 본에서 경매. 2026년이 166회, 진행은 소더비'),
           ], '샤블리와 본') + '</div></div>')
    b.append(chart('부르고뉴의 이름난 밭과 와인', brg, '이름은 생산자가 아니라 밭',
                   '로마네 콩티는 밭 이름이자 그 밭을 가진 도멘의 이름. 한 생산자가 밭 전체를 가진 경우를 모노폴(monopole)이라 부름. '
                   '클로 드 부조처럼 소유주가 많은 밭은 생산자에 따라 와인이 달라 생산자 이름을 함께 확인.'))
    b.append('</section>')

    # 05 샹파뉴
    b.append(sec('05', 'champagne', '샹파뉴: 섞어서 만드는 스파클링',
                 '샴페인은 샹파뉴 지방에서 병 속 2차 발효로 만든 스파클링 와인에만 쓰는 이름. 여러 마을, 세 품종, 여러 해의 와인을 섞어 '
                 '해마다 같은 맛을 내는 것이 기본.'))
    grid = dotgrid([(17, RED), (42, '#C58796'), (260, '#E8E4DA')], aria='샹파뉴 319개 마을 중 그랑 크뤼 17개, 프르미에 크뤼 42개')
    b.append('<div class="g3">'
             + chart('세 가지 품종', share([('피노 누아', 38.3, RED), ('뫼니에', 30.6, '#A9566B'), ('샤르도네', 30.8, WHITE)], d=1), '면적 %',
                     '셋 중 둘이 적포도. 껍질을 빼고 즙만 짜서 화이트로 양조. 포도밭은 3만 4,200 ha.')
             + chart('319개 마을의 등급', grid + legend([('그랑 크뤼 17', RED), ('프르미에 크뤼 42', '#C58796'), ('그 밖 260', '#D9D4C7')]), '네모 하나가 마을 하나')
             + chart('병 속 최소 숙성', stackrows([('논빈티지', [(15, SPARK)], ''), ('빈티지', [(36, '#6F6B1F')], '')], 36, lw='5em'), '개월',
                     '논빈티지(NV)는 여러 해를 섞은 것으로 연도 미표기. 빈티지는 한 해 포도만 사용.')
             + '</div>')
    b.append(table(['라벨의 말', '뜻'], [
        ['Blanc de Blancs', '청포도만 사용. 사실상 샤르도네 100%.'],
        ['Blanc de Noirs', '적포도(피노 누아, 뫼니에)만 사용. 색은 화이트.'],
        ['Rosé', '레드 와인을 조금 섞거나 껍질을 잠깐 담가 색을 냄.'],
        ['Millésimé', '빈티지. 라벨에 수확 연도 표기.'],
        ['NM · RM · CM', '병 아래 작은 글씨의 생산자 코드. NM은 포도를 사서 만드는 회사, RM은 자기 포도로 만드는 재배자, CM은 협동조합.'],
    ], minw=560))
    b.append('<p class="note">병 속에서 한 번 더 발효하는 순서는 와인의 세계 <a href="index.html#making-sparkling">만드는 법</a>에 그림으로 설명. Brut, Extra Dry 같은 당도 표시도 <a href="index.html#types">와인의 세계</a>에 정리. 샹파뉴 밖에서 같은 방식으로 만든 프랑스 스파클링은 크레망(Crémant)이라 부름.</p>')
    chp = ('<div class="g2">'
           + f'<div style="--fc:{SPARK};--fs:{SOFT[SPARK]}">' + winelist([
               ('모엣 & 샹동', 'Moët & Chandon', '1743년 설립, 에페르네. 대표 샴페인 모엣 앵페리알(Moët Impérial)'),
               ('뵈브 클리코', 'Veuve Clicquot', '1772년 설립, 랭스. 브뤼 옐로 레이블(Brut Yellow Label)과 라 그랑드 담(La Grande Dame)'),
               ('볼랭제', 'Bollinger', '1829년 설립, 아이. 스페셜 퀴베, 라 그랑드 아네, R.D.'),
               ('크뤼그', 'Krug', '1843년 설립, 랭스. 그랑드 퀴베(Grande Cuvée)를 해마다 새 에디시옹으로 출시'),
           ], '하우스와 대표 샴페인') + '</div>'
           + f'<div style="--fc:#6F6B1F;--fs:{SOFT[SPARK]}">' + winelist([
               ('동 페리뇽', 'Dom Pérignon', '빈티지로만 생산. 첫 빈티지 1921년산을 1936년 모엣 & 샹동이 출시'),
               ('루이 로드레 크리스탈', 'Louis Roederer Cristal', '1876년 러시아 황제 알렉산드르 2세의 주문으로 탄생'),
               ('살롱', 'Salon', '르 메닐 쉬르 오제 한 마을, 샤르도네 한 품종, 한 해의 포도만 사용. 첫 빈티지 1905년'),
               ('테탱제 콩트 드 샹파뉴 블랑 드 블랑', 'Taittinger Comtes de Champagne', '코트 데 블랑 그랑 크뤼 다섯 마을의 샤르도네 100%. 뛰어난 해에만 생산'),
               ('폴 로제 퀴베 서 윈스턴 처칠', 'Pol Roger Cuvée Sir Winston Churchill', '처칠 10주기인 1975년에 헌정. 그랑 크뤼의 피노 누아 중심'),
           ], '최고급 퀴베(프레스티지 퀴베)') + '</div></div>')
    b.append(chart('이름난 샴페인', chp, '회사 이름과 퀴베 이름',
                   '샹파뉴에서 이름난 것은 밭보다 회사(하우스). 하우스마다 해마다 같은 맛을 내는 논빈티지 샴페인과, 가장 좋은 포도로 만드는 최고급 퀴베를 따로 둠.'))
    b.append('</section>')

    # 06 그 밖의 산지
    b.append(sec('06', 'regions', '그 밖의 산지', '세 산지 말고도 프랑스에는 뚜렷한 개성을 가진 산지가 많음. 대표 품종과 이름을 짝지어 두면 라벨이 읽힘.'))
    rhone = ('<div class="g2">'
             + winelist([
                 ('에르미타주 라 샤펠', 'Hermitage La Chapelle', '폴 자불레 에네(1834년 설립, 탱 레르미타주)의 대표 레드. 1961년산이 특히 이름남'),
                 ('기갈 코트 로티 라 물린 · 라 튀르크 · 라 랑돈', 'E. Guigal La Mouline · La Turque · La Landonne',
                  '앙퓌의 생산자 기갈이 밭 이름을 붙여 내는 세 와인. 라 물린은 시라 89%에 비오니에 11%'),
                 ('장 루이 샤브 에르미타주', 'Domaine Jean-Louis Chave Hermitage', '1481년부터 이어진 가문. 에르미타주 언덕에 14 ha'),
                 ('샤푸티에 에르미타주 레르미트', "M. Chapoutier Ermitage L'Ermite", '1808년에 시작한 생산자. 에르미타주 레드는 시라로 양조'),
             ], '론 북부의 대표 와인')
             + winelist([
                 ('샤토 라야스', 'Château Rayas', '샤토뇌프 뒤 파프. 숲속 모래땅 약 10 ha, 레드는 그르나슈로 양조'),
                 ('샤토 드 보카스텔', 'Château de Beaucastel', '샤토뇌프 뒤 파프. 13개 품종을 모두 사용. 최고급은 오마주 아 자크 페랭'),
                 ('도멘 뒤 비유 텔레그라프', 'Domaine du Vieux Télégraphe', '샤토뇌프 뒤 파프의 라 크로 고원. 브뤼니에 가문이 1891년부터 운영'),
                 ('타벨', 'Tavel', '로제만 만드는 AOC(1936년 지정). 그르나슈 중심'),
             ], '론 남부의 대표 와인') + '</div>')
    b.append(cards([
        dict(no='RHÔNE', name='론', color=RED, soft=SOFT[RED], line='북부는 시라, 남부는 그르나슈',
             spec=[('북부', '코트 로티, 에르미타주'), ('남부', '샤토뇌프 뒤 파프'), ('AOC 포도밭', '6만 ha')],
             desc='북부는 가파른 비탈에서 시라 한 품종으로 양조. 화이트는 비오니에(콩드리외). 남부는 그르나슈에 시라, 무르베드르를 블렌딩. '
                  '샤토뇌프 뒤 파프는 13개 품종 허용. 론에서 이름난 와인은 산지 이름에 생산자와 밭 이름을 더한 것.',
             body=rhone),
    ], cols=1))
    b.append(cards([
        dict(no='LOIRE', name='루아르', color=WHITE, soft=SOFT[WHITE], line='강을 따라 바뀌는 네 품종',
             spec=[('하류', '뮈스카데'), ('상류', '상세르, 푸이 퓌메')],
             desc='대서양 쪽 낭트는 믈롱 드 부르고뉴(뮈스카데), 앙주와 부브레는 슈냉 블랑, 시농과 부르괴유는 카베르네 프랑 레드, '
                  '가장 안쪽 상세르는 소비뇽 블랑.',
             wines=[('쿨레 드 세랑', 'Coulée de Serrant', '사브니에르의 7 ha 밭. 슈냉 블랑, 1130년 시토회 수도사들이 식재'),
                    ('도멘 위에', 'Domaine Huet', '부브레. 1928년 설립, 슈냉 블랑만 재배. 밭은 르 오 리외 · 르 몽 · 클로 뒤 부르')]),
        dict(no='ALSACE', name='알자스', color=WHITE, soft=SOFT[WHITE], line='프랑스에서 드물게 품종 표기',
             spec=[('그랑 크뤼', '51개 밭'), ('크레망', '생산의 약 4분의 1')],
             desc='독일과 맞닿은 산지로 병도 가늘고 긴 플루트형 사용. 리슬링, 게뷔르츠트라미너, 피노 그리, 뮈스카 네 품종을 고급으로 분류.',
             wines=[('트림바크 클로 생트 윈', 'Trimbach Clos Sainte Hune', '위나비르의 그랑 크뤼 로사케르 안 1.67 ha 밭. 리슬링 100%')]),
        dict(no='BEAUJOLAIS', name='보졸레', color=RED, soft=SOFT[RED], line='가메 한 품종',
             spec=[('가메', '약 95%'), ('크뤼', '10개 마을')],
             desc='가볍고 과일 향이 많은 레드. 햇와인 보졸레 누보는 매년 11월 셋째 목요일 출시. 모르공, 물랭 아 방 같은 10개 크뤼는 마을 이름만 표기.',
             wines=[('조르주 뒤뵈프 보졸레 누보', 'Georges Dubœuf Beaujolais Nouveau', '햇와인 출시를 해마다의 행사로 키운 생산자. 근거지는 로마네슈 토랭')]),
        dict(no='PROVENCE', name='프로방스', color=ROSE, soft=SOFT[ROSE], line='로제의 본고장',
             spec=[('로제', '89%'), ('포도밭', '2만 7,900 ha')],
             desc='옅은 연어색의 드라이 로제. 그르나슈, 생소, 시라 사용. 레드로는 무르베드르 중심의 방돌이 유명.',
             wines=[('도멘 탕피에', 'Domaine Tempier', '방돌. 1834년부터 탕피에 가문 소유. 무르베드르의 선구자로 꼽히는 뤼시앵 페로가 1941~1982년 운영')]),
        dict(no='LANGUEDOC · ROUSSILLON', name='랑그도크·루시용', color=RED, soft=SOFT[RED], line='프랑스 포도밭의 27%',
             spec=[('포도밭', '20만 7천 ha'), ('IGP 페이 도크', '12만 ha')],
             desc='가장 넓은 산지. 품종 이름을 적는 IGP 페이 도크 와인이 많아 가격 부담이 적음. 루시용은 바뉠스, 모리 같은 주정강화 스위트 와인으로도 유명.',
             wines=[('마스 드 도마스 가삭', 'Mas de Daumas Gassac', '에로주 아니안. 카베르네 소비뇽 중심 레드, 첫 빈티지 1978년. 1982년 고 에 미요가 「랑그도크의 샤토 라피트」로 소개')]),
        dict(no='SUD-OUEST', name='남서부', color=RED, soft=SOFT[RED], line='말벡과 타나의 고향',
             spec=[('카오르', '말벡'), ('마디랑', '타나')],
             desc='보르도 상류의 여러 작은 산지를 묶은 이름. 아르헨티나를 대표하는 말벡이 건너간 곳. 쥐랑송은 프티 망상으로 만드는 화이트.',
             wines=[('샤토 몽튀스 · 샤토 부스카세', 'Château Montus · Château Bouscassé', '알랭 브뤼몽의 두 샤토. 부스카세는 마디랑, 타나 중심. 몽튀스는 1980년 인수')],
             chips=[('아르헨티나의 말벡', 'argentina.html')]),
        dict(no='JURA · SAVOIE', name='쥐라·사부아', color=WHITE, soft=SOFT[WHITE], line='알프스 기슭의 작은 산지',
             spec=[('쥐라', '2,100 ha'), ('뱅 존', '6년 3개월')],
             desc='쥐라의 뱅 존(노란 와인)은 사바냉을 통에서 6년 3개월 숙성하고 620 mL 전용 병에 병입. 사부아는 자케르로 가벼운 화이트 생산.',
             wines=[('샤토 샬롱', 'Château-Chalon', '샤토가 아니라 AOC 이름. 사바냉 한 품종으로 뱅 존만 생산')]),
        dict(no='CORSE', name='코르스', color=ROSE, soft=SOFT[ROSE], line='이탈리아 품종의 섬',
             spec=[('포도밭', '6,100 ha'), ('품종', '니엘루초')],
             desc='코르시카섬. 니엘루초는 이탈리아의 산지오베제와 같은 품종. 시아카렐루(레드·로제), 베르멘티누(화이트)도 사용.',
             wines=[('도멘 콩트 아바투치', 'Domaine Comte Abbatucci', '아작시오의 타라보 계곡. 2000년부터 바이오다이내믹 농법, 토착 품종 보존. 퀴베 포스틴(Faustine)')],
             chips=[('산지오베제', 'italy.html')]),
    ], cols=4))
    b.append('</section>')

    # 07 이름난 와인
    b.append(sec('07', 'famous', '이름난 와인 한눈에',
                 '앞에서 산지마다 짚은 와인을 지도 한 장에 정리. 산지 이름을 누르면 그 산지 설명으로 이동.'))
    b.append(famous_map())
    b.append(table(['산지', '이름이 가리키는 것', '예'], [
        ['보르도', '샤토, 곧 생산자. 등급도 샤토에 부여.', '샤토 마고, 샤토 디켐'],
        ['부르고뉴', '밭(클리마). 한 밭을 여러 생산자가 나눠 갖기도 해서 생산자 이름을 함께 확인.', '로마네 콩티, 클로 드 부조'],
        ['샹파뉴', '회사(하우스)와 그 회사의 최고급 퀴베.', '크뤼그, 동 페리뇽, 루이 로드레의 크리스탈'],
        ['론', '산지 이름에 생산자와 밭 이름을 더한 것.', '기갈의 코트 로티 라 물린, 샤푸티에의 에르미타주 레르미트'],
    ], minw=560))
    b.append('<p class="note">같은 「이름난 와인」이라도 산지마다 이름이 가리키는 대상이 다름. 라벨에서 가장 크게 적힌 말이 생산자인지, 밭인지, 산지인지를 먼저 확인.</p>')
    b.append('</section>')

    # 07 품종
    b.append(sec('08', 'grapes', '산지와 품종 짝짓기',
                 '프랑스 라벨에 품종이 없어도 되는 까닭. 산지 이름을 알면 품종이 따라옴. 큰 점은 그 산지의 주력 품종, 작은 점은 함께 쓰는 품종.'))
    cols = [('카베르네 소비뇽', RED), ('메를로', RED), ('카베르네 프랑', RED), ('피노 누아', RED), ('가메', RED), ('시라', RED), ('그르나슈', RED), ('말벡', RED),
            ('샤르도네', '#8F6F12'), ('소비뇽 블랑', '#8F6F12'), ('슈냉 블랑', '#8F6F12'), ('리슬링', '#8F6F12'), ('세미용', '#8F6F12'), ('비오니에', '#8F6F12')]
    rows = [('보르도 좌안', {'카베르네 소비뇽': 2, '메를로': 1, '카베르네 프랑': 1}),
            ('보르도 우안', {'메를로': 2, '카베르네 프랑': 1, '카베르네 소비뇽': 1}),
            ('보르도 화이트·소테른', {'소비뇽 블랑': 2, '세미용': 2}),
            ('부르고뉴', {'피노 누아': 2, '샤르도네': 2}),
            ('보졸레', {'가메': 2}),
            ('샹파뉴', {'피노 누아': 2, '샤르도네': 2}),
            ('알자스', {'리슬링': 2, '피노 누아': 1}),
            ('루아르', {'슈냉 블랑': 2, '소비뇽 블랑': 2, '카베르네 프랑': 2, '가메': 1}),
            ('론 북부', {'시라': 2, '비오니에': 1}),
            ('론 남부', {'그르나슈': 2, '시라': 1}),
            ('랑그도크·루시용', {'그르나슈': 2, '시라': 2, '메를로': 1, '카베르네 소비뇽': 1, '샤르도네': 1}),
            ('프로방스', {'그르나슈': 2, '시라': 1}),
            ('남서부', {'말벡': 2, '메를로': 1, '카베르네 프랑': 1})]
    b.append(chart('어느 산지가 어느 품종을 쓰나', matrix(cols, rows, lw=160, w=980, aria='프랑스 산지와 주요 품종의 짝'), '빨강은 적포도, 금색은 청포도',
                   '샹파뉴의 뫼니에, 알자스의 게뷔르츠트라미너, 랑그도크의 카리냥·생소처럼 한 산지에서만 두드러지는 품종은 표에서 제외.'))
    b.append(box('프랑스의 대표 품종, 카베르네 소비뇽',
                 '보르도 좌안의 주력 품종이자, 세계에서 가장 넓게 심은 양조용 품종(34.1만 ha). 미국 나파 밸리와 칠레 마이포의 주력 품종도 이것. '
                 '다만 프랑스 안의 재배 면적은 약 3만 7천 ha로 메를로(약 9만 3천 ha)의 절반에 못 미쳐, 면적 통계에서는 메를로가 앞.'))
    b.append('</section>')

    return page(
        key='france', title='프랑스 와인 — 와인의 세계',
        search='프랑스 와인 산지 지도와 AOC 등급, 보르도 좌안과 우안, 1855년 등급, 부르고뉴 그랑 크뤼, 샹파뉴 품종과 숙성, 산지별 품종과 이름난 와인을 그림으로 정리.',
        kicker=kicker('france'), h1='산지 이름이 곧 스타일<br><em>프랑스</em>',
        sub='보르도, 부르고뉴, 샹파뉴. 세계 와인의 기준이 된 이름들이 모두 프랑스의 지명. '
            '프랑스 와인 읽기는 곧 <b>지도 읽기</b>.',
        facts=[('3,610', '만 hl', '2025년 생산량. 이탈리아 다음으로 <b>세계 2위</b>.'), ('386', '개', '와인 AOP(AOC) 수. IGP는 77개.'),
               ('74.0', '만 ha', '포도밭 면적. 스페인 다음으로 넓음.'), ('112', '억 유로', '2025년 수출액. <b>세계 1위</b>.')],
        toc=[('map', '산지 지도', C), ('aoc', '등급 제도', INK3), ('bordeaux', '보르도', RED), ('bourgogne', '부르고뉴', '#A14A60'),
             ('champagne', '샹파뉴', SPARK), ('regions', '그 밖의 산지', ROSE), ('famous', '이름난 와인', SWEET), ('grapes', '산지와 품종', WHITE)],
        body=''.join(b),
        sources=[
            ('OIV, State of the World Wine Sector in 2025: 생산·면적·수출', 'https://www.oiv.int/sites/default/files/2026-05/OIV-State_of_the_World_Wine_Sector_in_2025.pdf'),
            ('FranceAgriMer, Chiffres-clés de la filière viti-vinicole 2025: 권역별 면적, AOP·IGP 비중, 품종 면적',
             'https://www.franceagrimer.fr/sites/default/files/2025-12/20251121_CC%20VITI%20VINICOLE%20%202025.pdf'),
            ('INAO: AOP·IGP 개수(2023)', 'https://www.inao.gouv.fr/'),
            ('CIVB(보르도 와인 협회): 면적, 품종 비율, AOC 수, 1855년·생테밀리옹 등급', 'https://www.bordeaux.com/'),
            ('BIVB(부르고뉴 와인 협회): AOC 84개, 등급별 생산 비중, 품종, 클리마', 'https://www.bourgogne-wines.com/'),
            ('Comité Champagne: 품종 비율, 319개 크뤼, 최소 숙성 기간', 'https://www.champagne.fr/'),
            ('Inter Beaujolais · Inter Rhône · CIVP(프로방스) · CIVA(알자스) · CIVJ(쥐라): 산지별 면적과 규정', 'https://www.vins-rhone.com/'),
            ('CIVB: 1855년 등급의 샤토', 'https://www.bordeaux.com/en/classifications/classifications-1855/'),
            ('CIVB: 그라브 등급', 'https://www.bordeaux.com/en/classifications/graves/'),
            ('CIVB: 포므롤', 'https://www.bordeaux.com/en/designations/saint-emilion-pomerol-fronsac/pomerol/'),
            ('Wikipedia: First Growth', 'https://en.wikipedia.org/wiki/First_Growth'),
            ('샤토 무통 로칠드: 1973년', 'https://www.chateau-mouton-rothschild.com/the-history/key-dates/key-date-1973'),
            ("Sotheby's: 보르도 1등급 안내", 'https://www.sothebys.com/en/articles/what-is-a-first-growth-a-guide-to-bordeauxs-best-wines'),
            ('소테른·바르사크: 1855년 등급', 'https://www.sauternes-barsac.com/en/the-history/'),
            ('샤토 디켐', 'https://yquem.fr/fr-en/history'),
            ('INAO (2022.9), 생테밀리옹 등급', 'https://inao.gouv.fr/sites/default/files/2024-10/CP_Classement%20St%20Emilion_08%2009%202022.pdf'),
            ('Decanter: 2022년 생테밀리옹 등급', 'https://www.decanter.com/wine-news/st-emilion-2022-classification-promotes-chateau-figeac-to-premier-grand-cru-classe-a-487144/'),
            ('Decanter: 페트뤼스', 'https://www.decanter.com/features/petrus-wine-behind-the-legend-248076/'),
            ('Decanter: 르 팽', 'https://www.decanter.com/learn/wine-legend-le-pin-1982-375061/'),
            ('도멘 드 라 로마네 콩티: 로마네 콩티', 'https://www.romanee-conti.fr/en/9-grand-crus/7/romanee-conti'),
            ('도멘 드 라 로마네 콩티: 라 타슈', 'https://www.romanee-conti.fr/en/9-grand-crus/5/la-tache'),
            ('Decanter: 도멘 드 라 로마네 콩티', 'https://decanter.com/features/domaine-de-la-romane-conti-decanter-profile-246783'),
            ('샤토 뒤 클로 드 부조: 보도 자료', 'https://www.closdevougeot.fr/f/fichier_attache/fr/1/f/dossier-de-presse-pdf.pdf'),
            ('샤블리 와인 협회: 레 클로', 'https://www.chablis-wines.com/explore/the-terroir/the-climats-of-chablis-micro-terroirs/les-clos,3251,15606.html'),
            ('오스피스 드 본 도멘', 'https://domaine.hospices-de-beaune.com/'),
            ('본 관광청: 와인 경매', 'https://www.beaune-tourisme.fr/explorer/decouvrir-les-hospices-de-beaune/la-vente-des-vins/'),
            ('LVMH: 모엣 & 샹동', 'https://www.lvmh.com/en/our-maisons/wines-spirits/moet-chandon'),
            ('LVMH: 뵈브 클리코', 'https://www.lvmh.com/en/our-maisons/wines-spirits/veuve-clicquot'),
            ('LVMH: 크뤼그', 'https://www.lvmh.com/en/our-maisons/wines-spirits/krug'),
            ('LVMH: 동 페리뇽', 'https://www.lvmh.com/our-maisons/wines-spirits/dom-perignon'),
            ('Decanter: 동 페리뇽', 'https://www.decanter.com/learn/wine-legend-dom-perignon-1961-374265/'),
            ('볼랭제', 'https://www.champagne-bollinger.com/en/the-house/'),
            ('루이 로드레: 크리스탈', 'https://app.louis-roederer.com/the-wines/cristal'),
            ('샴페인 살롱', 'https://www.champagne-salon.fr/en'),
            ('테탱제: 콩트 드 샹파뉴', 'https://www.taittinger.com/en/champagnes/comtes-de-champagne-blanc-de-blancs'),
            ('폴 로제: 퀴베 서 윈스턴 처칠', 'https://www.polroger.com/en/champagnes/4/cuvee-sir-winston-churchill'),
            ('폴 자불레 에네', 'https://jaboulet.com/our-history/'),
            ('기갈: 코트 로티 라 물린', 'https://www.guigal.com/vin/cote-rotie-la-mouline/'),
            ('기갈: 레 트레조르', 'https://www.guigal.com/en/collection/the-treasures/'),
            ('Decanter: 장 루이 샤브', 'https://www.decanter.com/learn/wine-legend-jl-chave-cathelin-ermitage-1990-297936/'),
            ('샤푸티에: 에르미타주', 'https://www.chapoutier.com/en/journal/in-the-vineyard/wines-appellation-ermitage-hermitage'),
            ('샤토 라야스', 'https://chateaurayas.fr/en/chateau-rayas.php'),
            ('샤토 드 보카스텔', 'https://www.beaucastel.com/en/pages/les-vins-de-beaucastel'),
            ('도멘 뒤 비유 텔레그라프', 'https://www.vieux-telegraphe.fr/en/'),
            ('Inter Rhône: 타벨', 'https://www.vins-rhone.com/en/cotes-du-rhone-cru-aoc-tavel'),
            ('쿨레 드 세랑', 'https://coulee-de-serrant.com/en/technical-sheet/'),
            ('도멘 위에', 'https://www.domainehuet.com/'),
            ('트림바크: 클로 생트 윈', 'https://www.trimbach.fr/en/clos-sainte-hune'),
            ('조르주 뒤뵈프: 보졸레 누보', 'https://www.duboeuf.com/en/beaujolais-nouveau/'),
            ('방돌 관광청: 도멘 탕피에', 'https://www.bandoltourisme.fr/en/producer/tempier-domain/'),
            ('마스 드 도마스 가삭', 'https://www.daumas-gassac.com/en/mas-de-daumas-gassac-history/'),
            ('비뇨블 브뤼몽', 'https://www.brumont.fr/en/OurProperties'),
            ('Wikipedia: Château-Chalon AOC', 'https://en.wikipedia.org/wiki/Ch%C3%A2teau-Chalon_AOC'),
            ('Dynamic Vines: 도멘 아바투치', 'https://www.dynamicvines.com/producers/domaine-abbatucci'),
        ],
        pager=country_pager('france'))
