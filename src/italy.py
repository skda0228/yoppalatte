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
    side = chart('주별 생산량', bars, '2024 · 만 hl', '1위 베네토는 세계에서 가장 많이 팔리는 스파클링, 프로세코의 고장.')
    leg = legend([('700만 hl 이상', SEQ[0]), ('200만~300만', SEQ[1]), ('100만~200만', SEQ[2]), ('50만~100만', SEQ[3]), ('50만 미만', SEQ[4])])
    return mapbox(svg, side, cls='even', below=leg)



def inside():
    """대표 와인의 병 속: 무슨 포도로 어떻게."""
    CS, ME, CF, PV, SG, NB = '카베르네 소비뇽', '메를로', '카베르네 프랑', '프티 베르도', '산지오베제', '네비올로'
    o = [sec('06', 'inside', '대표 와인의 병 속: 무슨 포도로, 어떻게',
             '앞에서 짚은 이름난 와인 열일곱 병이 왜 이름났고, 그 맛이 어디서 오는지. '
             '막대는 병에 섞은 품종의 비율. 해마다 조금씩 달라 어느 해의 것인지 함께 표기.')]
    o.append(subh('토스카나', '산지오베제와 보르도 품종'))
    o.append(bottles([
        dict(name='사시카이아', en='Tenuta San Guido Sassicaia', place='볼게리 사시카이아 DOC',
             grapes=[(CS, 80, None, '80 이상'), (CF, 20, None, '나머지')], basis='DOC 규정의 최소 비율',
             facts=[('이름', '가장 낮은 등급의 테이블 와인으로 1978년 세계 카베르네 시음에서 1위에 오른 와인. 슈퍼 투스칸의 문을 엶'),
                    ('밭', '자갈 섞인 땅이 보르도의 그라브를 닮았다고 보고 1944년 카베르네 소비뇽을 심음. 1968년산부터 판매'),
                    ('만들기', '보르도처럼 작은 프랑스 오크통에서 24개월. 2013년부터는 이 와인만을 위한 DOC가 따로 있음')]),
        dict(name='티냐넬로', en='Marchesi Antinori Tignanello', place='토스카나 IGT · 키안티 클라시코 지역',
             facts=[('이름', '키안티 클라시코의 밭에서 나고도 그 이름을 버린 와인. 흰 포도를 섞으라는 규정 대신 카베르네를 섞음'),
                    ('포도', '산지오베제 중심에 카베르네 소비뇽과 카베르네 프랑 소량. 비율은 밝히지 않음'),
                    ('만들기', '대부분 새 오크통에서 13개월 남짓, 병에서 12개월 더. 산지오베제의 신맛에 오크의 향을 더함')]),
        dict(name='솔라이아', en='Marchesi Antinori Solaia', place='토스카나 · 티냐넬로 농장 안 20 ha',
             grapes=[(CS, 80), (CF, 20)], basis='1978·1979년 첫 블렌드. 뒤에 산지오베제 20% 추가',
             facts=[('이름', '티냐넬로의 이웃 밭 20 ha에서, 비율을 거꾸로 세워 카베르네를 앞에 둔 와인'),
                    ('만들기', '새 프랑스 오크통에서 약 18개월. 좋은 해에만 만들어 1980, 1981, 1983, 1984, 1992년산은 없음')]),
        dict(name='오르넬라이아', en='Ornellaia', place='볼게리 DOC 수페리오레',
             grapes=[(CS, 55), (ME, 25), (CF, 10), (PV, 10)], basis='2022년산 블렌드',
             facts=[('이름', '사시카이아가 연 볼게리에 뒤이어 들어선 보르도식 블렌드. 첫 빈티지는 1985년산'),
                    ('만들기', '따로 발효한 와인을 작은 오크통(새 통 70%)에서 12개월 재운 뒤에 섞고, 6개월 더 어우러지게 함. 병에서 12개월')]),
        dict(name='마세토', en='Masseto', place='토스카나 IGT · 볼게리의 점토밭 11 ha',
             facts=[('밭', '메를로는 물을 머금는 서늘한 점토에 맞는 품종. 볼게리의 점토밭을 골라 심은 까닭으로, 보르도 우안과 같은 이치'),
                    ('포도', '메를로 중심에 최근에는 카베르네 프랑도 조금. 비율은 밝히지 않음'),
                    ('만들기', '껍질과 21~28일 우려 진하게 뽑고, 새 오크통에서 24개월, 병에서 12개월 더')]),
        dict(name='비온디 산티 브루넬로 리제르바', en='Biondi-Santi Brunello di Montalcino Riserva', place='브루넬로 디 몬탈치노 DOCG',
             grapes=[(SG, 100)], basis='DOCG 규정',
             facts=[('이름', '19세기 말, 산지오베제로 오래 묵힐 레드를 만들어 「브루넬로」라는 이름을 붙인 집안'),
                    ('만들기', '오래 견디도록 25년 넘은 나무의 포도만 골라, 좋은 해에만 리제르바로. 나무 향이 덜 배는 큰 통에서 3년'),
                    ('기다림', '2016년산이 나온 것은 2022년 11월')]),
        dict(name='폰토디 키안티 클라시코', en='Fontodi Chianti Classico', place='키안티 클라시코 DOCG · 판차노',
             grapes=[(SG, 100)], basis='',
             facts=[('이름', '한때 흰 포도를 섞어야 했던 키안티 클라시코를 산지오베제 하나로 빚은 병'),
                    ('만들기', '스테인리스에서 껍질과 3주 이상, 프랑스 오크통에서 18개월 이상'),
                    ('함께', '가장 좋은 밭의 포도는 따로 24개월 재워 플라차넬로 델라 피에베로 냄')]),
    ], cols=4))
    o.append(subh('피에몬테', '네비올로와 모스카토'))
    o.append(bottles([
        dict(name='자코모 콘테르노 몬포르티노', en='Giacomo Conterno Barolo Riserva Monfortino', place='바롤로 DOCG · 세라룽가 달바',
             grapes=[(NB, 100)], basis='DOCG 규정',
             facts=[('이름', '제1차 세계대전에서 돌아온 자코모 콘테르노가, 가장 좋은 해의 네비올로가 어디까지 가는지 보려고 만든 바롤로. 첫 빈티지는 1920년대'),
                    ('만들기', '껍질과 약 4주 우려 떫은맛을 한껏 뽑고, 그 맛이 풀리도록 큰 통에서 7년 이상. 규정의 18개월보다 네 배 넘게 긴 시간'),
                    ('귀함', '빼어난 해에만 만들어 한 해 평균 약 700상자')]),
        dict(name='가야 바르바레스코', en='Gaja Barbaresco', place='바르바레스코 DOCG',
             grapes=[(NB, 100)], basis='2023년산 자료',
             facts=[('이름', '바롤로에 견주어 덜 알려졌던 바르바레스코를 세계에 알린 집. 송이를 솎아 수확을 줄이고, 밭 하나만 담은 병(소리 산 로렌초, 1967년산)과 작은 오크통을 일찍 들여옴'),
                    ('만들기', '14개 밭을 따로 발효해 오크통에서 12개월 재우고, 섞은 뒤 12개월 더')]),
        dict(name='파올로 사라코 모스카토 다스티', en="Paolo Saracco Moscato d'Asti", place='모스카토 다스티 DOCG', kind=SWEET,
             grapes=[('모스카토 비앙코', 100)], basis='',
             facts=[('맛', '도수 5%쯤에서 차게 식혀 발효를 멈춤. 남은 당이 단맛이 되고, 갇힌 탄산이 약한 기포가 됨'),
                    ('만들기', '짠 즙을 영하 3℃에 재워 두었다가 필요한 만큼씩 발효. 갓 딴 포도의 향을 지키는 방법')]),
    ], cols=3))
    o.append(subh('베네토 · 롬바르디아', '말린 포도, 화산 토양, 두 가지 기포'))
    o.append(bottles([
        dict(name='마시 코스타세라 아마로네', en='Masi Costasera Amarone', place='아마로네 델라 발폴리첼라 클라시코 DOCG',
             grapes=[('코르비나', 70), ('론디넬라', 25), ('몰리나라', 5)], basis='미국 수입사 자료',
             facts=[('말리기', '대나무 발 위에서 100일 넘게. 무게가 30~40% 줄며, 그냥 빚으면 묽은 코르비나에 당과 향이 모임'),
                    ('맛', '진해진 당을 끝까지 발효하니 달지 않고 도수가 15%. 큰 오크통에서 30개월 다듬음')]),
        dict(name='피에로판 칼바리노', en='Pieropan Calvarino', place='소아베 클라시코 DOC', kind=WHITE,
             grapes=[('가르가네가', 70), ('트레비아노 디 소아베', 30)], basis='',
             facts=[('밭', '화산이 남긴 응회암과 현무암 언덕'),
                    ('만들기', '밭의 맛을 가리지 않게 나무통 없이, 시멘트 탱크에서 효모 앙금과 1년. 앙금이 부드러움을 보탬')]),
        dict(name='비솔 카르티체', en='Bisol Cartizze', place='발도비아데네 수페리오레 디 카르티체 DOCG', kind=SPARK,
             grapes=[('글레라', 100)], basis='',
             facts=[('밭', '발도비아데네에서 가장 이름난 언덕 카르티체. 여러 생산자가 나눠 가진 전체가 107 ha뿐'),
                    ('기포', '글레라의 과일 향이 살도록 병이 아니라 탱크에서 약 석 달 2차 발효'),
                    ('당도', '라벨은 「Dry」지만 남은 당이 20 g/L라 살짝 달콤한 술')]),
        dict(name='카 델 보스코 퀴베 프레스티지', en="Ca' del Bosco Cuvée Prestige", place='프란차코르타 DOCG', kind=SPARK,
             grapes=[('샤르도네', 80.5), ('피노 누아', 18), ('피노 비앙코', 1.5)], basis='48번째 에디션(2023년 기반)',
             facts=[('섞기', '샴페인처럼 여러 해를 섞음. 2023년 와인 88%에 2022년과 2021년 것 12%'),
                    ('기포', '병 속에서 효모 앙금과 평균 25개월. 규정의 18개월보다 길게 두어 빵 향을 얻음'),
                    ('당도', '1.5 g/L만 더한 엑스트라 브뤼')]),
    ], cols=4))
    o.append(subh('남부와 섬', '화산과 볕'))
    o.append(bottles([
        dict(name='마스트로베라르디노 라디치 타우라시', en='Mastroberardino Radici Taurasi', place='타우라시 DOCG · 캄파니아',
             grapes=[('알리아니코', 100)], basis='',
             facts=[('이름', '남부의 네비올로라 불리는 알리아니코의 대표. 10월 말에야 따는 늦은 포도라 신맛과 타닌이 강함'),
                    ('만들기', '그래서 오크통에서 24개월, 병에서 다시 약 24개월')]),
        dict(name='베난티 에트나 로소', en='Benanti Etna Rosso', place='에트나 DOC · 시칠리아',
             grapes=[('네렐로 마스칼레제', 82.5, None, '80~85'), ('네렐로 카푸초', 17.5, None, '15~20')], basis='',
             facts=[('밭', '활화산 에트나의 비탈, 해발 450~900 m. 남쪽 섬인데도 밤이 차서 신맛이 살아 있음'),
                    ('만들기', '그 섬세한 맛을 가리지 않게 80%는 스테인리스, 20%만 쓰던 오크통에서 8~10개월')]),
        dict(name='돈나푸가타 벤 리에', en='Donnafugata Ben Ryé', place='파시토 디 판텔레리아 DOC', kind=SWEET,
             grapes=[('지비보', 100)], basis='',
             facts=[('밭', '시칠리아와 아프리카 사이의 판텔레리아섬. 바람을 피하려고 땅을 파고 낮게 키우는 포도나무'),
                    ('맛', '볕에 말린 포도를 발효 중인 즙에 여러 번 나눠 넣어 단맛과 향을 우려냄. 도수 14.5%에 당이 199 g/L')]),
    ], cols=3))
    o.append('<p class="note">바롤로와 브루넬로의 전통은 수천 리터의 큰 통, 슈퍼 투스칸은 225 L 작은 통. 작고 새것일수록 나무 향이 진함.</p>')
    o.append('</section>')
    return ''.join(o)


def build():
    b = []
    b.append(sec('01', 'map', '20개 주가 모두 산지',
                 '알프스 기슭에서 시칠리아까지, 20개 주 모두에서 와인 생산. 그런데 많이 만드는 곳과 이름난 곳은 다름. 색이 가장 짙은 세 주가 전체의 60%를 만들지만, 이름난 토스카나와 피에몬테는 각각 6% 남짓.'))
    b.append(region_map())
    b.append('</section>')

    # 02 등급
    b.append(sec('02', 'docg', '등급: DOCG에서 IGT까지',
                 '병목에 두른 띠가 곧 등급. 가장 위의 DOCG는 정부가 품질까지 보증한다는 뜻이라, 시음 검사를 거치고 병마다 번호가 붙은 띠를 두름. 세 번째 칸 IGT는 나중에 생긴 자리로, 규정을 벗어난 명품들이 만들어 낸 등급.'))
    pyr = pyramid([('DOCG · 79개', '통제·보증 원산지. 가장 엄격.', C), ('DOC · 333개', '통제 원산지. 품종·수확량·숙성을 규정.', '#5C9C74'),
                   ('IGT · 119개', '지역 표시. 품종 선택이 자유.', '#9CC5AC'), ('Vino', '산지 표시 없는 와인.', '#D5E6DB')], w=540, tier=54, aria='이탈리아 와인 등급 4단계')
    b.append('<div class="g2">'
             + chart('네 단계', pyr, '2026년 1월 기준 개수', 'DOC는 1966년, 그 위의 DOCG는 1980년, IGT는 1992년에 시작. 유럽연합의 이름으로는 DOCG와 DOC가 PDO(DOP), IGT가 PGI(IGP).')
             + '<div>'
             + chart('등급별 생산 비중', share([('DOP(DOCG+DOC)', 47, C), ('IGP(IGT)', 28, '#79B38D'), ('그 밖', 25, '#B9BEC4')]), '2025 · %')
             + chart('라벨에 붙는 말', '<ul class="terms"><li><b>Classico</b>그 산지가 처음 시작된 중심 구역. 키안티 클라시코, 소아베 클라시코.</li><li><b>Gran Selezione</b>키안티 클라시코만 쓰는 최고 등급. 2026년 11월 법으로 다른 산지의 사용을 막음.</li>'
                     '<li><b>Superiore</b>기본보다 알코올 도수 기준이 높음.</li>'
                     '<li><b>Riserva</b>기본보다 오래 숙성. 기간은 산지마다 다름.</li></ul>', '산지 이름 뒤에 표기')
             + '</div></div>')
    b.append('</section>')

    # 03 숙성
    b.append(sec('03', 'aging', '이름난 레드의 최소 숙성 기간',
                 '네비올로와 산지오베제는 신맛과 떫은맛이 강해, 갓 빚은 와인은 마시기 힘듦. 그래서 이름난 레드는 팔기 전에 재워야 하는 기간을 법으로 규정. '
                 '짙은 부분은 그중 오크통에서 보내야 하는 최소 기간, 빗금 막대는 오크통 기간을 정하지 않은 와인.'))
    # (이름, 오크통 최소 개월 | None, 출시까지 개월 | (막대용 개월, 칸에 적을 글)) — 수치는 각 생산 규정(disciplinare)
    aging = agerows([
        ('바르바레스코', 9, 26), ('바르바레스코 리제르바', 9, 50),
        ('바롤로', 18, 38), ('바롤로 리제르바', 18, 62),
        ('브루넬로 디 몬탈치노', 24, (50, '5년째 1월')), ('브루넬로 디 몬탈치노 리제르바', 24, (62, '6년째 1월')),
        ('키안티 클라시코 기본', None, 12), ('키안티 클라시코 리제르바', None, 24),
        ('키안티 클라시코 그란 셀레치오네', None, 30),
        ('비노 노빌레 디 몬테풀차노', 12, 24), ('비노 노빌레 리제르바', 12, 36),
        ('아마로네 델라 발폴리첼라', None, 24), ('아마로네 리제르바', None, 48),
        ('타우라시', 12, 36), ('타우라시 리제르바', 18, 48),
    ], 62, lw='15.5em')
    sangio = hbar([('비노 노빌레', 70, '#C58796'), ('키안티 클라시코', 80, '#A9566B'), ('그란 셀레치오네', 90, '#93344D', '키안티 클라시코의 최고 등급 · 2027년산부터'), ('브루넬로', 100, RED)],
                  unit='%', maxv=100, lw='8.5em')
    b.append(chart('출시까지 최소 몇 개월, 그중 오크통은', aging, '생산 규정의 최소 기간',
                   '바롤로와 바르바레스코는 같은 네비올로. 바르바레스코 쪽이 더 낮고 따뜻한 땅이라 와인이 먼저 부드러워지니, 규정도 1년 짧음. '
                   '브루넬로의 <b>5년째 1월</b>은 판매를 시작하는 날로 정한 규정(리제르바는 6년째). 그 안에 오크통 24개월과 병 4개월(리제르바 6개월)이 의무이고, 막대는 수확한 해 11월부터 센 길이. '
                   '키안티 클라시코 기본 등급의 12개월은 생산자 협회의 안내, 비노 노빌레의 오크통 12개월은 고를 수 있는 세 방식 가운데 가장 짧은 것.'))
    b.append('<div class="g2">'
             + box('「오크통 규정 없음」의 뜻', '어떤 통에 얼마나 둘지를 생산자에게 맡긴다는 뜻. 그래서 같은 아마로네도 알레그리니는 작은 오크통에서 18개월, 베르타니는 큰 통에서 7년. 나무 향만 빨리 내는 오크 조각은 2017년부터 모든 DOC와 DOCG에서 금지.')
             + '<div>'
             + chart('산지오베제를 얼마나 넣어야 하나', sangio, '규정이 정한 최소 비율',
                     '키안티는 여러 품종을 섞어 마시기 좋게 맞추던 와인이고, 브루넬로는 처음부터 산지오베제로 오래 묵히려고 만든 와인. 그래서 다른 품종을 섞지 못함.')
             + box('몬테풀차노는 둘', '<b>비노 노빌레 디 몬테풀차노</b>는 토스카나의 마을 몬테풀차노에서 산지오베제로 양조. '
                   '<b>몬테풀차노 다브루초</b>는 아브루초 주에서 몬테풀차노라는 품종으로 양조. 이름만 같은 다른 와인.')
             + '</div></div></section>')

    # 04 슈퍼 투스칸
    b.append(sec('04', 'supertuscan', '슈퍼 투스칸',
                 '1967년의 키안티 규정은 산지오베제에 흰 포도를 10~30% 섞게 했고, 해안의 볼게리에는 레드의 규정이 아예 없었음. '
                 '그래서 더 진한 레드를 만들려던 토스카나의 생산자들은 규정을 버리고 가장 낮은 등급인 테이블 와인으로 판매. 이름과 값이 등급을 앞지르자 법이 뒤따라 바뀜.'))
    nm = lambda ko, orig: (f'{ko} <span style="font-family:var(--mono);font-size:.74rem;font-weight:500;'
                           f'color:var(--ink-3);white-space:nowrap">{orig}</span>')
    b.append(chart('규정 밖에서 나온 여덟 와인', timeline([
        ('1968', nm('사시카이아', 'Sassicaia'),
         '볼게리의 자갈 섞인 땅이 보르도의 그라브를 닮았다고 본 마리오 인치사 후작이 카베르네를 심은 와인. 집안에서만 마시다가 1968년산부터 판매. 1978년 잡지 디캔터의 세계 카베르네 시음에서 1위.'),
        ('1971', nm('티냐넬로', 'Tignanello'),
         '안티노리 가문이 키안티 클라시코의 밭에서 만들었지만, 카베르네를 섞고 작은 오크통에서 재우니 규정 밖. 그래서 1971년산부터 키안티라는 이름을 떼고 밭 이름으로 판매. 1975년산부터는 흰 포도도 뺌.'),
        ('1977', nm('레 페르골레 토르테', 'Le Pergole Torte'), '외국 품종 없이도 규정 밖이던 와인. 키안티에 산지오베제 100%가 허용되지 않던 때, 라다 인 키안티의 몬테베르티네가 산지오베제 하나로 만듦.'),
        ('1978', nm('솔라이아', 'Solaia'),
         '티냐넬로와 같은 농장, 거꾸로 된 비율. 카베르네 소비뇽 80%로 시작해 뒤에 산지오베제를 더함.'),
        ('1980', nm('체파렐로', 'Cepparello'), '키안티 클라시코 땅의 산지오베제 100%. 규정에 맞지 않아 그 이름을 쓰지 못함. 이솔레 에 올레나의 파올로 데 마르키가 만듦.'),
        ('1981', nm('플라차넬로 델라 피에베', 'Flaccianello della Pieve'),
         '폰토디의 산지오베제 100%. 규정이 풀린 지금은 키안티 클라시코의 최고 등급에 들 수 있는데도 스스로 IGT로 남은 와인.'),
        ('1985', nm('오르넬라이아', 'Ornellaia'),
         '사시카이아의 성공을 뒤따라 볼게리에 들어선 와인. 1981년 로도비코 안티노리가 세우고, 보르도처럼 카베르네 소비뇽과 메를로를 섞음.'),
        ('1987', nm('마세토', 'Masseto'),
         '오르넬라이아의 점토밭에서 난 메를로. 따로 담을 만큼 뛰어나 1987년산부터 제 이름을 얻음.'),
    ], C), '첫 빈티지 순서',
        '슈퍼 투스칸은 법의 이름이 아니라 별명. 그래서 보르도 품종을 섞은 것도, 산지오베제 100%도 모두 이 이름으로 부름.'))
    b.append(box('테이블 와인에서 독립 DOC까지',
                 '규정 밖의 명품을 담으려고 1992년 새 등급 IGT를 만들어, 지금은 대부분 IGT로 표기. 볼게리는 1994년부터 레드도 DOC가 됐고, 키안티 클라시코도 1990년대 중반 산지오베제 100%를 허용한 뒤 2006년에는 흰 포도를 금지. '
                 '2013년 볼게리 사시카이아는 한 농장의 와인만을 위한 DOC로 독립.'))
    b.append('</section>')

    # 05 산지
    b.append(sec('05', 'regions', '주요 산지', '북쪽은 알프스 기슭의 서늘한 산지, 가운데는 구릉의 산지오베제, 남쪽과 섬은 햇볕 많은 토착 품종의 땅.'))
    G, GS = C, CINFO['italy']['soft']
    b.append(cards([
        dict(no='NORD-OVEST', name='피에몬테', color=G, soft=GS, line='네비올로의 고향',
             desc='네비올로는 안개(네비아)에서 왔다고 하는 이름처럼 늦가을에야 익는 품종. 색은 옅지만 타닌과 신맛이 모두 강해, 바롤로와 바르바레스코는 10년쯤 지나야 부드러워짐.<br><br>'
                  '그동안 이곳 사람들이 날마다 마시던 것은 신맛이 산뜻한 바르베라. 모스카토 다스티는 발효를 일찍 멈춰 단맛과 약한 기포를 남긴 와인.',
             wines=[('브라이다 브리코 델루첼로네', 'Braida Bricco dell\'Uccellone', '날마다 마시던 바르베라를 작은 오크통에서 재워 고급 와인으로 만든 병. 첫 빈티지 1982년')]),
        dict(no='NORD-EST', name='베네토', color=G, soft=GS, line='생산량 1위',
             desc='양의 큰 몫은 글레라로 빚는 스파클링 프로세코. 탱크에서 짧게 만들어 많이 낼 수 있음.<br><br>'
                  '명성은 아마로네가 맡음. 주 품종 코르비나는 그냥 빚으면 묽은 편이라, 딴 포도를 몇 달 <a href="index.html#making-sweet">말려</a> 당과 향을 모은 뒤에 발효. 달콤한 레초토를 만들다 통 하나가 끝까지 발효돼 생겼다는 이야기가 전함.<br><br>'
                  '화이트는 화산 언덕의 가르가네가로 만드는 소아베.'),
        dict(no='CENTRO', name='토스카나', color=G, soft=GS, line='산지오베제의 땅',
             desc='산지오베제는 신 체리 향에 신맛이 높은 품종. 안쪽 구릉의 키안티 클라시코와 브루넬로가 모두 이 포도로 이름을 얻음. 키안티 클라시코 병목의 검은 수탉은 피렌체와 시에나의 경계 다툼에서 왔다는 전설. 닭이 울면 떠난 두 기사가 만나는 곳을 경계로 삼기로 했는데, 피렌체가 굶긴 수탉이 한밤에 울어 땅을 거의 차지했다고 전함.<br><br>'
                  '해안의 볼게리는 보르도를 닮은 자갈땅이라 카베르네 소비뇽과 메를로를 심음. 규정에 없던 이 와인들이 슈퍼 투스칸의 시작.',
             chips=[('슈퍼 투스칸', '#supertuscan')]),
        dict(no='NORD', name='롬바르디아', color=G, soft=GS, line='프란차코르타',
             desc='1961년 젊은 양조가 프랑코 칠리아니가 샴페인처럼 병 속에서 다시 발효한 와인을 처음 낸 뒤, 프란차코르타는 이탈리아의 병 속 발효 스파클링을 대표하는 이름이 됨.<br><br>'
                  '알프스 골짜기 발텔리나는 네비올로로 레드를 만듦.'),
        dict(no='NORD-EST', name='트렌티노알토아디제 · 프리울리', color=G, soft=GS, line='알프스 기슭의 화이트',
             desc='알프스 기슭이라 서늘해 신맛이 살아 있는 화이트의 땅. 세계에 팔리는 이탈리아 피노 그리조가 대부분 이 일대와 베네토산. 그 신맛은 스파클링에도 맞아, 병 속에서 발효하는 트렌토 DOC가 나옴.'),
        dict(no='CENTRO', name='에밀리아로마냐', color=G, soft=GS, line='람브루스코',
             desc='햄과 치즈, 기름진 요리의 고장. 그래서 입안을 씻어 주는 기포와 신맛을 지닌 레드 람브루스코가 식탁의 술로 자람. 동쪽의 로마냐는 산지오베제.'),
        dict(no='CENTRO', name='아브루초 · 마르케', color=G, soft=GS, line='아드리아해 쪽',
             desc='아브루초의 레드는 몬테풀차노 다브루초. 색이 짙으면서도 부드럽고 값이 부담 없는 와인. 마르케의 화이트는 신맛이 좋은 베르디키오.'),
        dict(no='SUD', name='캄파니아 · 풀리아', color=G, soft=GS, line='남부의 진한 레드',
             desc='같은 남부의 진한 레드지만 성격은 반대. 캄파니아의 알리아니코는 산자락에서 10월 말까지 익는 늦은 품종. 타닌이 강해 남부의 네비올로라 불리고, 오래 재운 타우라시가 대표.<br><br>'
                  '풀리아의 프리미티보는 「먼저 익는다」는 뜻의 이름처럼 이른 품종. 미국의 진판델과 같은 포도.',
             chips=[('미국의 진판델', 'usa.html')]),
        dict(no='ISOLE', name='시칠리아 · 사르데냐', color=G, soft=GS, line='두 섬',
             desc='시칠리아에서 가장 이름난 곳은 활화산 에트나의 비탈. 해발 450~1,100 m라 밤낮의 기온 차가 커서, 더운 섬인데도 네렐로 마스칼레제로 산뜻한 레드를 만듦.<br><br>'
                  '마르살라는 1773년 영국 상인 우드하우스가 긴 뱃길에도 상하지 않는 술임을 알아보고 영국에 내다 판 주정강화 와인.<br><br>'
                  '사르데냐의 칸노나우는 그르나슈와 같은 품종.'),
    ]))
    b.append('</section>')

    # 06 품종
    b.append(inside())
    b.append(sec('07', 'grapes', '토착 품종의 나라',
                 '19세기 후반에야 한 나라가 된 이탈리아는 그전까지 지방마다 말도 음식도 포도도 따로. 그래서 가장 넓게 심은 열 품종을 합쳐도 전체 67만 ha의 45%에 그침.'))
    gr = [('산지오베제', 6.51, RED), ('글레라', 3.89, WHITE, '프로세코의 품종'), ('피노 그리조', 3.15, WHITE), ('카타라토', 3.11, WHITE, '시칠리아'),
          ('몬테풀차노', 3.08, RED), ('트레비아노 토스카노', 2.71, WHITE, '프랑스 이름 위니 블랑'), ('샤르도네', 2.36, WHITE), ('바르베라', 1.97, RED),
          ('프리미티보', 1.91, RED), ('메를로', 1.88, RED)]
    b.append(chart('가장 넓게 심은 열 품종', hbar(gr, d=2, lw='10em'), '2022 · 만 ha',
                   '빨강은 적포도, 금색은 청포도. 열 가운데 프랑스에서 건너온 품종은 피노 그리조(피노 그리), 샤르도네, 메를로 셋뿐.'))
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
                   '표에 없는 것: 롬바르디아의 프란차코르타는 샤르도네와 피노 누아, 시칠리아는 청포도 카타라토, 사르데냐는 칸노나우.'))
    b.append('</section>')

    # 07 스파클링
    b.append(sec('08', 'sparkling', '이탈리아의 기포', '기포를 어디에 가두는가에 따라 맛이 갈림. 탱크에서 짧게 만들면 프로세코처럼 포도의 과일 향이, 병 속에서 효모와 오래 두면 프란차코르타처럼 빵 향이 앞섬. 프로세코는 본디 포도의 이름. 누구나 심고 그 이름을 쓰자 2009년 포도는 <b>글레라</b>로 고쳐 부르고, 프로세코는 산지의 이름으로 묶어 지킴. 두 방식의 그림은 와인의 세계 <a href="index.html#making-sparkling">만드는 법</a>에.'))
    fr = hbar([('기본', 18, SPARK), ('사텐 · 로제', 24, SPARK), ('밀레지마토(빈티지)', 30, '#7A7624'), ('리제르바', 60, '#5C591A')], unit='개월', lw='10em')
    b.append('<div class="g2">'
             + table(['이름', '방식', '품종', '스타일'], [
                 ['프로세코', '탱크에서 2차 발효', '글레라', '짧게 만들어 가볍고 과일 향이 풍부. 베네토와 프리울리.'],
                 ['프란차코르타', '병 속 2차 발효', '샤르도네, 피노 누아', '효모와 오래 재워 얻는 빵 향. 롬바르디아.'],
                 ['트렌토 DOC', '병 속 2차 발효', '샤르도네', '알프스 기슭의 서늘함이 남긴 산뜻한 신맛.'],
                 ['아스티', '탱크에서 발효 한 번', '모스카토', '발효를 도중에 멈춰 달고 도수가 낮음. 피에몬테.'],
                 ['람브루스코', '주로 탱크', '람브루스코', '기름진 음식에 맞춘, 기포가 있는 레드. 에밀리아로마냐.'],
             ], minw=520)
             + chart('프란차코르타의 효모 숙성', fr, '병 속 최소 기간',
                     '기본 등급도 샴페인 논빈티지(15개월)보다 석 달 긴 규정. 세계 출하량 비교는 <a href="index.html#types">와인의 세계</a>에.')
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
            ('Wikipedia: Chianti. 1967년 규정의 흰 포도, 산지오베제 100% 허용, 2006년의 금지', 'https://en.wikipedia.org/wiki/Chianti'),
            ('Wine Spectator: 산지오베제로 만든 슈퍼 투스칸', 'https://www.winespectator.com/articles/super-tuscans-sangiovese-103126'),
            ('테누타 산 귀도: 사시카이아의 역사', 'https://www.tenutasanguido.com/en/estate'),
            ('Jancis Robinson: 피에몬테', 'https://www.jancisrobinson.com/learn/wine-regions/italy/piemonte'),
            ('Jancis Robinson: 비온디 산티', 'https://www.jancisrobinson.com/articles/drinking-history-biondi-santi-back-to-1955'),
            ('Fine+Rare: 몬포르티노', 'https://www.frw.co.uk/editorial/Behind-The-Bottle-Monfortino'),
            ('Fine+Rare: 가야', 'https://www.frw.co.uk/editorial/gaja-the-legendary-estate-at-the-heart-of-barbaresco'),
            ('GuildSomm: 아마로네', 'https://www.guildsomm.com/public_content/features/articles/b/bryce-wiatrak/posts/decoding-amarone'),
            ('프란차코르타 협회: 역사', 'https://www.franciacorta.wine/en/region/origins-history/'),
            ('Decanter: 람브루스코와 음식', 'https://www.decanter.com/wine/food-matching-lessons-in-lambrusco-525636/'),
            ('Decanter: 에트나', 'https://www.decanter.com/wine-news/opinion/the-editors-blog/etna-wines-volcanic-soil-306217'),
            ('WineMaker: 프리미티보라는 이름', 'https://winemakermag.com/article/primitivo-the-early-ripening-varietal'),
            ('Wikipedia: Marsala', 'https://en.wikipedia.org/wiki/Marsala_wine'),
            ('Engelsberg Ideas: 이탈리아 품종이 많은 까닭', 'https://engelsbergideas.com/notebook/the-multiple-mysteries-of-italian-wine/'),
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
