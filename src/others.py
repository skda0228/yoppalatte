"""그 외 — 독일, 포르투갈, 남아공, 일본, 중국, 그리고 더. 호주와 뉴질랜드는 oceania.py."""
from lib import *
import parts

C = CINFO['others']['c']
CS_ = CINFO['others']['soft']
DE, PT_, ZA, JP, CN = '#B9942A', '#9A5B2A', '#1F7A8C', '#B8243B', '#7B1E3A'
OIV = 'https://www.oiv.int/sites/default/files/2026-05/OIV-State_of_the_World_Wine_Sector_in_2025.pdf'


# ── 대표 와인의 병 속: 무슨 포도로 어떻게 ─────────────────────
def de_inside():
    RI = '리슬링'
    return inside_block('리슬링 한 품종, 통과 당도의 차이', [
        dict(name='에곤 뮐러 샤르츠호프베르거', en='Egon Müller Scharzhofberger', place='모젤 · 자르 빌팅겐', kind=WHITE,
             facts=[('포도', '리슬링. 19세기에 심은 접붙이지 않은 나무 3 ha 포함'),
                    ('양조', '손 수확, 껍질과 닿지 않게 바로 압착. 깊은 지하 저장고의 1,000 L 오크통에서 발효, 반년쯤 뒤 병입'),
                    ('당도', '카비네트에서 트로켄베렌아우슬레제(TBA)까지. 도수 10% 아래의 단맛을 높은 산도가 받침'),
                    ('근거', '생산자 누리집을 읽지 못해 영국 와인상 BBR과 잰시스 로빈슨의 글')]),
        dict(name='J.J. 프륌 벨레너 존넨우어', en='Joh. Jos. Prüm Wehlener Sonnenuhr', place='모젤 · 베른카스텔벨렌', kind=WHITE,
             grapes=[(RI, 100)], basis='양조장 전체가 리슬링만 재배(Decanter)',
             facts=[('밭', '중부 모젤 22 ha, 풍화한 회색 점판암. 나무의 약 90%가 접붙이지 않은 것'),
                    ('양조', '손 수확, 저절로 일어나는 발효. 스테인리스 탱크에서 앙금과 오래 숙성'),
                    ('당도', '카비네트, 슈페틀레제, 아우슬레제가 중심. 2024년 슈페틀레제는 도수 8%'),
                    ('표시', '금색 캡슐(골트캅젤)은 가장 좋은 아우슬레제')]),
        dict(name='슐로스 요하니스베르크', en='Schloss Johannisberg', place='라인가우', kind=WHITE,
             grapes=[(RI, 100)], basis='생산자 자료. 1720년부터 리슬링만 재배',
             facts=[('밭', '정남향 50 ha 단일 밭을 홀로 소유. 타우누스 규암 위의 양토와 황토'),
                    ('양조', '와인에 따라 스테인리스 탱크 또는 큰 오크통. 통은 영지의 참나무 숲 300 ha에서 난 나무로 제작'),
                    ('드라이', '질버라크 GG 2024년산: 1,200 L 오크통, 도수 12.5%, 남은 당 4.8 g/L'),
                    ('단맛', '로트라크 카비네트 2024년산: 스테인리스 발효, 도수 10%, 남은 당 26.5 g/L')]),
        dict(name='로베르트 바일 키드리히 그레펜베르크', en='Robert Weil Kiedrich Gräfenberg', place='라인가우 · 키드리히', kind=WHITE,
             grapes=[(RI, 100)], basis='생산자 자료. 90 ha 전부 리슬링',
             facts=[('밭', '남서향, 경사 최대 60%. 돌이 많은 천매암 토양'),
                    ('수확', '손으로 골라 따기를 많게는 열일곱 번. 1989년부터 해마다 TBA까지 모든 등급 수확'),
                    ('양조', '포도 상태가 허락하면 야생 효모. 가볍고 단 와인은 스테인리스, 드라이는 나무통')]),
    ], 4, '같은 리슬링이라도 에곤 뮐러는 1,000 L 오크통, J.J. 프륌은 스테인리스 탱크. 슐로스 요하니스베르크는 봉랍(라크) 색으로 등급 구분. '
          '켈러 G-막스는 밭을 공개하지 않아 확인된 양조 자료가 거의 없어 싣지 않음.')


def pt_inside():
    TN, TF, TR, TC = '투리가 나시오날', '투리가 프란카', '틴타 로리스', '틴토 캉'
    return inside_block('발로 밟는 포트, 열로 익히는 마데이라', [
        dict(name='테일러스 빈티지 포트', en="Taylor's Vintage Port", place='도루 · 포트', kind=FORT,
             facts=[('포도', '투리가 나시오날, 투리가 프란카, 틴타 로리스, 틴타 바호카, 틴토 캉 등 도루 품종의 혼합. 비율 미공개'),
                    ('양조', '허벅지 깊이의 화강암 통(라가르)에서 발로 밟기. 당의 절반쯤이 알코올로 바뀌었을 때 77% 포도 증류주를 발효 중인 와인 435 L에 115 L쯤 첨가'),
                    ('숙성', '큰 오크통에서 두 겨울, 그 뒤 병에서 숙성. 규정은 수확 2~3년 뒤 병입'),
                    ('밭', '바르젤라스, 테하 페이타, 준쿠 세 농장의 가장 좋은 와인을 블렌딩. 가장 좋은 해에만 선언')]),
        dict(name='킨타 두 노발 나시오날', en='Quinta do Noval Nacional Vintage Port', place='도루 · 피냥', kind=FORT,
             facts=[('포도', '투리가 나시오날, 투리가 프란카, 틴토 캉, 틴타 로리스, 소장. 비율 미공개'),
                    ('밭', '노발 농장 한가운데의 작은 구획. 필록세라 피해 없이 남은, 접붙이지 않은 토착 품종 나무'),
                    ('양조', '돌 라가르에서 발로 밟기. 2,500 L 오크·밤나무 통에서 18개월'),
                    ('양', '내는 해에도 200~250상자. 2024년산은 167상자, 도수 19.5%, 당 108 g/L')]),
        dict(name='블랜디스 마데이라', en="Blandy's Madeira", place='마데이라', kind=FORT,
             facts=[('포도', '당도별로 한 품종: 세르시알(드라이), 베르델류(미디엄 드라이), 부알(미디엄 리치), 맘지(리치). 적포도 틴타 네그라는 모든 당도에 사용'),
                    ('강화', '96% 포도 증류주로 발효 중단. 도수 17.5~21%'),
                    ('가열', '에스투파젱: 탱크에서 45℃로 4개월. 틴타 네그라의 3년산에만 사용'),
                    ('숙성', '칸테이루: 따뜻한 다락의 통(평균 550 L)에서 최소 4년. 한 해 최대 7%가 증발')]),
        dict(name='바르카 벨랴', en='Casa Ferreirinha Barca-Velha', place='도루 DOC · 드라이 레드',
             grapes=[(TF, 45), (TN, 35), (TC, 10), (TR, 10)], basis='2011년산. 2015년산은 43 : 40에 소장 10, 틴토 캉 5, 틴타 로리스 2',
             facts=[('밭', '도루 수페리오르의 킨타 다 레다 포도 중심에 고지대 포도'),
                    ('양조', '줄기를 떼고 살짝 으깨 스테인리스 탱크에서 발효. 주정 강화 없는 드라이 레드'),
                    ('숙성', '프랑스 오크통 약 18개월(2011년산 새 통 60%). 병에서 여러 해 더: 2015년산은 9년 뒤 출시'),
                    ('선별', '기준에 못 미친 해는 레제르바 에스페시알이라는 이름으로 출시(Decanter)')]),
        dict(name='마테우스 로제', en='Mateus Rosé', place='포르투갈 · 로제', kind=ROSE,
             facts=[('포도', '바가, 후페트, 틴타 바호카, 투리가 프란카. 비율 미공개'),
                    ('양조', '적포도를 화이트 방식으로: 껍질 없이 즙만 16℃ 스테인리스 탱크에서 천천히 발효'),
                    ('맛', '약한 기포(탄산 2.2 g/L), 당 15 g/L, 도수 11%'),
                    ('병', '1차 세계대전 때 군인의 수통에서 따온 납작한 병')]),
    ], 3, '포트는 77% 증류주로, 마데이라는 96% 증류주로 강화. 바르카 벨랴는 같은 도루 품종으로 만들되 강화하지 않는 드라이 레드.')


def za_inside():
    CS, ME, CF, PV = '카베르네 소비뇽', '메를로', '카베르네 프랑', '프티 베르도'
    return inside_block('말려서 단 뱅 드 콩스탕스, 콘크리트 발효조의 레드', [
        dict(name='뱅 드 콩스탕스', en='Klein Constantia Vin de Constance', place='콘스탄시아', kind=SWEET,
             grapes=[('뮈스카 드 프롱티냥', 100)], basis='생산자 자료의 품종 표기(2019, 2021년산)',
             facts=[('수확', '산도 높은 이른 포도부터 건포도처럼 마른 늦은 포도까지 여러 번에 나눠 수확. 2021년은 3주 동안 25묶음'),
                    ('양조', '묶음마다 따로 양조해 발효 끝 무렵에 블렌딩. 발효는 손대지 않아도 저절로 멈춤. 귀부도 주정 강화도 없음(Decanter)'),
                    ('숙성', '500 L 통(새 통 50%, 헝가리와 프랑스 오크)에서 18개월, 큰 나무통에서 16개월 더(2021년산)'),
                    ('수치', '2021년산 도수 14%, 남은 당 173.5 g/L')]),
        dict(name='새디 패밀리 콜루멜라', en='The Sadie Family Wines Columella', place='스와틀랜드',
             facts=[('포도', '시라, 무르베드르, 그르나슈, 카리냥, 생소, 틴타 바로카, 피노타주 일곱 품종. 비율 미공개(2024년산)'),
                    ('밭', '스와틀랜드 곳곳의 열두 밭. 화강암, 점판암, 자갈, 사암'),
                    ('양조', '3,300 L 열린 콘크리트 발효조에서 저절로 발효 3주, 껍질과 3주 더'),
                    ('숙성', '첫해는 프랑스 오크통(새 통 10%), 둘째 해는 오래된 큰 나무통. 청징과 여과 없이 병입')]),
        dict(name='카논콥 폴 사우어', en='Kanonkop Paul Sauer', place='스텔렌보스 · 시몬스버그',
             facts=[('포도', '카베르네 소비뇽, 메를로, 카베르네 프랑의 보르도식 블렌드. 2023년산 자료에 비율 표기는 없음'),
                    ('양조', '위가 열린 콘크리트 발효조에서 29℃로 발효'),
                    ('숙성', '새 225 L 프랑스 느베르 오크통 100%에서 24개월. 도수 13%')]),
        dict(name='카논콥 피노타주', en='Kanonkop Pinotage', place='스텔렌보스 · 시몬스버그',
             facts=[('포도', '농장의 덤불 모양 나무에서 딴 피노타주. 블랙 라벨은 1953년에 심은 나무의 피노타주 100%'),
                    ('양조', '열린 콘크리트 발효조, 두 시간마다 손으로 눌러 주기. 발효는 보통 사흘'),
                    ('숙성', '프랑스 오크통 18개월, 새 통 80%. 블랙 라벨은 새 통 100%')]),
        dict(name='미어러스트 루비콘', en='Meerlust Rubicon', place='스텔렌보스',
             grapes=[(CS, 44), (ME, 40), (CF, 12), (PV, 4)], basis='2022년산. 1980년 첫 빈티지는 70 : 20 : 10',
             facts=[('양조', '품종과 구획마다 따로 발효. 젖산 발효는 300 L 통에서'),
                    ('숙성', '통에서 8개월 뒤 블렌딩, 다시 10개월. 모두 18개월, 도수 14.2%')]),
    ], 3)


def jp_inside():
    return inside_block('울타리로 키운 고슈, 송이째 발효하는 피노 누아', [
        dict(name='그레이스 고슈 미사와 빈야드', en='Grace Wine Koshu Misawa Vineyard', place='야마나시 · 호쿠토시 아케노', kind=WHITE,
             facts=[('포도', '고슈. 분홍빛 껍질의 야마나시 포도'),
                    ('이름', '퀴베 미사와 아케노 고슈가 「고슈 미사와 빈야드」로 이름을 바꿈(생산자)'),
                    ('밭', '해발 700 m. 시렁이 아니라 울타리 모양으로 고슈를 재배, 2005년부터 본격 생산. 지금 4 ha'),
                    ('양조', '손 수확, 천천히 부드럽게 압착. 스테인리스 탱크나 오래된 프랑스 오크통에서 7개월. 고슈에 드문 젖산 발효가 저절로 진행')]),
        dict(name='도멘 다카히코 나나쓰모리 피노 누아', en='Domaine Takahiko Nana-Tsu-Mori Pinot Noir', place='홋카이도 · 요이치',
             grapes=[('피노 누아', 100)], basis='2017년산, 일본무역진흥기구(JETRO) 자료',
             facts=[('밭', '자기 밭 약 4.6 ha, 유기농'),
                    ('양조', '야생 효모, 송이째 발효'),
                    ('특징', '2015년산부터 레드에 아황산 무첨가')]),
    ], 2, '샤토 메르시앙 기쿄가하라 메를로와 산토리 도미는 양조 자료를 읽지 못해 싣지 않음.')


# ── 01 한눈에 ─────────────────────────────────────────────
def overview():
    items = [('germany', 'germany', 'GERMANY', '독일', DE, '리슬링 · 당도로 나누는 등급'), ('portugal', 'portugal', 'PORTUGAL', '포르투갈', PT_, '포트와 마데이라 · 토착 품종'),
             ('southafrica', 'southafrica', 'SOUTH AFRICA', '남아프리카공화국', ZA, '슈냉 블랑과 피노타주'), ('japan', 'japan', 'JAPAN', '일본', JP, '고슈 · 야마나시와 나가노'),
             ('china', 'china', 'CHINA', '중국', CN, '닝샤와 산둥 · 줄어든 생산'), ]
    o = ['<div class="cgrid c3">']
    for a, g, en, ko, col, line in items:
        o.append(f'<a class="tile ct" href="#{a}" style="--pc:{col}"><span><b>{en}</b><strong>{ko}</strong><p>{line}</p></span>{sil(g, col, 54)}</a>')
    o.append(f'<a class="tile ct" href="#more" style="--pc:{C}"><span><b>AND MORE</b><strong>그리고 더</strong><p>조지아, 헝가리, 오스트리아, 그리스, 영국</p></span></a>')
    o.append('</div>')
    prod = hbar([('남아프리카공화국', 1020, ZA), ('독일', 760, DE), ('포르투갈', 600, PT_), ('중국', 220, CN)], lw='9em', fmt=lambda v: f'{v:,}')
    exp = hbar([('독일', 9.9, DE), ('포르투갈', 9.6, PT_), ('남아프리카공화국', 5.6, ZA)], d=1, lw='9em')
    o.append('<div class="g2">' + chart('생산량', prod, '2025 · 만 hl', '일본은 OIV 통계에 따로 나오지 않음. 일본산 포도로 만든 와인은 13만 hl쯤.')
             + chart('수출액', exp, '2025 · 억 유로', '수출량은 포르투갈 340만, 남아공 320만, 독일 300만 hl.') + '</div>')
    return ''.join(o)


# ── 02 독일 ───────────────────────────────────────────────
def de_map():
    SEQ = ['#8C6D14', '#B9942A', '#D8BF68', '#EFE3B4']
    R = [  # 번호, id, 이름, ha, 덧말, 배지 옮김
        (1, 'rheinhessen', '라인헤센', 27657, '가장 넓음 · 리슬링, 뮐러투르가우', (4, 4)), (2, 'pfalz', '팔츠', 23640, '리슬링 · 따뜻하고 건조', (-4, 8)),
        (3, 'baden', '바덴', 15142, '가장 남쪽 · 슈페트부르군더(피노 누아)', (-55, -62)), (4, 'wuerttemberg', '뷔르템베르크', 10694, '레드가 많음 · 트롤링거, 렘베르거', (8, 0)),
        (5, 'mosel', '모젤', 8287, '가파른 점판암 비탈의 리슬링', (-2, 0)), (6, 'franken', '프랑켄', 6040, '질바너 · 납작한 병 복스보이텔', (0, 0)),
        (7, 'nahe', '나에', 4166, '리슬링', (-13, 12)), (8, 'rheingau', '라인가우', 3117, '리슬링 · 남향 강변', (6, -14)),
        (9, 'saale', '잘레운슈트루트', 868, '북위 51도', (13, -9)), (10, 'ahr', '아르', 535, '슈페트부르군더', (-14, -10)),
        (11, 'sachsen', '작센', 531, '가장 동쪽 · 드레스덴 둘레', (13, -10)), (12, 'bergstrasse', '헤시셰 베르크슈트라세', 440, '', (18, 2)),
        (13, 'mittelrhein', '미텔라인', 439, '라인 협곡', (8, -16)),
    ]
    k = lambda ha: 0 if ha >= 20000 else 1 if ha >= 8000 else 2 if ha >= 3000 else 3
    y50 = pt('germany', 8, 50)[1]
    w = GEO['germany']['proj']['w']
    ex = (f'<line x1="0" y1="{y50:.1f}" x2="{w}" y2="{y50:.1f}" stroke="{INK3}" stroke-width="1" stroke-dasharray="5 4"/>'
          + T(w - 8, y50 - 6, '북위 50°', 10.5, 700, INK2, 'end', True, MONO)
          + mapdot('germany', 13.40, 52.52) + mapdot('germany', 11.58, 48.14) + mapdot('germany', 8.68, 50.11))
    svg = gmap('germany', regions=[(i, SEQ[k(ha)], .95) for _, i, _, ha, _, _ in R], marks=[(n, INK, i, dx, dy) for n, i, _, _, _, (dx, dy) in R],
               labels=[(13.40, 52.52, '베를린', dict(size=10.5, weight=500, fill=INK2, anchor='start', extra='dx="6" dy="4"')),
                       (11.58, 48.14, '뮌헨', dict(size=10.5, weight=500, fill=INK2, anchor='start', extra='dx="6" dy="4"')),
                       (8.68, 50.11, '프랑크푸르트', dict(size=10, weight=500, fill=INK2, anchor='start', extra='dx="7" dy="-6"'))],
               extra=ex, aria='독일 13개 와인 산지 지도. 산지는 남서쪽 라인강과 그 지류를 따라 집중.')
    side = numlist([(n, SEQ[min(k(ha), 2)] if k(ha) < 3 else '#B5A46A', name, f'{ha:,} ha' + (f' · {sub}' if sub else '')) for n, _, name, ha, sub, _ in R])
    return mapbox(svg, side, below=legend([('2만 ha 이상', SEQ[0]), ('8천~1만 6천 ha', SEQ[1]), ('3천~7천 ha', SEQ[2]), ('1천 ha 미만', SEQ[3])])
                  + '<p class="note">산지는 13곳이고 대부분 남서쪽 라인강과 그 지류 가에 분포. 포도가 겨우 익는 북쪽 한계선이라, 햇볕을 잘 받는 남향 강변 비탈에 밭을 조성. 독일 연방통계청 2025.</p>')


def germany():
    b = [sec('02', 'germany', '독일 — 리슬링과 당도의 사다리',
             '화이트가 70%. 포도가 얼마나 달게 익었는지로 등급을 구분. 와인을 세계에서 가장 많이 수입하는 나라이기도 함(2025년 1,290만 hl).')]
    b.append(de_map())
    praed = parts.band([dict(n=n, s=s, v=v[:-1], c=c, t=t, e=e, d=f'<p><b>최저 {v}</b><br>{d}</p>') for (n, s, v, t, e, d), c in zip([
        ('카비네트', '카비네트', '67~82°', '카비네트', 'Kabinett', '여섯 등급의 첫 칸'), ('슈페틀레제', '슈페트', '76~90°', '슈페틀레제', 'Spätlese', '늦게 딴 포도'), ('아우슬레제', '아우스', '83~100°', '아우슬레제', 'Auslese', '골라 딴 송이'),
        ('베렌아우슬레제', '베렌', '110~128°', '베렌아우슬레제', 'Beerenauslese', '골라 딴 알'), ('아이스바인', '아이스', '110~128°', '아이스바인', 'Eiswein', '언 포도. 최저 당도는 베렌아우슬레제와 같음'), ('트로켄베렌', '트로켄', '150~154°', '트로켄베렌아우슬레제', 'Trockenbeerenauslese', '마른 알만 골라 딴 것')],
        parts.ramp('#F6F0D8', '#E8C28C', 6))], '← 당도 낮게', '높게 →', aria='독일 프레디카트 등급별 최저 포도즙 당도')
    gr = [('리슬링', 23885, WHITE), ('슈페트부르군더', 11253, RED, '피노 누아'), ('뮐러투르가우', 10230, WHITE), ('그라우부르군더', 8388, WHITE, '피노 그리'),
          ('도른펠더', 6353, RED), ('바이스부르군더', 6351, WHITE, '피노 블랑'), ('질바너', 4115, WHITE)]
    b.append('<div class="g2">'
             + chart('프레디카트: 수확 때 당도로 나눈 여섯 등급', praed,
                     '최저 포도즙 당도 · 외슬레(°Oe)',
                     '외슬레는 포도즙이 물보다 얼마나 무거운지를 잰 값. 최저 기준은 산지와 품종에 따라 달라 구간으로 표기. '
                     '아이스바인은 언 포도를 짜서 양조. 당도가 높은 등급이라도 발효를 끝까지 하면 드라이 와인이 됨.')
             + '<div>'
             + chart('많이 심은 품종', hbar(gr, lw='9em', fmt=lambda v: f'{v:,}'), '2025 · ha', '리슬링이 23.4%. 독일은 리슬링을 세계에서 가장 많이 재배.')
             + chart('청포도와 적포도', share([('청포도', 69.5, WHITE), ('적포도', 30.5, RED)], d=1), '2025 · %')
             + '</div></div>')
    b.append('<div class="g2">'
             + chart('VDP의 네 단계', pyramid([('Grosse Lage', '최고의 밭 · 드라이는 Grosses Gewächs(GG)', '#8C6D14'), ('Erste Lage', '일급 밭', '#B9942A'),
                                           ('Ortswein', '마을 와인', '#D0B55A'), ('Gutswein', '양조장 기본 와인', '#E3D28F')], w=560, tier=44,
                                          aria='VDP 등급 네 단계: Grosse Lage, Erste Lage, Ortswein, Gutswein'),
                     '우수 양조장 협회의 자체 등급', '법정 등급은 당도가, VDP는 부르고뉴처럼 밭이 기준. 약 200개 양조장이 소속, 병목에 독수리 표지 부착.')
             + chart('라벨의 단맛 표시', '<ul class="terms">'
                     '<li><b>trocken</b>드라이. 남은 당이 1 L에 9 g 이하.</li>'
                     '<li><b>halbtrocken</b>약간 단맛. 18 g 이하.</li>'
                     '<li><b>feinherb</b>법 규정은 없음. 반쯤 드라이한 맛에 사용.</li>'
                     '<li><b>Sekt</b>스파클링 와인.</li></ul>', '', '카비네트나 슈페틀레제에 trocken이 함께 적혀 있으면 달지 않음.')
             + '</div>')
    b.append(wines(DE, '모젤', [
        ('에곤 뮐러 샤르츠호프베르거', 'Egon Müller Scharzhofberger Riesling', '자르 지역 빌팅겐 · 샤르츠호프베르크 밭의 리슬링'),
        ('요한 요셉 프륌 벨레너 존넨우어', 'Joh. Jos. Prüm Wehlener Sonnenuhr', '베른카스텔벨렌 · 1911년 설립, 리슬링'),
    ], '그 밖의 산지', [
        ('슐로스 요하니스베르크', 'Schloss Johannisberg', '리슬링 · 1775년 수확 허가가 늦어 슈페틀레제가 우연히 탄생'),
        ('로베르트 바일 키드리히 그레펜베르크', 'Robert Weil Kiedrich Gräfenberg', '라인가우 키드리히 · VDP Grosse Lage 밭의 리슬링'),
        ('켈러 G-막스', 'Keller G-Max', '라인헤센 플뢰르스하임달스하임 · 드라이 리슬링'),
    ]))
    b.append(de_inside())
    b.append('</section>')
    return ''.join(b)


# ── 03 포르투갈 ───────────────────────────────────────────
def pt_map():
    R = [(1, 'vinhoverde', '비뉴 베르드', WHITE, '알바리뉴, 로레이루 · 가볍고 산뜻한 화이트'), (2, 'douro', '도루', FORT, '포트와 진한 레드 · 계단식 밭'),
         (3, 'dao', '당', RED, '투리가 나시오날 · 화강암 고원'), (4, 'bairrada', '바이라다', RED, '바가 · 스파클링'),
         (5, 'lisboa', '리스보아', '#B56A7C', '바닷바람 · 가벼운 와인'), (6, 'tejo', '테주', '#B56A7C', '강변 평야'),
         (7, 'alentejo', '알렌테주', RED, '따뜻한 평원의 부드러운 레드 · 코르크 숲'), (8, 'setubal', '세투발', SWEET, '모스카텔 주정 강화 와인'),
         (9, 'algarve', '알가르브', '#B56A7C', '남쪽 해안')]
    svg = gmap('portugal', regions=[(i, c, .92) for _, i, _, c, _ in R], marks=[(n, INK, i) for n, i, _, _, _ in R],
               labels=[(-8.61, 41.15, '포르투', dict(size=10, weight=500, fill=INK2, anchor='end', extra='dx="-6" dy="4"')),
                       (-9.14, 38.72, '리스본', dict(size=10, weight=500, fill=INK2, anchor='end', extra='dx="-6" dy="12"'))],
               extra=mapdot('portugal', -8.61, 41.15) + mapdot('portugal', -9.14, 38.72),
               aria='포르투갈 와인 산지 지도. 북쪽 비뉴 베르드와 도루에서 남쪽 알가르브까지 아홉 산지.')
    side = ('<div class="grp-cols">' + grp('북부', FORT, [(n, c, name, sub) for n, _, name, c, sub in R[:4]])
            + grp('중부 · 남부', RED, [(n, c, name, sub) for n, _, name, c, sub in R[4:]]) + '</div>'
            + '<div class="g3" style="margin-top:6px">' + tile('1756', '도루 산지 지정', '법으로 경계를 정한 가장 오래된 산지 가운데 하나.', PT_)
            + tile('250+', '토착 품종', '국제 품종보다 제 나라 포도를 사용.', PT_) + tile('46%', '세계 코르크 생산', '코르크참나무 숲의 34%가 포르투갈에 분포.', PT_) + '</div>')
    return mapbox(svg, side, cls='tall', below='<p class="note">마데이라섬은 지도 밖, 리스본에서 남서쪽으로 1,000 km쯤 떨어진 대서양에 위치. 법정 산지는 DOC 31곳, IGP 14곳. 코르크 수치는 포르투갈 코르크 협회(APCOR).</p>')


def portugal():
    b = [sec('03', 'portugal', '포르투갈 — 포트와 토착 품종', '작은 나라에 250종이 넘는 토착 품종. 주정 강화 와인 포트와 마데이라의 고향.')]
    b.append(pt_map())
    b.append(chart('주정 강화 와인 두 가지', flow([
        ('포트', FORT, [
            dict(n='으깨기', i='거르기', t='포도를 으깸'), dict(n='발효', i='발효', t='당의 절반쯤 발효', d='단맛이 아직 많이 남은 때.'),
            dict(n='첨가', i='증류기', t='77% 포도 증류주 첨가', d='발효 도중에 증류주를 넣는 것이 포트의 핵심.', on=1),
            dict(n='발효 멈춤', i='포도', t='발효가 멈추고 단맛이 남음', d='포도의 단맛이 그대로 남음.'), dict(n='완성', i='병', t='도수 19~22%')]),
        ('마데이라', SWEET, [
            dict(n='발효', i='발효', t='발효'), dict(n='첨가', i='증류기', t='증류주 첨가'),
            dict(n='가열', i='가마', t='열을 가하며 숙성', d='탱크를 데우는 에스투파젱, 더운 다락에서 여러 해 두는 칸테이루.', on=1),
            dict(n='산화', i='오크', t='산화한 견과 향', d='일부러 열과 공기에 노출시킨 결과.'), dict(n='완성', i='병', t='따도 오래 유지')]),
    ]), '만드는 순서', '포트는 발효 도중에 증류주를 넣어 포도의 단맛을 남김. 마데이라는 일부러 열과 공기에 노출시켜 숙성. 탱크를 데우는 에스투파젱, 더운 다락에서 여러 해 두는 칸테이루 두 방법. 포트와 셰리가 어디서 갈리는지는 와인의 세계 <a href="index.html#making-fortified">만드는 법</a>에 그림으로 비교.'))
    b.append(table(['포트의 종류', '숙성', '맛'], [
        ['<span class="sw" style="background:#9B2335"></span>루비 Ruby', '큰 통에서 2~3년', '붉은 과일, 가장 젊고 저렴'],
        ['<span class="sw" style="background:#B5651D"></span>토니 Tawny', '작은 통에서 오래 · 10, 20, 30, 40, 50년 표시', '공기와 닿아 옅어진 색, 견과·캐러멜 향'],
        ['<span class="sw" style="background:#7B1E3A"></span>LBV', '한 해의 포도 · 통에서 4~6년', '빈티지 포트의 성격을 더 싸고 빨리 마시게 한 것'],
        ['<span class="sw" style="background:#4A1023"></span>빈티지 Vintage', '좋은 해에만 · 통 2년쯤, 그 뒤 병에서 수십 년', '가장 진하고 수명이 긴 포트. 침전물이 있어 따라 내어 마심'],
    ], minw=620))
    b.append(wines(PT_, '포트 · 마데이라', [
        ('테일러스', "Taylor's", '포트 · 1692년 창업'),
        ('킨타 두 노발 나시오날', 'Quinta do Noval Nacional', '접붙이지 않은 포도나무 구획에서 나는 빈티지 포트'),
        ('블랜디스', "Blandy's", '마데이라 · 1811년 창업한 블랜디 가문의 회사'),
    ], '레드 · 로제', [
        ('바르카 벨랴', 'Casa Ferreirinha Barca-Velha', '도루의 레드 · 첫 빈티지 1952, 2015년산이 21번째 출시'),
        ('마테우스 로제', 'Mateus Rosé', '소그라프(Sogrape) 창업자가 1942년에 만든 로제'),
    ]))
    b.append(pt_inside())
    b.append('</section>')
    return ''.join(b)


# ── 04 남아공 ─────────────────────────────────────────────
def za_map():
    CO, SC, BR, OL = '#1F7A8C', '#2F7D4A', '#C8501A', '#B9942A'
    R = [(1, 'olifants', '올리판츠 리버', OL, '따뜻한 북쪽 · 대량 생산', (0, 0)), (2, 'swartland', '스와틀랜드', CO, '슈냉 블랑, 시라 · 오래된 덤불 포도나무', (0, 0)),
         (3, 'paarl', '팔', CO, '따뜻한 내륙', (6, -8)), (4, 'stellenbosch', '스텔렌보스', CO, '카베르네 소비뇽, 피노타주 · 가장 이름난 산지', (-12, 4)),
         (5, 'franschhoek', '프란슈후크', CO, '1688년 위그노 정착지 · 스파클링', (14, -2)), (6, 'constantia', '콘스탄시아', CO, '1685년 시작 · 가장 오래된 산지', (-6, 0)),
         (7, 'elgin', '엘긴', SC, '서늘한 고지 · 샤르도네, 피노 누아', (2, 8)), (8, 'walkerbay', '워커 베이', SC, '찬 바닷바람 · 피노 누아', (6, 6)),
         (9, 'breede', '브리더 리버 밸리', BR, '로버트슨, 우스터 · 화이트와 브랜디용', (8, 0))]
    svg = gmap('southafrica', regions=[(i, c, .9) for _, i, _, c, _, _ in R], marks=[(n, INK, i, dx, dy) for n, i, _, _, _, (dx, dy) in R],
               labels=[(18.42, -33.92, '케이프타운', dict(size=10.5, weight=500, fill=INK2, anchor='end', extra='dx="-7" dy="-6"'))],
               extra=mapdot('southafrica', 18.42, -33.92),
               aria='남아프리카공화국 웨스턴케이프 와인 산지 지도. 케이프타운 둘레에 산지가 집중.')
    side = (grp('코스털 리전', CO, [(n, c, name, sub) for n, _, name, c, sub, _ in R[1:6]]) + grp('케이프 사우스 코스트', SC, [(n, c, name, sub) for n, _, name, c, sub, _ in R[6:8]])
            + grp('내륙', BR, [(n, c, name, sub) for n, _, name, c, sub, _ in (R[8], R[0])]))
    return mapbox(svg, side, cls='even', below='<p class="note">산지는 대부분 남서쪽 끝 웨스턴케이프주에 분포. 남극에서 올라오는 찬 벵겔라 해류와 바닷바람이 더위를 식힘. 모양과 위치는 대략의 표시.</p>')


def southafrica():
    b = [sec('04', 'southafrica', '남아프리카공화국 — 슈냉 블랑과 피노타주', '신대륙으로 분류되지만 역사는 360년 이상. 프랑스 루아르의 슈냉 블랑을 세계에서 가장 많이 재배.')]
    b.append(za_map())
    gr = [('슈냉 블랑', 18.4, WHITE), ('소비뇽 블랑', 12.1, WHITE), ('콜롱바르', 10.6, WHITE, '브랜디 원료로도 사용'), ('카베르네 소비뇽', 9.9, RED), ('시라즈', 9.4, RED),
          ('샤르도네', 7.6, WHITE), ('피노타주', 7.6, RED, '남아공에서 만든 품종'), ('메를로', 5.7, RED)]
    b.append('<div class="g2">'
             + chart('많이 심은 품종', hbar(gr, unit='%', d=1, lw='9.5em', maxv=20), '2025 · 양조용 포도밭 8.7만 ha 가운데', 'SAWIS(남아공 와인 산업 통계) 2025.')
             + '<div>'
             + chart('산지 표시(Wine of Origin)의 네 단계', flow([('WO', ZA, [('지리 단위', '웨스턴케이프'), ('지역', '코스털 리전'), ('지구', '스텔렌보스'), ('구', '시몬스버그', 1)])]),
                     '1973년 도입', '구의 예는 시몬스버그스텔렌보스. 라벨에 산지를 적으려면 그곳 포도 100%, 품종과 빈티지는 85% 이상이어야 함.')
             + '<div class="g3">' + tile('1659', '첫 와인', '네덜란드 동인도회사의 기항지 케이프에서 첫 포도 압착.', ZA)
             + tile('1925', '피노타주', '피노 누아와 생소의 교배로 탄생.', ZA) + tile('CAP CLASSIQUE', '캡 클라시크', '병 속에서 2차 발효한 스파클링의 이름.', ZA) + '</div>'
             + '</div></div>')
    b.append(wines(ZA, '콘스탄시아 · 스와틀랜드', [
        ('클라인 콘스탄시아 뱅 드 콩스탕스', 'Klein Constantia Vin de Constance', '뮈스카 드 프롱티냥 · 현대 첫 빈티지 1986, 1990년 부활'),
        ('새디 패밀리 콜루멜라', 'The Sadie Family Wines Columella', '에벤 새디의 스와틀랜드 레드 · 화이트는 팔라디우스(Palladius)'),
    ], '스텔렌보스', [
        ('카논콥 폴 사우어', 'Kanonkop Paul Sauer', '보르도식 블렌드 · 첫 빈티지 1981'),
        ('미어러스트 루비콘', 'Meerlust Rubicon', '카베르네 소비뇽·메를로 등 네 품종 블렌드 · 첫 빈티지 1980'),
    ]))
    b.append(za_inside())
    b.append('</section>')
    return ''.join(b)


# ── 05 일본 ───────────────────────────────────────────────
def jp_map():
    m = GEO['japan']
    fills = {'Yamanashi': JP, 'Nagano': '#D0596B', 'Hokkaidō': '#DE8C98', 'Yamagata': '#EDB9C1', 'Iwate': '#F6DCE0'}
    L = [('Yamanashi', '야마나시', 228, 292, 'start'), ('Nagano', '나가노', 118, 198, 'end'), ('Yamagata', '야마가타', 262, 170, 'start'), ('Iwate', '이와테', 280, 140, 'start')]
    ex = []
    for k, ko, lx, ly, an in L:
        x, y = m['admin'][k]['c']
        ex.append(f'<line x1="{x:.1f}" y1="{y:.1f}" x2="{lx + (-4 if an == "start" else 4)}" y2="{ly - 4}" stroke="{INK}" stroke-width=".9"/>')
        ex.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="2" fill="{INK}"/>')
        ex.append(T(lx, ly, ko, 11.5, 700, INK, an))
    hx, hy = m['admin']['Hokkaidō']['c']
    ex.append(T(hx, hy + 4, '홋카이도', 11.5, 700, INK, 'middle'))
    ex.append(mapdot('japan', 139.69, 35.69))
    svg = gmap('japan', admin=fills, admin_stroke='#fff',
               labels=[(139.69, 35.69, '도쿄', dict(size=10, weight=500, fill=INK2, anchor='start', extra='dx="6" dy="10"')),
                       (135.2, 39.6, '동해', dict(size=10.5, weight=500, fill='#7FA3B5', anchor='middle', halo=False)),
                       (143.6, 36.6, '태평양', dict(size=10.5, weight=500, fill='#7FA3B5', anchor='middle', halo=False))],
               extra=''.join(ex), aria='일본 와인 산지 지도. 야마나시, 나가노, 홋카이도, 야마가타 네 곳이 일본 와인의 79%를 생산.')
    bars = hbar([('야마나시', 3762, JP), ('나가노', 2981, '#D0596B'), ('홋카이도', 2180, '#DE8C98'), ('야마가타', 1062, '#E5A3AD'), ('이와테', 546, '#EDC3CA'), ('그 밖', 2151, '#D8D3C6')],
                lw='6em', fmt=lambda v: f'{v:,}')
    side = (chart('일본 와인 생산량', bars, '2024 · kL', '전체 12,682 kL. 와이너리는 519곳이고 야마나시 85, 나가노 81, 홋카이도 69곳 순(2025년 1월).')
            + chart('일본에서 만든 와인 가운데', share([('일본 와인(국산 포도 100%)', 32.1, JP), ('수입 원료를 쓴 와인', 67.9, '#D8D3C6')], d=1), '2024 · %',
                    '수입 포도즙이나 벌크 와인으로 만든 것이 더 많음. 2018년부터 둘을 라벨에서 구분.'))
    return mapbox(svg, side, cls='even', below='<p class="note">일본 국세청 「주류 제조업 및 도매업의 개황」(2025년 조사).</p>')


def japan():
    b = [sec('05', 'japan', '일본 — 고슈와 일본 와인', '비가 많고 습해 포도 키우기에 쉽지 않은 땅. 그래도 와이너리가 500곳을 넘었고, 2018년부터 「일본 와인」이라는 이름을 법으로 보호.')]
    b.append(jp_map())
    gr = [('고슈', 3567, WHITE, '분홍빛 껍질의 토착 품종'), ('머스캣 베일리 A', 2388, RED, '1927년 일본에서 교배'), ('나이아가라', 1559, WHITE), ('샤르도네', 1408, WHITE),
          ('메를로', 1248, RED), ('델라웨어', 1052, WHITE)]
    b.append('<div class="g2">'
             + chart('와인용으로 받은 국산 포도', hbar(gr, lw='9.5em', fmt=lambda v: f'{v:,}'), '2024년도 · t',
                     '고슈는 2010년, 머스캣 베일리 A는 2013년 국제포도와인기구(OIV)에 품종으로 등록되어 유럽 수출 라벨에 이름 표기 가능.')
             + '<div>'
             + chart('2018년 표시 기준', '<ul class="terms">'
                     '<li><b>일본 와인</b>국산 포도만 써서 일본에서 만든 와인.</li>'
                     '<li><b>국내 제조 와인</b>수입 원료 사용 가능. 라벨에 그 사실을 표기.</li>'
                     '<li><b>지명</b>그 지역 포도를 85% 이상 쓰고 그곳에서 양조해야 산지 이름 표기 가능.</li>'
                     '<li><b>품종 · 연도</b>각각 85% 이상.</li></ul>', '2018년 10월 30일 시행')
             + box('덮개와 시렁', '비를 피하려고 포도송이에 종이 갓을 씌우고, 바람이 통하게 머리 위 높이의 시렁에 올려 재배. 야마나시 고슈 밭의 풍경.')
             + '</div></div>')
    b.append(wines(JP, '야마나시', [
        ('그레이스 와인 퀴베 미사와 아케노 고슈', 'Grace Wine Cuvée Misawa Akeno Koshu', '고슈 · 2013년산이 2014년 디캔터 대회 일본 첫 트로피. 지금 이름은 고슈 미사와 빈야드'),
        ('산토리 도미', 'Suntory 登美〈赤〉', '가이시 도미노오카 와이너리 · 산토리 일본 와인의 최상위 시리즈'),
    ], '나가노 · 홋카이도', [
        ('샤토 메르시앙 기쿄가하라 메를로', 'Château Mercian Kikyogahara Merlot', '나가노 시오지리 근처 · 1985년산이 류블랴나 대회 대금상'),
        ('도멘 다카히코 나나쓰모리', 'Domaine Takahiko Nana-Tsu-Mori', '홋카이도 요이치의 피노 누아 · 2010년 소가 다카히코 설립'),
    ]))
    b.append(jp_inside())
    b.append('</section>')
    return ''.join(b)


# ── 06 중국 ───────────────────────────────────────────────
def cn_map():
    m = GEO['china']
    fills = {'Ningxia': CN, 'Shandong': '#A8475F', 'Hebei': '#C98392', 'Xinjiang': '#E4BCC5', 'Gansu': '#E4BCC5', 'Yunnan': '#C98392'}
    P = [(1, 'Ningxia', (0, -4)), (2, 'Shandong', (2, 2)), (3, 'Hebei', (-2, 6)), (4, 'Xinjiang', (0, 0)), (5, 'Gansu', (-30, -22)), (6, 'Yunnan', (0, 0))]
    marks = ''.join(badge(m['admin'][k]['c'][0] + dx, m['admin'][k]['c'][1] + dy, n, INK) for n, k, (dx, dy) in P)
    svg = gmap('china', admin=fills, admin_stroke='#fff',
               labels=[(116.40, 39.90, '베이징', dict(size=10, weight=500, fill=INK2, anchor='start', extra='dx="5" dy="-5"')),
                       (121.47, 31.23, '상하이', dict(size=10, weight=500, fill=INK2, anchor='start', extra='dx="6" dy="4"'))],
               extra=marks + mapdot('china', 116.40, 39.90, INK, 2.2) + mapdot('china', 121.47, 31.23, INK, 2.2),
               aria='중국 와인 산지 지도. 닝샤, 산둥, 허베이, 신장, 간쑤, 윈난 여섯 곳 표시.')
    side = numlist([(1, CN, '닝샤', '허란산 동쪽 기슭 · 해발 1,100 m 안팎의 사막 가장자리. 겨울에는 포도나무를 흙에 묻음'),
                    (2, '#A8475F', '산둥', '옌타이 · 1892년 첫 근대식 와이너리가 선 바닷가 산지'),
                    (3, '#C98392', '허베이', '화이라이, 창리 · 베이징과 가까움'),
                    (4, '#C9A0AA', '신장', '포도밭은 가장 넓지만 대부분 생식용·건포도용'),
                    (5, '#C9A0AA', '간쑤', '허시 회랑의 건조 지대'),
                    (6, '#C98392', '윈난', '샹그릴라 둘레 · 해발 2,000 m가 넘는 고지대')])
    return mapbox(svg, side, below='<p class="note">산지 설명은 일반 개론 수준. 주력 품종은 카베르네 소비뇽이고, 마르슬랑이 새 간판 품종으로 꼽힘.</p>')


def china():
    b = [sec('06', 'china', '중국 — 넓은 포도밭, 줄어든 와인', '포도밭은 세계 3위(73.3만 ha)지만 대부분 먹는 포도. 와인 생산은 5년 사이 3분의 1로 감소.')]
    b.append(cn_map())
    b.append('<div class="g2">'
             + chart('와인 생산량', hbar([('2020', 660, '#C98392'), ('2025', 220, CN)], lw='4em', fmt=lambda v: f'{v:,}'), '만 hl', '2025년 소비량은 480만 hl로, 마시는 양의 절반 이상을 수입. OIV 2025.')
             + box('겨울에 묻는 포도나무', '닝샤, 신장, 허베이 같은 북쪽 산지는 겨울이 몹시 춥고 건조. 가을에 가지를 눕혀 흙으로 덮고 봄에 다시 파냄. 일손이 많이 드는 까닭.')
             + '</div>')
    b.append(wines(CN, '산둥', [
        ('장위', 'Changyu', '옌타이 · 1892년 장비스(Cheong Fatt Tze) 설립'),
        ('롱다이', 'Long Dai', '산둥반도 · 라피트(DBR)의 와이너리, 첫 빈티지 2017'),
    ], '닝샤 · 윈난', [
        ('허란칭쉐 자베이란', 'He Lan Qing Xue Jia Bei Lan', '닝샤의 카베르네 블렌드 · 2009년산이 2011년 디캔터 국제 트로피'),
        ('아오윈', 'Ao Yun', '윈난 북부 2,200~2,600 m · 모엣 헤네시, 첫 빈티지 2013'),
    ]))
    b.append('</section>')
    return ''.join(b)


# ── 07 그리고 더 ──────────────────────────────────────────
def more():
    b = [sec('07', 'more', '그리고 더', '지도에는 작게 보이지만 와인 이야기에서 빠지지 않는 나라들.')]
    b.append(cards([
        dict(no='GEORGIA', name='조지아', color='#9A3B55', soft=SOFT[RED], line='가장 오래된 와인의 땅',
             spec=[('품종', '사페라비, 르카치텔리'), ('토착 품종', '525종 이상')],
             desc='크베브리라는 큰 항아리를 땅에 묻고 껍질째 발효. 이 방식은 2013년 유네스코 인류무형문화유산 등재. 껍질과 함께 익힌 호박색 화이트, 곧 오렌지 와인의 본고장.'),
        dict(no='HUNGARY', name='헝가리', color=SWEET, soft=SOFT[SWEET], line='토카이의 귀부 와인',
             spec=[('품종', '푸르민트'), ('산지 지정', '1737년')],
             desc='토카이는 귀부균이 말린 포도로 만드는 스위트 와인 아수로 유명. 1737년에 산지 경계를 정해, 법으로 지정한 산지로는 가장 이른 축.'),
        dict(no='AUSTRIA', name='오스트리아', color=WHITE, soft=SOFT[WHITE], line='그뤼너 벨트리너',
             spec=[('품종', '그뤼너 벨트리너 32.3%'), ('산지 등급', 'DAC 18곳')],
             desc='도나우 강변의 바하우, 캄프탈에서 후추 향이 도는 드라이 화이트 생산. 리슬링과 레드 품종 츠바이겔트, 블라우프렌키슈도 재배.'),
        dict(no='GREECE', name='그리스', color='#27408B', soft=CINFO['france']['soft'], line='섬과 토착 품종',
             spec=[('화이트', '아시르티코'), ('레드', '시노마브로, 아요르기티코')],
             desc='화산섬 산토리니에서는 바람을 피하려고 포도나무를 바구니 모양으로 낮게 감아 재배. 여기서 산도가 높고 짭짤한 아시르티코 생산.'),
        dict(no='GREAT BRITAIN', name='영국', color=SPARK, soft=SOFT[SPARK], line='새로 뜨는 스파클링',
             spec=[('포도밭', '약 4,800 ha'), ('주력', '병 속 2차 발효 스파클링')],
             desc='잉글랜드 남부의 백악질 땅은 샹파뉴와 지질이 이어짐. 기온이 오르면서 샤르도네와 피노 누아가 익게 되었고, 포도밭이 빠르게 증가.'),
    ], cols=3))
    b.append('</section>')
    return ''.join(b)


def build():
    body = (sec('01', 'overview', '다섯 나라 한눈에', '나라 이름을 누르면 그 나라로 이동. 호주와 뉴질랜드는 <a href="oceania.html">따로 한 쪽</a>으로 정리.') + overview() + '</section>'
            + germany() + portugal() + southafrica() + japan() + china() + more())
    return page(
        key='others', title='그 외 나라의 와인 — 와인의 세계',
        search='독일 리슬링과 프레디카트, 포르투갈 포트와 마데이라, 남아공 슈냉 블랑과 피노타주, 일본 고슈와 일본 와인, 중국 닝샤, 조지아·헝가리·오스트리아·그리스·영국을 지도와 도표로 정리. 뱅 드 콩스탕스, 바르카 벨랴, 빈티지 포트 등 대표 와인의 품종과 만드는 법.',
        kicker=kicker('others'), h1='여덟 나라 밖의 와인<br><em>그 외</em>',
        sub='독일과 포르투갈, 남반구의 남아프리카공화국, 그리고 일본과 중국. '
            '<b>나라마다 내세우는 품종과 등급의 기준이 다름.</b>',
        facts=[('1,020', '만 hl', '남아프리카공화국의 2025년 생산량. 이 페이지 나라 가운데 최대.'), ('23.4', '%', '독일 포도밭에서 리슬링이 차지하는 비율.'),
               ('46', '%', '세계 코르크 생산에서 포르투갈이 차지하는 비율.'), ('519', '곳', '일본의 와이너리(2025년 1월).')],
        toc=[('overview', '한눈에', C), ('germany', '독일', DE), ('portugal', '포르투갈', PT_), ('southafrica', '남아공', ZA),
             ('japan', '일본', JP), ('china', '중국', CN), ('more', '그리고 더', INK3)],
        body=body,
        sources=[
            ('OIV, State of the World Wine Sector in 2025: 생산·소비·수출입·포도밭', OIV),
            ('독일 연방통계청(Destatis) 2025: 산지별·품종별 포도밭', 'https://www.destatis.de/'),
            ('포르투갈 포트·도루 와인 협회(IVDP): 포트 제조 규정', 'https://www.ivdp.pt/'),
            ('포르투갈 코르크 협회(APCOR): 코르크 생산과 숲 면적', 'https://apcor.pt/en/social-and-economic'),
            ('SAWIS(남아공 와인 산업 통계) 2025: 품종별 면적, Wine of Origin 제도', 'https://www.sawis.co.za/'),
            ('일본 국세청, 酒類製造業及び酒類卸売業の概況(令和7年調査) 와인 제조업: 와이너리 수·생산량·품종',
             'https://www.nta.go.jp/taxes/sake/shiori-gaikyo/seizo_oroshiuri/r07/pdf/06.pdf'),
            ('wein.plus 용어집, Egon Müller Scharzhof: 자르 지역 빌팅겐 소재', 'https://glossary.wein.plus/egon-mueller-scharzhof'),
            ("Sotheby's Wine, Egon Müller: 샤르츠호프베르크 밭의 리슬링", 'https://wine.sothebys.com/blogs/producer/world-conquering-riesling-from-egon-muller'),
            ('Weingut Joh. Jos. Prüm: 양조장 이름과 주소', 'https://www.jjpruem.com/'),
            ('Valckenberg(유통사), Joh. Jos. Prüm: 1911년 설립, 벨레너 존넨우어', 'https://www.valckenberg.com/en/joh-jos-pruem/'),
            ('Schloss Johannisberg, 연혁: 리슬링 식재, 1775년 슈페틀레제', 'https://schloss-johannisberg.de/en/history'),
            ('VDP(독일 우수 양조장 협회), Weingut Robert Weil: 키드리히 그레펜베르크', 'https://www.vdp.de/en/die-winzer/rheingau/vdpweingut-robert-weil'),
            ('wein.plus 와인 가이드, Weingut Keller: 플뢰르스하임달스하임, G-Max', 'https://wineguide.wein.plus/weingut-keller'),
            ("Taylor's, Our History: 1692년 창업", 'https://taylor.pt/en/about/our-history'),
            ('Quinta do Noval, Nacional Vintage Port: 접붙이지 않은 포도나무 구획', 'https://www.quintadonoval.com/en/vin/12/nacional-vintage-port'),
            ('Sogrape, Barca-Velha 2015 보도 자료: 출시 빈티지 목록', 'https://sogrape.com/press/barca-velha-2015-21st-vintage-of-douros-most-iconic-wine'),
            ('Madeira Wine Company, The Blandy Family: 1811년 창업', 'https://madeirawinecompany.com/en/about-us/the-blandy-family.html'),
            ('Mateus Rosé, History: 1942년 출시', 'https://www.mateusrose.us/history'),
            ('Klein Constantia, Our Story: 뱅 드 콩스탕스 1990년 부활', 'https://www.kleinconstantia.com/our-story/'),
            ('Decanter, Wine Legend: Vin de Constance 1986: 현대 첫 빈티지와 품종', 'https://www.decanter.com/learn/wine-legend-klein-constantia-vin-de-constance-1986-316130/'),
            ('Falstaff, The Sadie Family Wines: 콜루멜라와 팔라디우스', 'https://www.falstaff.com/en/nd/the-sadie-family-wines-columella-palladius-evolution/'),
            ('Kanonkop, Paul Sauer: 첫 빈티지 1981', 'https://kanonkop.co.za/our-story/paul-sauer/'),
            ('Meerlust, Rubicon: 첫 빈티지 1980과 품종', 'https://meerlust.co.za/our-wines/meerlust-rubicon/'),
            ('Grace Wine, History: 퀴베 미사와 아케노 고슈 2013의 수상', 'https://www.grace-wine.com/en/history/'),
            ('Decanter World Wine Awards 2014, 지역 트로피: 일본 첫 트로피',
             'https://www.decanter.com/decanter-world-wine-awards/latest-coverage/dwwa-2014-regional-trophy-white-middle-far-east-asia-over-15-11781/'),
            ('산토리, 日本ワイン 상품 안내: 登美 시리즈', 'https://www.suntory.co.jp/wine/nihon/wine-cellar/index.html'),
            ('산토리 도미노오카 와이너리 안내: 소재지', 'https://www.suntory.co.jp/factory/tominooka/about/'),
            ('Château Mercian, Vineyards: 기쿄가하라 메를로와 1985년산 수상', 'https://www.chateaumercian.com/en/about-us/vineyards.html'),
            ('JETRO(일본무역진흥기구), Domaine Takahiko 방문기: 2010년 설립, 요이치', 'https://wine-jfoodo.jetro.go.jp/hk-en/visit_domaine_takahiko_001.html'),
            ('JETRO, Nana-Tsu-Mori Pinot Noir 소개 자료: 와인 이름과 품종', 'https://wine-jfoodo.jetro.go.jp/hk-en/img/intro/winery/nana-tsu-mori_pinot_noir_en.pdf'),
            ('Changyu, 연혁: 1892년 옌타이 설립', 'https://en.changyu.com.cn/bainianlicheng/'),
            ('Domaines Barons de Rothschild (Lafite), Long Dai: 산둥반도, 2017년 첫 빈티지', 'https://www.lafite.com/?p=1007'),
            ('Decanter, DWWA 2011 수상 기사: Jia Bei Lan 2009 국제 트로피', 'https://www.decanter.com/wine-news/chinese-wine-wins-top-honour-at-decanter-world-wine-awards-36689/'),
            ('LVMH, Ao Yun: 윈난 북부, 밭 고도, 2013년 첫 빈티지', 'https://www.lvmh.com/en/our-maisons/wines-spirits/ao-yun'),
            ('Berry Bros. & Rudd, 에곤 뮐러: 손 수확, 1,000 L 오크통, 반년 뒤 병입', 'https://www.bbr.com/producer-2804-egon-muller'),
            ('JancisRobinson.com, 에곤 뮐러 샤르츠호프베르거: 낮은 도수와 TBA 수확량', 'https://www.jancisrobinson.com/articles/celebrating-christmas-with-egon-mullers-scharzhofberger'),
            ('Decanter, J.J. 프륌 생산자 소개: 리슬링만, 스테인리스, 22 ha, 골트캅젤', 'https://www.decanter.com/premium/joh-jos-prum-producer-profile-10-wines-tasted-516272'),
            ('Valckenberg(수입사), 벨레너 존넨우어 슈페틀레제 2024 자료', 'https://www.valckenberg.com/en/portfolio/wein/3047-wehlener-sonnenuhr-riesling-spaetlese-2024-jj2-24/pdf'),
            ('Schloss Johannisberg, 소개: 1720년부터 리슬링, 50 ha, 참나무 숲', 'https://schloss-johannisberg.de/en/schloss-johannisberg/'),
            ('Schloss Johannisberg, 질버라크 2024 자료', 'https://schloss-johannisberg.de/app/uploads/Silberlack-2024_en.pdf'),
            ('Schloss Johannisberg, 로트라크 카비네트 2024 자료', 'https://schloss-johannisberg.de/app/uploads/Rotlack-Kabinett-2024_en.pdf'),
            ('Weingut Robert Weil, 리슬링: 90 ha, 열일곱 번 수확, 양조 용기', 'https://www.weingut-robert-weil.com/en/wines/riesling'),
            ('Weingut Robert Weil, 키드리히 그레펜베르크 GG 자료: 경사와 토양', 'https://www.weingut-robert-weil.com/Assets/RobertWeil/Media/Expertisen/EN/Weingut_Robert_Weil_Kiedrich_Graefenberg_Dry_GG.pdf'),
            ("Taylor's, 포트 만드는 법: 라가르, 77% 증류주, 115 L 대 435 L", 'https://www.taylor.pt/en/what-is-port-wine/how-is-port-made'),
            ("Taylor's, 빈티지 포트: 두 겨울, 세 농장 블렌드", 'https://www.taylor.pt/en/port-wine/vintage-port'),
            ("Taylor's, 포트의 품종", 'https://taylor.pt/en/what-is-port-wine/the-douro-valley/port-grape-varieties'),
            ('IVDP, 포트의 특별 범주: 빈티지 포트 병입 시기', 'https://ivdp.pt/en/wines/port-wines/special-categories/'),
            ('Quinta do Noval, 나시오날 구획의 특징: 접붙이지 않은 나무, 생산량', 'https://www.quintadonoval.com/en/terroir/the-particularity-of-our-nacional-vintage-port'),
            ('Fells(영국 수입사), 블랜디스 안내서: 품종과 당도, 에스투파젱, 칸테이루', 'https://fells.co.uk/wp-content/uploads/BROC_FINAL_Blandys.pdf'),
            ('Sogrape, 바르카 벨랴 2011 자료(판매점 게시본): 품종 비율, 스테인리스 발효, 18개월', 'https://trendy.pt/wp-content/uploads/2020/09/Ficha-Tecnica-Barca-Velha-2011.pdf'),
            ('The Drinks Business, 바르카 벨랴 2015: 품종 비율', 'https://www.thedrinksbusiness.com/2024/07/outstanding-casa-ferreirinha-barca-velha-2015-released/'),
            ('Decanter, 바르카 벨랴 시음: 레제르바 에스페시알', 'https://www.decanter.com/premium/barca-velha-vertical-378964/'),
            ('Sogrape, 마테우스 로제 자료(유통사 게시본): 품종, 16℃ 발효, 당과 탄산', 'https://evaton.com/wp-content/uploads/2016/12/Mateus-Rose-Tech-Sheet.pdf'),
            ('Klein Constantia, 뱅 드 콩스탕스 2021 자료: 품종, 숙성, 당', 'https://www.kleinconstantia.com/wp-content/uploads/2025/09/Klein-Constantia-Vin-de-Constance-2021.pdf'),
            ('Klein Constantia, 뱅 드 콩스탕스 2019 자료: 나눠 따기, 저절로 멈추는 발효', 'https://www.kleinconstantia.com/wp-content/uploads/2025/09/Klein-Constantia-Vin-de-Constance-2019.pdf'),
            ('The Sadie Family Wines, 콜루멜라 2024 자료: 일곱 품종, 콘크리트 발효조', 'https://thesadiefamily.com/wp-content/uploads/2026/05/COLUMELLA-2024-TECHNICAL-DETAILS.pdf'),
            ('Kanonkop, 폴 사우어 2023: 품종, 열린 콘크리트 발효조, 새 느베르 오크 24개월', 'https://kanonkop.co.za/wine.html?w=paul-sauer'),
            ('Kanonkop, 피노타주 이야기: 덤불 모양 나무, 사흘 발효, 숙성', 'https://kanonkop.co.za/the-story-of-kanonkop-pinotage/'),
            ('Meerlust, 루비콘 2022 자료: 44·40·12·4, 18개월', 'https://meerlust.co.za/wp-content/uploads/Rubicon-2022.pdf'),
            ('Grace Wine, 고슈 미사와 빈야드: 이름 변경, 압착과 숙성', 'https://www.grace-wine.com/en/wine_list/28/'),
            ('Grace Wine, 포도밭: 해발 700 m, 고슈 울타리 재배', 'https://www.grace-wine.com/en/vineyard/'),
        ],
        pager=country_pager('others'))
