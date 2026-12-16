"""스페인 — 산지 지도, 숙성 등급, 카바, 셰리."""
from lib import *

C = CINFO['spain']['c']
CS_ = CINFO['spain']['soft']
# 브라우저에서는 결과가 같음. lib.py를 고치면 이 줄은 삭제.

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


def build():
    b = []
    b.append(sec('01', 'map', '산지 지도', '가운데는 해발 600 m가 넘는 건조한 고원(메세타). 북서쪽은 비가 많은 대서양, 동쪽은 지중해, 남쪽 끝은 셰리의 땅.'))
    b.append(region_map())
    area = hbar([('카스티야라만차', 43.45, C), ('카스티야이레온', 8.48, '#DB8A62'), ('에스트레마두라', 7.48, '#DB8A62'), ('카탈루냐', 5.60, '#DB8A62'),
                 ('발렌시아', 5.53, '#DB8A62'), ('라 리오하', 4.70, '#DB8A62'), ('아라곤', 3.51, '#DB8A62'), ('갈리시아', 3.36, '#DB8A62')], d=2, lw='8.5em')
    dop = pyramid([('DOCa · 2개', '리오하와 프리오라트뿐.', C), ('DO · 70개', '원산지 명칭. 대부분의 이름난 산지.', '#DB8A62'),
                   ('Vino de Calidad · 7개', 'DO로 가기 전 단계.', '#E9B497'), ('Vino de la Tierra · 43개', '지역 표시(IGP).', '#F1D2C0'),
                   ('Vino', '산지 표시 없는 와인.', '#F7E7DD')], w=540, tier=46, aria='스페인 와인 등급')
    b.append('<div class="g2">'
             + chart('자치주별 포도밭', area, '만 ha', '전국 91만 ha 가운데 47.6%가 카스티야라만차 한 곳에 집중. 스페인 농수산식품부 집계.')
             + chart('원산지 등급', dop, '개수', '이와 별도로 단일 포도원에 주는 Vino de Pago가 27곳. DOCa·DO·Pago·Vino de Calidad를 합친 DOP는 106개.')
             + '</div></section>')

    # 02 숙성
    b.append(sec('02', 'aging', '숙성 기간이 곧 등급',
                 '스페인 레드의 라벨에는 크리안사, 레세르바, 그란 레세르바를 표기. 얼마나 오래 숙성하고 그중 얼마를 오크통에서 보냈는지를 알리는 말. '
                 '전국 기준은 2003년 포도·와인법이 정했던 수치이고, 오늘날은 산지마다 자체 규정집이 기준.'))
    # (이름, 오크통 최소 개월, 전체 개월, 덧말) — 2003년 법 3조, 리오하·리베라 델 두에로 규정집
    ag = agerows([
        ('크리안사', 6, 24, '2003년 법의 전국 기준'), ('크리안사', 12, 24, '리오하 · 리베라 델 두에로'),
        ('레세르바', 12, 36, '2003년 법의 전국 기준'), ('레세르바', 12, 36, '리오하 · 리베라 델 두에로'),
        ('그란 레세르바', 18, 60, '2003년 법의 전국 기준'), ('그란 레세르바', 24, 60, '리오하 · 리베라 델 두에로'),
    ], 60, lw='10.5em', total='전체', rest='나머지(통·병)').replace('<span><b class="ag-no"></b>오크통 규정 없음</span>', '')
    b.append('<div class="g2">'
             + chart('레드 와인의 최소 숙성', ag, '오크통과 전체 · 개월',
                     '전국 기준은 2003년 포도·와인법(Ley 24/2003) 3조가 정했던 수치. 스페인 관보(BOE)의 현행 통합본은 이 조항을 폐지(Derogado)로 표시하므로, '
                     '지금은 산지마다 자체 규정집(pliego de condiciones)이 기준. '
                     '오크통은 작은 통(barrica)이어야 하고 최대 용량은 2003년 법과 리베라 델 두에로가 330 L, 리오하는 약 225 L. 리오하 규정은 오크 조각 사용 금지. '
                     '리오하는 레세르바에 병 숙성 6개월, 그란 레세르바에 병 숙성 24개월을 따로 요구하고, 크리안사는 2년 가운데 1년 이상 오크통. '
                     '화이트와 로사도는 기준이 더 짧음.')
             + '<div>'
             + chart('라벨에서 읽는 법', '<ul class="terms"><li><b>Joven</b>숙성 규정 없이 바로 내는 어린 와인.</li>'
                     '<li><b>Roble</b>오크통을 잠깐 거쳤지만 크리안사 기준에는 미달.</li>'
                     '<li><b>Crianza</b>2년 숙성. 매일 마시기 좋은 가격대.</li>'
                     '<li><b>Reserva</b>3년 숙성.</li>'
                     '<li><b>Gran Reserva</b>5년 숙성. 보통 작황이 뛰어난 해에만 생산.</li></ul>', '어린 것에서 오래된 것 순')
             + box('숙성 등급은 품질 등급이 아님', '오래 숙성했다는 뜻일 뿐. 요즘은 이 말을 쓰지 않고 밭이나 마을 이름을 앞세우는 생산자도 많음. '
                   '리오하는 2017년에 단일 포도밭(Viñedo Singular) 범주를 신설하고 마을과 구역 이름 표기 규정을 정비. '
                   '첫 84개 단일 포도밭은 2019년 7월 30일 농수산식품부가 인정.')
             + '</div></div></section>')

    # 03 산지
    b.append(sec('03', 'regions', '주요 산지', '템프라니요가 중심이지만, 지역마다 이름도 스타일도 다름.'))
    b.append(cards([
        dict(no='DOCA', name='리오하', color=C, soft=CS_, line='스페인의 대표 레드',
             spec=[('품종', '템프라니요, 가르나차'), ('면적', '6.6만 ha')],
             desc='에브로강을 따라 리오하 알타, 리오하 알라베사, 리오하 오리엔탈 세 구역으로 구분. 1991년 스페인의 첫 DOCa로 지정. '
                  '미국산 오크통에서 오래 숙성한 바닐라 향이 전통 스타일.',
             wines=[('마르케스 데 리스칼', 'Marqués de Riscal', '1858년 설립. 생산자 연표로는 1895년 보르도 박람회에서 프랑스 밖 와인으로 처음 명예상 수상'),
                    ('비냐 톤도니아', 'R. López de Heredia Viña Tondonia', '1877년 아로에 세운 양조장. 에브로강 굽이의 100 ha 남짓한 밭, 2012 레세르바는 미국산 오크통 6년'),
                    ('그란 레세르바 904', 'La Rioja Alta Gran Reserva 904', '1890년 아로 역 지구에서 다섯 가문이 설립. 1904년 레세르바에서 이어진 이름'),
                    ('임페리알 그란 레세르바', 'Cune(CVNE) Imperial Gran Reserva', '1879년 설립. 2004년산이 2013년 와인 스펙테이터 올해의 와인')]),
        dict(no='DO', name='리베라 델 두에로', color=C, soft=CS_, line='고원의 진한 템프라니요',
             spec=[('품종', '틴토 피노 75% 이상'), ('지형', '두에로강 고원')],
             desc='템프라니요를 여기서는 틴토 피노라 부름. 낮과 밤의 기온 차가 커서 리오하보다 색이 짙고 힘이 있음.',
             wines=[('베가 시실리아 우니코', 'Vega Sicilia Único', '틴토 피노에 카베르네 소비뇽. 보통 나무통 6년, 병 4년 뒤 출시'),
                    ('핑구스', 'Pingus', '피터 시섹(Peter Sisseck)의 틴토 피노 100%. 첫 빈티지 1995'),
                    ('알리온', 'Alión', '베가 시실리아의 두 번째 리베라 델 두에로 양조장. 1991년')]),
        dict(no='DOQ', name='프리오라트', color=C, soft=CS_, line='점판암 비탈',
             spec=[('품종', '가르나차, 카리녜나'), ('토양', '이코레야(점판암)')],
             desc='카탈루냐의 가파른 계단식 밭. 오래된 나무에서 수확량이 적고 농축된 레드를 생산. 리오하와 함께 둘뿐인 최상위 등급 산지. 카탈루냐어로는 DOQ로 표기.',
             wines_title='대표 와인 · 생산자',
             wines=[('레르미타', 'Álvaro Palacios L’Ermita', '가르나차 중심. 첫 빈티지 1993, 그라탈롭스 근처 급경사 밭'),
                    ('스칼라 데이', 'Scala Dei', '고지대 가르나차. 생산자 설명으로는 1194년부터 이어진 양조')]),
        dict(no='DO', name='리아스 바이샤스', color=WHITE, soft=SOFT[WHITE], line='대서양의 알바리뇨',
             spec=[('품종', '알바리뇨 97%'), ('면적', '4,848 ha')],
             desc='비가 많은 갈리시아 해안. 산도가 높고 짭짤한 느낌이 있어 해산물과 잘 맞는 화이트.'),
        dict(no='DO', name='루에다', color=WHITE, soft=SOFT[WHITE], line='베르데호',
             spec=[('품종', '베르데호'), ('이웃', '토로, 리베라 델 두에로')],
             desc='레드 산지에 둘러싸인 화이트 산지. 풀 향과 쌉쌀한 끝맛이 있는 산뜻한 화이트 생산.'),
        dict(no='DO', name='토로 · 비에르소', color=C, soft=CS_, line='북서부 내륙의 레드',
             spec=[('토로', '틴타 데 토로'), ('비에르소', '멘시아')],
             desc='토로는 템프라니요의 지역형 품종으로 도수 높고 묵직한 레드 생산. 비에르소의 멘시아는 가볍고 화사한 향.',
             wines=[('핀티아', 'Pintia', '베가 시실리아가 토로에 세운 양조장. 2001년')]),
        dict(no='DO', name='라 만차 · 발데페냐스', color=C, soft=CS_, line='가장 넓은 산지',
             spec=[('라 만차 DO', '14.5만 ha'), ('품종', '아이렌, 센시벨')],
             desc='건조한 고원이라 포도나무를 띄엄띄엄 식재. 청포도 아이렌은 브랜디 원료로도 많이 사용. 센시벨은 템프라니요의 이곳 이름.'),
        dict(no='DO', name='후미야 · 우티엘 레케나', color=C, soft=CS_, line='지중해 쪽 레드',
             spec=[('후미야', '모나스트렐'), ('우티엘 레케나', '보발')],
             desc='덥고 건조한 남동부. 모나스트렐은 프랑스의 무르베드르와 같은 품종으로 색이 짙고 묵직함. 보발은 이 지역 토착 품종.'),
        dict(no='DO', name='나바라 · 아라곤', color=C, soft=CS_, line='가르나차의 고향',
             spec=[('나바라', '로사도, 레드'), ('아라곤', '카리녜나, 캄포 데 보르하')],
             desc='가르나차(그르나슈)는 아라곤에서 시작된 품종으로 봄. 오래된 나무의 가르나차로 만든 값 좋은 레드가 많음.',
             wines_title='대표 생산자',
             wines=[('비냐스 델 베로', 'Viñas del Vero', '아라곤 소몬타노 DO. 1986년 설립, 곤살레스 비아스 소유')]),
    ]))
    b.append('</section>')

    # 04 카바
    b.append(sec('04', 'cava', '카바: 병 속에서 만드는 기포',
                 '카바는 샴페인과 같은 방식, 곧 병 속 2차 발효로 생산. 품종과 기후가 달라 맛은 더 부드럽고 가격 부담은 적음. 대부분 카탈루냐 페네데스 일대에서 생산. 그 순서는 와인의 세계 <a href="index.html#making-sparkling">만드는 법</a>에 그림으로 설명.'))
    cav = hbar([('카바 데 과르다', 9, '#B5B15A'), ('레세르바', 18, SPARK), ('그란 레세르바', 30, '#6F6C22'), ('파라헤 칼리피카도', 36, '#55521A')], unit='개월', lw='10em')
    b.append('<div class="g2">'
             + chart('효모와 함께 숙성하는 최소 기간', cav, '병 속',
                     '레세르바 이상은 과르다 수페리오르로 묶어 부름. 파라헤 칼리피카도는 지정된 단일 구획의 포도로만 생산. 샴페인 논빈티지의 최소 기간은 15개월.')
             + chart('카바의 품종', share([('마카베오', 36.5, '#B9942A'), ('사렐로', 26, '#D0B458'), ('파레야다', 19.2, '#E3D08F'), ('그 밖', 18.3, '#B9BEC4')], d=1),
                     '포도밭 면적 % · 2025', '세 토착 청포도가 기본. 샤르도네와 피노 누아도 사용 가능. 등록 포도밭 3.7만 ha, 2025년 출하 1억 9,000만 병.')
             + '</div>')
    b.append(chart('이름으로 기억할 와인', '<div class="g2">'
                   + winelist([('코도르니우', 'Codorníu', '생산자 설명으로는 1872년 전통 방식으로 첫 카바 생산'),
                               ('안나 데 코도르니우', 'Anna de Codorníu', '1984년 출시. 생산자 설명으로는 첫 샤르도네 카바')], '카바')
                   + winelist([('마스 라 플라나', 'Familia Torres Mas La Plana', '페네데스 DO의 카베르네 소비뇽 레드. 첫 빈티지 1970')],
                              '같은 페네데스의 레드')
                   + '</div>', '페네데스 일대',
                   '마스 라 플라나의 1970 빈티지는 그란 코로나스 에티케타 네그라(Gran Coronas Etiqueta Negra)라는 이름으로 출시. '
                   '생산자 설명으로는 1979년 고 에 미요(Gault &amp; Millau)가 파리에서 연 와인 올림픽에서 우승.'))
    b.append('</section>')

    # 05 셰리
    b.append(sec('05', 'sherry', '셰리: 강화하고 섞어서 숙성',
                 '안달루시아의 헤레스 데 라 프론테라, 산루카르 데 바라메다, 엘 푸에르토 데 산타 마리아 세 도시 사이에서 생산. '
                 '발효가 끝난 와인에 포도 증류주를 넣어 도수를 올리고, 솔레라에서 여러 해의 와인을 섞으며 숙성. 포트와 견준 그림은 와인의 세계 <a href="index.html#making-fortified">만드는 법</a>에 정리.'))
    sh = ranges([('피노 · 만사니야', 15, 17, '#E3CB6B', '15~17%'), ('아몬티야도', 16, 22, '#C98A2E', '16~22%'), ('팔로 코르타도', 17, 22, '#A8632A', '17~22%'),
                 ('올로로소', 17, 22, '#8A4A1F', '17~22%'), ('크림', 15.5, 22, '#6B3418', '15.5~22%'), ('페드로 히메네스', 15, 22, '#3A1C10', '15~22%')],
                14, 23, [15, 17, 19, 21], '%', w=480, lw=118, aria='셰리 종류별 알코올 도수 범위')
    b.append('<div class="g2">'
             + chart('종류별 도수', sh, '알코올 % · 막대 색은 와인 색',
                     '피노는 15%로 강화해 효모 막(플로르)이 살아 있고, 올로로소는 17% 이상으로 강화해 플로르가 자랄 수 없음. 이 차이에서 두 갈래로 갈림.')
             + chart('솔레라 시스템', solera(), '통을 단으로 쌓아 블렌딩',
                     '아래 통에서 뺀 만큼을 위 단의 어린 와인으로 보충. 병 속에는 여러 해의 와인이 섞여 있어 빈티지 미표기.')
             + '</div>')
    sw = lambda c, n: f'<i class="sw" style="background:{c}"></i>{n}'
    b.append(table(['종류', '숙성 방식', '맛', '품종'], [
        [sw('#E3CB6B', '피노'), '플로르 아래에서(생물학적 숙성)', '드라이. 아몬드, 빵 반죽 향. 가벼움.', '팔로미노'],
        [sw('#E8D27A', '만사니야'), '피노와 같지만 바닷가 산루카르에서', '드라이. 짭짤한 느낌.', '팔로미노'],
        [sw('#C98A2E', '아몬티야도'), '플로르 아래에서 시작해 산화 숙성으로', '드라이. 헤이즐넛 향.', '팔로미노'],
        [sw('#A8632A', '팔로 코르타도'), '플로르가 일찍 사라져 산화 숙성으로', '드라이. 향은 아몬티야도, 맛은 올로로소.', '팔로미노'],
        [sw('#8A4A1F', '올로로소'), '처음부터 공기와 닿는 산화 숙성', '드라이. 호두, 가죽 향. 묵직함.', '팔로미노'],
        [sw('#6B3418', '크림'), '올로로소에 단 와인 블렌딩', '단맛.', '팔로미노 + 페드로 히메네스'],
        [sw('#3A1C10', '페드로 히메네스(PX)'), '햇볕에 말린 포도로 양조', '매우 강한 단맛. 건포도, 무화과 향.', '페드로 히메네스'],
    ], minw=620))
    b.append('<p class="note">VOS는 평균 20년 이상, VORS는 평균 30년 이상 숙성한 셰리에 붙는 표시. 이웃한 몬티야 모릴레스도 같은 방식으로 만들지만 페드로 히메네스가 주품종.</p>')
    b.append(chart('이름으로 기억할 셰리', '<div class="g2">'
                   + winelist([('티오 페페', 'González Byass Tío Pepe', '헤레스의 피노. 팔로미노 피노 100%, 플로르 아래 평균 4~5년'),
                               ('이노센테', 'Valdespino Inocente', '발데스피노의 피노. 호세 에스테베스(José Estévez) 그룹 소속')], '피노')
                   + winelist([('라 히타나', 'La Gitana', '산루카르의 만사니야. 보데가스 이달고 라 히타나, 1792년 설립'),
                               ('라 기타', 'La Guita', '호세 에스테베스 그룹의 만사니야'),
                               ('루스타우', 'Bodegas Lustau', '헤레스의 양조장. 셰리 세 도시 모두에서 와인 숙성')], '만사니야와 여러 종류')
                   + '</div>', '종류별 대표 상표',
                   '티오 페페를 만드는 곤살레스 비아스(González Byass)는 1835년 설립. 라 히타나의 생산자 이름은 Bodegas Hidalgo-La Gitana. '
                   '루스타우의 종류별 상표는 피노 하라나(JARANA), 아몬티야도 에스쿠아드리야(ESCUADRILLA), 팔로 코르타도 페닌술라(PENINSULA), '
                   '올로로소 엠페라트리스 에우헤니아(EMPERATRIZ EUGENIA), 페드로 히메네스 산 에밀리오(SAN EMILIO). '
                   '원산지 통제위원회 명단에는 산루카르의 바르바디요(Bodegas Barbadillo), 엘 푸에르토 데 산타 마리아의 오스보르네(Bodegas Osborne)도 등재.'))
    b.append('</section>')

    # 06 품종
    b.append(sec('06', 'grapes', '품종과 다른 이름들', '두 품종이 포도밭의 41.7% 차지. 같은 품종도 지역마다 이름이 다름.'))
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
        search='스페인 와인 산지 지도, 크리안사·레세르바·그란 레세르바 숙성 기간, 리오하와 리베라 델 두에로, 카바의 숙성 등급, 셰리의 종류와 솔레라 시스템, 템프라니요의 여러 이름을 그림으로 정리.',
        kicker=kicker('spain'), h1='세계에서 가장 넓은 포도밭<br><em>스페인</em>',
        sub='포도밭은 세계에서 가장 넓지만 생산량은 3위. 건조한 고원에 나무를 띄엄띄엄 심기 때문. '
            '스페인 와인은 <b>얼마나 오래 숙성했는지</b>를 라벨에 표기.',
        facts=[('91.9', '만 ha', '포도밭 면적. <b>세계 1위</b>.'), ('2,870', '만 hl', '2025년 생산량. 세계 3위.'),
               ('1,960', '만 hl', '2025년 수출량. 57%가 병에 담지 않은 벌크.'), ('106', '개', 'DOP 수. 그중 최상위 DOCa는 2개.')],
        toc=[('map', '산지 지도', C), ('aging', '숙성 등급', RED), ('regions', '주요 산지', '#DB8A62'), ('cava', '카바', SPARK),
             ('sherry', '셰리', FORT), ('grapes', '품종', WHITE)],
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
        ],
        pager=country_pager('spain'))
