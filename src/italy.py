"""이탈리아 — 20개 주, DOCG, 숙성 규정, 토착 품종."""
from lib import *

C = CINFO['italy']['c']
SEQ = ['#1E5C36', '#3F8A59', '#79B38D', '#B5D6C0', '#E4F0E8']
# 지도 키, 이름, 2024 생산량(천 hl, 없으면 None), 글자 옮김
REG = [
    ('Veneto', '베네토', 11699, (4, -2)), ('Apulia', '풀리아', 7672, (-4, 2)), ('Emilia-Romagna', '에밀리아로마냐', 7169, (-2, 2)),
    ('Sicily', '시칠리아', 2774, (0, 6)), ('Toscana', '토스카나', 2710, (0, 6)), ('Piemonte', '피에몬테', 2698, (0, 8)),
    ('Abruzzo', '아브루초', 2292, (6, 2)), ('Friuli-Venezia Giulia', '프리울리', 1655, (8, -6)), ('Trentino-Alto Adige', '트렌티노알토아디제', 1156, (0, -4)),
    ('Lombardia', '롬바르디아', 989, (0, 2)), ('Lazio', '라치오', 728, (-4, 6)), ('Marche', '마르케', 710, (10, 0)),
    ('Campania', '캄파니아', 616, (-2, 6)), ('Sardegna', '사르데냐', 403, (0, 4)), ('Umbria', '움브리아', 391, (0, 4)),
    ("Valle d'Aosta", '발레다오스타', None, (-4, -8)), ('Liguria', '리구리아', None, (-6, 14)), ('Molise', '몰리세', None, (16, -2)),
    ('Basilicata', '바실리카타', None, (0, 4)), ('Calabria', '칼라브리아', None, (4, 4)),
]


def klass(v):
    if v is None or v < 500:
        return 4
    return 0 if v >= 7000 else 1 if v >= 2000 else 2 if v >= 1000 else 3


def region_map():
    m = GEO['italy']
    fills = {k: SEQ[klass(v)] for k, _, v, _ in REG}
    ex = []
    for k, ko, v, (dx, dy) in REG:
        x, y = m['admin'][k]['c']
        big = v is not None and v >= 2000
        ex.append(T(x + dx, y + dy, ko, 12 if big else 10.5, 700, INK, 'middle'))
        if v is not None and v >= 1000:
            ex.append(T(x + dx, y + dy + 13, f'{v / 10:,.0f}만', 10.5, 700, INK, 'middle', True, MONO))
    ex.append(T(*pt('italy', 14.3, 43.6), '아드리아해', 11, 500, '#7FA3B5', 'start', False))
    ex.append(T(*pt('italy', 10.6, 40.4), '티레니아해', 11, 500, '#7FA3B5', 'start', False))
    svg = gmap('italy', admin=fills, admin_stroke='#fff', extra=''.join(ex),
               aria='이탈리아 20개 주의 2024년 와인 생산량. 베네토, 풀리아, 에밀리아로마냐 세 주가 전체의 60%를 생산.')
    bars = hbar([(ko if ko not in ('프리울리',) else '프리울리베네치아줄리아', v / 10, SEQ[klass(v)] if klass(v) < 3 else '#8FBFA1') for _, ko, v, _ in REG if v]
                + [('나머지 5개 주', 40.4, '#8FBFA1')], d=0, lw='10.5em')
    side = chart('주별 생산량', bars, '2024 · 만 hl', '베네토·풀리아·에밀리아로마냐 세 주가 60% 생산. 이름난 토스카나와 피에몬테는 각각 6% 남짓. 양과 명성은 다른 지도.')
    leg = legend([('700만 hl 이상', SEQ[0]), ('200만~300만', SEQ[1]), ('100만~200만', SEQ[2]), ('50만~100만', SEQ[3]), ('50만 미만', SEQ[4])])
    return mapbox(svg, side, cls='even', below=leg)



def inside():
    """대표 와인의 병 속: 무슨 포도로 어떻게."""
    CS, ME, CF, PV, SG, NB = '카베르네 소비뇽', '메를로', '카베르네 프랑', '프티 베르도', '산지오베제', '네비올로'
    o = [sec('06', 'inside', '대표 와인의 병 속: 무슨 포도로, 어떻게',
             '앞에서 짚은 이름난 와인 열일곱 병을 골라, 무슨 포도를 얼마나 쓰고 어디서 얼마나 익히는지 생산자 자료로 정리. '
             '막대는 품종 비율, 그 아래는 양조와 숙성. 블렌드 비율은 빈티지마다 달라 기준을 함께 표기.')]
    o.append(subh('토스카나', '산지오베제와 보르도 품종'))
    o.append(bottles([
        dict(name='사시카이아', en='Tenuta San Guido Sassicaia', place='볼게리 사시카이아 DOC',
             grapes=[(CS, 80, None, '80 이상'), (CF, 20, None, '나머지')], basis='DOC 규정의 최소 비율. 생산자는 두 품종의 이름만 표기',
             facts=[('양조', '손 수확. 28~29℃를 넘기지 않는 발효, 젖산 발효는 스테인리스에서 저절로'),
                    ('숙성', '프랑스 오크통 24개월, 새 통 약 40%(2021년산). 규정은 225 L 통에서 18개월 이상'),
                    ('밭', '해발 100~300 m. 1944년 카베르네 소비뇽 1 ha 남짓에서 시작, 시판은 1968년산부터')]),
        dict(name='티냐넬로', en='Marchesi Antinori Tignanello', place='토스카나 IGT · 키안티 클라시코 지역',
             facts=[('포도', '산지오베제 중심에 카베르네 소비뇽과 카베르네 프랑 소량. 생산자는 비율 미공개'),
                    ('양조', '원뿔대 모양 발효조, 젖산 발효는 작은 오크통에서'),
                    ('숙성', '프랑스 오크와 헝가리 오크 조금, 대부분 새 통에서 13개월 남짓. 병에서 12개월 더(2022년산)'),
                    ('밭', '해발 350~400 m, 석회암(알베레세)과 이회토')]),
        dict(name='솔라이아', en='Marchesi Antinori Solaia', place='토스카나 · 티냐넬로 농장 안 20 ha',
             grapes=[(CS, 80), (CF, 20)], basis='1978·1979년 첫 블렌드. 뒤에 산지오베제 20% 추가',
             facts=[('숙성', '새 프랑스 오크통에서 약 18개월. 젖산 발효도 작은 통에서'),
                    ('해마다', '좋은 해에만 생산. 1980, 1981, 1983, 1984, 1992년산은 없음')]),
        dict(name='오르넬라이아', en='Ornellaia', place='볼게리 DOC 수페리오레',
             grapes=[(CS, 55), (ME, 25), (CF, 10), (PV, 10)], basis='2022년산 블렌드',
             facts=[('수확', '15 kg 상자에 손으로. 줄기를 떼기 전과 뒤에 손 선별, 광학 선별까지'),
                    ('양조', '스테인리스와 콘크리트 탱크에서 1주 발효, 껍질과 약 15일'),
                    ('숙성', '작은 오크통 18개월(새 통 70%). 12개월 뒤 섞어 6개월 더, 병에서 12개월')]),
        dict(name='마세토', en='Masseto', place='토스카나 IGT · 볼게리의 점토밭 11 ha',
             facts=[('포도', '메를로 중심. 생산자의 2019·2022년산 자료에는 카베르네 프랑도 기재, 비율 미공개'),
                    ('양조', '중력으로 콘크리트 탱크에 옮겨 토착 효모로 발효. 껍질과 21~28일'),
                    ('숙성', '새 오크통 100%에서 24개월. 12개월 뒤에 섞고, 병에서 12개월 더')]),
        dict(name='비온디 산티 브루넬로 리제르바', en='Biondi-Santi Brunello di Montalcino Riserva', place='브루넬로 디 몬탈치노 DOCG',
             grapes=[(SG, 100)], basis='DOCG 규정상 산지오베제 한 품종',
             facts=[('밭', '수령 25년 넘은 포도나무만. 그레포 농장 해발 385~507 m'),
                    ('양조', '밭에서 온 토착 효모만 사용'),
                    ('숙성', '슬라보니아산 큰 오크통에서 3년. 좋은 해에만 내며 2016년산은 2022년 11월 출시')]),
        dict(name='폰토디 키안티 클라시코', en='Fontodi Chianti Classico', place='키안티 클라시코 DOCG · 판차노',
             grapes=[(SG, 100)], basis='생산자 자료',
             facts=[('양조', '토착 효모, 스테인리스 탱크에서 3주 이상'),
                    ('숙성', '프랑스 오크 작은 통과 큰 통에서 18개월 이상. 한 해 약 17만 병'),
                    ('함께', '플라차넬로 델라 피에베: 가장 좋은 밭만 골라 24개월, 약 6만 병')]),
    ], cols=4))
    o.append(subh('피에몬테', '네비올로와 모스카토'))
    o.append(bottles([
        dict(name='자코모 콘테르노 몬포르티노', en='Giacomo Conterno Barolo Riserva Monfortino', place='바롤로 DOCG · 세라룽가 달바',
             grapes=[(NB, 100)], basis='DOCG 규정상 네비올로 한 품종',
             facts=[('밭', '프란차 밭 14 ha, 해발 350~440 m. 빼어난 해에 가장 좋은 포도만'),
                    ('양조', '나무 발효조에서 껍질과 약 4주, 온도 조절 없이'),
                    ('숙성', '큰 오크통에서 7년 이상. 한 해 평균 약 700상자'),
                    ('근거', '생산자 누리집이 없어 미국 수입사 자료와 Fine+Rare 기사')]),
        dict(name='가야 바르바레스코', en='Gaja Barbaresco', place='바르바레스코 DOCG',
             grapes=[(NB, 100)], basis='2023년산 자료',
             facts=[('밭', '바르바레스코 마을의 14개 밭, 해발 250~330 m'),
                    ('양조', '밭마다 따로 발효하고 껍질과 우림'),
                    ('숙성', '밭별로 오크통 12개월, 섞은 뒤 12개월 더. 첫 빈티지 1859년')]),
        dict(name='파올로 사라코 모스카토 다스티', en="Paolo Saracco Moscato d'Asti", place='모스카토 다스티 DOCG', kind=SWEET,
             grapes=[('모스카토 비앙코', 100)], basis='',
             facts=[('양조', '짠 즙을 영하 3℃ 스테인리스 통에 발효 없이 두었다가, 필요한 만큼씩 밀폐 압력 탱크에서 발효'),
                    ('단맛', '도수 5%쯤에서 차게 식혀 발효를 멈춤. 남은 당이 단맛, 갇힌 탄산이 약한 기포'),
                    ('규정', '도수 4.5~6.5%, 압력 2.5바 이하. 탄산을 따로 넣는 것은 금지')]),
    ], cols=3))
    o.append(subh('베네토 · 롬바르디아', '말린 포도, 화산 토양, 두 가지 기포'))
    o.append(bottles([
        dict(name='마시 코스타세라 아마로네', en='Masi Costasera Amarone', place='아마로네 델라 발폴리첼라 클라시코 DOCG',
             grapes=[('코르비나', 70), ('론디넬라', 25), ('몰리나라', 5)], basis='미국 수입사 자료. 생산자는 세 품종의 이름만 표기',
             facts=[('말리기', '건조실의 대나무 발 위에서 100일 넘게. 무게가 30~40% 줄며 당이 농축'),
                    ('압착', '겨울을 넘겨 1월 말에서 2월 초'),
                    ('숙성', '30개월, 주로 슬라보니아산 큰 오크통. 도수 15%')]),
        dict(name='피에로판 칼바리노', en='Pieropan Calvarino', place='소아베 클라시코 DOC', kind=WHITE,
             grapes=[('가르가네가', 70), ('트레비아노 디 소아베', 30)], basis='생산자 자료',
             facts=[('밭', '해발 200~300 m, 화산성 응회암과 현무암. 수령 30~60년'),
                    ('양조', '손 수확을 두 번에 나눠. 유리를 입힌 시멘트 탱크에서 16~18℃ 발효, 나무통 없음'),
                    ('숙성', '같은 탱크에서 효모 앙금과 1년')]),
        dict(name='비솔 카르티체', en='Bisol Cartizze', place='발도비아데네 수페리오레 디 카르티체 DOCG', kind=SPARK,
             grapes=[('글레라', 100)], basis='생산자 자료',
             facts=[('밭', '카르티체 언덕 해발 250~300 m. 언덕 전체가 107 ha'),
                    ('기포', '밀폐 압력 탱크에서 2차 발효(마르티노티 방식), 약 석 달'),
                    ('당도', '남은 당 20 g/L의 「Dry」, 도수 11.5%')]),
        dict(name='카 델 보스코 퀴베 프레스티지', en="Ca' del Bosco Cuvée Prestige", place='프란차코르타 DOCG', kind=SPARK,
             grapes=[('샤르도네', 80.5), ('피노 누아', 18), ('피노 비앙코', 1.5)], basis='48번째 에디션(2023년 기반)',
             facts=[('섞기', '2023년 와인 88%에 2022년 10%, 2021년 2%의 리저브 와인'),
                    ('기포', '병 속 2차 발효. 효모 앙금과 평균 25개월'),
                    ('도자주', '1.5 g/L, 엑스트라 브뤼')]),
    ], cols=4))
    o.append(subh('남부와 섬', '화산과 볕'))
    o.append(bottles([
        dict(name='마스트로베라르디노 라디치 타우라시', en='Mastroberardino Radici Taurasi', place='타우라시 DOCG · 캄파니아',
             grapes=[('알리아니코', 100)], basis='생산자 자료',
             facts=[('밭', '몬테마라노와 미라벨라 에클라노 두 곳, 평균 해발 450 m'),
                    ('양조', '10월 말~11월 초 손 수확. 껍질과 약 15일'),
                    ('숙성', '프랑스 오크 작은 통과 슬라보니아 큰 통에서 24개월, 병에서 약 24개월')]),
        dict(name='베난티 에트나 로소', en='Benanti Etna Rosso', place='에트나 DOC · 시칠리아',
             grapes=[('네렐로 마스칼레제', 82.5, None, '80~85'), ('네렐로 카푸초', 17.5, None, '15~20')], basis='생산자 자료',
             facts=[('밭', '화산의 북, 남동, 남서 비탈 해발 450~900 m. 모래 섞인 화산토'),
                    ('양조', '10월 손 수확, 스테인리스에서 껍질과 20~21일'),
                    ('숙성', '약 80%는 스테인리스, 약 20%는 쓰던 프랑스 오크통에서 8~10개월')]),
        dict(name='돈나푸가타 벤 리에', en='Donnafugata Ben Ryé', place='파시토 디 판텔레리아 DOC', kind=SWEET,
             grapes=[('지비보', 100)], basis='2023년산 자료',
             facts=[('밭', '판텔레리아섬. 땅을 오목하게 파고 낮게 키우는 덤불 포도나무'),
                    ('양조', '말릴 포도를 8월 초부터 먼저 수확. 발효 중인 즙에 말린 포도를 여러 번 나눠 넣어 우려냄'),
                    ('숙성', '탱크 약 5개월, 병 16개월 이상. 남은 당 199 g/L, 도수 14.5%')]),
    ], cols=3))
    o.append('<p class="note">큰 통과 작은 통: 바롤로와 브루넬로의 전통은 수천 리터짜리 슬라보니아산 큰 오크통, 슈퍼 투스칸은 프랑스식 225 L 작은 통. '
             '같은 오크라도 통이 작고 새것일수록 나무 향이 진하게 배어듦. 말려서 만드는 아마로네와 파시토, 발효를 멈추는 모스카토 다스티는 '
             '와인의 세계 <a href="index.html#making-sweet">만드는 법</a>의 단맛 네 길과 함께 보면 이해가 쉬움.</p>')
    o.append('</section>')
    return ''.join(o)


def build():
    b = []
    b.append(sec('01', 'map', '20개 주가 모두 산지',
                 '알프스 기슭에서 시칠리아까지, 이탈리아는 20개 주 모두에서 와인 생산. 색이 짙을수록 생산량이 많은 주.'))
    b.append(region_map())
    b.append('</section>')

    # 02 등급
    b.append(sec('02', 'docg', '등급: DOCG에서 IGT까지',
                 '병목에 두른 띠로 등급 확인. DOCG는 정부가 품질까지 보증한다는 뜻으로, 시음 검사를 거치고 병마다 번호가 붙은 띠를 부착.'))
    pyr = pyramid([('DOCG · 79개', '통제·보증 원산지. 가장 엄격.', C), ('DOC · 333개', '통제 원산지. 품종·수확량·숙성을 규정.', '#5C9C74'),
                   ('IGT · 119개', '지역 표시. 품종 선택이 자유.', '#9CC5AC'), ('Vino', '산지 표시 없는 와인.', '#D5E6DB')], w=540, tier=54, aria='이탈리아 와인 등급 4단계')
    b.append('<div class="g2">'
             + chart('네 단계', pyr, '2026년 1월 기준 개수', 'DOCG와 DOC는 유럽연합의 PDO(이탈리아어 DOP), IGT는 PGI(IGP)에 해당.')
             + '<div>'
             + chart('등급별 생산 비중', share([('DOP(DOCG+DOC)', 47, C), ('IGP(IGT)', 28, '#79B38D'), ('그 밖', 25, '#B9BEC4')]), '2025 · %')
             + chart('라벨에 붙는 말', '<ul class="terms"><li><b>Classico</b>그 산지가 처음 시작된 중심 구역. 키안티 클라시코, 소아베 클라시코.</li>'
                     '<li><b>Superiore</b>기본보다 알코올 도수 기준이 높음.</li>'
                     '<li><b>Riserva</b>기본보다 오래 숙성. 기간은 산지마다 다름.</li></ul>', '산지 이름 뒤에 표기')
             + '</div></div>')
    b.append(chart('등급 제도가 걸어온 길', timeline([
        ('1966', '첫 DOC', '베르나차 디 산 지미냐노가 첫 DOC로 지정. 법은 1963년 제정.'),
        ('1968', '규정 밖의 와인', '토스카나 해안 볼게리에서 카베르네 소비뇽으로 만든 사시카이아의 첫 빈티지. 1970년대 초 출시.'),
        ('1971', '티냐넬로', '키안티 클라시코라는 이름을 떼고 테이블 와인으로 출시. 작은 오크통 숙성은 한 해 앞선 1970년산부터. 이런 와인을 <a href="#supertuscan">슈퍼 투스칸</a>이라 불렀고, 등급은 가장 낮은 테이블 와인.'),
        ('1980', '첫 DOCG', '바롤로, 바르바레스코, 브루넬로 디 몬탈치노, 비노 노빌레 디 몬테풀차노.'),
        ('1992', 'IGT 신설', '규정 밖의 고급 와인이 설 자리 마련.'),
        ('2013', '볼게리 사시카이아 DOC', '한 생산자의 와인이 독립된 DOC 획득.'),
    ], C), '1966~2013 · 규정 밖의 명품이 바꾼 제도'))
    b.append('</section>')

    # 03 숙성
    b.append(sec('03', 'aging', '이름난 레드의 최소 숙성 기간',
                 '이탈리아의 고급 레드는 출시 전에 채워야 하는 숙성 기간을 법으로 규정. 짙은 부분은 그중 오크통에서 보내야 하는 최소 기간. '
                 '빗금 막대는 오크통 기간을 정하지 않은 와인.'))
    # (이름, 오크통 최소 개월 | None, 출시까지 개월 | (막대용 개월, 칸에 적을 글)) — 수치는 각 생산 규정(disciplinare)
    aging = agerows([
        ('바르바레스코', 9, 26), ('바르바레스코 리제르바', 9, 50),
        ('바롤로', 18, 38), ('바롤로 리제르바', 18, 62),
        ('브루넬로 디 몬탈치노', 24, (50, '5년째 1월')), ('브루넬로 디 몬탈치노 리제르바', 24, (62, '6년째 1월')),
        ('키안티 클라시코(안나타)', None, 12), ('키안티 클라시코 리제르바', None, 24),
        ('키안티 클라시코 그란 셀레치오네', None, 30),
        ('비노 노빌레 디 몬테풀차노', 12, 24), ('비노 노빌레 리제르바', 12, 36),
        ('아마로네 델라 발폴리첼라', None, 24), ('아마로네 리제르바', None, 48),
        ('타우라시', 12, 36), ('타우라시 리제르바', 18, 48),
    ], 62, lw='15.5em')
    sangio = hbar([('비노 노빌레', 70, '#C58796'), ('키안티 클라시코', 80, '#A9566B'), ('그란 셀레치오네', 90, '#93344D'), ('브루넬로', 100, RED)],
                  unit='%', maxv=100, lw='8.5em')
    b.append(chart('출시까지 최소 몇 개월, 그중 오크통은', aging, '생산 규정의 최소 기간',
                   '<b>5년째 1월</b>은 개월 수 대신 판매 시작일을 정한 규정. 브루넬로는 수확 뒤 5년째 1월 1일(리제르바는 6년째)부터 판매이고, '
                   '그 안에 오크통 24개월과 병 4개월(리제르바 6개월)이 의무. 막대는 바롤로처럼 수확한 해 11월부터 센 50·62개월. '
                   '키안티 클라시코 기본(안나타)도 규정은 이듬해 10월 1일부터 판매로만 지정, 12개월은 생산자 협회 안내 수치. '
                   '비노 노빌레는 나무통 24개월, 18개월 이상, 12개월 이상에 병 6개월 이상 가운데 선택이라 최소는 12개월. '
                   '세기 시작하는 날은 규정마다 달라 수확한 해 11월 1일이나 12월 1일, 또는 이듬해 1월 1일. '
                   '규정의 표현은 대부분 나무통(legno)이고 오크(rovere)라고 적은 것은 브루넬로. '
                   '바롤로와 바르바레스코는 같은 네비올로지만 바롤로 쪽이 1년 더 긴 숙성.'))
    b.append('<div class="g2">'
             + box('오크통 규정 없음은 탱크와 오크 칩이라는 뜻이 아님',
                   '키안티 클라시코 세 등급과 아마로네·아마로네 리제르바의 규정은 전체 숙성 기간만 지정(키안티 클라시코 리제르바와 그란 셀레치오네는 그중 병 3개월). '
                   '나무통에 넣을지, 넣는다면 어떤 통에 얼마나 둘지는 생산자의 선택이고 스테인리스나 시멘트 탱크도 가능. '
                   '<b>오크 조각(칩)은 따로 금지</b>: 유럽연합 규정은 허용하지만, 이탈리아는 2017년 6월 21일 자 장관령(관보 게재 2017년 8월 16일)으로 '
                   '모든 DOP(DOC·DOCG) 와인의 양조와 숙성에 사용 금지. 따라서 이 와인들을 탱크에 오크 칩을 넣어 숙성하는 방식은 불가.<br>'
                   '<b>실제 숙성 예</b>: 알레그리니(Allegrini)의 아마로네 클라시코 2020은 작은 오크통(바리크)에서 18개월 이상, 블렌딩 뒤 7개월, 병에서 14개월. '
                   '베르타니(Bertani)의 아마로네 클라시코는 50~100 hl짜리 슬라보니아 오크 큰 통에서 7년, 병에서 1년 이상. '
                   '반피(Banfi)의 키안티 클라시코 리제르바 2023은 60 hl와 90 hl짜리 프랑스산 큰 나무통에서 약 12개월, 병에서 3개월 이상. '
                   '아마로네 규정도 산지를 설명하는 조항에서 나무통 숙성 뒤 병입을 통상의 방식으로 서술. '
                   '아마로네가 포도를 몇 달 말려 양조하는 와인이라는 점은 <a href="#regions">주요 산지</a>의 베네토 참고.')
             + '<div>'
             + chart('산지오베제를 얼마나 넣어야 하나', sangio, '토스카나 · 최소 비율',
                     '토스카나의 세 대표 와인은 모두 산지오베제. 브루넬로만 다른 품종 블렌딩 불가.')
             + box('몬테풀차노는 둘', '<b>비노 노빌레 디 몬테풀차노</b>는 토스카나의 마을 몬테풀차노에서 산지오베제로 양조. '
                   '<b>몬테풀차노 다브루초</b>는 아브루초 주에서 몬테풀차노라는 품종으로 양조. 이름만 같은 다른 와인.')
             + '</div></div></section>')

    # 04 슈퍼 투스칸
    b.append(sec('04', 'supertuscan', '슈퍼 투스칸',
                 '공식 정의는 없지만, DOC 규정 밖에서 만들어 처음에는 테이블 와인으로 팔린 토스카나 와인을 가리키는 말로 오늘날은 대부분 IGT 표기. '
                 '키안티 규정이 너무 좁다고 본 생산자들이 규정에 없는 품종과 작은 오크통을 택했고, 해안의 볼게리는 1994년까지 레드 와인이 DOC의 대상 밖.'))
    nm = lambda ko, orig: (f'{ko} <span style="font-family:var(--mono);font-size:.74rem;font-weight:500;'
                           f'color:var(--ink-3);white-space:nowrap">{orig}</span>')
    b.append(chart('규정 밖에서 나온 여덟 와인', timeline([
        ('1968', nm('사시카이아', 'Sassicaia'),
         '테누타 산 귀도(Tenuta San Guido), 볼게리. 카베르네 소비뇽과 카베르네 프랑, 프랑스 오크 작은 통 24개월(2021 빈티지). '
         '1968 빈티지를 1970년대 초에 출시. 오늘의 표기는 Bolgheri DOC Sassicaia.'),
        ('1971', nm('티냐넬로', 'Tignanello'),
         '마르케시 안티노리(Marchesi Antinori), 키안티 클라시코 지역. 1970년에는 키안티 클라시코 리제르바로 생산, 1971 빈티지부터 테이블 와인으로 이 이름 사용. '
         '산지오베제 중심에 카베르네 소비뇽과 카베르네 프랑 소량, 청포도는 1975 빈티지부터 제외. 오늘의 표기는 Toscana IGT.'),
        ('1977', nm('레 페르골레 토르테', 'Le Pergole Torte'), '몬테베르티네(Montevertine), 라다 인 키안티. 산지오베제 100%.'),
        ('1978', nm('솔라이아', 'Solaia'),
         '안티노리(Antinori), 티냐넬로 농장 안의 밭. 첫 블렌드는 카베르네 소비뇽 80%, 카베르네 프랑 20%. 뒤에 산지오베제 추가.'),
        ('1980', nm('체파렐로', 'Cepparello'), '이솔레 에 올레나(Isole e Olena)의 파올로 데 마르키(Paolo de Marchi). 산지오베제 100%.'),
        ('1981', nm('플라차넬로 델라 피에베', 'Flaccianello della Pieve'),
         '폰토디(Fontodi), 판차노. 산지오베제 100%, 프랑스 오크 24개월. 오늘의 표기는 Colli Toscana Centrale IGT.'),
        ('1985', nm('오르넬라이아', 'Ornellaia'),
         '볼게리. 양조장은 1981년 로도비코 안티노리(Lodovico Antinori)가 설립, 지금은 프레스코발디(Frescobaldi) 소유. '
         '2022 빈티지는 카베르네 소비뇽 55%, 메를로 25%, 카베르네 프랑 10%, 프티 베르도 10%. 오늘의 표기는 Bolgheri DOC Superiore.'),
        ('1987', nm('마세토', 'Masseto'),
         '오르넬라이아의 메를로 와인에서 출발. 메를로 중심이고 최근 빈티지 자료에는 카베르네 프랑도 기재. 앞선 병은 Merlot dell’Ornellaia라는 이름이었고 1987 빈티지부터 마세토.'),
    ], C), '첫 빈티지 순서',
        '오늘의 표기를 적지 않은 와인은 생산자 자료에서 등급 표기를 확인하지 못한 경우. 슈퍼 투스칸이 모두 보르도 품종은 아니어서 '
        '레 페르골레 토르테, 체파렐로, 플라차넬로는 산지오베제 100%. 이 말의 출처는 자료마다 달라, 잡지 디캔터(Decanter)는 '
        '1980년대 중반 영국 기자 니컬러스 벨프리지(Nicolas Belfrage)의 말로 소개.'))
    b.append(box('테이블 와인에서 독립 DOC까지',
                 '처음에는 등급이 가장 낮은 테이블 와인으로 판매. 1992년 법(법률 164호)이 지역 이름을 표시하는 IGT를 신설했고, 이 법 자체는 2010년에 폐지. '
                 '볼게리 DOC는 1983년 화이트와 로제만으로 출발해 1994년 개정으로 레드와 사시카이아 하위 구역을 포함. '
                 '2013년에는 볼게리 사시카이아가 독립된 DOC로 분리. 생산자 설명으로는 한 농장의 와인 하나만을 위한 이탈리아 유일의 DOC. '
                 '사시카이아는 1978년 잡지 디캔터의 세계 카베르네 비교 시음에서 1위.'))
    b.append('</section>')

    # 05 산지
    b.append(sec('05', 'regions', '주요 산지', '북쪽은 알프스 기슭의 서늘한 산지, 가운데는 구릉의 산지오베제, 남쪽과 섬은 햇볕 많은 토착 품종의 땅.'))
    G, GS = C, CINFO['italy']['soft']
    b.append(cards([
        dict(no='NORD-OVEST', name='피에몬테', color=G, soft=GS, line='네비올로의 고향',
             spec=[('레드', '바롤로, 바르바레스코'), ('스위트', '모스카토 다스티')],
             desc='네비올로는 색이 옅지만 타닌과 산도가 모두 높아 장기 숙성. 바르베라는 매일 마시는 레드. 모스카토 다스티는 도수가 낮고 달콤한 약발포 와인.',
             wines=[('자코모 콘테르노 몬포르티노', 'Giacomo Conterno Monfortino', '바롤로 리제르바. 카시나 프란차 밭, 큰 통에서 7년 이상'),
                    ('가야 바르바레스코', 'Gaja Barbaresco', '네비올로. 단일 밭 소리 산 로렌초(Sorí San Lorenzo)는 1967 빈티지부터'),
                    ('브라이다 브리코 델루첼로네', 'Braida Bricco dell\'Uccellone', '바르베라 다스티 DOCG. 첫 빈티지 1982, 작은 오크통 숙성'),
                    ('파올로 사라코 모스카토 다스티', 'Paolo Saracco Moscato d\'Asti', '모스카토 다스티 DOCG. 도수 5~6%(규정 4.5~6.5%)')]),
        dict(no='NORD-EST', name='베네토', color=G, soft=GS, line='생산량 1위',
             spec=[('스파클링', '프로세코'), ('레드', '아마로네'), ('화이트', '소아베')],
             desc='프로세코는 글레라, 소아베는 가르가네가로 양조. 아마로네는 코르비나 포도를 몇 달 말려 당을 농축한 뒤 드라이하게 발효한 진한 레드.',
             wines=[('마시 코스타세라', 'Masi Costasera', '아마로네 클라시코 DOCG. 코르비나, 론디넬라, 몰리나라를 말려 양조'),
                    ('피에로판 칼바리노', 'Pieropan Calvarino', '소아베 클라시코. 가르가네가 70%, 트레비아노 디 소아베 30%'),
                    ('피에로판 라 로카', 'Pieropan La Rocca', '소아베 클라시코. 가르가네가 100%, 2,500 L 큰 통에서 양조'),
                    ('비솔 카르티체', 'Bisol Cartizze', '발도비아데네 수페리오레 디 카르티체 DOCG. 글레라. 카르티체 언덕 전체가 107 ha')]),
        dict(no='CENTRO', name='토스카나', color=G, soft=GS, line='산지오베제의 땅',
             spec=[('구릉', '키안티 클라시코, 브루넬로'), ('해안', '볼게리')],
             desc='산지오베제는 신 체리 향과 높은 산도가 특징. 해안의 볼게리는 카베르네 소비뇽과 메를로로 보르도식 블렌드 생산.',
             wines=[('사시카이아', 'Tenuta San Guido Sassicaia', '볼게리 사시카이아 DOC. 카베르네 소비뇽, 카베르네 프랑'),
                    ('티냐넬로', 'Marchesi Antinori Tignanello', '토스카나 IGT. 산지오베제 중심에 카베르네 소량'),
                    ('폰토디 키안티 클라시코', 'Chianti Classico Fontodi', '산지오베제 100%. 프랑스 오크에서 18개월 이상'),
                    ('구아도 알 타소', 'Guado al Tasso', '볼게리 DOC 수페리오레. 안티노리 가문의 농장')],
             chips=[('슈퍼 투스칸', '#supertuscan')]),
        dict(no='NORD', name='롬바르디아', color=G, soft=GS, line='프란차코르타',
             spec=[('스파클링', '프란차코르타'), ('레드', '발텔리나')],
             desc='프란차코르타는 샴페인과 같은 병 속 2차 발효로 생산. 알프스 골짜기 발텔리나는 네비올로 재배.'),
        dict(no='NORD-EST', name='트렌티노알토아디제 · 프리울리', color=G, soft=GS, line='알프스 기슭의 화이트',
             spec=[('화이트', '피노 그리조'), ('스파클링', '트렌토 DOC')],
             desc='서늘한 기후에서 산뜻한 화이트 생산. 세계에 팔리는 이탈리아 피노 그리조가 대부분 이 일대와 베네토산.'),
        dict(no='CENTRO', name='에밀리아로마냐', color=G, soft=GS, line='람브루스코',
             spec=[('약발포 레드', '람브루스코'), ('레드', '로마냐 산지오베제')],
             desc='람브루스코는 기포가 있는 레드 와인. 기름진 음식이 많은 이 지방 식탁에 맞춰 발달.'),
        dict(no='CENTRO', name='아브루초 · 마르케', color=G, soft=GS, line='아드리아해 쪽',
             spec=[('레드', '몬테풀차노 다브루초'), ('화이트', '베르디키오')],
             desc='몬테풀차노는 색이 짙고 부드러운 레드로 가격 부담이 적음. 마르케의 베르디키오는 산도가 좋은 화이트.'),
        dict(no='SUD', name='캄파니아 · 풀리아', color=G, soft=GS, line='남부의 진한 레드',
             spec=[('캄파니아', '알리아니코(타우라시)'), ('풀리아', '프리미티보')],
             desc='알리아니코는 타닌이 강해 남부의 네비올로라 불림. 풀리아의 프리미티보는 미국의 진판델과 같은 품종.',
             chips=[('미국의 진판델', 'usa.html')]),
        dict(no='ISOLE', name='시칠리아 · 사르데냐', color=G, soft=GS, line='두 섬',
             spec=[('시칠리아', '네로 다볼라, 에트나'), ('사르데냐', '칸노나우')],
             desc='에트나 화산 비탈 해발 450~1,100 m에서 네렐로 마스칼레제 재배. 마르살라는 1773년에 시작된 주정강화 와인. '
                  '사르데냐의 칸노나우는 그르나슈와 같은 품종.'),
    ]))
    b.append('</section>')

    # 06 품종
    b.append(inside())
    b.append(sec('07', 'grapes', '토착 품종의 나라',
                 '프랑스 품종이 세계로 퍼졌다면, 이탈리아는 자기 품종을 고수. 가장 넓게 심은 열 품종을 합쳐도 전체 67만 ha의 45%에 그침.'))
    gr = [('산지오베제', 6.51, RED), ('글레라', 3.89, WHITE, '프로세코의 품종'), ('피노 그리조', 3.15, WHITE), ('카타라토', 3.11, WHITE, '시칠리아'),
          ('몬테풀차노', 3.08, RED), ('트레비아노 토스카노', 2.71, WHITE, '프랑스 이름 위니 블랑'), ('샤르도네', 2.36, WHITE), ('바르베라', 1.97, RED),
          ('프리미티보', 1.91, RED), ('메를로', 1.88, RED)]
    b.append(chart('가장 넓게 심은 열 품종', hbar(gr, d=2, lw='10em'), '2022 · 만 ha',
                   '빨강은 적포도, 금색은 청포도. 열 가운데 외국 품종은 샤르도네와 메를로 둘뿐. 이탈리아 농식품시장연구소(ISMEA) 집계.'))
    Wc = '#8F6F12'
    cols = [('네비올로', RED), ('바르베라', RED), ('산지오베제', RED), ('몬테풀차노', RED), ('코르비나', RED), ('람브루스코', RED), ('알리아니코', RED),
            ('프리미티보', RED), ('네로 다볼라', RED), ('글레라', Wc), ('피노 그리조', Wc), ('가르가네가', Wc), ('모스카토', Wc), ('트레비아노', Wc), ('베르멘티노', Wc)]
    rows = [('피에몬테', {'네비올로': 2, '바르베라': 2, '모스카토': 2}),
            ('롬바르디아', {'네비올로': 1}),
            ('베네토', {'글레라': 2, '코르비나': 2, '가르가네가': 2, '피노 그리조': 2}),
            ('트렌티노·프리울리', {'피노 그리조': 2, '글레라': 1}),
            ('에밀리아로마냐', {'람브루스코': 2, '산지오베제': 2, '트레비아노': 2}),
            ('토스카나', {'산지오베제': 2, '트레비아노': 1, '베르멘티노': 1}),
            ('마르케·움브리아', {'산지오베제': 2, '몬테풀차노': 2, '트레비아노': 1}),
            ('아브루초', {'몬테풀차노': 2, '트레비아노': 2}),
            ('캄파니아', {'알리아니코': 2}),
            ('풀리아', {'프리미티보': 2, '산지오베제': 1}),
            ('시칠리아', {'네로 다볼라': 2}),
            ('사르데냐', {'베르멘티노': 2})]
    b.append(chart('어느 주가 어느 품종을 쓰나', matrix(cols, rows, lw=150, w=980, aria='이탈리아 주와 주요 품종의 짝', stagger=True), '빨강은 적포도, 금색은 청포도',
                   '롬바르디아의 프란차코르타는 샤르도네와 피노 네로를, 시칠리아는 청포도 카타라토를, 사르데냐는 칸노나우를 함께 사용.'))
    b.append('</section>')

    # 07 스파클링
    b.append(sec('08', 'sparkling', '이탈리아의 기포', '프로세코가 전부는 아님. 만드는 방식에 따라 맛이 갈림. 탱크와 병 속 2차 발효가 어떻게 다른지는 와인의 세계 <a href="index.html#making-sparkling">만드는 법</a>에 그림으로 설명.'))
    fr = hbar([('기본', 18, SPARK), ('사텐 · 로제', 24, SPARK), ('밀레지마토(빈티지)', 30, '#7A7624'), ('리제르바', 60, '#5C591A')], unit='개월', lw='10em')
    b.append('<div class="g2">'
             + table(['이름', '방식', '품종', '스타일'], [
                 ['프로세코', '탱크에서 2차 발효', '글레라', '가볍고 과일 향이 풍부. 베네토와 프리울리.'],
                 ['프란차코르타', '병 속 2차 발효', '샤르도네, 피노 네로', '효모와의 긴 숙성에서 오는 빵 향. 롬바르디아.'],
                 ['트렌토 DOC', '병 속 2차 발효', '샤르도네', '알프스 기슭의 산뜻한 스파클링.'],
                 ['아스티', '탱크에서 발효 한 번', '모스카토', '달고 낮은 도수. 피에몬테.'],
                 ['람브루스코', '주로 탱크', '람브루스코', '기포가 있는 레드. 에밀리아로마냐.'],
             ], minw=520)
             + chart('프란차코르타의 효모 숙성', fr, '병 속 최소 기간',
                     '샴페인 논빈티지의 최소 숙성이 15개월이니, 프란차코르타 기본 등급 쪽이 조금 더 긴 편. 출하량 비교는 <a href="index.html#types">와인의 세계</a>에 정리.')
             + '</div></section>')

    return page(
        key='italy', title='이탈리아 와인 — 와인의 세계',
        search='이탈리아 20개 주의 와인 생산량 지도, DOCG·DOC·IGT 등급, 바롤로·브루넬로·키안티 클라시코의 숙성 규정, 토착 품종과 산지의 짝, 프로세코와 프란차코르타, 대표 와인 열일곱 병의 포도와 만드는 법을 그림으로 정리.',
        kicker=kicker('italy'), h1='토착 품종의 나라<br><em>이탈리아</em>',
        sub='세계에서 와인을 가장 많이 만드는 나라. 산지오베제, 네비올로처럼 <b>다른 나라에는 거의 없는 품종</b>으로 만들기 때문에, '
            '이탈리아 와인은 주와 품종을 함께 외우는 편이 빠름.',
        facts=[('4,440', '만 hl', '2025년 생산량. <b>세계 1위</b>.'), ('79', '개', 'DOCG 수. DOC는 333개, IGT는 119개.'),
               ('2,100', '만 hl', '2025년 수출량. <b>세계 1위</b>. 금액으로는 프랑스 다음.'), ('72.6', '만 ha', '포도밭 면적.')],
        toc=[('map', '20개 주 지도', C), ('docg', '등급', INK3), ('aging', '숙성 규정', RED), ('supertuscan', '슈퍼 투스칸', '#93344D'),
             ('regions', '주요 산지', '#5C9C74'), ('inside', '대표 와인의 병 속', '#93344D'),
             ('grapes', '품종', WHITE), ('sparkling', '스파클링', SPARK)],
        body=''.join(b),
        sources=[
            ('OIV, State of the World Wine Sector in 2025: 생산·면적·수출', 'https://www.oiv.int/sites/default/files/2026-05/OIV-State_of_the_World_Wine_Sector_in_2025.pdf'),
            ('ISMEA(이탈리아 농식품시장연구소): 주별 생산량(2024, Agea 신고 기준), 품종별 면적(2022)', 'https://www.ismeamercati.it/'),
            ('Federdoc: DOCG·DOC·IGT 개수(2026.1)', 'https://www.federdoc.com/'),
            ('ISTAT: 등급별 생산 비중(2025)', 'https://www.istat.it/'),
            ('Consorzio di Tutela Barolo Barbaresco: 최소 숙성 기간', 'https://www.langhevini.it/'),
            ('Consorzio del Vino Brunello di Montalcino: 숙성과 출시 규정', 'https://www.consorziobrunellodimontalcino.it/'),
            ('Consorzio Vino Chianti Classico: 산지오베제 비율과 세 등급', 'https://www.chianticlassico.com/'),
            ('Consorzio Franciacorta · Consorzio Valpolicella: 효모 숙성 기간, 아마로네 규정', 'https://www.franciacorta.wine/'),
            ('피에몬테 주정부: 바롤로 DOCG 생산 규정(38개월, 그중 나무통 18개월, 리제르바 62개월)', 'https://www.regione.piemonte.it/web/media/6424/download'),
            ('피에몬테 주정부: 바르바레스코 DOCG 생산 규정(26개월, 그중 나무통 9개월, 리제르바 50개월)', 'https://www.regione.piemonte.it/web/media/6408/download'),
            ('Consorzio del Vino Brunello di Montalcino: 생산 규정(오크통 24개월, 병 4개월, 판매 시작일)', 'https://consorziobrunellodimontalcino.it/files/Disciplinari/disciplinare-bdm-19-a4-bdm.pdf'),
            ('이탈리아 소믈리에 협회(AIS) 게재본: 키안티 클라시코 DOCG 생산 규정(세 등급의 숙성 기간, 나무통 기간 없음)', 'https://aisitalia.it/Disciplinari/Toscana/DOCG/Chianti%20Classico.pdf'),
            ('Consorzio Vino Chianti Classico: 생산 규정 영문본(2023)', 'https://www.chianticlassico.com/wp-content/uploads/2024/01/Production-Code-2023.pdf'),
            ('Consorzio Vino Chianti Classico: 등급별 최소 숙성 안내(안나타 12개월)', 'https://www.chianticlassico.com/vino/tipologie/'),
            ('이탈리아 소믈리에 협회(AIS) 게재본: 비노 노빌레 디 몬테풀차노 DOCG 생산 규정(2년, 나무통 12~24개월, 리제르바 3년)', 'https://aisitalia.it/Disciplinari/Toscana/DOCG/Vino%20Nobile%20di%20Montepulciano.pdf'),
            ('유럽연합 관보 C/2025/2742: 비노 노빌레 디 몬테풀차노 규정 고시(2년, 그중 나무통 1년 이상)', 'https://eur-lex.europa.eu/eli/C/2025/2742/oj'),
            ('이탈리아 소믈리에 협회(AIS) 게재본: 아마로네 델라 발폴리첼라 DOCG 생산 규정(2년, 리제르바 4년)', 'https://aisitalia.it/Disciplinari/Veneto/DOCG/Amarone%20della%20Valpolicella.pdf'),
            ('Consorzio Valpolicella: 아마로네 생산 규정 영문본(나무통 의무 없음, 산지 설명 조항의 나무통 숙성)', 'https://www.consorziovalpolicella.it/wp-content/uploads/2021/03/DOCG_Amarone_della_Valpolicella-ENG.pdf'),
            ('캄파니아 주정부: 타우라시 DOCG 생산 규정(3년, 그중 나무통 1년, 리제르바 4년과 18개월)', 'https://agricoltura.regione.campania.it/pubblicazioni/pdf/DOCGTAU1.PDF'),
            ('이탈리아 관보 2017년 8월 16일 제190호: DOP 와인의 오크 조각 사용 금지 장관령(2017년 6월 21일)', 'https://www.gazzettaufficiale.it/eli/gu/2017/08/16/190/sg/html'),
            ('유럽연합 위임규정 2019/934(채택본, 영국 법령 사이트 게재): 양조와 숙성에 오크 조각 사용 허용 조건', 'https://www.legislation.gov.uk/eur/2019/934/pdfs/eur_20190934_adopted_en.pdf'),
            ('Allegrini: 아마로네 델라 발폴리첼라 클라시코 2020 기술 자료(바리크 18개월 이상)', 'https://allegrini.it/wp-content/uploads/2025/02/2020_Amarone_ita.pdf'),
            ('Bertani: 아마로네 클라시코 소개(슬라보니아 오크 큰 통 7년)', 'https://bertani.net/it/vini/amarone-classico'),
            ('Banfi: 키안티 클라시코 리제르바 2023 기술 자료(60·90 hl 프랑스산 나무통 약 12개월)', 'https://www.banfi.it/wp-content/uploads/2026/02/chianti_classico_riserva_ITA_2023.pdf'),
            ('Decanter: 슈퍼 투스칸 50년(공식 정의 없음, 말의 출처, IGT 표기)', 'https://www.decanter.com/premium/supertuscans-at-50-471939/'),
            ('Wine Spectator: 슈퍼 투스칸의 뜻(키안티 규정과 IGT)', 'https://www.winespectator.com/articles/what-is-the-definition-of-a-super-tuscan-40562'),
            ('Tenuta San Guido: 사시카이아의 역사(첫 출시 빈티지 1968)', 'https://www.tenutasanguido.com/en/history'),
            ('Club Oenologique: 사시카이아 보고서(1968 빈티지의 출시 시기)', 'https://cluboenologique.com/report/sassicaia-wine-report-2022/'),
            ('Tenuta San Guido: 사시카이아 2021 자료(품종, 오크 숙성 24개월, DOC 표기)', 'https://tenutasanguido.com/en/sassicaia-2021-en'),
            ('Tenuta San Guido: 볼게리 사시카이아 DOC(1994년 하위 구역, 2013년 독립 DOC)', 'https://www.tenutasanguido.com/en/blog/bolgheri-sassicaia-doc'),
            ('이탈리아 소믈리에 협회(AIS) 게재본: 볼게리 DOC 생산 규정(1978년 디캔터 비교 시음 서술)', 'https://aisitalia.it/Disciplinari/Toscana/DOC/Bolgheri.pdf'),
            ('Consorzio Bolgheri: 볼게리 DOC의 역사(1983년 화이트와 로제, 1994년 레드)', 'https://www.bolgheridoc.com/en/history/'),
            ('Consorzio Bolgheri: 테누타 구아도 알 타소 소개(볼게리 DOC 수페리오레)', 'https://www.bolgheridoc.com/en/consorziati/tenuta-guado-al-tasso-en/'),
            ('Marchesi Antinori: 티냐넬로 소개(1970·1971년, 토스카나 IGT, 품종)', 'https://www.antinori.it/vino/tignanello-en/'),
            ('Marchesi Antinori: 티냐넬로 2012 자료(1975 빈티지부터 청포도 제외)', 'https://www.antinori.it/de/vino/tignanello-de/tignanello-2012/klima/?gen_pdf=1'),
            ('Marchesi Antinori: 솔라이아 소개(첫 생산 1978, 첫 블렌드)', 'https://antinori.it/en/vino/solaia-en'),
            ('Ornellaia: 역사와 소유(1981년 설립)', 'https://ornellaia.com/en/history-and-ownership'),
            ('Decanter: 오르넬라이아 생산자 소개(첫 빈티지 1985)', 'https://www.decanter.com/wine/producer-profiles/ornellaia-producer-profile-246008/'),
            ('Ornellaia: 2022 빈티지 자료(볼게리 DOC 수페리오레, 품종 비율)', 'https://www.ornellaia.com/filemanager/view/15ac5dec-ad5f-4daa-b380-1e1558c640fa'),
            ('Decanter: 마세토의 시작(메를로, 1987년부터 마세토라는 이름)', 'https://www.decanter.com/premium/the-making-of-a-megastar-masseto-549410/'),
            ('이탈리아 1992년 2월 10일 법률 164호 원문: IGT의 정의', 'https://www.ce.camcom.it/sites/default/files/contenuto_redazione/allegati/l164_92.pdf'),
            ('Montevertine: 레 페르골레 토르테(첫 빈티지 1977, 산지오베제 100%)', 'https://www.montevertine.it/prodotti/le-pergole-torte/'),
            ('Fontodi: 플라차넬로 델라 피에베(산지오베제 100%, Colli Toscana Centrale IGT)', 'https://www.fontodi.com/Flaccianello.html'),
            ('Fontodi: 키안티 클라시코(산지오베제 100%, 프랑스 오크 18개월 이상)', 'https://www.fontodi.com/en/Chianti-Classico-Fontodi.html'),
            ('Decanter: 이솔레 에 올레나 체파렐로(첫 생산 1980, 산지오베제)', 'https://www.decanter.com/learn/isole-e-olena-cepparello-1982-352892/'),
            ('frw.co.uk(와인 상인): 자코모 콘테르노 몬포르티노(카시나 프란차, 큰 통 7년 이상)', 'https://www.frw.co.uk/editorial/Behind-The-Bottle-Monfortino'),
            ('Decanter: 가야(소리 산 로렌초 1967 빈티지)', 'https://www.decanter.com/premium/groundbreaking-gaja-a-lifetimes-work-523817/'),
            ('Braida 자료(이탈리아 무역공사 게재): 브리코 델루첼로네(바르베라 다스티 DOCG, 첫 빈티지 1982)', 'https://www.ice.it/it/area-clienti/repository/vetrine/36304/1742915883.1844.pdf'),
            ('Falstaff: 파올로 사라코 모스카토 다스티 DOCG', 'https://www.falstaff.com/en/wines/paolo-saracco-2015-moscato-dasti-docg'),
            ('Masi: 코스타세라 아마로네 델라 발폴리첼라 클라시코 DOCG(품종)', 'https://masi.it/en/wines/costasera-amarone-valpolicella-classico-docg'),
            ('Decanter: 피에로판 생산자 소개(칼바리노, 라 로카)', 'https://www.decanter.com/premium/pieropan-producer-profile-479012/'),
            ('Bisol: 카르티체(발도비아데네 수페리오레 디 카르티체 DOCG, 107 ha)', 'https://bisol.it/bisol/en/wines/cartizze/'),
            ('안티노리: 티냐넬로 2022', 'https://www.antinori.it/en/vino/tignanello-en/?wineyear=2022'),
            ('마세토: 2022년산 자료', 'https://www.masseto.com/filemanager/view/efcbdef9-030d-4117-8c0f-96726a74b5ee'),
            ('마세토: 2019년산 자료', 'https://www.masseto.com/filemanager/view/26fc7c0e-744b-4ad4-afd1-3f6193ba669c'),
            ('비온디 산티: 브루넬로 디 몬탈치노 리제르바', 'https://www.biondisanti.it/en/prodotti/vini/7/vini/79/brunello-di-montalcino'),
            ('Wilson Daniels: 비온디 산티 리제르바', 'https://wilsondaniels.com/wine/brunello-di-montalcino-docg-riserva/'),
            ('Decanter: 비온디 산티 리제르바', 'https://www.decanter.com/premium/a-biondi-santi-riserva-vertical-434543/'),
            ('Rare Wine Co.: 자코모 콘테르노 자료', 'https://www.rarewineco.com/media/167311/conterno-tech-sheet.pdf'),
            ('가야: 바르바레스코 2023 자료', 'https://images.salsify.com/images/xgzq1u082u9vjje2e2vc/Gaja_2023_Barbaresco_Fact_Sheet.pdf'),
            ('파올로 사라코: 모스카토 다스티', 'https://paolosaracco.it/en/wines-saracco-piedmont/moscato-d-asti-docg-saracco'),
            ('아스티 DOCG 협회: 발효를 멈추는 법', 'https://www.astidocg.it/en/?p=2687'),
            ('피에몬테주: 아스티 DOCG 규정', 'https://www.regione.piemonte.it/web/media/3717/download'),
            ('마시: 아파시멘토', 'https://masi.it/en/node/479'),
            ('마시: 코스타세라', 'https://masi.it/files/masi_costasera_en.pdf'),
            ('Santa Margherita USA: 마시 코스타세라 품종 비율', 'https://www.santamargheritausa.com/wp-content/uploads/2020/04/MASI-SellSheet-2020.pdf'),
            ('Decanter(마시 협찬 기사): 코스타세라 숙성', 'https://www.decanter.com/wine/veneto/a-benchmark-for-the-category-masis-costasera-amarone-della-valpolicella-classico/'),
            ('피에로판: 칼바리노', 'https://www.pieropan.it/scheda-tecnica-vini/Calvarino_en.pdf'),
            ('비솔: 카르티체', 'https://bisol.it/bisol/wp-content/uploads/sites/2/2021/10/Cartizze-Valdobbiadene-Superiore-di-Cartizze-DOCG-Dry-_2025-en.pdf'),
            ("카 델 보스코: 퀴베 프레스티지 48번째 에디션", 'https://www.cadelbosco.com/wp-content/uploads/2025/12/Cuvee_Prestige_Ed_48_ENG.pdf'),
            ('마스트로베라르디노: 라디치 타우라시', 'https://mastroberardino.com/wp-content/uploads/2025/06/RADICI-TAURASI-DOCG-1.pdf'),
            ('베난티: 에트나 로소', 'https://benanti.it/wines/BENANTI-Product-profile-Etna-Rosso.pdf'),
            ('돈나푸가타: 벤 리에 2023', 'https://www.donnafugata.it/wp-content/uploads/2026/06/Ben-Rye-2023-DF-EN.pdf'),
        ],
        pager=country_pager('italy'))
