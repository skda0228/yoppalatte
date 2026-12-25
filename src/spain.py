"""스페인 — 산지 지도, 숙성 등급, 카바, 셰리."""
from lib import *

C = CINFO['spain']['c']
CS_ = CINFO['spain']['soft']
# 브라우저에서는 결과가 같음. lib.py를 고치면 이 줄은 삭제.

def sweet_lanes():
    """셰리와 포트의 당을 한 눈금 위아래에. 0~260 g/L. 값은 두 규정집."""
    M = 260
    X = lambda v: min(v, M) / M * 100

    def lane(segs):
        return '<div class="tr">' + ''.join(f'<i style="left:{X(a):.1f}%;width:{max(X(b) - X(a), 1.6):.1f}%;background:{c}"></i>' for a, b, c in segs) + '</div>'

    def lab(rows):
        o = ''
        for v, n, t, al in rows:
            pos = f'right:{100 - X(v):.1f}%' if al == 'r' else f'left:{X(v):.1f}%'
            o += f'<span class="{al}" style="{pos}"><b>{n}</b><small>{t}</small></span>'
        return f'<div class="lb">{o}</div>'
    sherry = lane([(0, 4, '#D9B93E'), (4, 115, '#F1DFC0'), (115, 140, '#A8714B'), (212, 260, '#5A3524')])
    port = lane([(17.5, 40, '#F0DADB'), (40, 65, '#E2BFC1'), (65, 85, '#D3A0A4'), (85, 130, '#B8686D'), (130, 260, '#8F3A44')])
    ax = '<div class="ax" aria-hidden="true">' + ''.join(f'<span style="left:{X(t):.1f}%">{t}{" g" if not t else ""}</span>' for t in (0, 50, 100, 150, 200)) + '</div>'
    return ('<div class="lanes" role="group" aria-label="1리터에 든 당. 셰리는 피노 등 다섯 가지가 4그램 이하, 미디엄 4~115, 크림 115~140, 페드로 히메네스 212그램 이상. '
            '포트는 엑스트라 드라이 17.5~40, 드라이 40~65, 세미 드라이 65~85, 스위트 85~130, 아주 단 라그리마 130그램 넘게.">'
            '<p><b>셰리</b><span>발효가 끝난 뒤 증류주</span></p>'
            + lab([(0, '피노 등 다섯', '4 이하', 'l'), (76, '미디엄', '4~115', 'c'), (127.5, '크림', '115~140', 'c'), (260, '페드로 히메네스', '212부터', 'r')])
            + sherry + ax + port
            + lab([(17.5, '엑스트라 드라이', '17.5~40', 'l'), (107.5, '스위트', '85~130', 'c'), (140, '라그리마', '130 넘게', 'l')])
            + '<p><b>포트</b><span>발효 도중 증류주</span></p></div>')


SWEET_WHY = ('<ul class="kls"><li><div class="kl say"><b>셰리: 나중에 더한 단맛</b><span>당이 다 발효된 뒤에 증류주를 부어, 피노부터 올로로소까지 다섯 가지가 드라이. 크림은 여기에 단 와인을 섞은 것. 페드로 히메네스는 햇볕에 말린 포도의 당이 진하게 남은 술.</span></div></li>'
             '<li><div class="kl say"><b>포트: 남겨 둔 단맛</b><span>발효 도중에 증류주를 부어 포도의 당이 남음. 일찍 멈출수록 단 술. 가장 드라이한 포트도 17.5 g은 남아 드라이 셰리의 네 배가 넘음.</span></div></li></ul>')


def region_map():
    R = [  # 번호, id, 이름, 색, 덧말
        (1, 'riasbaixas', '리아스 바이샤스', WHITE, '화이트 · 알바리뇨'),
        (2, 'ribeirasacra', '리베이라 사크라', RED, '레드 · 멘시아'),
        (3, 'bierzo', '비에르소', RED, '레드 · 멘시아'),
        (4, 'toro', '토로', RED, '레드 · 틴타 데 토로'),
        (5, 'rueda', '루에다', WHITE, '화이트 · 베르데호'),
        (6, 'ribera', '리베라 델 두에로', RED, '레드 · 틴토 피노'),
        (7, 'rioja', '리오하', RED, '레드 · 템프라니요'),
        (8, 'txakoli', '차콜리', WHITE, '화이트 · 온다라비 수리'),
        (9, 'navarra', '나바라', RED, '레드와 로사도 · 가르나차'),
        (10, 'aragon', '아라곤', RED, '레드 · 가르나차, 카리녜나'),
        (11, 'priorat', '프리오라트', RED, '레드 · 가르나차, 카리녜나'),
        (12, 'penedes', '페네데스', SPARK, '스파클링 · 카바'),
        (13, 'mancha', '라 만차', WHITE, '화이트 중심 · 아이렌'),
        (14, 'valdepenas', '발데페냐스', RED, '레드 · 센시벨'),
        (15, 'utiel', '우티엘 레케나', RED, '레드 · 보발'),
        (16, 'jumilla', '후미야 · 예클라 · 알리칸테', RED, '레드 · 모나스트렐'),
        (17, 'jerez', '헤레스', FORT, '주정강화 · 셰리'),
        (18, 'montilla', '몬티야 모릴레스 · 말라가', FORT, '주정강화와 스위트 · 페드로 히메네스, 모스카텔'),
    ]
    off = {'riasbaixas': (-15, 0), 'ribeirasacra': (0, 14), 'bierzo': (0, -14), 'toro': (-14, 4), 'rueda': (0, 14), 'txakoli': (0, -13),
           'priorat': (-13, 6), 'penedes': (14, 4), 'valdepenas': (0, 14), 'jerez': (-15, 0), 'montilla': (14, 0), 'utiel': (14, 0),
           'jumilla': (12, 8), 'navarra': (12, -6), 'rioja': (-4, 13)}
    adm = {k: '#FBFAF6' for k in GEO['spain']['admin']}
    svg = gmap('spain', admin=adm, regions=[(i, c) for _, i, _, c, _ in R],
               marks=[(n, INK, i, *off.get(i, (0, 0))) for n, i, *_ in R] + [(10, INK, (0.10, 42.05), 13, 0), (18, INK, (-4.40, 36.80), 13, 0)],
               labels=[(-3.70, 40.42, '마드리드', dict(size=10.5, weight=500, fill=INK2, anchor='middle')),
                       (-8.6, 39.7, '포르투갈', dict(size=11, weight=500, fill=INK3, anchor='middle', halo=False)),
                       (-9.3, 44.2, '대서양', dict(size=11, weight=500, fill='#7FA3B5', halo=False)),
                       (1.4, 39.6, '지중해', dict(size=11, weight=500, fill='#7FA3B5', halo=False))],
               extra='<circle cx="%.1f" cy="%.1f" r="2.2" fill="%s"/>' % (*pt('spain', -3.70, 40.20), INK2),
               aria='스페인 와인 산지 지도. 북쪽과 내륙 고원은 레드, 대서양 쪽과 루에다는 화이트, 카탈루냐는 카바, 남쪽 끝은 셰리.')
    half = len(R) // 2
    lists = ('<div class="g2 nl2">' + numlist([(n, c, name, sub) for n, _, name, c, sub in R[:half]])
             + numlist([(n, c, name, sub) for n, _, name, c, sub in R[half:]]) + '</div>')
    leg = legend([('레드 중심', RED), ('화이트 중심', WHITE), ('스파클링', SPARK), ('주정강화', FORT)])
    return mapbox(svg, below=leg + lists + '<p class="note">산지 모양과 위치는 대략의 표시. 아라곤은 카리녜나·캄포 데 보르하·칼라타유드·소몬타노를 묶은 것.</p>')


def solera():
    w, h = 566, 318
    rows = [('2차 크리아데라', '가장 어린 단', '#E9D48A'), ('1차 크리아데라', '가운데 단', '#D7AD55'), ('솔레라', '가장 오래된 단', '#B57B2B')]
    o = [f'<svg viewBox="0 0 {w} {h}" role="img" aria-label="솔레라 시스템. 맨 아래 통에서 일부를 병에 담고, 빈 만큼을 윗단의 어린 와인으로 보충.">',
         '<defs><marker id="so-a" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto">'
         f'<path d="M0,0 L10,5 L0,10 Z" fill="{INK2}"/></marker></defs>']
    x0, bw, bh, gap, nb = 142, 62, 44, 14, 4
    o.append(T(x0 + (bw + gap) * nb / 2 - gap / 2, 18, '새 와인(소브레타블라)은 맨 위에 채움', 13, 700, INK2, 'middle', False))
    o.append(f'<line x1="{x0 + (bw + gap) * nb / 2 - gap / 2}" y1="25" x2="{x0 + (bw + gap) * nb / 2 - gap / 2}" y2="44" stroke="{INK2}" stroke-width="1.6" marker-end="url(#so-a)"/>')
    for r, (name, sub, col) in enumerate(rows):
        y = 50 + r * 88
        o.append(T(x0 - 16, y + bh / 2 - 1, name, 13.5, 700, INK, 'end', False))
        o.append(T(x0 - 16, y + bh / 2 + 15, sub, 11.5, 500, INK3, 'end', False))
        for i in range(nb):
            x = x0 + i * (bw + gap)
            o.append(f'<rect x="{x}" y="{y}" width="{bw}" height="{bh}" rx="16" fill="{col}" stroke="#7A5520" stroke-width="1.2"/>')
            for hx in (x + 13, x + bw - 13):
                o.append(f'<line x1="{hx}" y1="{y + 2}" x2="{hx}" y2="{y + bh - 2}" stroke="#7A5520" stroke-width="1.6" opacity=".55"/>')
            if r < 2:
                o.append(f'<line x1="{x + bw / 2}" y1="{y + bh + 5}" x2="{x + bw / 2}" y2="{y + 82}" stroke="{INK2}" stroke-width="1.4" marker-end="url(#so-a)"/>')
        if r < 2:
            o.append(T(x0 + nb * (bw + gap) - 2, y + bh + 26, '일부만 아래로', 12, 500, INK3, 'start', False))
    ys = 50 + 2 * 88
    xe = x0 + nb * (bw + gap) - gap
    o.append(f'<line x1="{xe + 6}" y1="{ys + bh / 2}" x2="{xe + 44}" y2="{ys + bh / 2}" stroke="{INK}" stroke-width="2" marker-end="url(#so-a)"/>')
    o.append(T(xe + 6, ys + bh + 18, '병입(사카)', 13, 700, INK, 'start', False))
    o.append(T(xe - 4, ys + bh + 34, '통을 다 비우지 않음', 11.5, 500, INK3, 'start', False))
    o.append('</svg>')
    return ''.join(o)



def inside():
    """대표 와인의 병 속: 무슨 포도로 어떻게."""
    TE, TF, GR, MZ, GA, CS = '템프라니요', '틴토 피노', '그라시아노', '마수엘로', '가르나차', '카베르네 소비뇽'
    o = [sec('06', 'inside', '대표 와인: 왜 이름났고 왜 그 맛인가',
             '이름난 열여섯 병. 막대는 그 병에 섞은 품종의 비율이고, 해마다 달라 수확한 해를 함께 적음.')]
    o.append(subh('리오하', '템프라니요, 그리고 오래 묵히는 오크통'))
    o.append(bottles([
        dict(name='마르케스 데 리스칼 레세르바', en='Marqués de Riscal Reserva', place='리오하 DOCa',
             grapes=[(TE, 90, None, '90 이상'), (GR, 10, None, '10 이하')], basis='2021년산. 그라시아노는 10%를 넘지 않음',
             facts=[('명성', '1862년 리오하 와인을 처음 병에 담은 집(생산자 설명). 1895년 보르도 박람회에서 프랑스 밖 와인으로 처음 명예상을 받고, 그 상장을 라벨에 넣음. 이름이 나자 빈 병에 다른 와인을 채워 파는 가짜가 따라붙어, 뜯으면 티가 나게 병을 금빛 철망으로 쌈. 리오하의 표시가 된 그 철망을 이 집은 2024년에 벗김.'),
                    ('맛', '1970년대 이전에 심은 템프라니요를 미국산 오크통에서 2년 안팎, 병에서 1년 이상 익힘. 오래된 나무의 과일 맛에 통의 바닐라 향이 겹침.')]),
        dict(name='비냐 톤도니아 레세르바', en='R. López de Heredia Viña Tondonia Reserva', place='리오하 DOCa · 아로',
             grapes=[(TE, 75), (GA, 15), ('그라시아노 · 마수엘로', 10, '#5E2B4A')], basis='2012년산',
             facts=[('명성', '바꾸지 않아서 이름난 와인. 1877년 아로에 세운 양조장을 4대째 잇는 가족이 옛 방식을 그대로 지킴.'),
                    ('맛', '큰 나무통에서 발효하고, 새 통 없이 손질해 쓰는 헌 미국산 통에서 6년. 새 나무 향은 거의 배지 않고 천천히 익어, 힘이 있으면서도 모서리가 둥근 맛. 2012년산은 10년 만인 2022년에야 병에 담음.')]),
        dict(name='그란 레세르바 904', en='La Rioja Alta Gran Reserva 904', place='리오하 DOCa · 아로',
             grapes=[(TE, 90), (GR, 10)], basis='2016년산',
             facts=[('명성', '철도역이 있던 아로에 1890년 다섯 가문이 세운 라 리오하 알타의 간판. 이름은 1904년의 레세르바에서.'),
                    ('맛', '직접 만든 미국산 오크통에서 4년. 규정의 두 배를 두지만 통의 나이가 평균 4.5년이라, 새 통보다 나무 향이 덜 뱀. 여섯 달마다 촛불에 비춰 맑은 술만 옮겨 담아 앙금을 덜어 냄.')]),
        dict(name='임페리알 그란 레세르바', en='CVNE Imperial Gran Reserva', place='리오하 DOCa · 리오하 알타',
             grapes=[(TE, 85), (GR, 10), (MZ, 5)], basis='2018년산',
             facts=[('명성', '2004년산이 미국 잡지 와인 스펙테이터의 2013년 올해의 와인. 좋은 해에만 만드는 술.'),
                    ('맛', '작은 나무 발효조에서 발효하고 24개월을 통에서 보냄. 프랑스 오크 80%, 미국 오크 20%로 바닐라 향이 전통 리오하보다 옅은 쪽.')]),
        dict(name='카스티요 이가이 그란 레세르바 에스페시알', en='Marqués de Murrieta Castillo Ygay', place='리오하 DOCa · 이가이 농장',
             grapes=[(TE, 81), (MZ, 19)], basis='2012년산',
             facts=[('명성', '19세기에 보르도의 오크통 숙성을 리오하에 다시 들여온 루시아노 무리에타의 양조장. 그 농장에서 가장 높은 한 밭의 포도로만 만듦.'),
                    ('맛', '1950년에 심은 두 품종을 따로 익힘. 템프라니요는 미국산, 마수엘로(카리녜나의 리오하 이름)는 프랑스산 통에서 34개월씩. 섞은 뒤 콘크리트 탱크에서 20개월 더.')]),
    ], cols=3))

    o.append(subh('리베라 델 두에로 · 카탈루냐', '틴토 피노, 가르나차, 카베르네 소비뇽'))
    o.append(bottles([
        dict(name='베가 시실리아 우니코', en='Vega Sicilia Único', place='리베라 델 두에로 DO',
             grapes=[(TF, 96), (CS, 4)], basis='2016년산. 카베르네 소비뇽은 해마다 3~8%',
             facts=[('명성', '1864년 보르도에서 가져온 포도나무로 시작한 양조장. 다 익기 전에는 내놓지 않는 와인으로 이름을 얻음. 2024년에는 스페인 양조장으로 처음 고급 와인 거래소 리벡스의 순위 1위.'),
                    ('맛', '나무통에서 보통 6년, 병에서 4년. 작은 통과 2만 L 큰 통, 새 통과 헌 통을 옮겨 다니며 나무 향은 누그러지고 힘은 남음. 그래서 나오자마자 마시기 좋음.')]),
        dict(name='핑구스', en='Dominio de Pingus Pingus', place='리베라 델 두에로 DO · 라 오라',
             grapes=[(TF, 100)], basis='1995년산과 수입사 자료',
             facts=[('명성', '1995년 피터 시섹이 친구의 차고에서 만든 첫 빈티지가 며칠 만에 다 팔림. 한 해 약 500상자뿐인 귀한 와인으로, 리베라 델 두에로의 늙은 밭을 다시 보게 함.'),
                    ('맛', '1929년에 심은 나무라 1헥타르에서 와인 1,200 L쯤만 나오고, 그만큼 맛이 진하게 모임. 첫해에는 새 통에, 지금은 한 번 쓴 통에 18~24개월을 두어 나무 향을 줄임.')]),
        dict(name='레르미타', en='Álvaro Palacios L’Ermita', place='프리오라트 DOQ · 그라탈롭스',
             facts=[('명성', '버려지던 프리오라트를 고급 산지로 바꿔 놓은 와인. 첫 빈티지는 1993년. 1.44 ha 한 밭에서 한 해 500~1,800병만 나옴.'),
                    ('맛', '1910년과 1940년 무렵 점판암 비탈에 심은 가르나차 중심. 1헥타르에서 와인 500 L 안팎만 나와 맛이 진함. 새 작은 통에 18개월을 두던 것을 큰 통에서 12개월로 바꿔 밭의 맛을 앞세움.')]),
        dict(name='마스 라 플라나', en='Familia Torres Mas La Plana', place='페네데스 DO',
             grapes=[(CS, 100)], basis='2020년산',
             facts=[('명성', '1979년 파리에서 열린 와인 올림픽에서 1970년산이 우승(생산자 설명). 토착 품종의 나라에서 나온 카베르네 소비뇽.'),
                    ('맛', '1960~70년대에 심은 29 ha의 카베르네 소비뇽만 사용. 껍질과 15~25일 우려 색과 타닌을 얻고, 3분의 2가 새 통인 프랑스 오크통에서 18개월.')]),
    ], cols=4))
    o.append(subh('화이트와 카바', '알바리뇨, 베르데호, 병 속 2차 발효'))
    o.append(bottles([
        dict(name='파소 세뇨란스 알바리뇨', en='Pazo de Señoráns Albariño', place='리아스 바이샤스 DO · 발 도 살네스', kind=WHITE,
             grapes=[('알바리뇨', 100)], basis='2015년산',
             facts=[('명성', '흔히 어릴 때 마시는 알바리뇨를, 탱크에서 30개월 넘게 익힌 셀렉시온 데 아냐다까지 내는 양조장.'),
                    ('맛', '시렁에 올려 키운 포도를 16℃의 낮은 온도에서 발효해 향을 지킴. 신맛을 누그러뜨리는 젖산 발효를 막아 산도를 남기고, 효모 앙금 위에 4~5개월을 두어 맛에 두께를 더함. 오크통은 쓰지 않음.')]),
        dict(name='마르케스 데 리스칼 베르데호', en='Marqués de Riscal Verdejo', place='루에다 DO', kind=WHITE,
             facts=[('명성', '리오하의 리스칼이 1972년 루에다로 건너와 만든 화이트. 1980년 루에다가 공식 산지가 되는 데 앞장섬.'),
                    ('맛', '베르데호를 스테인리스 탱크에서 발효하고, 오크통 없이 앙금 위에 1~2개월만 둠. 풀과 회향 향의 산뜻함이 그대로 남음.')]),
        dict(name='프레시넷 코르돈 네그로 브뤼트', en='Freixenet Cordon Negro Brut', place='카바 DO', kind=SPARK,
             facts=[('명성', '1974년에 나온 검은 병으로 누구나 알아보는 카바.'),
                    ('맛', '파레야다, 마카베오, 사렐로 세 토착 청포도로 빚음. 병 속에서 카바의 최소 기간인 9개월만 익혀 신선한 맛이 앞섬. 당은 1 L에 9 g으로 드라이한 브뤼트.')]),
        dict(name='안나 데 코도르니우 블랑 드 블랑', en='Anna de Codorníu Blanc de Blancs Brut Reserva', place='카바 DO', kind=SPARK,
             grapes=[('샤르도네', 70), ('파레야다', 15), ('그 밖', 15, '#B9BEC4')], basis='시음 기사의 표기',
             facts=[('명성', '토착 포도로만 빚던 카바에 샴페인의 청포도 샤르도네를 처음 넣은 술. 생산자 설명으로 1984년의 일.'),
                    ('맛', '샤르도네가 70%, 토착 품종 파레야다가 15%. 레세르바 등급이라 병 속에서 18개월 넘게 익힘.')]),
    ], cols=4))
    o.append(subh('셰리', '증류주를 넣는 때와 익히는 곳'))
    o.append(bottles([
        dict(name='티오 페페', en='González Byass Tío Pepe', place='헤레스 DO · 피노', kind=FORT,
             grapes=[('팔로미노 피노', 100)], basis='생산자 자료',
             facts=[('명성', '1835년에 세운 곤살레스 비아스의 간판.'),
                    ('맛', '살짝 눌러 처음 흘러나온 즙만 쓰고, 증류주로 도수를 15.5%까지만 올려 플로르를 살림. 그 막 아래에서 공기를 피해 4년 넘게 익혀 옅고 가벼움. 남은 당은 1 L에 1 g뿐인 바싹 드라이한 맛.')]),
        dict(name='만사니야', en='Manzanilla · La Gitana 등', place='만사니야 산루카르 데 바라메다 DO', kind=FORT,
             grapes=[('팔로미노', 100, '#D9B25A')], basis='',
             facts=[('명성', '피노와 만드는 법은 같아도, 바닷가 산루카르에서 익힌 것만 쓸 수 있는 이름.'),
                    ('맛', '과달키비르강 어귀라 바다와 습지 덕에 온화하고 습함. 플로르가 잘 자라 공기를 막아 주니, 피노보다도 가볍고 짭짤함.')]),
        dict(name='페드로 히메네스', en='Pedro Ximénez · Noé, San Emilio 등', place='헤레스 DO · 단맛 셰리', kind=SWEET,
             grapes=[('페드로 히메네스', 100)], basis='',
             facts=[('명성', '포도의 이름이 곧 술의 이름인 가장 단 셰리.'),
                    ('맛', '다 익은 포도를 햇볕에 말려 당을 모으고, 증류주를 넣어 발효를 일찍 멈춤. 남은 당이 1 L에 212 g을 넘고, 공기와 만나며 익는 동안 색이 검어지고 건포도와 무화과 향이 짙어짐.')]),
    ], cols=3))
    o.append('<p class="note">증류주를 발효가 끝난 뒤에 넣으면 드라이한 피노, 도중에 넣으면 단 페드로 히메네스. 포트와 견준 그림은 와인의 세계 <a href="index.html#making-fortified">만드는 법</a>에.</p>')
    o.append('</section>')
    return ''.join(o)

def build():
    b = []
    b.append(sec('01', 'map', '산지 지도', '가운데는 해발 600 m가 넘는 건조한 고원(메세타).'))
    b.append(region_map())
    area = hbar([('카스티야라만차', 43.45, C), ('카스티야이레온', 8.48, '#DB8A62'), ('에스트레마두라', 7.48, '#DB8A62'), ('카탈루냐', 5.60, '#DB8A62'),
                 ('발렌시아', 5.53, '#DB8A62'), ('라 리오하', 4.70, '#DB8A62'), ('아라곤', 3.51, '#DB8A62'), ('갈리시아', 3.36, '#DB8A62')], d=2, lw='8.5em')
    dop = pyramid([('DOCa · 2개', '리오하와 프리오라트뿐.', C), ('DO · 70개', '원산지 명칭. 대부분의 이름난 산지.', '#DB8A62'),
                   ('Vino de Calidad · 7개', 'DO로 가기 전 단계.', '#E9B497'), ('Vino de la Tierra · 43개', '지역 표시(IGP).', '#F1D2C0'),
                   ('Vino', '산지 표시 없는 와인.', '#F7E7DD')], w=540, tier=46, aria='스페인 와인 등급')
    b.append('<div class="g2">'
             + chart('자치주별 포도밭', area, '만 ha', '전국 91만 ha의 47.6%가 카스티야라만차 한 곳에. 주의 넓이라 산지와는 다름. 리오하 산지(6.6만 ha)는 세 주에 걸쳐 라 리오하주보다 넓음.')
             + chart('원산지 등급', dop, '개수', '위의 세 단계(DOCa, DO, Vino de Calidad)에 단일 포도원의 Vino de Pago 27곳을 더한 106개가 EU의 원산지 보호 명칭(DOP).')
             + '</div></section>')

    # 02 숙성
    b.append(sec('02', 'aging', '라벨에 적는 것은 익힌 기간',
                 '스페인에서는 양조장이 와인을 익혀, 마실 때가 되면 내놓음.'))
    # (이름, 오크통 최소 개월, 전체 개월, 덧말) — 2003년 법 3조, 리오하·리베라 델 두에로 규정집
    ag = agerows([
        ('크리안사', 12, 24, ''), ('레세르바', 12, 36, ''), ('그란 레세르바', 24, 60, ''),
    ], 60, lw='7.5em', total='전체', rest='나머지(통·병)').replace('<span><b class="ag-no"></b>오크통 규정 없음</span>', '')
    b.append('<div class="g2">'
             + chart('레드 와인의 최소 숙성', ag, '리오하와 리베라 델 두에로 · 개월',
                     '2003년 법이 전국에 정했던 오크통 6, 12, 18개월은 폐지되고, 지금은 산지마다 규정집을 따름. '
                     '통도 작은 것만 인정해 리베라 델 두에로는 330 L까지, 리오하는 약 225 L. 화이트와 로사도는 기준이 더 짧음.')
             + '<div>'
             + box('크리안사보다 어린 와인', '숙성 없이 바로 내면 호벤(Joven), 오크통을 잠깐 거쳤지만 크리안사 기준에 못 미치면 로블레(Roble).')
             + box('숙성 등급은 품질 등급이 아님', '오래 익혔다는 뜻일 뿐, 어느 밭의 포도인지는 알 수 없음. 그래서 요즘은 밭이나 마을 이름을 앞세우는 생산자가 많고, '
                   '리오하도 2017년에 단일 포도밭(Viñedo Singular) 표시를 새로 만듦. 2019년에 84곳이 처음 인정받음.')
             + '</div></div></section>')

    # 03 산지
    b.append(sec('03', 'regions', '주요 산지', '바다와 높이가 맛을 가름.'))
    b.append(cards([
        dict(no='DOCa', name='리오하', color=C, soft=CS_, line='오크통에서 익힌 바닐라 향',
             desc='1870년대 프랑스 포도밭이 뿌리를 먹는 벌레 필록세라로 무너지자, 보르도 상인들이 아직 성한 리오하로 내려옴. 그들의 작은 오크통 숙성이 이 땅의 방식이 되고, 철도역이 있는 아로에 양조장이 모임. 톤도니아와 904, 임페리알이 모두 그 무렵 아로에서 시작.<br><br>미국산 오크통에서 오래 익혀 바닐라 향이 도는 템프라니요가 리오하의 전통. 1991년 스페인의 첫 최상위 등급(DOCa).',
             wines=[('마르케스 데 리스칼', 'Marqués de Riscal', '보르도가 먼저 알아본 리오하. 1895년 보르도 박람회에서 프랑스 밖 와인으로 처음 명예상'),
                    ('비냐 톤도니아', 'R. López de Heredia Viña Tondonia', '4대째 바꾸지 않은 옛 방식. 1877년 아로에 세운 양조장'),
                    ('그란 레세르바 904', 'La Rioja Alta Gran Reserva 904', '1904년의 레세르바에서 온 이름. 1890년 아로에 다섯 가문이 세운 양조장의 간판'),
                    ('임페리알 그란 레세르바', 'Cune(CVNE) Imperial Gran Reserva', '2004년산이 2013년 올해의 와인. 미국 잡지 와인 스펙테이터가 뽑음. 양조장은 1879년 설립')]),
        dict(no='DO', name='리베라 델 두에로', color=C, soft=CS_, line='높은 고원이 만든 진한 레드',
             desc='해발 720 m에서 1,000 m가 넘는 두에로강 고원. 한낮의 센 자외선에 껍질이 두꺼워져 색과 타닌이 짙어지고, 낮보다 20℃쯤 떨어지는 밤이 산도를 지킴. 그래서 같은 템프라니요라도 리오하보다 색이 짙고 힘이 있음. 여기서는 이 포도를 틴토 피노라 부르고, 레드에 75% 이상 넣도록 정함.',
             wines=[('베가 시실리아 우니코', 'Vega Sicilia Único', '10년을 익혀 내놓는 와인. 나무통에서 보통 6년, 병에서 4년'),
                    ('핑구스', 'Pingus', '첫해부터 다 팔린 와인. 1995년 피터 시섹(Peter Sisseck)이 친구의 차고에서 만듦'),
                    ('알리온', 'Alión', '베가 시실리아의 둘째 양조장. 1991년 리베라 델 두에로에 세움')]),
        dict(no='DOQ', name='프리오라트', color=C, soft=CS_, line='마른 점판암이 모아 준 진한 맛',
             desc='흙이 거의 없이 부서진 점판암(리코레야)뿐인 가파른 비탈. 뿌리는 물을 찾아 깊이 내려가고, 작은 포도알이 적게 열려 맛이 진하게 모임.<br><br>19세기에 15,000 ha이던 밭이 900 ha까지 줄었다가, 1980년대 말 알바로 팔라시오스를 비롯한 몇 사람의 손에 되살아남. 늙은 가르나차와 카리녜나의 농축된 레드로 이름을 얻어, 지금은 리오하와 함께 둘뿐인 최상위 등급(카탈루냐 말로 DOQ).',
             wines_title='대표 와인 · 생산자',
             wines=[('레르미타', 'Álvaro Palacios L’Ermita', '프리오라트를 세계에 알린 밭. 첫 빈티지 1993, 그라탈롭스의 가파른 비탈'),
                    ('스칼라 데이', 'Scala Dei', '높은 밭의 가르나차. 생산자 설명으로는 1194년부터 이어진 양조')]),
        dict(no='DO', name='리아스 바이샤스', color=WHITE, soft=SOFT[WHITE], line='비 많은 바닷가의 짭짤한 화이트',
             desc='한 해 비가 1,700 mm까지 내리는 대서양 바닷가. 습기에 상하지 않도록 포도나무를 시렁에 높이 올려 바람을 통하게 함. 심은 포도의 97%가 알이 작고 껍질이 두꺼운 알바리뇨. 산도가 높고 짭짤한 느낌이 있어 해산물과 잘 맞는 화이트.'),
        dict(no='DO', name='루에다', color=WHITE, soft=SOFT[WHITE], line='추운 밤이 지킨 베르데호의 신선함',
             desc='레드 산지에 둘러싸인 해발 600~800 m 고원. 여름은 덥고 마르지만 밤이 추워 청포도도 신선함을 잃지 않음. 토착 품종 베르데호에서 갓 벤 풀과 회향 향, 쌉쌀한 끝맛이 남.'),
        dict(no='DO', name='토로 · 비에르소', color=C, soft=CS_, line='이웃한 두 산지의 묵직함과 화사함',
             desc='같은 북서부 내륙이지만 포도가 달라 맛은 반대. 토로는 템프라니요의 지역형인 틴타 데 토로로 도수 높고 묵직한 레드를, 비에르소는 멘시아로 가볍고 화사한 레드를 냄.',
             wines=[('핀티아', 'Pintia', '베가 시실리아가 토로에 세운 양조장. 2001년')]),
        dict(no='DO', name='라 만차 · 발데페냐스', color=C, soft=CS_, line='마른 고원을 덮은 청포도 아이렌',
             desc='라 만차는 14.5만 ha로 스페인에서 가장 넓은 산지. 건조한 고원이라 나무를 띄엄띄엄 심음. 가장 많은 청포도 아이렌은 와인뿐 아니라 브랜디의 원료로도 쓰임. 남쪽의 발데페냐스는 레드가 중심이고, 템프라니요를 센시벨이라 부름.'),
        dict(no='DO', name='후미야 · 우티엘 레케나', color=C, soft=CS_, line='더운 남동부의 짙은 레드',
             desc='덥고 건조한 지중해 쪽이라 색이 짙은 적포도가 주인공. 후미야의 모나스트렐은 프랑스의 무르베드르와 같은 품종으로 묵직하고, 우티엘 레케나의 보발은 이 지역 토착 품종.'),
        dict(no='DO', name='나바라 · 아라곤', color=C, soft=CS_, line='가르나차의 고향',
             desc='프랑스에서 그르나슈라 부르는 가르나차는 아라곤에서 시작된 품종으로 봄. 고향답게 오래된 나무가 많아, 진하면서도 값 좋은 레드가 이름남. 나바라에서는 같은 포도로 분홍빛 로사도도 빚음.',
             wines_title='대표 생산자',
             wines=[('비냐스 델 베로', 'Viñas del Vero', '아라곤 소몬타노 DO. 1986년 설립, 곤살레스 비아스 소유')]),
    ]))
    b.append('</section>')

    # 04 카바
    b.append(sec('04', 'cava', '카바: 병 속에서 만드는 기포',
                 '카바는 샴페인과 같은 방식, 곧 병 속 2차 발효로 생산. 이름은 스페인 말로 동굴, 병을 재우던 지하 저장고. 샴페인은 샹파뉴의 이름이라 1970년 생산자들이 새로 정한 것. 포도와 기후가 달라 맛은 더 부드럽고, 병에서 보내는 최소 기간도 짧아 값이 가벼운 편. 대부분 카탈루냐 페네데스 일대에서 생산. 만드는 순서는 <a href="index.html#making-sparkling">그림</a>으로.'))
    cav = hbar([('카바 데 과르다', 9, '#B5B15A'), ('레세르바', 18, SPARK), ('그란 레세르바', 30, '#6F6C22'), ('파라헤 칼리피카도', 36, '#55521A')], unit='개월', lw='10em')
    b.append('<div class="g2">'
             + chart('효모와 함께 숙성하는 최소 기간', cav, '병 속',
                     '샴페인은 15개월부터. 맨 위의 파라헤 칼리피카도는 지정된 한 구획의 포도로만 만드는 카바.')
             + chart('카바의 품종', share([('마카베오', 36.5, '#B9942A'), ('사렐로', 26, '#D0B458'), ('파레야다', 19.2, '#E3D08F'), ('그 밖', 18.3, '#B9BEC4')], d=1),
                     '포도밭 면적 % · 2025', '세 토착 청포도가 역할을 나눔. 마카베오는 꽃과 레몬 향, 사렐로는 산도와 오래 가는 힘, 파레야다는 부드러움. 샤르도네와 피노 누아도 쓸 수 있음.')
             + '</div>')
    b.append(chart('이름으로 기억할 와인', '<div class="g2">'
                   + winelist([('코도르니우', 'Codorníu', '첫 카바를 만든 집. 생산자 설명으로는 1872년, 샴페인과 같은 방식으로'),
                               ('안나 데 코도르니우', 'Anna de Codorníu', '샤르도네를 쓴 첫 카바. 생산자 설명으로 1984년')], '카바')
                   + winelist([('마스 라 플라나', 'Familia Torres Mas La Plana', '1979년 파리의 와인 올림픽에서 우승한 페네데스의 카베르네 소비뇽. 첫 빈티지 1970')],
                              '같은 페네데스의 레드')
                   + '</div>', '페네데스 일대',
                   '우승은 생산자 설명. 프랑스 안내서 고 에 미요(Gault &amp; Millau)가 연 시음회. 그때의 이름은 그란 코로나스 에티케타 네그라(Gran Coronas Etiqueta Negra).'))
    b.append('</section>')

    # 05 셰리
    b.append(sec('05', 'sherry', '셰리: 강화하고 섞어서 숙성',
                 '발효가 끝난 와인에 포도 증류주를 넣은 술.'))
    sh = ranges([('피노 · 만사니야', 14, 17, '#E3CB6B', '14~17%'), ('아몬티야도', 16, 22, '#C98A2E', '16~22%'),
                 ('팔로 코르타도 · 올로로소', 17, 22, '#8A4A1F', '17~22%'), ('크림 · 페드로 히메네스', 15, 22, '#6B3418', '15~22%')],
                14, 23, [15, 17, 19, 21], '%', w=480, lw=118, aria='셰리 종류별 알코올 도수 범위')
    b.append(chart('셰리와 포트의 단맛', sweet_lanes() + SWEET_WHY, '1 L에 든 당, g · 왼쪽이 드라이, 오른쪽이 스위트',
                   id='sherry-sweet'))
    b.append(box('빈 통은 위스키로', '드라이한 올로로소도 오래 익으면 장미와 꿀, 호두 향이 늘어남. 이 술로 길들인 통에 위스키를 담으면 그 단 향이 옮겨 가는 것으로 보임. 셰리 통의 꿀맛이 설탕이 아닌 까닭은 <a href="../whisky/index.html#cask">위스키의 풍미</a>에.'))
    b.append('<div class="g2">'
             + chart('종류별 도수', sh, '다 익은 술의 알코올 % · 막대 색은 와인 색',
                     '증류주를 넣어 맞춘 15%, 17%가 아니라 다 익어 병에 담는 술의 도수. 아몬티야도와 팔로 코르타도는 두 길의 사이. 플로르 아래에서 시작해 공기와 만나며 끝남.')
             + chart('솔레라 시스템', solera(), '통을 단으로 쌓아 블렌딩',
                     '맨 아래 단이 솔레라, 그 위가 크리아데라. 한 번에 일부만 병에 담음.')
             + '</div>')
    sw = lambda c, n: f'<i class="sw" style="background:{c}"></i>{n}'
    b.append(table(['종류', '당(1 L)', '숙성 방식', '맛'], [
        [sw('#E3CB6B', '피노'), '4 g 이하', '효모 막(플로르) 아래에서', '드라이. 아몬드, 빵 반죽 향. 가벼움.'],
        [sw('#E8D27A', '만사니야'), '4 g 미만', '피노와 같지만 바닷가 산루카르에서', '드라이. 짭짤한 느낌.'],
        [sw('#C98A2E', '아몬티야도'), '4 g 이하', '플로르 아래에서 시작해 산화 숙성으로', '드라이. 헤이즐넛 향.'],
        [sw('#A8632A', '팔로 코르타도'), '4 g 이하', '플로르가 일찍 사라져 산화 숙성으로', '드라이. 향은 아몬티야도, 맛은 올로로소.'],
        [sw('#8A4A1F', '올로로소'), '4 g 이하', '처음부터 공기와 닿는 산화 숙성', '드라이. 호두, 가죽 향. 묵직함.'],
        [sw('#6B3418', '크림'), '115~140 g', '올로로소에 단 와인 블렌딩', '단맛.'],
        [sw('#3A1C10', '페드로 히메네스(PX)'), '212 g 이상', '햇볕에 말린 포도로 양조', '매우 강한 단맛. 건포도, 무화과 향.'],
    ], minw=620))
    b.append('<p class="note">여러 해가 섞이므로 나이는 평균으로 셈. VOS는 평균 20년, VORS는 평균 30년 넘게 익힌 셰리. 포도는 팔로미노가 거의 전부이고, 이웃한 몬티야 모릴레스만 페드로 히메네스. 세비야 근처 로마 무덤에서 나온 2천 년 된 화이트 와인도 무기질의 짜임이 이 두 산지의 와인에 가까움.</p>')
    b.append(chart('이름으로 기억할 셰리', '<div class="g2">'
                   + winelist([('티오 페페', 'González Byass Tío Pepe', '플로르 아래 4년 넘게 익힌 피노'),
                               ('이노센테', 'Valdespino Inocente', '발데스피노 양조장의 피노')], '피노')
                   + winelist([('라 히타나', 'La Gitana', '바닷가 산루카르의 만사니야. 양조장은 1792년 설립'),
                               ('라 기타', 'La Guita', '이노센테와 같은 그룹의 만사니야'),
                               ('루스타우', 'Bodegas Lustau', '셰리의 세 도시 모두에서 익히는 양조장')], '만사니야와 여러 종류')
                   + '</div>', '종류별 대표 상표',
                   '루스타우의 병은 종류마다 이름이 따로. 피노 하라나, 아몬티야도 에스쿠아드리야, 팔로 코르타도 페닌술라, '
                   '올로로소 엠페라트리스 에우헤니아, 페드로 히메네스 산 에밀리오.'))
    b.append('</section>')

    # 06 품종
    b.append(inside())

    b.append(sec('07', 'grapes', '품종과 다른 이름들', '템프라니요와 아이렌, 두 품종이 스페인 포도밭의 42%.'))
    gr = [('템프라니요', 19.51, RED), ('아이렌', 18.56, WHITE, '라 만차의 청포도'), ('가르나차 틴타', 5.92, RED), ('마카베오(비우라)', 5.69, WHITE), ('보발', 5.20, RED),
          ('가르나차 틴토레라', 4.28, RED, '과육까지 붉은 품종'), ('모나스트렐', 3.29, RED), ('베르데호', 2.52, WHITE), ('파르디나', 2.11, WHITE, '에스트레마두라'), ('카베르네 소비뇽', 1.66, RED)]
    b.append(chart('가장 넓게 심은 열 품종', hbar(gr, d=2, lw='10em'), '2024 · 만 ha', '빨강은 적포도, 금색은 청포도. 열 가운데 외국 품종은 카베르네 소비뇽 하나뿐.'))
    b.append(table(['스페인 이름', '지역에 따라', '다른 나라에서는'], [
        ['템프라니요', '틴토 피노(리베라 델 두에로) · 틴타 데 토로(토로) · 센시벨(라 만차) · 울 데 예브레(카탈루냐)', '포르투갈의 틴타 호리스, 아라고네스'],
        ['가르나차', '', '프랑스의 그르나슈, 사르데냐의 칸노나우'],
        ['모나스트렐', '', '프랑스의 무르베드르'],
        ['카리녜나', '마수엘로(리오하)', '프랑스의 카리냥'],
        ['마카베오', '비우라(리오하)', '프랑스 루시용의 마카뵈'],
        ['알바리뇨', '', '포르투갈의 알바리뉴'],
    ], minw=560))
    b.append('</section>')

    return page(
        key='spain', title='스페인 와인 — 와인의 세계',
        search='스페인 와인 산지 지도, 크리안사·레세르바·그란 레세르바 숙성 기간, 리오하와 리베라 델 두에로, 카바의 숙성 등급, 셰리의 종류와 솔레라 시스템, 템프라니요의 여러 이름을 그림으로 정리. 우니코, 톤도니아, 904, 핑구스, 레르미타, 티오 페페 등 대표 와인의 품종 비율과 숙성 방식.',
        kicker=kicker('spain'), h1='세계에서 가장 넓은 포도밭<br><em>스페인</em>',
        sub='건조한 고원에 나무를 띄엄띄엄 심어, 포도밭은 세계에서 가장 넓어도 생산량은 3위. '
            '스페인 와인은 <b>얼마나 오래 숙성했는지</b>를 라벨에 표기.',
        facts=[('91.9', '만 ha', '포도밭 면적. <b>세계 1위</b>.'), ('2,870', '만 hl', '2025년 생산량. 세계 3위.'),
               ('1,960', '만 hl', '2025년 수출량. 57%가 병에 담지 않은 벌크.'), ('106', '개', 'DOP 수. 그중 최상위 DOCa는 2개.')],
        toc=[('map', '산지 지도', C), ('aging', '숙성 등급', RED), ('regions', '주요 산지', '#DB8A62'), ('cava', '카바', SPARK),
             ('sherry', '셰리', FORT), ('inside', '대표 와인', '#93344D'), ('grapes', '품종', WHITE)],
        body=''.join(b),
        sources=[
            ('OIV, State of the World Wine Sector in 2025: 면적·생산·수출', 'https://www.oiv.int/sites/default/files/2026-05/OIV-State_of_the_World_Wine_Sector_in_2025.pdf'),
            ('스페인 농수산식품부(MAPA): DOP·IGP 개수, 자치주별 면적, 품종별 면적(2024)', 'https://www.mapa.gob.es/'),
            ('스페인 관보(BOE): 포도·와인법(Ley 24/2003) 현행 통합본. 숙성 기준을 담았던 3조는 폐지(Derogado)로 표시', 'https://www.boe.es/buscar/pdf/2003/BOE-A-2003-13864-consolidado.pdf'),
            ('WIPO Lex 게재본: 포도·와인법(Ley 24/2003) 2003년 원문. 3조의 크리안사·레세르바·그란 레세르바 기준, 오크통 최대 330 L', 'https://www.wipo.int/wipolex/en/text/220887'),
            ('Consejo Regulador DOCa Rioja: 숙성 기준, 면적, 세 구역', 'https://www.riojawine.com/'),
            ('Consejo Regulador DO Ribera del Duero: 숙성 기준, 품종 비율', 'https://www.riberadelduero.es/'),
            ('DO Cava: 숙성 등급, 품종별 면적, 출하량(2025)', 'https://www.cava.wine/'),
            ('Consejo Regulador Jerez-Xérès-Sherry: 종류별 도수, 솔레라, VOS·VORS', 'https://www.sherry.wine/'),
            ('Consejo Regulador DO Rías Baixas: 면적, 알바리뇨 비율', 'https://doriasbaixas.com/'),
            ('Consejo Regulador DOCa Rioja: 현행 규정집(크리안사·레세르바·그란 레세르바의 오크통과 병 숙성 기간)', 'https://riojawine.com/wp-content/uploads/2023/07/pliego-de-condiciones-de-la-doca-rioja-en-vigor.pdf'),
            ('스페인 농수산식품부(MAPA): DOCa 리오하 규정집(오크통 약 225 L, 오크 조각 금지, 마을과 구역 이름 표기)', 'https://mapa.gob.es/es/alimentacion/temas/calidad-diferenciada/pliegodecondicionesdocariojamodificado_tcm30-680343.pdf'),
            ('Consejo Regulador DO Ribera del Duero: 규정집(크리안사 24개월 중 오크통 12개월, 레세르바 36개월 중 12개월)', 'https://riberadelduero.es/sites/default/files/2020-12/PLIEGO%20DE%20CONDICIONES%20DOP%20RIBERA%20DEL%20DUERO_DOUE%2006-03-20.pdf'),
            ('스페인 농수산식품부(MAPA): DO 리베라 델 두에로 규정집 2023년판(그란 레세르바 60개월 중 오크통 24개월, 오크통 최대 330 L)', 'https://www.mapa.gob.es/es/alimentacion/temas/calidad-diferenciada/ribera_del_duero_2023_07_31_tcm30-210154.pdf'),
            ('스페인 농수산식품부(MAPA) 보도자료: 리오하 단일 포도밭 84곳 인정(2019년 7월 30일), 2017년 범주 신설', 'https://www.mapa.gob.es/en/prensa/ultimas-noticias/detalle_noticias/-el-ministerio-de-agricultura--pesca-y-alimentacion-reconoce-84-vinedos-singulares-dentro-de-la-denominacion-de-origen-calificada-rioja-/3549f44d-726a-4cef-a9ef-113e3aaeb472'),
            ('Consejo Regulador DOCa Rioja 소식지 96호(2017년 12월): 구역과 마을 이름 표기 정비, 단일 포도밭 표시', 'https://riojawine.com/wp-content/uploads/2018/09/boletin_Consejo_96.pdf'),
            ('Marqués de Riscal: 연혁(1858년 설립, 1895년 보르도 박람회 명예상)', 'https://www.marquesderiscal.com/en/our-history'),
            ('Decanter: 로페스 데 에레디아와 비냐 톤도니아(1877년 아로, 밭 100 ha 남짓, 미국산 오크통 6년)', 'https://www.decanter.com/premium/spanish-icons-lopez-de-heredia-vina-tondonia-550873'),
            ('La Rioja Alta: 연혁(1890년 아로 역 지구, 그란 레세르바 904의 이름)', 'https://riojalta.com/history'),
            ('Wine Spectator: 2013년 100대 와인 1위 쿠네 임페리알 그란 레세르바 2004(1879년 설립)', 'https://top100.winespectator.com/2013/wine/1-cune/'),
            ('Vega Sicilia: 우니코 소개(나무통 6년, 병 4년)', 'https://www.temposvegasicilia.com/en/wine/234/unico'),
            ('Vega Sicilia: 역사(토로의 핀티아, 알리온)', 'https://www.temposvegasicilia.com/en/presentation/history'),
            ('Spanish Wine Lover: 베가 시실리아 계열 양조장(알리온 1991, 핀티아 2001)', 'https://spanishwinelover.com/108-winerie-bodegas'),
            ('Decanter: 핑구스 1995(첫 빈티지, 틴토 피노 100%)', 'https://www.decanter.com/learn/wine-legend-pingus-1995-354163/'),
            ('Decanter: 알바로 팔라시오스 레르미타 1993(첫 빈티지, 가르나차 중심)', 'https://www.decanter.com/wine-news/alvaro-palacios-lermita-1993-299678/'),
            ('Cellers de Scala Dei: 프리오라트의 양조장 소개', 'https://cellersdescaladei.com/'),
            ('González Byass: 계열 양조장 소개(비냐스 델 베로, 소몬타노 DO, 1986년 설립)', 'https://www.gonzalezbyass.com/es/bodegas-marcas'),
            ('Raventós Codorníu: 역사(1872년 첫 카바, 1984년 안나 데 코도르니우)', 'https://raventoscodorniu.com/en/nuestra-historia/'),
            ('Familia Torres: 마스 라 플라나(1970 빈티지, 1979년 파리 와인 올림픽)', 'https://www.torres.es/en/blog/wine-planet/familia-torres-red-wines-essential-classics'),
            ('Familia Torres: 마스 라 플라나 와인 소개(페네데스 DO, 카베르네 소비뇽)', 'https://www.torres.es/en/wines/familia-torres/mas-la-plana'),
            ('González Byass: 티오 페페(팔로미노 피노 100%, 플로르 아래 평균 4~5년)', 'https://www.gonzalezbyass.com/es/bodegas-marcas/tio-pepe-1'),
            ('Consejo Regulador Jerez-Xérès-Sherry: 티오 페페 양조장 소개(1835년 설립)', 'https://www.sherry.wine/sherry-wine/bodegas/bodegas-tio-pepe'),
            ('Consejo Regulador Jerez-Xérès-Sherry: 보데가스 이달고 라 히타나(만사니야 라 히타나, 1792년 설립)', 'https://www.sherry.wine/sherry-wine/bodegas/bodegas-hidalgo-la-gitana'),
            ('Consejo Regulador Jerez-Xérès-Sherry: 보데가스 루스타우(세 도시의 숙성, 종류별 상표)', 'https://www.sherry.wine/sherry-wine/bodegas/bodegas-lustau'),
            ('Consejo Regulador Jerez-Xérès-Sherry: 호세 에스테베스 그룹(발데스피노 이노센테, 라 기타)', 'https://www.sherry.wine/sherry-wine/bodegas/bodegas-real-tesoro-valdespino-y-bodegas-la-guita'),
            ('Consejo Regulador Jerez-Xérès-Sherry: 양조장 명단(바르바디요, 오스보르네)', 'https://www.sherry.wine/sherry-wine/bodegas/bodegas-listing'),
            ('Marqués de Riscal: 레세르바 2021 자료(그라시아노 10% 이하, 미국산 오크, 병 1년 이상)', 'https://www.marquesderiscal.com/public/Attachment/2026/8/marqusderiscalreserva2021_eng.pdf'),
            ('Berry Bros. & Rudd: 비냐 톤도니아 레세르바 2012(품종 75·15·10, 통갈이와 청징 메모)', 'https://www.bbr.com/products-20121152566-2012-vina-tondonia-tinto-reserva-bodegas-r-lopez-de-heredia-rioja-spain'),
            ('Decanter: 로페스 데 에레디아 양조장(나무 발효조 72개, 새 통 없음, 통 장인)', 'https://www.decanter.com/premium/r-lopez-de-heredia-profiling-the-iconic-rioja-bodega-454152'),
            ('La Rioja Alta: 그란 레세르바 904 2016 자료(90·10, 미국산 오크 4년, 2021년 5월 병입)', 'https://www.riojalta.com/media/I_Gran_Reserva_904-2016.pdf'),
            ('La Rioja Alta: 만드는 법(직접 만드는 통, 촛불 통갈이)', 'https://riojalta.com/en/la-rioja-alta-group/making'),
            ('CVNE: 임페리알 그란 레세르바 2018 자료(85·10·5, 24개월, 프랑스 80·미국 20)', 'https://cvne.com/wp-content/uploads/2021/03/IMPERIAL-GRAN-RVA-18-ESP.pdf'),
            ('Marqués de Murrieta: 카스티요 이가이 2012 자료(81·19, 34개월, 콘크리트 20개월)', 'https://cdn.shopify.com/s/files/1/0413/0232/7459/files/Wine_Sheet_-_Castillo_Ygay_2012_8d37537b-f066-4fde-a41f-9deebf4a1e43.pdf'),
            ('Decanter: 베가 시실리아 우니코(스페인의 아이콘)', 'https://www.decanter.com/premium/spanish-icons-vega-sicilia-unico-550308/'),
            ('Rare Wine Co.(미국 수입사): 핑구스 자료(1929년 식재 두 구획, 한 번 쓴 통 18~24개월)', 'https://www.rarewineco.com/media/183280/pingus-tech-sheet.pdf'),
            ('Decanter: 도미니오 데 핑구스(스페인의 아이콘)', 'https://www.decanter.com/premium/spanish-icons-dominio-de-pingus-pingus-550672'),
            ('Decanter: 알바로 팔라시오스 레르미타(1.44 ha, 푸드르 12개월, 송이째 55%)', 'https://www.decanter.com/premium/spanish-icons-alvaro-palacios-lermita-550385'),
            ('Familia Torres: 마스 라 플라나 2020 자료(카베르네 소비뇽 100%, 18개월, 새 통 67.5%)', 'https://www.torres.es/sites/default/files/2026-07/Familia_Torres_Mas_La_Plana__2020_p_ENG%20%281%29.pdf'),
            ('Rías Baixas Wines: 파소 세뇨란스 알바리뇨(알바리뇨 100%, 16℃ 발효)', 'https://www.riasbaixaswines.com/?p=9680'),
            ('European Cellars(미국 수입사): 파소 데 세뇨란스(스테인리스, 앙금 숙성, 페르골라)', 'https://www.europeancellars.com/producer/pazo-de-senorans/'),
            ('Spanish Wine Lover: 파소 세뇨란스(셀렉시온 데 아냐다 30개월)', 'https://spanishwinelover.com/winerie/pazo-senorans'),
            ('Marqués de Riscal: 베르데호 오가닉 2025 자료(유기농 220 ha, 스테인리스, 앙금 1~2개월)', 'https://www.marquesderiscal.com/public/Attachment/2026/8/marqusderiscalverdejoorganic2025en.pdf'),
            ('Freixenet: 코르돈 네그로 브뤼트(세 토착 품종, 9개월, 브뤼트 9 g/L)', 'https://freixenet.com/our-products/spanish-classics/cordon-negro-brut'),
            ('Freixenet: 연표(1974년 코르돈 네그로)', 'https://freixenet.com/us/our-story-timeline'),
            ('Decanter: 안나 데 코도르니우 블랑 드 블랑(샤르도네 70%, 파레야다 15%)', 'https://www.decanter.com/wine-reviews/spain/catalonia/codorniu-anna-blanc-de-blancs-brut-reserva-cava-31944'),
            ('D.O. Cava: 등급과 최소 숙성 기간', 'https://www.cava.wine/en/categories-types/'),
            ('González Byass: 티오 페페 자료(팔로미노 피노 100%, 15.5% 강화, 최소 4년)', 'https://www.tiopepe.com/sites/default/files/2020-01/Ficha%20TioPepe.pdf'),
            ('Consejo Regulador Jerez-Xérès-Sherry: 피노(15%로 강화, 2년 이상)', 'https://www.sherry.wine/sherry-wine/dry-sherry-wines/fino'),
            ('Consejo Regulador Jerez-Xérès-Sherry: 만사니야(산루카르에서만 숙성)', 'https://www.sherry.wine/sherry-wine/dry-sherry-wines/manzanilla'),
            ('Consejo Regulador Jerez-Xérès-Sherry: 페드로 히메네스(햇볕에 말린 포도, 212 g/L 초과)', 'https://www.sherry.wine/sherry-wine/naturally-sweet-sherry-wine/pedro-ximenez'),
            ('Foods & Wines from Spain: 아로 역 지구(1863년 철도, 필록세라와 프랑스 상인, 오크통 숙성)', 'https://www.foodswinesfromspain.com/en/wine/articles/2019/july/haro-rioja-station-district'),
            ('위키백과(영어): 리오하 와인의 역사(보르도 상인, 루시아노 무리에타의 오크통)', 'https://en.wikipedia.org/wiki/History_of_Rioja_wine'),
            ('DO Ribera del Duero: 고도와 일교차, 자외선과 껍질', 'https://riberadelduero.es/uk/en/communication-and-branding/taking-winemaking-extreme'),
            ('Decanter: 프리오라트(점판암, 낮은 수확량, 1980년대 말의 부흥)', 'https://www.decanter.com/features/priorat-247387/'),
            ('Decanter: 리아스 바이샤스(비, 시렁, 알바리뇨의 두꺼운 껍질)', 'https://www.decanter.com/sponsored/rias-baixas-10-facts-to-know-488116/'),
            ('Decanter: 루에다(고도, 일교차, 베르데호의 맛)', 'https://www.decanter.com/sponsored/rueda-10-facts-to-know-489784/'),
            ('Wine Folly: 카바(세 품종의 역할)', 'https://winefolly.com/deep-dive/what-is-cava/'),
        ],
        pager=country_pager('spain'))
