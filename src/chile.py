"""칠레 — 남북으로 긴 산지 지도, 동서 단면, 품종, 계곡."""
from lib import *

C = CINFO['chile']['c']
CS_ = CINFO['chile']['soft']
AT, CO, AC, VC, SU, AU = '#C8501A', '#B9942A', '#2F7D4A', '#B8243B', '#1F7A8C', '#27408B'


def valley_map():
    R = [  # 번호, id, 이름, 색, 덧말, 반지름(km)
        (1, 'copiapo', '코피아포', AT, '', 32), (2, 'huasco', '우아스코', AT, '', 32),
        (3, 'elqui', '엘키', CO, '고지대 시라', 44), (4, 'limari', '리마리', CO, '샤르도네', 38), (5, 'choapa', '초아파', CO, '', 30),
        (6, 'aconcagua', '아콩카과', AC, '카베르네 소비뇽, 시라', 42), (7, 'casablanca', '카사블랑카', AC, '소비뇽 블랑, 샤르도네', 15),
        (8, 'sanantonio', '산안토니오 · 레이다', AC, '소비뇽 블랑, 피노 누아', 13),
        (9, 'maipo', '마이포', VC, '카베르네 소비뇽', 34), (10, 'cachapoal', '카차포알', VC, '카르메네르', 36),
        (11, 'colchagua', '콜차과', VC, '카르메네르, 시라', 50), (12, 'curico', '쿠리코', VC, '소비뇽 블랑, 카베르네', 44),
        (13, 'maule', '마울레', VC, '가장 넓음 · 파이스, 카리냥', 60),
        (14, 'itata', '이타타', SU, '오래된 파이스, 생소', 46), (15, 'biobio', '비오비오', SU, '피노 누아, 리슬링', 40), (16, 'malleco', '마예코', SU, '샤르도네', 30),
        (17, 'cautin', '카우틴', AU, '', 28), (18, 'osorno', '오소르노', AU, '가장 남쪽', 28),
    ]
    east = {'maipo', 'cachapoal'}
    marks = []
    for n, i, _, c, _, rk in R:
        dx = (rk * 0.5165 + 11) * (1 if i in east else -1)
        marks.append((n, INK, i, dx, 0))
    svg = gmap('chile', regions=[(i, c) for _, i, _, c, _, _ in R], marks=marks,
               labels=[(-70.10, -33.30, '산티아고', dict(size=10.5, weight=500, fill=INK2, anchor='start')),
                       (-74.25, -31.2, '태평양', dict(size=11, weight=500, fill='#7FA3B5', halo=False)),
                       (-69.75, -36.9, '아르헨티나', dict(size=11, weight=500, fill=INK3, anchor='middle', halo=False)),
                       (-69.9, -25.6, '아타카마 사막', dict(size=10.5, weight=500, fill=INK3, anchor='middle', halo=False))],
               extra='<circle cx="%.1f" cy="%.1f" r="2.4" fill="%s"/>' % (*pt('chile', -70.65, -33.45), INK2),
               aria='칠레 와인 산지 지도. 북쪽 아타카마에서 남쪽 오소르노까지 18개 계곡이 남북으로 이어짐.')
    groups = [('아타카마', AT, R[0:2]), ('코킴보', CO, R[2:5]), ('아콩카과', AC, R[5:8]), ('센트럴 밸리', VC, R[8:13]), ('남부(Sur)', SU, R[13:16]),
              ('최남부(Austral)', AU, R[16:18])]
    side = ''.join(f'<div class="grp-b"><h3 class="grp" style="--c:{c}">{g}</h3>' + numlist([(n, c, name, sub) for n, _, name, c, sub, _ in rs]) + '</div>'
                   for g, c, rs in groups)
    return mapbox(svg, f'<div class="grp-cols">{side}</div>', cls='tall',
                  below='<p class="note">법으로 정한 여섯 산지 지역(색)과 그 안의 계곡. 카차포알과 콜차과를 묶어 라펠 밸리라 부름. 모양과 위치는 대략의 표시.</p>')


def cross_section():
    w, h = 820, 330
    o = [f'<svg class="scroll" viewBox="0 0 {w} {h}" role="img" aria-label="칠레 동서 단면. 태평양, 해안 산맥, 가운데 평지, 안데스산맥 순.">',
         f'<rect width="{w}" height="{h}" fill="#FBFAF6"/>',
         '<defs><marker id="cs-a" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 Z" fill="#4F7F96"/></marker></defs>']
    base = 236
    # 바다
    o.append(f'<path d="M0,{base - 14} q14,-7 28,0 t28,0 t28,0 t28,0 t28,0 V{base + 30} H0 Z" fill="#CFE0EA"/>')
    # 땅
    o.append(f'<path d="M140,{base + 30} V{base - 16} C170,{base - 30} 196,{base - 86} 226,{base - 92} C258,{base - 96} 280,{base - 30} 320,{base - 26} '
             f'L520,{base - 34} C560,{base - 40} 590,{base - 120} 630,{base - 160} L668,{base - 208} L700,{base - 170} L730,{base - 214} L770,{base - 150} L{w},{base - 120} V{base + 30} Z" fill="#E6DFCF"/>')
    # 눈
    o.append(f'<path d="M652,{base - 188} L668,{base - 208} L682,{base - 191} L674,{base - 186} L666,{base - 192} L659,{base - 184} Z" fill="#fff"/>')
    o.append(f'<path d="M716,{base - 195} L730,{base - 214} L744,{base - 192} L735,{base - 188} L729,{base - 196} L722,{base - 189} Z" fill="#fff"/>')
    # 포도밭 띠
    for xa, xb, ya, yb, col in ((250, 318, base - 72, base - 28, AC), (330, 512, base - 27, base - 34, VC), (524, 600, base - 40, base - 122, '#7B1E3A')):
        o.append(f'<line x1="{xa}" y1="{ya}" x2="{xb}" y2="{yb}" stroke="{col}" stroke-width="7" stroke-linecap="round"/>')
    # 지형 이름
    o.append(T(70, base + 8, '태평양', 13, 700, '#4F7F96', 'middle', False))
    o.append(T(70, base + 23, '찬 훔볼트 해류', 11, 500, '#4F7F96', 'middle', False))
    o.append(T(226, base - 102, '해안 산맥', 13, 700, INK2, 'middle', False))
    o.append(T(420, base - 4, '가운데 평지', 13, 700, INK2, 'middle', False))
    o.append(T(700, base - 226, '안데스산맥', 13, 700, INK2, 'middle', False))
    o.append(T(700, base - 60, '5,000~6,000 m급', 11, 500, INK3, 'middle', False))
    # 바람
    o.append(f'<path d="M96,{base - 44} C140,{base - 70} 170,{base - 112} 214,{base - 118}" fill="none" stroke="#4F7F96" stroke-width="1.6" stroke-dasharray="4 3" marker-end="url(#cs-a)"/>')
    o.append(T(86, base - 60, '찬 바람과 아침 안개', 11.5, 700, '#4F7F96', 'middle'))
    o.append(f'<path d="M640,{base - 150} C610,{base - 120} 590,{base - 84} 560,{base - 58}" fill="none" stroke="#4F7F96" stroke-width="1.6" stroke-dasharray="4 3" marker-end="url(#cs-a)"/>')
    o.append(T(560, base - 142, '밤에 내려오는', 11.5, 700, '#4F7F96', 'middle'))
    o.append(T(560, base - 128, '찬 공기', 11.5, 700, '#4F7F96', 'middle'))
    # 세 구역
    for xa, xb, nm, sub, col in ((150, 322, 'Costa', '해안 · 서늘함', AC), (330, 512, 'Entre Cordilleras', '두 산맥 사이 · 따뜻함', VC), (520, 800, 'Andes', '산기슭 · 큰 일교차', '#7B1E3A')):
        o.append(f'<rect x="{xa}" y="{base + 40}" width="{xb - xa}" height="40" rx="8" fill="{tint(col, .16)}" stroke="{col}" stroke-width="1.6"/>')
        o.append(T((xa + xb) / 2, base + 57, nm, 13, 700, col, 'middle', False))
        o.append(T((xa + xb) / 2, base + 72, sub, 10.5, 500, INK, 'middle', False))
    o.append(T(8, 18, '서', 12, 700, INK3, 'start', False))
    o.append(T(w - 8, 18, '동', 12, 700, INK3, 'end', False))
    o.append('</svg>')
    return ''.join(o)


def build():
    b = []
    b.append(sec('01', 'map', '남북 1,400 km의 산지', '사막에서 빙하 가까이까지, 계곡이 남북으로 줄지어 분포. 계곡은 안데스에서 태평양으로 흐르는 강을 따라 동서로 뻗음.'))
    b.append(valley_map())
    adm = hbar([('마울레', 4.64, C), ('오이긴스', 3.31, '#D0596B'), ('뉴블레', 1.02, '#E08C99'), ('수도권(산티아고)', 0.83, '#E08C99'), ('발파라이소', 0.75, '#E08C99'),
                ('코킴보', 0.29, '#EDB9C1'), ('비오비오', 0.22, '#EDB9C1')], d=2, lw='9em')
    b.append(chart('행정 구역별 양조용 포도밭', adm, '2025 · 만 ha',
                   '전체 11.1만 ha 가운데 마울레와 오이긴스 두 곳이 72%. 포도밭은 10년 사이 3만 ha 넘게 감소. 칠레 농축산청(SAG) 포도밭 대장.'))
    b.append('</section>')

    # 02 단면
    b.append(sec('02', 'section', '남북보다 동서가 중요',
                 '칠레는 폭이 평균 180 km 남짓. 그 좁은 폭 안에서 바다 쪽이냐 산 쪽이냐에 따라 기후가 갈림. 그래서 2011년부터 라벨에 동서 위치 표기를 허용.'))
    b.append(chart('동서 단면', cross_section(), '서쪽 태평양에서 동쪽 안데스까지',
                   'Costa, Entre Cordilleras, Andes는 산지 이름 뒤에 표기. 그 구역 포도를 85% 이상 사용해야 함.'))
    b.append(table(['구역', '기후', '잘 되는 품종', '대표 산지'], [
        ['Costa(해안)', '찬 바닷바람과 안개로 서늘함', '소비뇽 블랑, 샤르도네, 피노 누아', '카사블랑카, 산안토니오, 리마리'],
        ['Entre Cordilleras(산맥 사이)', '따뜻하고 건조', '카르메네르, 메를로, 카베르네 소비뇽', '콜차과, 쿠리코, 마울레의 평지'],
        ['Andes(안데스 기슭)', '낮은 덥고 밤은 서늘함', '카베르네 소비뇽, 시라', '마이포 고지대, 카차포알 고지대'],
    ], minw=600))
    b.append('</section>')

    # 03 필록세라
    b.append(sec('03', 'isolated', '필록세라가 들어오지 못한 나라',
                 '19세기 유럽 포도밭을 무너뜨린 필록세라가 칠레에는 퍼지지 못함. 사방이 자연 장벽으로 막혀 있기 때문. 그래서 접붙이지 않은 제 뿌리 포도나무가 지금도 건재.'))
    tile = lambda d, n, t: f'<div class="tile"><b>{d}</b><strong>{n}</strong><p>{t}</p></div>'
    b.append('<div class="g4">' + tile('NORTH · 북', '아타카마 사막', '세계에서 가장 건조한 사막으로 꼽힘.') + tile('EAST · 동', '안데스산맥', '5,000 m가 넘는 산줄기.')
             + tile('WEST · 서', '태평양', '찬 훔볼트 해류.') + tile('SOUTH · 남', '파타고니아', '빙원과 찬 바다.') + '</div>')
    b.append(timeline([
        ('1554년경', '첫 포도나무', '스페인 선교사들이 미사용 와인을 만들려고 파이스 품종을 식재.'),
        ('19세기 중반', '프랑스 품종 도입', '필록세라가 유럽에 퍼지기 전에 보르도 품종이 건너옴. 카르메네르도 이때 섞여 들어옴.'),
        ('1994', '카르메네르 재발견', '칠레에서 메를로로 알고 키우던 포도 가운데 상당수가 보르도에서 거의 사라진 카르메네르로 확인.'),
        ('2004', '베를린 테이스팅', '1월 23일 베를린 시음회에서 비녜도 채드윅 2000이 1위, 세냐 2001이 2위. 샤토 라피트 로칠드 2000이 3위, 샤토 마고 2001과 세냐 2000이 공동 4위.'),
    ], C))
    b.append('</section>')

    # 04 품종
    b.append(sec('04', 'grapes', '품종', '보르도 품종이 중심. 식민지 시대의 파이스가 아직도 세 번째로 넓음.'))
    gr = [('카베르네 소비뇽', 2.93, RED), ('소비뇽 블랑', 1.37, WHITE), ('파이스', 1.00, RED, '식민지 시대 품종'), ('샤르도네', 0.89, WHITE), ('카르메네르', 0.89, RED, '칠레의 간판 품종'),
          ('메를로', 0.88, RED), ('틴토레라', 0.57, RED), ('시라', 0.52, RED), ('모스카텔 데 알레한드리아', 0.40, WHITE), ('피노 누아', 0.34, RED)]
    b.append('<div class="g2">'
             + chart('가장 넓게 심은 열 품종', hbar(gr, d=2, lw='11em'), '2025 · 만 ha', '빨강은 적포도, 금색은 청포도. 카베르네 소비뇽 하나가 전체의 26%.')
             + '<div>'
             + cards([dict(no='SIGNATURE', name='카르메네르', color=C, soft=CS_, line='보르도에서 건너와 칠레에 남은 품종',
                           spec=[('맛', '검붉은 과일, 피망·향신료 향'), ('산지', '카차포알, 콜차과')],
                           desc='늦게 익는 품종이라 가을이 길고 건조한 칠레 중부에서 잘 익음. 덜 익으면 풋내가 강함.',
                           wines=[('퍼플 엔젤', 'Purple Angel', '몬테스의 콜차과 카르메네르 · 2003년 출시')])], cols=1)
             + box('Reserva는 숙성 등급이 아님', '칠레 라벨의 Reserva와 Gran Reserva는 스페인과 달리 숙성 기간 규정이 없음. 알코올 도수 기준이 조금 높고 품질이 낫다는 뜻으로 사용.')
             + '</div></div></section>')

    # 05 계곡
    b.append(sec('05', 'valleys', '주요 계곡', '북쪽에서 남쪽 순서.'))
    b.append(cards([
        dict(no='COQUIMBO', name='엘키 · 리마리', color=CO, soft=SOFT[WHITE], line='사막 가장자리',
             spec=[('품종', '샤르도네, 시라'), ('특징', '석회질 토양, 맑은 하늘')],
             desc='비가 거의 없음. 바다 안개가 들어오는 리마리는 샤르도네로, 고지대 엘키는 시라로 유명. 증류주 피스코의 산지이기도 함.',
             wines=[('팔레르니아 시라', 'Falernia Syrah', '엘키 밸리 · 시라 100%'),
                    ('타발리 탈리나이', 'Tabalí Talinay', '리마리 · 태평양에서 12 km, 석회질 토양의 밭'),
                    ('아멜리아 샤르도네', 'Amelia Chardonnay', '리마리 케브라다 세카 밭 · 2017년 수확분부터')]),
        dict(no='ACONCAGUA', name='카사블랑카 · 산안토니오', color=AC, soft=CINFO['italy']['soft'], line='서늘한 해안',
             spec=[('품종', '소비뇽 블랑, 샤르도네, 피노 누아'), ('하위 구역', '레이다')],
             desc='바다와 가까움. 아침 안개와 찬 바람 덕에 산도가 살아 있는 화이트와 피노 누아 생산. 1980년대에 새로 개척된 산지.',
             wines=[('마테틱 EQ 시라', 'Matetic EQ Cool Climate Syrah', '산안토니오 밸리 원산지 표시의 시라'),
                    ('아마이나', 'Amayna', '레이다 · 가르세스 실바의 주력 상표, 밭의 절반이 소비뇽 블랑'),
                    ('카사 마린 시프레세스', 'Casa Marin Sauvignon Blanc Cipreses', '로 아바르카(카르타헤나) 양조장의 소비뇽 블랑')]),
        dict(no='VALLE CENTRAL', name='마이포', color=VC, soft=CS_, line='카베르네 소비뇽의 본고장',
             spec=[('품종', '카베르네 소비뇽'), ('위치', '산티아고 둘레')],
             desc='칠레에서 가장 오래 이름난 레드 산지. 안데스 기슭의 알토 마이포에서 구조가 단단한 카베르네 소비뇽 생산.',
             wines=[('돈 멜초', 'Don Melchor', '콘차 이 토로 · 푸엔테 알토의 카베르네 소비뇽, 첫 빈티지 1987'),
                    ('알마비바', 'Almaviva', '푸엔테 알토 · 콘차 이 토로와 바롱 필립 드 로칠드의 1997년 합작'),
                    ('비녜도 채드윅', 'Viñedo Chadwick', '푸엔테 알토의 카베르네 소비뇽 · 2000년산이 베를린 테이스팅 1위'),
                    ('카시예로 델 디아블로', 'Casillero del Diablo', '콘차 이 토로의 상표 · 회사 연표에는 1966년 등장')]),
        dict(no='VALLE CENTRAL', name='카차포알 · 콜차과', color=VC, soft=CS_, line='라펠 밸리',
             spec=[('품종', '카르메네르, 카베르네 소비뇽, 시라'), ('이름난 곳', '페우모, 아팔타')],
             desc='따뜻한 내륙. 카차포알의 페우모는 카르메네르로, 콜차과의 아팔타는 진한 레드 블렌드로 유명.',
             wines=[('카르민 데 페우모', 'Carmín de Peumo', '카차포알 페우모 밭 · 카르메네르 중심, 첫 빈티지 2003'),
                    ('클로 아팔타', 'Clos Apalta', '콜차과 · 2005년산이 2008년 와인 스펙테이터 100대 와인 1위'),
                    ('몬테스 폴리', 'Montes Folly', '콜차과 아팔타 밭 가장 높은 비탈의 시라 · 2000년 출시'),
                    ('로스 바스코스', 'Los Vascos', '콜차과 · 1988년부터 로칠드(라피트) 소유, 주품종 카베르네 소비뇽')]),
        dict(no='VALLE CENTRAL', name='쿠리코 · 마울레', color=VC, soft=CS_, line='가장 넓은 산지',
             spec=[('품종', '카베르네 소비뇽, 파이스, 카리냥'), ('특징', '비에 기대는 오래된 밭')],
             desc='대량 생산의 중심이면서, 물을 대지 않고 키운 수령 높은 파이스와 카리냥 밭이 남아 있음.',
             wines=[('만소 데 벨라스코', 'Manso de Velasco', '미겔 토레스 칠레 · 쿠리코의 카베르네 소비뇽, 1985년 첫 생산'),
                    ('비뇨', 'VIGNO', '마울레의 수령 30년 이상 카리냥 공동 상표 · 2010년 결성')]),
        dict(no='SUR', name='이타타 · 비오비오 · 마예코', color=SU, soft=CINFO['usa']['soft'], line='비가 많은 남부',
             spec=[('오래된 품종', '파이스, 생소, 모스카텔'), ('새 품종', '피노 누아, 샤르도네, 리슬링')],
             desc='칠레에서 가장 오래된 포도 산지 가운데 하나. 서늘하고 비가 잦아 가볍고 산뜻한 와인 생산.',
             wines=[('데 마르티노 비에하스 티나하스', 'De Martino Viejas Tinajas Cinsault', '이타타 과릴리우에 · 화강암 비탈 밭의 생소'),
                    ('솔데솔 샤르도네', 'SOLdeSOL Chardonnay', '비냐 아키타니아 · 마예코 트라이겐, 첫 와인 2000년')]),
    ]))
    b.append(chart('산지 표시의 네 단계', flow([('산지 표시', C, ['지역 · 센트럴 밸리', '하위 지역 · 라펠 밸리', '구역 · 콜차과 밸리', ('마을 · 아팔타', 1)])]),
                   '예: 콜차과의 아팔타', '라벨에 품종, 빈티지, 산지를 적으려면 각각 75% 이상이어야 함. 수출용은 대부분 유럽 기준인 85%에 맞춤.'))
    b.append('</section>')

    return page(
        key='chile', title='칠레 와인 — 와인의 세계',
        search='칠레 와인 산지 지도와 18개 계곡, 태평양에서 안데스까지의 동서 단면, Costa·Entre Cordilleras·Andes 표기, 필록세라가 없는 이유, 카르메네르와 품종별 면적을 그림으로 정리.',
        kicker=kicker('chile'), h1='안데스와 태평양 사이<br><em>칠레</em>',
        sub='남북으로 1,400 km가 넘게 이어지는 계곡들. 북쪽은 사막, 동쪽은 안데스, 서쪽은 찬 바다. '
            '<b>바다에 가까운지 산에 가까운지</b>가 와인의 성격을 좌우.',
        facts=[('840', '만 hl', '2025년 생산량.'), ('710', '만 hl', '2025년 수출량. <b>세계 4위</b>. 만든 와인의 대부분을 수출.'),
               ('11.1', '만 ha', '양조용 포도밭(2025).'), ('18', '개', '지도에 표시한 계곡. 여섯 산지 지역 소속.')],
        toc=[('map', '산지 지도', C), ('section', '동서 단면', AC), ('isolated', '자연 장벽', INK3), ('grapes', '품종', RED), ('valleys', '주요 계곡', SU)],
        body=''.join(b),
        sources=[
            ('OIV, State of the World Wine Sector in 2025: 생산·수출', 'https://www.oiv.int/sites/default/files/2026-05/OIV-State_of_the_World_Wine_Sector_in_2025.pdf'),
            ('SAG(칠레 농축산청), Catastro Vitícola Nacional 2025: 품종별·행정 구역별 면적', 'https://www.sag.gob.cl/'),
            ('칠레 농업부령 464호(산지 구역)와 2011년 개정: 산지 지역, Costa·Entre Cordilleras·Andes 표기, 라벨 75% 기준', 'https://www.bcn.cl/leychile/'),
            ('Wines of Chile: 계곡별 기후와 품종', 'https://www.winesofchile.org/'),
            ('The Berlin Tasting(주최 측): 2004년 1월 23일 시음회 날짜와 순위', 'https://theberlintasting.com/?p=312'),
            ('Viña Concha y Toro, 회사 연혁: 돈 멜초 1987, 알마비바 합작 1997, 카시예로 델 디아블로 1966', 'https://vinacyt.com/en/our-company/our-history/'),
            ('Concha y Toro, Our History: 돈 멜초의 푸엔테 알토 밭과 품종', 'https://conchaytoro.com/en/about-us/our-history/'),
            ('The World\'s Best Vineyards(the50.com), Almaviva: 푸엔테 알토 소재', 'https://www.the50.com/vineyards/best-in-the-world/the-list/31-40/Almaviva.html'),
            ('Viñedo Chadwick, Legacy of Excellence: 푸엔테 알토의 밭', 'https://vinedochadwick.cl/legacy-of-excellence'),
            ('Wine Spectator, 2008 Top 100: 클로 아팔타 2005 올해의 와인', 'https://www.winespectator.com/webfeature/show/id/41076'),
            ('Viña Montes, 연혁: 몬테스 폴리 2000, 퍼플 엔젤 2003', 'https://www.monteswines.com/EN/historia'),
            ('Viña Montes, Folly: 아팔타 밭의 시라', 'https://monteswines.com/ES/vinos/folly'),
            ('Viña Concha y Toro, 카르메네르 기사: 카르민 데 페우모의 밭과 첫 빈티지',
             'https://vinacyt.com/en/noticia/excellence/vina-concha-y-toro-custodians-of-the-history-of-carmenere-in-chile/'),
            ('Domaines Barons de Rothschild (Lafite), Los Vascos: 1988년 인수와 품종', 'https://www.lafite.com/domaines/los-vascos/read/'),
            ('Matetic, EQ Cool Climate Syrah: 산안토니오 밸리 원산지 표시', 'https://matetic.com/en/eq/syrah-3/'),
            ('Wine Anorak, Garcés Silva: 레이다의 아마이나', 'https://wineanorak.com/2026/02/13/garces-silva-is-making-some-lovely-wines-in-chiles-leyda-valley-mostly-under-the-amayna-label/'),
            ('Casa Marín: 로 아바르카의 양조장과 와인 이름', 'https://www.casamarin.cl/en'),
            ('Viña Falernia, Falernia Syrah: 엘키 밸리, 시라 100%', 'https://falernia.com/portfolio/falernia/faler-sy.html'),
            ('Tabalí, Limarí Valley: 탈리나이 밭의 위치와 토양', 'https://tabali.com/en/limari-valley/'),
            ('Viña Concha y Toro, Viña Amelia 기사: 아멜리아 샤르도네의 리마리 케브라다 세카 밭',
             'https://vinacyt.com/en/noticia/excellence/vina-concha-y-toro-launches-vina-amelia-to-boost-the-exclusive-production-of-chardonnay-and-pinot-noir/'),
            ('Familia Torres, Manso de Velasco: 쿠리코의 카베르네 소비뇽, 1985년', 'https://www.torres.es/en/wines/miguel-torres-chile/manso-de-velasco'),
            ('Wine Anorak, VIGNO in Maule: 마울레 카리냥 공동 상표', 'https://wineanorak.com/2022/10/15/dry-farmed-chile-the-exciting-wines-of-the-south-1-vigno-in-maule/'),
            ('De Martino, Programme 2022: 비에하스 티나하스 생소', 'https://demartino.cl/wp-content/uploads/2022/08/DeMartino-Programme-2022-EN.pdf'),
            ('Viña Aquitania, SOLdeSOL Chardonnay: 마예코 트라이겐', 'https://aquitania.cl/en/vinos/soldesol-chardonnay-2/'),
        ],
        pager=country_pager('chile'))
