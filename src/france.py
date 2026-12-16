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
        (9, 'bordeaux', '보르도', RED, '레드 · 메를로, 카베르네 소비뇽'),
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
    svg = gmap('france', regions=[(i, c) for _, i, _, c, _ in R],
               marks=[(n, INK, i, *off.get(i, (0, 0))) for n, i, *_ in R] + [(3, INK, (2.75, 47.25))],
               labels=[(2.35, 48.86, '파리', dict(size=10.5, weight=500, fill=INK2, anchor='middle')),
                       (-4.6, 46.2, '대서양', dict(size=11, weight=500, fill='#7FA3B5', halo=False)),
                       (4.2, 42.55, '지중해', dict(size=11, weight=500, fill='#7FA3B5', halo=False))],
               extra='<circle cx="%.1f" cy="%.1f" r="2.2" fill="%s"/>' % (*pt('france', 2.35, 48.6), INK2),
               aria='프랑스 와인 산지 지도. 북쪽은 스파클링과 화이트, 남쪽은 레드와 로제가 중심이다.')
    side = numlist([(n, c, name, sub) for n, _, name, c, sub in R])
    leg = legend([('레드 중심', RED), ('화이트 중심', WHITE), ('로제 중심', ROSE), ('스파클링', SPARK), ('브랜디용', FORT)])
    return mapbox(svg, side, below=leg + '<p class="note">색은 그 산지에서 가장 많이 만드는 종류다. 산지 모양과 위치는 대략의 표시다.</p>')


def bordeaux_map():
    w, h = 620, 400
    o = [f'<svg viewBox="0 0 {w} {h}" role="img" aria-label="보르도 개략도. 지롱드강 왼쪽이 좌안, 도르도뉴강 오른쪽이 우안이다.">',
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
    o.append(f'<rect x="22" y="232" width="150" height="50" rx="10" fill="{RED}"/>')
    o.append(T(97, 252, '좌안', 14, 700, '#fff', 'middle', False) + T(97, 271, '자갈 · 카베르네 소비뇽', 11, 500, '#fff', 'middle', False))
    o.append(f'<rect x="452" y="18" width="156" height="50" rx="10" fill="{MERLOT}"/>')
    o.append(T(530, 38, '우안', 14, 700, '#fff', 'middle', False) + T(530, 57, '점토·석회 · 메를로', 11, 500, '#fff', 'middle', False))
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
    o = [f'<svg viewBox="0 0 {w} {h}" role="img" aria-label="부르고뉴 그랑 크뤼 33개가 있는 마을. 코트 드 뉘에 24개가 몰려 있다.">',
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
                 '프랑스 라벨에는 품종보다 산지 이름이 크게 적힌다. 산지마다 심을 수 있는 품종과 만드는 방식이 법으로 정해져 있어, '
                 '이름만으로 스타일을 알 수 있기 때문이다. 먼저 어디에 무엇이 있는지부터 본다.'))
    b.append(region_map())
    bassin = [('랑그도크·루시용', 20.7), ('론·프로방스', 11.3), ('보르도', 11.2), ('루아르', 5.5), ('부르고뉴·보졸레·사부아·쥐라', 5.2),
              ('남서부', 4.3), ('샹파뉴', 3.2), ('알자스', 1.6), ('코르스', 0.6)]
    b.append('<div class="g2">'
             + chart('산지 권역별 포도밭', hbar([(n, v, C) for n, v in bassin], d=1, lw='13em'), '2024 · 만 ha',
                     '프랑스 농수산물청(FranceAgriMer)의 권역 구분. 코냑을 만드는 샤랑트 지방은 이 목록에 들어 있지 않다.')
             + chart('포도밭은 무엇을 위해 쓰이나', share([('AOP', 55, C), ('IGP', 27, '#7E93CF'), ('코냑·아르마냑 증류용', 13, FORT), ('산지 표시 없는 와인', 5, '#B9BEC4')]),
                     '2024 · 면적 %',
                     '전체 76만 7천 ha 가운데 절반 이상이 가장 엄격한 AOP 밭이다. 8분의 1은 와인이 아니라 브랜디가 된다. '
                     '가장 넓게 심은 품종도 코냑용 청포도 위니 블랑(약 10만 ha)이고, 그다음이 메를로(약 9만 ha)다.')
             + '</div></section>')

    # 02 등급
    b.append(sec('02', 'aoc', '같은 AOC, 서로 다른 등급',
                 'AOC(유럽연합 표기로 AOP)는 산지 이름을 쓸 자격이다. 그 안에서 무엇에 등급을 매기는지는 산지마다 다르다. '
                 '보르도는 <b>샤토</b>(생산자), 부르고뉴와 알자스는 <b>밭</b>, 샹파뉴는 <b>마을</b>에 등급을 매긴다.'))
    b.append(table(['산지', '등급을 매기는 대상', '최상위 등급', '개수', '바뀌는가'], [
        ['<a href="#bordeaux">보르도 메도크</a>', '샤토(생산자)', 'Premier Grand Cru Classé', ('61개 샤토 중 5개', 'n'), '1855년 이후 한 번(1973년)'],
        ['보르도 생테밀리옹', '샤토(생산자)', 'Premier Grand Cru Classé A', ('85개 샤토 중 2개', 'n'), '약 10년마다 다시 심사(최근 2022년)'],
        ['<a href="#bourgogne">부르고뉴</a>', '밭(클리마)', 'Grand Cru', ('33개', 'n'), '밭에 붙으므로 주인이 바뀌어도 그대로'],
        ['<a href="#champagne">샹파뉴</a>', '마을(크뤼)', 'Grand Cru', ('319개 마을 중 17개', 'n'), '마을 단위'],
        ['알자스', '밭', 'Alsace Grand Cru', ('51개', 'n'), '밭 단위'],
    ]))
    b.append(box('그랑 크뤼의 뜻이 산지마다 다르다',
                 '부르고뉴의 Grand Cru는 최상위 밭이지만, 생테밀리옹의 Saint-Émilion Grand Cru는 등급이 아니라 산지 이름(AOC)이다. '
                 '생테밀리옹에서 등급을 받은 와인은 Grand Cru <b>Classé</b>라고 적는다.'))
    b.append('</section>')

    # 03 보르도
    b.append(sec('03', 'bordeaux', '보르도: 강이 가르는 두 스타일',
                 '지롱드강과 가론강의 왼쪽(좌안)은 자갈밭이라 늦게 익는 카베르네 소비뇽이 잘 자란다. 도르도뉴강의 오른쪽(우안)은 점토와 석회암이라 메를로가 중심이다. '
                 '보르도 와인은 대부분 여러 품종을 섞어 만든다.'))
    b.append('<div class="g2">'
             + chart('보르도 개략도', bordeaux_map(), '방위와 위치를 단순하게 그린 그림',
                     '좌안의 네 마을(생테스테프·포이약·생쥘리앵·마고)에 1855년 등급 샤토가 몰려 있다. 소테른은 귀부 포도로 만드는 스위트 와인 산지다.')
             + '<div>'
             + chart('무엇을 심었나', '<div class="sh-row" style="--lw:5em"><b>적포도</b><div>'
                     + share([('메를로', 66, MERLOT), ('카베르네 소비뇽', 22.5, RED), ('카베르네 프랑', 9.5, '#C58796'), ('그 밖', 2, '#B9BEC4')], d=1)
                     + '</div></div><div class="sh-row" style="--lw:5em"><b>청포도</b><div>'
                     + share([('소비뇽 블랑', 45, WHITE), ('세미용', 42, '#D8BC62'), ('뮈스카델', 5, '#E9D9A2'), ('그 밖', 8, '#B9BEC4')])
                     + '</div></div>', '품종별 면적 %',
                     '지롱드주 포도밭 9만 1,500 ha. 생산량의 83%가 레드이고 AOC는 65개다. 좌안이 유명해도 보르도 전체에서는 메를로가 3분의 2다.')
             + chart('1855년 등급', dotrows([('1등급', 5, RED, 'Premiers Crus'), ('2등급', 14, '#93344D'), ('3등급', 14, '#A9566B'), ('4등급', 10, '#BE7C8C'),
                                         ('5등급', 18, '#D2A3AE'), ('소테른 특1등급', 1, SWEET, 'Premier Cru Supérieur'), ('소테른 1등급', 11, '#D99A3D'),
                                         ('소테른 2등급', 15, '#E8BD7C')]), '메도크 레드 61개 · 소테른 27개',
                     '파리 만국박람회에 맞춰 당시 거래 가격 순으로 매겼다. 그 뒤 바뀐 것은 1973년 샤토 무통 로칠드가 2등급에서 1등급으로 오른 일뿐이다.')
             + '</div></div>')
    b.append(box('샤토는 성이 아니다', '보르도에서 샤토(Château)는 포도밭과 양조장을 가진 생산자를 뜻한다. 등급은 밭이 아니라 샤토에 붙기 때문에, 샤토가 밭을 사고팔아도 등급은 그대로다.'))
    b.append('</section>')

    # 04 부르고뉴
    b.append(sec('04', 'bourgogne', '부르고뉴: 밭에 매긴 등급',
                 '레드는 피노 누아, 화이트는 샤르도네 한 품종으로 만든다. 그래서 차이는 품종이 아니라 밭에서 나온다. '
                 '부르고뉴는 밭을 1,247개의 클리마(climat)로 잘게 나누고 네 단계로 등급을 매겼다.'))
    pyr = pyramid([('그랑 크뤼 · 33개 AOC', '생산량의 1%. 밭 이름만 적는다.', RED),
                   ('프르미에 크뤼', '마을 안에서 따로 지정한 밭.', '#A14A60'),
                   ('마을 · 44개 AOC', '프르미에 크뤼와 합쳐 46%.', '#C58796'),
                   ('광역 · 7개 AOC', 'Bourgogne로 시작. 53%.', '#E3C3CB')], w=500, tier=54, aria='부르고뉴 등급 4단계')
    b.append('<div class="g2">'
             + chart('부르고뉴의 네 단계', pyr, 'AOC 84개 · %는 생산량 비중', '위로 갈수록 밭이 좁아진다. 프르미에 크뤼는 마을 이름 뒤에 밭 이름을 붙여 적는다. 같은 밭도 생산자에 따라 맛이 달라, 부르고뉴는 밭 이름과 생산자 이름을 함께 본다.')
             + chart('그랑 크뤼 33개는 어디에 있나', cote_dor(), '마을별 개수',
                     '33개 가운데 24개가 코트 드 뉘의 여섯 마을에 있고 거의 모두 레드다. 화이트 그랑 크뤼는 샤블리와 코트 드 본에 있다.')
             + '</div>')
    b.append('<div class="g2">'
             + chart('품종', share([('샤르도네', 57, WHITE), ('피노 누아', 34, RED), ('알리고테', 6, '#D8BC62'), ('그 밖', 3, '#B9BEC4')]), '면적 %')
             + chart('만드는 와인', share([('화이트', 61, WHITE), ('레드·로제', 27, RED), ('크레망(스파클링)', 12, SPARK)]), '생산량 %',
                     '피노 누아로 유명하지만 부르고뉴 와인의 61%는 화이트다. 포도밭은 3만 2,300 ha로 보르도의 3분의 1이다.')
             + '</div>')
    b.append(flow([('북 → 남', C, ['샤블리', ('코트 드 뉘', 1), ('코트 드 본', 1), '코트 샬로네즈', '마코네', '보졸레(가메)'])]))
    b.append('<p class="note">강조한 두 구역을 합쳐 코트 도르(황금 언덕)라고 부른다. 보졸레는 행정상 부르고뉴와 묶이지만 품종이 가메로 달라 따로 본다.</p>')
    b.append('</section>')

    # 05 샹파뉴
    b.append(sec('05', 'champagne', '샹파뉴: 섞어서 만드는 스파클링',
                 '샴페인은 샹파뉴 지방에서 병 속 2차 발효로 만든 스파클링 와인에만 쓰는 이름이다. 여러 마을, 세 품종, 여러 해의 와인을 섞어 '
                 '해마다 같은 맛을 내는 것이 기본이다.'))
    grid = dotgrid([(17, RED), (42, '#C58796'), (260, '#E8E4DA')], aria='샹파뉴 319개 마을 중 그랑 크뤼 17개, 프르미에 크뤼 42개')
    b.append('<div class="g3">'
             + chart('세 가지 품종', share([('피노 누아', 38.3, RED), ('뫼니에', 30.6, '#A9566B'), ('샤르도네', 30.8, WHITE)], d=1), '면적 %',
                     '셋 중 둘이 적포도다. 껍질을 빼고 즙만 짜서 화이트로 만든다. 포도밭은 3만 4,200 ha.')
             + chart('319개 마을의 등급', grid + legend([('그랑 크뤼 17', RED), ('프르미에 크뤼 42', '#C58796'), ('그 밖 260', '#D9D4C7')]), '네모 하나가 마을 하나')
             + chart('병 속 최소 숙성', stackrows([('논빈티지', [(15, SPARK)], ''), ('빈티지', [(36, '#6F6B1F')], '')], 36, lw='5em'), '개월',
                     '논빈티지(NV)는 여러 해를 섞은 것으로 연도를 적지 않는다. 빈티지는 한 해 포도만 쓴다.')
             + '</div>')
    b.append(table(['라벨의 말', '뜻'], [
        ['Blanc de Blancs', '청포도만 썼다. 사실상 샤르도네 100%.'],
        ['Blanc de Noirs', '적포도(피노 누아, 뫼니에)만 썼다. 색은 화이트다.'],
        ['Rosé', '레드 와인을 조금 섞거나 껍질을 잠깐 담가 색을 낸다.'],
        ['Millésimé', '빈티지. 라벨에 수확 연도가 있다.'],
        ['NM · RM · CM', '병 아래 작은 글씨의 생산자 코드. NM은 포도를 사서 만드는 회사, RM은 자기 포도로 만드는 재배자, CM은 협동조합이다.'],
    ], minw=560))
    b.append('<p class="note">병 속에서 한 번 더 발효하는 순서는 와인의 세계 <a href="index.html#making-sparkling">만드는 법</a>에 그림으로 풀었다. Brut, Extra Dry 같은 당도 표시도 <a href="index.html#types">와인의 세계</a>에 정리했다. 샹파뉴 밖에서 같은 방식으로 만든 프랑스 스파클링은 크레망(Crémant)이라고 부른다.</p>')
    b.append('</section>')

    # 06 그 밖의 산지
    b.append(sec('06', 'regions', '그 밖의 산지', '세 산지 말고도 프랑스에는 뚜렷한 개성을 가진 산지가 많다. 대표 품종과 이름을 짝지어 두면 라벨이 읽힌다.'))
    b.append(cards([
        dict(no='RHÔNE', name='론', color=RED, soft=SOFT[RED], line='북부는 시라, 남부는 그르나슈',
             spec=[('북부', '코트 로티, 에르미타주'), ('남부', '샤토뇌프 뒤 파프')],
             desc='북부는 가파른 비탈에서 시라 한 품종으로 만든다. 화이트는 비오니에(콩드리외). 남부는 그르나슈에 시라, 무르베드르를 섞는다. '
                  '샤토뇌프 뒤 파프는 13개 품종을 허용한다. AOC 포도밭 6만 ha.'),
        dict(no='LOIRE', name='루아르', color=WHITE, soft=SOFT[WHITE], line='강을 따라 바뀌는 네 품종',
             spec=[('하류', '뮈스카데'), ('상류', '상세르, 푸이 퓌메')],
             desc='대서양 쪽 낭트는 믈롱 드 부르고뉴(뮈스카데), 앙주와 부브레는 슈냉 블랑, 시농과 부르괴유는 카베르네 프랑 레드, '
                  '가장 안쪽 상세르는 소비뇽 블랑이다.'),
        dict(no='ALSACE', name='알자스', color=WHITE, soft=SOFT[WHITE], line='프랑스에서 드물게 품종을 적는다',
             spec=[('그랑 크뤼', '51개 밭'), ('크레망', '생산의 약 4분의 1')],
             desc='독일과 맞닿은 산지로 병도 가늘고 긴 플루트형을 쓴다. 리슬링, 게뷔르츠트라미너, 피노 그리, 뮈스카 네 품종을 고급으로 친다.'),
        dict(no='BEAUJOLAIS', name='보졸레', color=RED, soft=SOFT[RED], line='가메 한 품종',
             spec=[('가메', '약 95%'), ('크뤼', '10개 마을')],
             desc='가볍고 과일 향이 많은 레드. 햇와인 보졸레 누보는 매년 11월 셋째 목요일에 출시한다. 모르공, 물랭 아 방 같은 10개 크뤼는 마을 이름만 적는다.'),
        dict(no='PROVENCE', name='프로방스', color=ROSE, soft=SOFT[ROSE], line='로제의 본고장',
             spec=[('로제', '89%'), ('포도밭', '2만 7,900 ha')],
             desc='옅은 연어색의 드라이 로제. 그르나슈, 생소, 시라를 쓴다. 레드로는 무르베드르 중심의 방돌이 알려져 있다.'),
        dict(no='LANGUEDOC · ROUSSILLON', name='랑그도크·루시용', color=RED, soft=SOFT[RED], line='프랑스 포도밭의 27%',
             spec=[('포도밭', '20만 7천 ha'), ('IGP 페이 도크', '12만 ha')],
             desc='가장 넓은 산지. 품종 이름을 적는 IGP 페이 도크 와인이 많아 값이 편하다. 루시용은 바뉠스, 모리 같은 주정강화 스위트 와인으로도 알려져 있다.'),
        dict(no='SUD-OUEST', name='남서부', color=RED, soft=SOFT[RED], line='말벡과 타나의 고향',
             spec=[('카오르', '말벡'), ('마디랑', '타나')],
             desc='보르도 상류의 여러 작은 산지를 묶은 이름. 아르헨티나를 대표하는 말벡이 여기서 건너갔다. 쥐랑송은 프티 망상으로 만드는 화이트다.',
             chips=[('아르헨티나의 말벡', 'argentina.html')]),
        dict(no='JURA · SAVOIE', name='쥐라·사부아', color=WHITE, soft=SOFT[WHITE], line='알프스 기슭의 작은 산지',
             spec=[('쥐라', '2,100 ha'), ('뱅 존', '6년 3개월')],
             desc='쥐라의 뱅 존(노란 와인)은 사바냉을 통에서 6년 3개월 숙성하고 620 mL 전용 병에 담는다. 사부아는 자케르로 가벼운 화이트를 만든다.'),
        dict(no='CORSE', name='코르스', color=ROSE, soft=SOFT[ROSE], line='이탈리아 품종의 섬',
             spec=[('포도밭', '6,100 ha'), ('품종', '니엘루초')],
             desc='코르시카섬. 니엘루초는 이탈리아의 산지오베제와 같은 품종이다. 시아카렐루(레드·로제), 베르멘티누(화이트)도 쓴다.',
             chips=[('산지오베제', 'italy.html')]),
    ]))
    b.append('</section>')

    # 07 품종
    b.append(sec('07', 'grapes', '산지와 품종 짝짓기',
                 '프랑스 라벨에 품종이 없어도 되는 까닭이다. 산지 이름을 알면 품종이 따라온다. 큰 점은 그 산지의 주력 품종, 작은 점은 함께 쓰는 품종이다.'))
    cols = [('메를로', RED), ('카베르네 소비뇽', RED), ('카베르네 프랑', RED), ('피노 누아', RED), ('가메', RED), ('시라', RED), ('그르나슈', RED), ('말벡', RED),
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
                   '샹파뉴의 뫼니에, 알자스의 게뷔르츠트라미너, 랑그도크의 카리냥·생소처럼 한 산지에서만 두드러지는 품종은 표에서 뺐다.'))
    b.append('</section>')

    return page(
        key='france', title='프랑스 와인 — 와인의 세계',
        search='프랑스 와인 산지 지도와 AOC 등급, 보르도 좌안과 우안, 1855년 등급, 부르고뉴 그랑 크뤼, 샹파뉴 품종과 숙성, 산지별 품종을 그림으로 정리했다.',
        kicker=kicker('france'), h1='산지 이름이 곧 스타일<br><em>프랑스</em>',
        sub='보르도, 부르고뉴, 샹파뉴. 세계 와인의 기준이 된 이름들이 모두 프랑스의 지명이다. '
            '프랑스 와인을 읽는다는 것은 <b>지도를 읽는 일</b>이다.',
        facts=[('3,610', '만 hl', '2025년 생산량. 이탈리아 다음으로 <b>세계 2위</b>.'), ('386', '개', '와인 AOP(AOC) 수. IGP는 77개다.'),
               ('74.0', '만 ha', '포도밭 면적. 스페인 다음으로 넓다.'), ('112', '억 유로', '2025년 수출액. <b>세계 1위</b>.')],
        toc=[('map', '산지 지도', C), ('aoc', '등급 제도', INK3), ('bordeaux', '보르도', RED), ('bourgogne', '부르고뉴', '#A14A60'),
             ('champagne', '샹파뉴', SPARK), ('regions', '그 밖의 산지', ROSE), ('grapes', '산지와 품종', WHITE)],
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
        ],
        pager=country_pager('france'))
