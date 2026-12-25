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



def inside():
    """대표 와인의 병 속: 무슨 포도로 어떻게."""
    CS, ME, CF, PV, MB, CA = '카베르네 소비뇽', '메를로', '카베르네 프랑', '프티 베르도', '말벡', '카르메네르'
    o = [sec('06', 'inside', '대표 와인: 왜 이름났고 왜 그 맛인가',
             '계곡마다 고른 이름난 열한 병. 막대는 그 병에 섞은 품종의 비율이고, 해마다 달라 수확한 해를 함께 적음.')]
    o.append(chart('여섯 레드의 블렌드', grows([
        ('돈 멜초', '2022 · 푸엔테 알토', [(CS, 95), (CF, 3), ('그 밖', 2, '#B9BEC4')]),
        ('비녜도 채드윅', '2021 · 푸엔테 알토', [(CS, 97), (PV, 3)]),
        ('알마비바', '2024 · 푸엔테 알토', [(CS, 70), (CA, 24), (CF, 4), (PV, 2)]),
        ('세냐', '2023 · 아콩카과', [(CS, 60), (MB, 19), (CA, 15), (PV, 6)]),
        ('클로 아팔타', '2022 · 콜차과', [(CA, 68), (CS, 22), (ME, 10)]),
        ('퍼플 엔젤', '생산자 표기 · 콜차과', [(CA, 92), (PV, 8)]),
    ]), '병에 섞은 품종의 비율 %',
        '땅이 잘 익히는 포도가 병의 중심. 안데스 기슭 푸엔테 알토의 세 병은 카베르네 소비뇽, 따뜻한 콜차과의 두 병은 카르메네르.'))
    o.append(subh('마이포 · 아콩카과', '카베르네 소비뇽 중심의 블렌드'))
    o.append(bottles([
        dict(name='알마비바', en='Almaviva', place='마이포 · 푸엔테 알토',
             grapes=[(CS, 70), (CA, 24), (CF, 4), (PV, 2)], basis='2024년산. 카베르네 소비뇽은 해마다 61~86%',
             facts=[('명성', '칠레의 콘차 이 토로와, 보르도의 샤토 무통을 가진 바롱 필립 드 로칠드가 손잡고 만든 와인. 첫 빈티지 1996.'),
                    ('맛', '푸엔테 알토의 카베르네 소비뇽에 따뜻한 페우모의 카르메네르를 섞어, 보르도의 틀에 칠레의 포도를 담음. 프랑스 오크통에서 18개월, 새 통은 76%.')]),
        dict(name='돈 멜초', en='Don Melchor', place='마이포 · 푸엔테 알토',
             grapes=[(CS, 95), (CF, 3), ('그 밖', 2, '#B9BEC4')], basis='2022년산. 그 밖은 메를로와 프티 베르도 1%씩',
             facts=[('명성', '2021년산이 미국 잡지 와인 스펙테이터의 2024년 올해의 와인.'),
                    ('맛', '해발 650 m의 자갈밭. 3월 중순부터 5월 초까지 익은 구획부터 따로 따니 다 익은 포도만 모여, 도수 15%의 진한 맛. 프랑스 오크통에서 15개월, 새 통은 72%.')]),
        dict(name='비녜도 채드윅', en='Viñedo Chadwick', place='마이포 · 푸엔테 알토',
             grapes=[(CS, 97), (PV, 3)], basis='2021년산',
             facts=[('명성', '평론가들이 칠레를 눈여겨보지 않자 주인 에두아르도 채드윅이 2004년 베를린에서 라벨을 가린 시음회를 엶. 진행자는 1976년 파리의 심판을 연 스티븐 스퍼리어. 여기서 2000년산이 샤토 라피트와 마고를 누르고 1위.'),
                    ('맛', '집안의 폴로 경기장이던 15 ha에 1992년 심은 밭. 강이 쌓은 자갈이라 물이 잘 빠져 카베르네 소비뇽이 단단하게 익음. 22개월 숙성, 새 통은 80%.')]),
        dict(name='세냐', en='Seña', place='아콩카과 밸리',
             grapes=[(CS, 60), (MB, 19), (CA, 15), (PV, 6)], basis='2023년산',
             facts=[('명성', '1995년 에두아르도 채드윅과 캘리포니아의 로버트 몬다비가 함께 시작. 2001년산이 베를린 시음회 2위.'),
                    ('맛', '태평양에서 41 km라 바닷바람이 드는 비탈. 3월 초의 말벡부터 5월의 카르메네르까지 두 달에 걸쳐 저마다 익는 때에 따서 섞음. 18개월 숙성, 도수는 13.5%로 낮은 편.')]),
    ], cols=4))
    o.append(subh('카차포알 · 콜차과', '카르메네르와 시라'))
    o.append(bottles([
        dict(name='클로 아팔타', en='Clos Apalta', place='콜차과 · 아팔타',
             grapes=[(CA, 68), (CS, 22), (ME, 10)], basis='2022년산',
             facts=[('명성', '2005년산이 와인 스펙테이터의 2008년 100대 와인 1위. 카르메네르를 앞세워 얻은 자리.'),
                    ('맛', '아팔타의 유기농 밭 가운데 3분의 1만 골라, 나무 발효조에서 5~6주 우려 진하게 뽑음. 부드러운 카르메네르를 카베르네 소비뇽이 받치고, 프랑스 오크통에서 21개월.')]),
        dict(name='퍼플 엔젤', en='Montes Purple Angel', place='콜차과 · 아팔타와 마르치구에',
             grapes=[(CA, 92), (PV, 8)], basis='2022년산',
             facts=[('명성', '카르메네르를 주인공으로 내세워 2003년에 나온 몬테스의 와인.'),
                    ('맛', '따뜻한 아팔타와 바다에 가까워 조금 더 서늘한 마르치구에의 포도를 섞어 진함과 신선함을 함께 얻음. 프랑스 오크통에서 16~18개월, 새 통은 70%.')]),
        dict(name='몬테스 폴리', en='Montes Folly', place='콜차과 · 아팔타',
             facts=[('명성', '아팔타 농장에서 가장 높고 가파른 45도 비탈에 심은 시라. 2000년에 첫 출시.'),
                    ('맛', '비탈이라 1헥타르에 포도 3.5~4톤만 열려 맛이 진함. 발효 전에 10℃에서 닷새 우려 색과 향을 먼저 뽑고, 프랑스 오크통에서 18개월. 도수 15%의 묵직한 레드.')]),
        dict(name='카르민 데 페우모', en='Concha y Toro Carmín de Peumo', place='카차포알 · 페우모',
             facts=[('명성', '카르메네르의 성지로 꼽히는 페우모에서 2003년부터 나온 와인.'),
                    ('맛', '강가의 깊은 점토가 물을 머금어 5월 중순까지 잎이 시들지 않음. 그래서 카르메네르가 풋내를 벗고 끝까지 익음. 카베르네를 조금 섞고 프랑스 오크통에서 1년 남짓.')]),
    ], cols=4))
    o.append(subh('북쪽과 남쪽', '리마리의 샤르도네, 이타타와 마울레의 오래된 밭'))
    o.append(bottles([
        dict(name='아멜리아 샤르도네', en='Amelia Chardonnay', place='리마리 · 케브라다 세카 밭', kind=WHITE,
             grapes=[('샤르도네', 100)], basis='2022년산',
             facts=[('명성', '콘차 이 토로가 2017년 수확분부터 서늘한 리마리로 밭을 옮긴 샤르도네.'),
                    ('맛', '태평양에서 22 km라 바닷바람이 열을 식히고, 석회 많은 점토가 짜임새를 줌. 송이째 짜서 오크통에서 발효하되 새 통은 10~18%만 써 산뜻함을 남김.')]),
        dict(name='비에하스 티나하스 생소', en='De Martino Viejas Tinajas Cinsault', place='이타타 · 과릴리우에',
             grapes=[('생소', 100)], basis='2024년산',
             facts=[('명성', '2011년 새 오크통을 모두 치운 데 마르티노가 옛 농가의 흙 항아리(티나하)를 모아 만든 와인.'),
                    ('맛', '비로만 자란 이타타의 생소를 항아리에서 발효하고 그대로 9개월. 나무 향이 없어 맑고 가벼운 체리 향이 드러남.')]),
        dict(name='비뇨', en='VIGNO · Vignadores de Carignan', place='마울레 · 공동 상표',
             facts=[('명성', '1930년대 말 지진 뒤 농가를 도우려고 마울레에 심은 카리냥이 반세기 잊힘. 이 나무를 살리려고 2010년 생산자들이 함께 만든 상표.'),
                    ('맛', '수령 30년 이상, 물을 대지 않은 덤불 모양 나무만 인정. 열매가 적어 맛이 진하고, 카리냥답게 산도가 높고 색이 짙음. 2년을 익혀 내놓음.')]),
    ], cols=3))
    o.append('<p class="note">익히는 그릇도 계곡만큼 다양. 마이포와 콜차과의 간판 레드는 새 오크통, 이타타의 생소는 흙 항아리.</p>')
    o.append('</section>')
    return ''.join(o)

def build():
    b = []
    b.append(sec('01', 'map', '남북 1,400 km의 산지', '사막에서 빙하 가까이까지. 안데스에서 태평양으로 흐르는 강마다 계곡이 하나씩 생겨, 산지의 이름도 대개 계곡의 이름.'))
    b.append(valley_map())
    adm = hbar([('마울레', 4.64, C), ('오이긴스', 3.31, '#D0596B'), ('뉴블레', 1.02, '#E08C99'), ('수도권(산티아고)', 0.83, '#E08C99'), ('발파라이소', 0.75, '#E08C99'),
                ('코킴보', 0.29, '#EDB9C1'), ('비오비오', 0.22, '#EDB9C1')], d=2, lw='9em')
    b.append(chart('행정 구역별 양조용 포도밭', adm, '2025 · 만 ha',
                   '가운데의 마울레와 오이긴스 두 주가 전체 11.1만 ha의 72%. 오이긴스는 카차포알과 콜차과 계곡이 있는 주.'))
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
                 '19세기 유럽 포도밭을 무너뜨린 뿌리 벌레 필록세라가 칠레에는 퍼지지 못함. 사방이 자연 장벽인 데다, 1877년부터 외국 포도나무의 수입을 법으로 막았기 때문. 1900년에는 국립 농장이 프랑스에서 주문한 가지 13,223개를 항구에서 불태움. 그래서 접붙이지 않은 나무가 그대로 자라고, 보르도에서 거의 사라진 카르메네르도 여기서 살아남음.'))
    tile = lambda d, n, t: f'<div class="tile"><b>{d}</b><strong>{n}</strong><p>{t}</p></div>'
    b.append('<div class="g4">' + tile('NORTH · 북', '아타카마 사막', '세계에서 가장 건조한 사막으로 꼽힘.') + tile('EAST · 동', '안데스산맥', '5,000 m가 넘는 산줄기.')
             + tile('WEST · 서', '태평양', '찬 훔볼트 해류.') + tile('SOUTH · 남', '파타고니아', '빙원과 찬 바다.') + '</div>')
    b.append(timeline([
        ('1554년경', '첫 포도나무', '스페인 선교사들이 미사에 쓸 와인을 만들려고 파이스 품종을 식재. 캘리포니아의 미션, 아르헨티나의 크리오야 치카와 같은 포도.'),
        ('19세기 중반', '프랑스 품종 도입', '필록세라가 유럽에 퍼지기 전에 보르도 품종이 건너옴. 카르메네르도 이때 섞여 들어옴.'),
        ('1994', '카르메네르 재발견', '칠레에서 메를로로 알고 키우던 포도 가운데 상당수가 보르도에서 거의 사라진 카르메네르로 확인.'),
        ('2004', '베를린 테이스팅', '1월 23일 베를린 시음회에서 비녜도 채드윅 2000이 1위, 세냐 2001이 2위. 샤토 라피트 로칠드 2000이 3위, 샤토 마고 2001과 세냐 2000이 공동 4위.'),
    ], C))
    b.append('</section>')

    # 04 품종
    b.append(sec('04', 'grapes', '품종', '19세기에 보르도에서 건너온 품종이 중심.'))
    gr = [('카베르네 소비뇽', 2.93, RED), ('소비뇽 블랑', 1.37, WHITE), ('파이스', 1.00, RED, '식민지 시대 품종'), ('샤르도네', 0.89, WHITE), ('카르메네르', 0.89, RED, '칠레의 간판 품종'),
          ('메를로', 0.88, RED), ('틴토레라', 0.57, RED), ('시라', 0.52, RED), ('모스카텔 데 알레한드리아', 0.40, WHITE), ('피노 누아', 0.34, RED)]
    b.append('<div class="g2">'
             + chart('가장 넓게 심은 열 품종', hbar(gr, d=2, lw='11em'), '2025 · 만 ha', '카베르네 소비뇽 하나가 전체의 26%. 간판인 카르메네르는 8%로 넓지는 않음. 빨강은 적포도, 금색은 청포도.')
             + '<div>'
             + cards([dict(no='SIGNATURE', name='카르메네르', color=C, soft=CS_, line='보르도가 잃고 칠레가 지킨 포도',
                           desc='보르도에서는 열매가 고르게 맺히지 않고 끝까지 익히기도 어려워, 필록세라 뒤에 거의 다시 심지 않음. 그 전에 칠레로 건너온 나무가 메를로와 섞여 자라다 1994년 프랑스 학자의 눈에 띔. 이름은 진홍색을 뜻하는 카르맹에서 온 말로, 가을이면 잎이 새빨갛게 물듦.<br><br>메를로보다 2~3주 늦게 익어, 함께 따면 피망 같은 풋내가 남. 가을이 길고 마른 카차포알과 콜차과에서 끝까지 기다려 따면 검붉은 과일과 향신료 향.',
                           wines=[('퍼플 엔젤', 'Purple Angel', '카르메네르를 앞세운 레드. 몬테스가 2003년 출시')])], cols=1)
             + box('Reserva는 숙성 등급이 아님', '칠레의 Reserva와 Gran Reserva는 스페인과 달리 숙성 기간 규정이 없음. 알코올 도수 기준이 조금 높고 품질이 낫다는 뜻으로 사용.')
             + '</div></div></section>')

    # 05 계곡
    b.append(sec('05', 'valleys', '주요 계곡', '북쪽에서 남쪽 순서.'))
    b.append(cards([
        dict(no='COQUIMBO', name='엘키 · 리마리', color=CO, soft=SOFT[WHITE], line='사막의 볕과 바다의 냉기',
             desc='비가 거의 없지만 덥지만은 않은 땅. 리마리는 해안 산맥이 끊긴 틈으로 찬 바닷바람이 들고 석회질 흙이 물을 머금어, 짜임새 있는 샤르도네가 남. 더 높은 엘키는 시라로 유명.',
             wines=[('팔레르니아 시라', 'Falernia Syrah', '엘키의 높은 땅에서 난 시라'),
                    ('타발리 탈리나이', 'Tabalí Talinay', '리마리의 석회질 밭. 태평양에서 12 km'),
                    ('아멜리아 샤르도네', 'Amelia Chardonnay', '서늘한 리마리로 옮긴 샤르도네. 2017년 수확분부터')]),
        dict(no='ACONCAGUA', name='카사블랑카 · 산안토니오', color=AC, soft=CINFO['italy']['soft'], line='안개가 지킨 산뜻한 화이트',
             desc='아침 안개와 찬 바닷바람이 더위를 막아 포도의 산도가 살아 있음. 산뜻한 소비뇽 블랑과 샤르도네, 피노 누아를 찾아 1980년대에 새로 연 산지. 레이다는 산안토니오 안의 구역.',
             wines=[('마테틱 EQ 시라', 'Matetic EQ Cool Climate Syrah', '서늘한 해안에서 키운 시라'),
                    ('아마이나', 'Amayna', '레이다의 산뜻한 화이트. 밭의 절반이 소비뇽 블랑'),
                    ('카사 마린 시프레세스', 'Casa Marin Sauvignon Blanc Cipreses', '바닷가 로 아바르카의 소비뇽 블랑')]),
        dict(no='VALLE CENTRAL', name='마이포', color=VC, soft=CS_, line='자갈과 산바람의 카베르네 소비뇽',
             desc='산티아고 둘레의, 칠레에서 가장 오래 이름난 레드 산지. 자갈땅이 물을 빨리 빼고 낮의 열을 머금어 카베르네 소비뇽이 잘 익고, 밤에는 안데스의 찬 공기가 산도를 지킴. 그래서 진하면서도 곧고 단단한 맛. 돈 멜초, 알마비바, 채드윅이 모두 산기슭의 푸엔테 알토에.',
             wines=[('돈 멜초', 'Don Melchor', '2021년산이 2024년 올해의 와인. 와인 스펙테이터 선정, 첫 빈티지 1987'),
                    ('알마비바', 'Almaviva', '보르도의 무통과 손잡은 와인. 콘차 이 토로와의 합작'),
                    ('비녜도 채드윅', 'Viñedo Chadwick', '2004년 베를린 시음회 1위. 보르도의 샤토들을 이김'),
                    ('카시예로 델 디아블로', 'Casillero del Diablo', '「악마의 저장고」. 아끼는 와인이 자꾸 사라지자 주인이 저장고에 악마가 산다는 소문을 냈다는 전설에서. 1966년부터 나온 대중 상표')]),
        dict(no='VALLE CENTRAL', name='카차포알 · 콜차과', color=VC, soft=CS_, line='카르메네르가 다 익는 따뜻한 내륙',
             desc='두 산맥 사이의 따뜻한 땅이라, 늦게 익는 카르메네르도 끝까지 기다릴 수 있음. 물을 머금는 점토의 페우모(카차포알)는 카르메네르로, 늙은 나무가 많은 아팔타(콜차과)는 진한 레드 블렌드로 유명. 두 계곡을 묶어 라펠 밸리라 부름.',
             wines=[('카르민 데 페우모', 'Carmín de Peumo', '페우모 점토의 카르메네르. 첫 빈티지 2003'),
                    ('클로 아팔타', 'Clos Apalta', '2005년산이 2008년 올해의 와인. 와인 스펙테이터 100대 와인 1위'),
                    ('몬테스 폴리', 'Montes Folly', '가장 가파른 비탈의 시라. 콜차과 아팔타, 2000년 출시'),
                    ('로스 바스코스', 'Los Vascos', '샤토 라피트의 로칠드가 가진 양조장. 1988년부터, 주로 카베르네 소비뇽')]),
        dict(no='VALLE CENTRAL', name='쿠리코 · 마울레', color=VC, soft=CS_, line='양 많은 평지와 되살아난 늙은 밭',
             desc='칠레에서 가장 넓은 대량 생산지. 그 한편에 비로만 키운 늙은 파이스와 카리냥 밭이 잊힌 채 남아 있었음. 2010년 생산자들이 이 카리냥을 살리려고 공동 상표 비뇨(VIGNO)를 만들면서 다시 눈길을 끎.',
             wines=[('만소 데 벨라스코', 'Manso de Velasco', '스페인의 토레스가 만든 레드. 쿠리코의 카베르네 소비뇽'),
                    ('비뇨', 'VIGNO', '늙은 카리냥의 공동 상표. 수령 30년 이상, 2010년 결성')]),
        dict(no='SUR', name='이타타 · 비오비오 · 마예코', color=SU, soft=CINFO['usa']['soft'], line='비로 키우는 남쪽의 산뜻한 와인',
             desc='한 해 비가 1,100 mm쯤인 이타타는 물을 대지 않아도 되는 땅. 오래된 파이스와 생소 밭이 부드럽고 가벼운 레드를 냄. 더 남쪽의 비오비오와 마예코는 서늘함을 찾아 피노 누아와 샤르도네, 리슬링을 새로 심은 곳.',
             wines=[('데 마르티노 비에하스 티나하스', 'De Martino Viejas Tinajas Cinsault', '흙 항아리에서 익힌 생소'),
                    ('솔데솔 샤르도네', 'SOLdeSOL Chardonnay', '남쪽 마예코의 샤르도네. 첫 와인 2000년')]),
    ]))
    b.append(chart('산지 표시의 네 단계', flow([('산지 표시', C, [('지역', '센트럴 밸리'), ('하위 지역', '라펠 밸리'), ('구역', '콜차과 밸리'), ('마을', '아팔타', 1)])]),
                   '예: 콜차과의 아팔타', '품종, 빈티지, 산지를 적으려면 법으로 각각 75% 이상. 수출용은 대부분 유럽의 기준인 85%에 맞춤.'))
    b.append('</section>')

    b.append(inside())

    return page(
        key='chile', title='칠레 와인 — 와인의 세계',
        search='칠레 와인 산지 지도와 18개 계곡, 태평양에서 안데스까지의 동서 단면, Costa·Entre Cordilleras·Andes 표기, 필록세라가 없는 이유, 카르메네르와 품종별 면적을 그림으로 정리. 알마비바, 돈 멜초, 비녜도 채드윅, 세냐, 클로 아팔타, 퍼플 엔젤 등 대표 와인의 품종 비율과 숙성 방식.',
        kicker=kicker('chile'), h1='안데스와 태평양 사이<br><em>칠레</em>',
        sub='남북으로 1,400 km가 넘게 이어지는 계곡들. 북쪽은 사막, 동쪽은 안데스, 서쪽은 찬 바다. '
            '<b>바다에 가까운지 산에 가까운지</b>가 와인의 성격을 좌우.',
        facts=[('840', '만 hl', '2025년 생산량.'), ('710', '만 hl', '2025년 수출량. <b>세계 4위</b>. 만든 와인의 대부분을 수출.'),
               ('11.1', '만 ha', '양조용 포도밭(2025).'), ('18', '개', '지도에 표시한 계곡. 여섯 산지 지역 소속.')],
        toc=[('map', '산지 지도', C), ('section', '동서 단면', AC), ('isolated', '자연 장벽', INK3), ('grapes', '품종', RED), ('valleys', '주요 계곡', SU), ('inside', '대표 와인', '#93344D')],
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
            ('Almaviva, 2024 빈티지 자료: 품종 비율, 18개월, 새 통 76%, 페우모의 카르메네르', 'https://www.almavivawinery.com/wp-content/uploads/2026/09/Almaviva_2024_eng.pdf'),
            ('Almaviva, 와인: 빈티지별 블렌드와 숙성', 'https://www.almavivawinery.com/the-wine'),
            ('Almaviva, 양조: 손 선별, 구획별 발효, 달걀흰자 청징', 'https://www.almavivawinery.com/winemaking'),
            ('Almaviva, 테루아: 65 ha, 해발 650 m, 1978년 식재', 'https://www.almavivawinery.com/terroir'),
            ('Don Melchor, 2022 빈티지 자료: 품종 비율, 125 ha, 15개월, 새 통 72%', 'https://donmelchor.com/wp-content/uploads/2025/01/TS-Don-Melchor-2022-ENG.pdf'),
            ('Berry Bros. & Rudd, 비녜도 채드윅 2021: 97·3, 22개월, 발효조', 'https://www.bbr.com/products-20218118725-2021-vinedo-chadwick-maipo-valley-chile'),
            ('Viñedo Chadwick, 지난 빈티지: 1999년산과 2020년산', 'https://vinedochadwick.cl/past-vintage'),
            ('Viñedo Chadwick, 포도밭: 1992년 15 ha, 폴로 경기장 자리', 'https://vinedochadwick.cl/route-vineyard'),
            ('Seña, 2023 빈티지 자료: 60·19·15·6, 18개월', 'https://www.sena.cl/tf/ENG/2023_sena.pdf'),
            ('Seña, 2021 빈티지 자료: 50·27·17·6', 'https://www.sena.cl/tf/ENG/2021_sena.pdf'),
            ('Hatch Mansfield(영국 수입사), 세냐 소개: 42 ha, 태평양에서 41 km, 1995년 합작', 'https://hatchmansfield.com/our-winemakers/sena/background'),
            ('Clos Apalta, 2022 빈티지: 68·22·10', 'https://www.closapalta.com/wine/clos-apalta/2022'),
            ('Clos Apalta, 2022 빈티지 자료: 발효조, 21개월, 새 통 73%', 'https://www.closapalta.com/ClosApalta/media/pdfs/ClosApalta_FT_2022_ENG.pdf'),
            ('Clos Apalta, 2020 빈티지 자료: 53 ha, 해발, 5~6주 침용, 무청징·무여과', 'https://www.closapalta.com/ClosApalta/media/pdfs/technicalsheets/closapalta/ClosApalta_FT_2020_ENG.pdf'),
            ('Viña Montes, 퍼플 엔젤 스무 번째 빈티지: 카르메네르 92%, 프티 베르도 8%, 새 통 70%', 'https://www.monteswines.com/purple-angel-20-vintage'),
            ('Liberty Wines(영국 수입사), 퍼플 엔젤: 두 농장, 손 수확, 저온 침용', 'https://www.libertywines.co.uk/our-portfolio/VM320-purple-angel-colchagua'),
            ('Liberty Wines(영국 수입사), 몬테스 폴리: 45도 비탈, 수확량, 18개월', 'https://www.libertywines.co.uk/our-portfolio/VM321-folly-apalta-vineyard-syrah'),
            ('Concha y Toro, 카르민 데 페우모: 밭, 토양, 15개월·새 통 91% 표기', 'https://conchaytoro.com/en/vinos/carmin-de-peumo/'),
            ('Concha y Toro, 카르민 데 페우모 2022 자료: 5월 수확, 13개월·새 통 75% 표기', 'https://conchaytoro.com/wp-content/uploads/2018/05/TS-Carmin-de-Peumo-2022_ENG-min.pdf'),
            ('Concha y Toro, 아멜리아 샤르도네 2022 자료: 송이째 압착, 12개월', 'https://conchaytoro.com/wp-content/uploads/2018/04/technical-sheet-amelia-chardonnay-2022-eng.pdf'),
            ('Concha y Toro, 아멜리아: 케브라다 세카 밭, 해발 190 m', 'https://conchaytoro.com/en/vinos/amelia/'),
            ('De Martino, 비에하스 티나하스 2024 자료: 생소 100%, 항아리 9개월', 'https://demartino.cl/wp-content/uploads/2026/06/DM_VT_TN_2024_ES.pdf'),
            ('Casillero del Diablo, 카베르네 소비뇽 레세르바: 산지 표기 센트럴 밸리', 'https://www.casillerodeldiablo.com/wine/reserva-cabernet-sauvignon/'),
            ('Decanter, 칠레의 카르메네르 30년: 1994년 11월의 발견, 보르도에서 사라진 까닭, 페우모와 아팔타', 'https://www.decanter.com/premium/carmenere-marks-30-years-in-chile-537326/'),
            ('위키백과(영어), 카르메네르: 메를로보다 2~3주 늦게 익음, 피망 향', 'https://en.wikipedia.org/wiki/Carm%C3%A9n%C3%A8re'),
            ('The Wine Society, 칠레 와인 안내: 리마리의 석회질과 바닷바람, 마이포의 자갈, 이타타의 강수량', 'https://www.thewinesociety.com/discover/explore/regional-guides/chilean-wine-ultimate-guide'),
            ('Decanter, 남미의 카베르네: 푸엔테 알토의 자갈 단구와 일교차', 'https://www.decanter.com/premium/great-cabernets-of-south-america-537824/'),
            ('Wine Spectator, 2024년 올해의 와인 돈 멜초 2021', 'https://top100.winespectator.com/2024/wine/wine-no-1-2/'),
            ('The Drinks Business, 에두아르도 채드윅과 베를린 시음회', 'https://www.thedrinksbusiness.com/2017/08/chadwick-i-did-the-berlin-tasting-out-of-desperation/'),
            ('Jancis Robinson, 데 마르티노 비에하스 티나하스: 2011년 새 오크통을 없앰, 항아리 양조', 'https://www.jancisrobinson.com/articles/de-martino-viejas-tinajas-cinsault-2012-itata'),
            ('Wine Anorak, 마울레의 비뇨: 지진 뒤에 심은 카리냥, 공동 상표의 규칙', 'https://wineanorak.com/2022/10/15/dry-farmed-chile-the-exciting-wines-of-the-south-1-vigno-in-maule/'),
        ],
        pager=country_pager('chile'))
