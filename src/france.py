"""프랑스 — 산지 지도, 등급 제도, 보르도·부르고뉴·샹파뉴."""
from lib import *

from making import steps, pic, bunch, sun, p_press, s_rot

C = CINFO['france']['c']
MERLOT = '#A3475C'
CS, ME, CF, PV = '카베르네 소비뇽', '메를로', '카베르네 프랑', '프티 베르도'
SEM, SB, CH, PN, MEU = '세미용', '소비뇽 블랑', '샤르도네', '피노 누아', '뫼니에'
GREY = '#B9BEC4'


# ── 샤토 디켐: 만드는 순서의 작은 그림 ───────────────────
def y_mist():
    waves = ''.join(f'<path d="M8,{y} q7,-4 14,0 t14,0 t14,0 t14,0 t14,0 t14,0 t14,0" fill="none" stroke="#6FA9CC" stroke-width="1.8" stroke-linecap="round"/>'
                    for y in (53, 59))
    fog = ''.join(f'<rect x="{x}" y="{y}" width="{w}" height="6" rx="3" fill="#D9DEE3"/>' for x, y, w in ((10, 24, 46), (30, 33, 58), (14, 42, 40)))
    return pic(fog + waves + sun(100, 15, 6.5), 64)


def y_tries():
    ring = '<circle cx="60" cy="36" r="19" fill="none" stroke="#C97A0A" stroke-width="1.6" stroke-dasharray="3 3"/>'
    return pic(bunch(26, 36, '#D2A32E') + bunch(60, 36, '#8A5A46', shrivel=True) + bunch(94, 36, '#D2A32E') + ring, 64)


def y_barrel():
    return pic('<ellipse cx="60" cy="35" rx="34" ry="22" fill="#EBD8B0" stroke="#8B6B3E" stroke-width="1.8"/>'
               '<path d="M38,18 q-8,17 0,34 M82,18 q8,17 0,34 M60,13 v44" fill="none" stroke="#8B6B3E" stroke-width="1.4"/>'
               '<circle cx="60" cy="15" r="3" fill="#6E5330"/>'
               '<path d="M98,22 c-3,5 -4,7 -4,9 a4,4 0 0 0 8,0 c0,-2 -1,-4 -4,-9 z" fill="#E2A31C"/>', 64)


def y_select():
    def bt(cx, fill, extra):
        d = f'M{cx - 3},8 h6 v10 c0,4 6,5 6,10 v28 q0,2 -2,2 h-14 q-2,0 -2,-2 v-28 c0,-5 6,-6 6,-10 z'
        return f'<path d="{d}" {fill} stroke-linejoin="round"/>' + extra
    ok = bt(42, 'fill="#F1D48A" stroke="#8B6B3E" stroke-width="1.6"',
            '<path d="M36,38 l4,5 l8,-10" fill="none" stroke="#2F7D4A" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/>')
    no = bt(80, 'fill="#fff" stroke="#B9BEC4" stroke-width="1.6" stroke-dasharray="3 3"',
            '<path d="M75,32 l10,12 M85,32 l-10,12" fill="none" stroke="#B8243B" stroke-width="2.2" stroke-linecap="round"/>')
    return pic(ok + no, 64)


def yquem_steps():
    return steps([
        ('1', '아침 안개, 오후 햇볕', '차가운 시롱강이 가론강과 만나는 자리. 9월 말부터 아침에는 안개, 오후에는 볕이 드는 날이 번갈아 이어져야 함.', y_mist()),
        ('2', '귀부균', '곰팡이 보트리티스 시네레아가 껍질에 구멍을 내 수분이 날아가고 당과 향이 농축. 포도알은 보랏빛으로 쪼그라듦.', s_rot()),
        ('3', '여러 번 나눠 수확', '귀부가 든 포도만 작은 가위로 골라 손으로 수확. 평년에는 구획마다 여섯 번쯤 다시 찾음. 2023년 수확은 4주, 2022년은 5주 남짓.', y_tries(), 'key'),
        ('4', '바로 압착', '양조장에 닿는 대로 압착하고 즙은 곧장 새 오크통으로. Decanter에 따르면 압착은 세 차례.', p_press()),
        ('5', '새 오크통에서 발효와 숙성', '발효한 그 통에서 약 30개월 숙성하며 줄어든 만큼 채우고 통을 갈아 줌. 예전에는 36개월 이상.', y_barrel()),
        ('6', '고르고, 안 되면 포기', '기준에 못 미치면 디켐이라는 이름으로 내지 않음. 1910, 1915, 1930, 1951, 1952, 1964, 1972, 1974, 1992, 2012년이 그런 해.', y_select()),
    ], 'c3', SWEET, run='안개:mist,귀부균:rot,수확:cut,압착:press,숙성:오크,선별:pick')


def bordeaux_inside():
    """보르도 이름난 와인의 포도와 만드는 법, 샤토 디켐."""
    o = [subh('1등급 다섯 샤토는 무슨 포도로 만드나', '생산자가 밝힌 블렌드')]
    o.append(chart('다섯 샤토의 블렌드', grows([
        ('샤토 라피트 로칠드', '2022년산', [(CS, 94), (ME, 5), (PV, 1)]),
        ('샤토 라투르', '밭에 심은 비율', [(CS, 80), (ME, 18), ('카베르네 프랑·프티 베르도', 2, GRAPE[CF])]),
        ('샤토 마고', '2024년산', [(CS, 93), (ME, 5), (CF, 1), (PV, 1)]),
        ('샤토 오브리옹', '2024년산', [(CS, 47.2), (ME, 37.5), (CF, 15.3)]),
        ('샤토 오브리옹', '2022년산', [(CS, 35.4), (ME, 53.6), (CF, 11)]),
        ('샤토 무통 로칠드', '2024년산', [(CS, 93), (ME, 7)]),
    ]), '% · 해마다 달라짐',
        '보르도 레드는 품종과 구획별로 따로 양조한 뒤 섞는 와인이라 비율이 해마다 달라짐. 포이약과 마고의 네 샤토는 카베르네 소비뇽이 80~90%대. '
        '그라브의 오브리옹만 메를로와 카베르네 프랑의 몫이 크고, 2022년산은 메를로가 절반을 넘김. 마고 2013년산은 메를로 없이 카베르네 소비뇽 94%. '
        '라투르는 공식 사이트가 열리지 않아 위키백과가 인용한 식재 비율.'))
    o.append(bottles([
        dict(name='샤토 라피트 로칠드', en='Château Lafite Rothschild', place='포이약 · 1855년 1등급',
             grapes=[(CS, 94), (ME, 5), (PV, 1)], basis='2022년산 블렌드',
             facts=[('양조', '구획과 익은 정도에 따라 나무, 스테인리스, 콘크리트 발효조로 나눠 발효. 껍질과 약 22일'),
                    ('숙성', '포이약에 둔 자체 통 제작소의 새 프랑스 오크통'),
                    ('밭', '샤토 서쪽 50 ha 카뤼아드 고원이 중심. 점토 섞인 자갈'),
                    ('함께', '카뤼아드 드 라피트. 2022년산은 카베르네 소비뇽 53, 메를로 40, 카베르네 프랑 4, 프티 베르도 3')]),
        dict(name='샤토 라투르', en='Château Latour', place='포이약 · 1855년 1등급',
             grapes=[(CS, 80), (ME, 18), ('카베르네 프랑·프티 베르도', 2, GRAPE[CF])], basis='밭에 심은 비율(위키백과 인용)',
             facts=[('밭', '78 ha 가운데 샤토를 둘러싼 47 ha가 랑클로(L’Enclos)'),
                    ('함께', '둘째 와인 레 포르 드 라투르, 1989년부터 셋째 와인 포이약 드 라투르'),
                    ('생산', '그랑 뱅은 한 해 약 1만 8천 상자')]),
        dict(name='샤토 마고', en='Château Margaux', place='마고 · 1855년 1등급',
             grapes=[(CS, 93), (ME, 5), (CF, 1), (PV, 1)], basis='2024년산 블렌드',
             facts=[('고르기', '수확의 약 40%만 그랑 뱅으로. 2024년산 46%, 2016년산 28%'),
                    ('숙성', '새 프랑스 오크통에서 평균 21개월'),
                    ('해마다', '2005~2025년산의 카베르네 소비뇽은 85~94%'),
                    ('생산', '해에 따라 약 12만 병. 같은 샤토의 다른 와인으로 파비용 루주, 파비용 블랑')]),
        dict(name='샤토 오브리옹', en='Château Haut-Brion', place='페삭 · 1855년 1등급, 그라브 등급',
             grapes=[(CS, 47.2), (ME, 37.5), (CF, 15.3)], basis='2024년산 블렌드',
             facts=[('밭', '51 ha. 적포도 48 ha(메를로, 카베르네 소비뇽, 카베르네 프랑, 프티 베르도), 청포도 약 3 ha'),
                    ('수확', '익은 정도에 맞춰 손으로'),
                    ('숙성', '오크통 18~20개월. 새 통은 2024년산 75%, 2022년산 62.9%'),
                    ('함께', '둘째 와인 르 클라랑스 드 오브리옹. 2007년산부터의 이름이고 그전에는 샤토 바앙 오브리옹')]),
        dict(name='샤토 무통 로칠드', en='Château Mouton Rothschild', place='포이약 · 1973년 1등급 승격',
             grapes=[(CS, 93), (ME, 7)], basis='2024년산 블렌드',
             facts=[('수확', '손으로 따서 바구니에. 줄기를 뗀 뒤 진동 선별대에서 손으로 고름'),
                    ('양조', '발효조 대부분이 오크, 스테인리스는 20개. 포도는 중력만으로 이동'),
                    ('숙성', '새 오크통에서 약 20개월, 달걀흰자로 맑게 함'),
                    ('함께', '둘째 와인 르 프티 무통(첫 빈티지 1993). 화이트 엘 다르장'),
                    ('라벨', '1924년 장 카를뤼의 라벨이 첫 시도, 1945년부터 해마다의 전통')]),
    ]))
    o.append(subh('우안의 이름난 와인은 무슨 포도로', '메를로와 카베르네 프랑'))
    o.append(chart('우안 네 와인과 포므롤', grows([
        ('페트뤼스', '포므롤', [(ME, 95), (CF, 5)]),
        ('르 팽', '포므롤', [(ME, 100)]),
        ('샤토 피자크', '생테밀리옹 · 밭', [(CS, 35), (ME, 35), (CF, 30)]),
        ('샤토 파비', '생테밀리옹 · 밭', [(ME, 60), ('카베르네 프랑·카베르네 소비뇽', 40, GRAPE[CF])]),
        ('포므롤 산지 전체', '밭', [(ME, 80), ('그 밖', 20, GREY)]),
    ]), '%',
        '점토가 많은 우안은 메를로가 중심. 페트뤼스의 카베르네 프랑은 아주 잘 익은 해에만 5%까지(Decanter). '
        '피자크는 자갈밭이라 우안에서 드물게 카베르네 소비뇽이 3분의 1. 파비는 생테밀리옹 와인 협의회가 메를로 60%만 기재.'))
    o.append(bottles([
        dict(name='페트뤼스', en='Pétrus', place='포므롤 · 등급 없는 산지', grapes=[(ME, 95), (CF, 5)], basis='Decanter 기사 기준',
             facts=[('흙', '포므롤 고지대에 20 ha쯤 솟은 점토 「단추 구멍」 위의 11.4 ha'),
                    ('양조', '콘크리트 발효조, 껍질과 18~25일'),
                    ('숙성', '새 오크통 100%에서 시작, 필요하면 한두 해 쓴 통으로 옮김')]),
        dict(name='르 팽', en='Le Pin', place='포므롤 · 등급 없는 산지', grapes=[(ME, 100)], basis='Decanter 기사 기준',
             facts=[('밭', '2.7 ha. 자크 티앵퐁의 첫 빈티지 1979년'),
                    ('양조', '스테인리스 발효, 젖산 발효는 작은 오크통에서'),
                    ('숙성', '새 오크통 14~16개월, 여과 없이 병입')]),
        dict(name='샤토 피자크', en='Château Figeac', place='생테밀리옹 · 2022년 프르미에 그랑 크뤼 클라세 A',
             grapes=[(CS, 35), (ME, 35), (CF, 30)], basis='밭에 심은 비율',
             facts=[('밭', '54 ha, 점토 섞인 자갈. 평균 수령 40년'),
                    ('양조', '손 수확, 나무와 스테인리스 발효조'),
                    ('숙성', '새 오크통 100%. 한 해 평균 10만 병')]),
        dict(name='샤토 파비', en='Château Pavie', place='생테밀리옹 · 2022년 프르미에 그랑 크뤼 클라세 A',
             grapes=[(ME, 60), ('카베르네 프랑·카베르네 소비뇽', 40, GRAPE[CF])], basis='밭에 심은 비율. 메를로만 수치 확인',
             facts=[('밭', '37 ha. 석회암 위의 붉고 갈색인 점토'),
                    ('숙성', '새 오크통 80%'),
                    ('생산', '한 해 평균 9만 병')]),
    ], cols=4))
    # 샤토 디켐
    o.append(subh('샤토 디켐: 무슨 포도로, 어떻게', '소테른 · 1855년 특1등급').replace('<h3 class="sub-h">', '<h3 class="sub-h" id="yquem">', 1))
    o.append('<p class="sec-lead" style="margin-top:0">포도는 세미용과 소비뇽 블랑 두 가지뿐. 달게 만드는 비결은 설탕이 아니라 곰팡이와 수확 방식. '
             '귀부균이 수분을 날린 포도만 여러 번에 걸쳐 골라 따기 때문에 양이 아주 적음.</p>')
    o.append('<div class="g3">'
             + chart('해마다 다른 블렌드', grows([
                 ('2016년산', '', [(SEM, 75), (SB, 25)]),
                 ('2022년산', '', [(SEM, 80), (SB, 20)]),
                 ('2023년산', '', [(SEM, 70), (SB, 30)]),
             ], lw='5em'), '%', '세미용이 70~80%. 소테른 규정이 허용하는 품종은 세미용, 소비뇽 블랑, 소비뇽 그리, 뮈스카델 네 가지.')
             + chart('얼마나 적게 거두나', hbar([
                 ('샤토 마고 2020년', 36, RED), ('샤토 마고 2024년', 30, RED), ('소테른 규정 상한', 25, '#D99A3D'),
                 ('소테른 등급 샤토', 12.5, '#D99A3D'), ('샤토 디켐', 10, SWEET, '평균, Decanter'),
             ], d=0, lw='9em', fmt=lambda v: '10~15' if v == 12.5 else num(v)), '포도밭 1 ha에서 나오는 와인 · hl',
                 '포도나무 한 그루에서 와인 한 잔꼴. 같은 보르도의 레드 1등급과 견주면 3분의 1 안팎.')
             + chart('병에 남은 당', hbar([
                 ('2016년산', 135, SWEET), ('2022년산', 160, SWEET), ('2023년산', 153, SWEET), ('소테른 규정 최소', 45, '#E8BD7C'),
             ], lw='8em'), '와인 1 L에 든 당 · g', '알코올은 13.5~14.2%. 규정은 즙 1 L에 당 221 g 이상인 포도만 인정.')
             + '</div>')
    o.append(yquem_steps())
    o.append(table(['샤토 디켐', '숫자와 사실'], [
        ['포도밭', '약 100 ha'],
        ['안 만든 해', '20세기에 아홉 번, 21세기에는 2012년'],
        ['드라이 와인', '「Y」(이그렉). 소비뇽 블랑 75%, 세미용 25%로 디켐과 비율이 반대. 첫 빈티지 1959년'],
        ['주인', '1593년부터 소바주, 뤼르 살뤼스 두 가문. 1999년부터 LVMH'],
        ['소테른 규정', '귀부가 든 포도를 손으로 여러 차례 나눠 수확. 1 ha에 25 hl까지, 와인에 남는 당은 1 L에 45 g 이상'],
    ], minw=520))
    o.append('<p class="note">귀부균과 다른 단맛 와인의 길은 와인의 세계 <a href="index.html#making-sweet">만드는 법</a>에 그림으로 설명. '
             '샤토 디켐의 양조 수치는 소유주 LVMH, 보르도 그랑 크뤼 연합, 1855년 등급 협의회, Decanter의 자료 기준.</p>')
    return ''.join(o)


def bourgogne_inside():
    o = [subh('병 속: 한 품종, 서로 다른 밭', '부르고뉴 네 와인')]
    o.append(bottles([
        dict(name='로마네 콩티 · 라 타슈', en='Domaine de la Romanée-Conti', place='본 로마네 · 한 도멘이 통째로 가진 두 그랑 크뤼',
             grapes=[(PN, 100)], basis='부르고뉴 레드 그랑 크뤼의 품종',
             facts=[('양조', '송이를 줄기째 나무 발효조에. 낮은 온도에서 길게는 한 달'),
                    ('숙성', '새 오크통 100%에서 16~20개월, 여과 없이 병입'),
                    ('밭', '평균 수령 약 44년, 평균 수확량 25 hl/ha. 으뜸 밭은 말로 갈이'),
                    ('근거', '도멘은 양조법을 밝히지 않아 영국 수입사 Corney &amp; Barrow와 Decanter의 설명')]),
        dict(name='몽라셰', en='Montrachet · Marquis de Laguiche', place='퓔리니와 샤사뉴 두 마을에 걸친 8 ha 그랑 크뤼', kind=WHITE,
             grapes=[(CH, 100)], basis='',
             facts=[('양조', '손 수확, 천천히 압착. 발효와 젖산 발효, 숙성 모두 오크통에서'),
                    ('숙성', '18~21개월, 새 통은 약 30%'),
                    ('주인', '가장 큰 몫은 라기슈 후작 가문의 2.06 ha. 1776년부터 소유, 양조는 조제프 드루앵')]),
        dict(name='샤블리 그랑 크뤼 레 클로', en='Chablis Grand Cru Les Clos · William Fèvre', place='샤블리 · 26 ha', kind=WHITE,
             grapes=[(CH, 100)], basis='',
             facts=[('양조', '스테인리스 탱크에서 발효(윌리엄 페브르 2022년산)'),
                    ('숙성', '모두 20개월. 블렌드의 40%만 5~6개월 오크통을 거치고 탱크에서 마무리'),
                    ('샤블리', '오크통은 아껴 쓰고 새 통은 드묾. 그랑 크뤼는 이듬해 3월 15일 이후 출하')]),
        dict(name='클로 드 부조', en='Clos de Vougeot · Louis Latour', place='부조 · 소유주 82명의 그랑 크뤼',
             grapes=[(PN, 100)], basis='',
             facts=[('양조', '손 수확, 뚜껑 없는 발효조(루이 라투르)'),
                    ('숙성', '자체 제작소의 새 오크통 100%에서 10~12개월'),
                    ('밭', '비탈 위쪽은 석회암 위 얇은 점토, 아래쪽은 깊은 이회토와 점토. 자리에 따라 와인이 달라짐')]),
    ], cols=4))
    o.append('<p class="note">같은 피노 누아, 같은 샤르도네라도 줄기를 쓰는지, 새 오크통을 얼마나 쓰는지, 스테인리스인지 오크통인지에 따라 달라지는 맛. '
             '부르고뉴에서 생산자 이름을 함께 보는 까닭.</p>')
    return ''.join(o)


def champagne_inside():
    o = [subh('병 속: 일곱 샴페인의 블렌드', '세 품종을 섞는 비율')]
    o.append(chart('무슨 포도를 얼마나', grows([
        ('모엣 앵페리알', '논빈티지', [(PN, 35, None, '30~40'), (MEU, 35, None, '30~40'), (CH, 30, None, '20~30')]),
        ('뵈브 클리코 옐로 레이블', '논빈티지', [(PN, 50), (MEU, 20), (CH, 30)]),
        ('볼랭제 스페셜 퀴베', '논빈티지', [(PN, 60), (MEU, 15), (CH, 25)]),
        ('크뤼그 그랑드 퀴베', '172번째 에디시옹', [(PN, 44), (MEU, 20), (CH, 36)]),
        ('동 페리뇽', '2015년산', [(PN, 51), (CH, 49)]),
        ('루이 로드레 크리스탈', '빈티지', [(PN, 60, None, '약 60'), (CH, 40, None, '약 40')]),
        ('살롱', '빈티지', [(CH, 100)]),
    ], lw='11.5em'), '%',
        '논빈티지는 적포도 두 품종이 뼈대. 최고급 퀴베로 갈수록 뫼니에가 빠지고 피노 누아와 샤르도네 두 품종, 살롱은 샤르도네 하나. '
        '모엣 앵페리알은 생산자가 범위로 밝힌 값이라 막대는 가운데쯤으로 표시. 동 페리뇽 수치는 전문지 The Buyer 기준.'))
    o.append(table(['샴페인', '무엇을 섞나', '첫 발효', '병 속에서', '도자주'], [
        ['모엣 앵페리알', '100가지 넘는 와인. 리저브 와인 20~30%', '', '', '1 L에 7 g 또는 9 g(자사 두 페이지가 다름)'],
        ['뵈브 클리코 옐로 레이블', '50~60개 마을. 리저브 와인 최대 45%', '', '', '9 g'],
        ['볼랭제 스페셜 퀴베', '그랑 크뤼와 프르미에 크뤼 80% 이상. 매그넘에 둔 리저브 와인 5%', '오크통 양조를 지켜 온 하우스', '규정의 두 배 넘게', '6~7 g'],
        ['크뤼그 그랑드 퀴베', '10개 넘는 해의 와인 120가지 이상. 174번째 에디시옹은 10개 해 143가지, 리저브 36%', '작은 헌 오크통', '7년 이상', ''],
        ['동 페리뇽', '한 해 포도만. 늘 블렌드', '', '8년 이상', '5 g(2015년산)'],
        ['루이 로드레 크리스탈', '그랑 크뤼만, 좋은 해에만', '일부만 오크통(2012년산 32%). 젖산 발효 없음', '6년, 데고르주망 뒤 8개월 더', '7~7.5 g'],
        ['살롱', '르 메닐 쉬르 오제 한 마을 20개 구획, 한 해 포도만', '스테인리스. 젖산 발효 없음', '평균 10년', '8 g 이하'],
    ], minw=820))
    o.append('<p class="note">빈 칸은 생산자가 밝히지 않았거나 확인하지 못한 것. 리저브 와인은 지난 해들의 와인을 남겨 둔 것으로, 해마다 같은 맛을 내는 재료. '
             '논빈티지의 법정 최소 숙성은 15개월. 살롱의 양조와 도자주는 Decanter 기준.</p>')
    return ''.join(o)


def rhone_inside():
    SY, GR, MO = '시라', '그르나슈', '무르베드르'
    o = [chart('병 속: 론 일곱 와인의 포도', grows([
        ('기갈 라 물린', '코트 로티', [(SY, 89), ('비오니에', 11)]),
        ('기갈 라 튀르크', '코트 로티', [(SY, 93), ('비오니에', 7)]),
        ('기갈 라 랑돈', '코트 로티', [(SY, 100)]),
        ('에르미타주 라 샤펠', '2021·2022년산', [(SY, 100)]),
        ('샤토 라야스', '샤토뇌프 뒤 파프', [(GR, 100)]),
        ('샤토 드 보카스텔', '2018·2020년산', [(GR, 30), (MO, 30), (SY, 15), ('쿠누아즈', 10), ('생소', 5), ('그 밖 여덟 품종', 10, GREY)]),
        ('오마주 아 자크 페랭', '2021년산', [(MO, 60), (GR, 20), (SY, 20)]),
    ], lw='10.5em'), '%',
        '북부 레드는 시라가 중심이고 코트 로티는 청포도 비오니에를 조금 섞기도 함. 남부 샤토뇌프 뒤 파프는 열세 품종을 쓸 수 있는데, '
        '라야스는 그르나슈 하나로, 보카스텔은 열셋을 모두 사용. INAO는 색이 다른 변종까지 세어 18개 품종으로 기재.')]
    o.append(bottles([
        dict(name='기갈 코트 로티 라 물린', en='E. Guigal Côte-Rôtie La Mouline', place='코트 로티 · 코트 블롱드의 1.5 ha',
             grapes=[(SY, 89), ('비오니에', 11)], basis='생산자가 밝힌 블렌드',
             facts=[('밭', '수령 약 100년, 수확량 35 hl/ha. 첫 빈티지 1966년'),
                    ('양조', '온도를 조절하는 스테인리스 탱크, 껍질과 5주'),
                    ('숙성', '새 오크통에서 40개월. 라 튀르크, 라 랑돈도 같은 기간')]),
        dict(name='에르미타주 라 샤펠', en='Hermitage La Chapelle', place='에르미타주 · 2021년산부터 라벨은 도멘 드 라 샤펠',
             grapes=[(SY, 100)], basis='2021·2022년산',
             facts=[('밭', '한 밭이 아니라 언덕의 여러 구획(레 베사르, 르 메알 등)을 섞음. 수령 40~100년'),
                    ('양조', '손 수확과 선별, 토착 효모로 열흘쯤 발효한 뒤 껍질과 2주'),
                    ('숙성', '프랑스 오크통 12개월, 새 통은 15%. 일부는 콘크리트 달걀형 탱크')]),
        dict(name='샤토 라야스', en='Château Rayas', place='샤토뇌프 뒤 파프 · 숲속 모래땅 약 10 ha',
             grapes=[(GR, 100)], basis='',
             facts=[('양조', '줄기를 떼지 않은 송이째, 시멘트 발효조에서 3~4주'),
                    ('숙성', '새것이 아닌 큰 오크통에서 16개월'),
                    ('밭', '수확량 약 15 hl/ha. 자갈밭이 흔한 산지에서 드문 모래땅')]),
        dict(name='샤토 드 보카스텔', en='Château de Beaucastel', place='샤토뇌프 뒤 파프 · 레드 밭 70 ha',
             grapes=[(GR, 30), (MO, 30), (SY, 15), ('쿠누아즈', 10), ('생소', 5), ('그 밖 여덟 품종', 10, GREY)], basis='2018·2020년산',
             facts=[('수확', '품종마다 따로 손으로 수확해 따로 양조'),
                    ('양조', '무르베드르와 시라는 오크 발효조, 나머지는 법랑 입힌 콘크리트 탱크'),
                    ('숙성', '섞은 뒤 큰 오크통(푸드르)에서 1년'),
                    ('밭', '1960년대부터 유기 재배. 무르베드르 60%의 오마주 아 자크 페랭이 최고급')]),
    ], cols=4))
    return ''.join(o)


def others_inside():
    o = [subh('병 속: 한 품종으로 만드는 화이트와 방돌', '알자스 · 루아르 · 프로방스')]
    o.append(bottles([
        dict(name='트림바크 클로 생트 윈', en='Trimbach Clos Sainte Hune', place='알자스 · 그랑 크뤼 로사케르 안 1.67 ha', kind=WHITE,
             grapes=[('리슬링', 100)], basis='',
             facts=[('양조', '완전히 드라이하게 발효, 젖산 발효 없음. 오크 향을 입히지 않음'),
                    ('숙성', '이듬해 봄에 병입한 뒤 병에서 5~6년 넘게 두었다가 출하'),
                    ('밭', '평균 수령 60년 이상, 수확량 상한 55 hl/ha. 한 해 7,000~9,000병')]),
        dict(name='도멘 위에 부브레', en='Domaine Huet Vouvray', place='루아르 · 세 밭 30 ha', kind=WHITE,
             grapes=[('슈냉 블랑', 100)], basis='',
             facts=[('양조', '송이째 살살 압착. 즙의 절반은 탱크, 절반은 헌 오크통에서'),
                    ('숙성', '여섯 달 뒤 4월에 병입'),
                    ('당도', '레시피가 아니라 그해 날씨와 수확 차례가 결정. 섹부터 드미 섹, 무알뢰까지, 기포 있는 페티앙도 생산')]),
        dict(name='쿨레 드 세랑', en='Clos de la Coulée de Serrant', place='루아르 · 한 가문이 가진 7 ha, 밭 하나가 AOC', kind=WHITE,
             grapes=[('슈냉 블랑', 100)], basis='',
             facts=[('수확', '3~4주에 걸쳐 여러 번 나눠 수확'),
                    ('양조', '토착 효모, 온도 조절 없이 탱크나 500 L 통에서'),
                    ('숙성', '500 L 통에서 6~8개월, 새 통은 5% 이하. 1984년부터 밭 전체가 바이오다이내믹')]),
        dict(name='도멘 탕피에 방돌', en='Domaine Tempier Bandol', place='프로방스 · 방돌',
             grapes=[('무르베드르', 75), ('그르나슈', 14), ('생소', 9), ('카리냥', 2)], basis='2018년산(미국 수입사 자료)',
             facts=[('숙성', '25~50 hl 큰 오크통(푸드르)에서 18~20개월'),
                    ('밭', '수령 40년 이상, 점토와 석회암')]),
    ], cols=4))
    return ''.join(o)




def region_map():
    """산지 지도. 지도 위 산지와 옆 이름을 누르면 설명: 세 큰 산지는 아래 구역으로, 나머지는 산지 카드의 창으로."""
    R = [  # id, 이름, 색, 주력, 가는 곳(#구역 · 다른 쪽 주소 · 카드 창 id), 지도 글자 자리(경도, 위도, 맞춤)
        ('champagne', '샹파뉴', SPARK, '피노 누아 · 샤르도네', '#champagne', (4.05, 49.36, 'middle')),
        ('alsace', '알자스', WHITE, '리슬링', 'alsace', (7.12, 48.28, 'end')),
        ('loire', '루아르', WHITE, '슈냉 블랑 · 소비뇽 블랑', 'loire', (0.15, 47.52, 'middle')),
        ('chablis', '샤블리', WHITE, '샤르도네', '#bourgogne', (3.42, 47.72, 'end')),
        ('bourgogne', '부르고뉴', RED, '피노 누아 · 샤르도네', '#bourgogne', (4.55, 46.76, 'end')),
        ('beaujolais', '보졸레', RED, '가메', 'beaujolais', (4.38, 46.05, 'end')),
        ('jura', '쥐라', WHITE, '사바냉', 'jura', (5.92, 46.82, 'start')),
        ('savoie', '사부아', WHITE, '자케르', 'jura', (6.20, 45.52, 'start')),
        ('bordeaux', '보르도', RED, '메를로 · 카베르네 소비뇽', '#bordeaux', (-1.05, 44.72, 'end')),
        ('cognac', '코냑', FORT, '위니 블랑(브랜디용)', '../brandy/index.html#cognac', (-1.25, 45.74, 'end')),
        ('sudouest', '남서부', RED, '말벡 · 타나', 'sudouest', (0.62, 43.40, 'start')),
        ('rhone_n', '론 북부', RED, '시라', 'rhone', (4.60, 45.02, 'end')),
        ('rhone_s', '론 남부', RED, '그르나슈', 'rhone', (5.38, 44.16, 'start')),
        ('languedoc', '랑그도크', RED, '그르나슈 · 시라', 'languedoc', (3.05, 43.72, 'middle')),
        ('roussillon', '루시용', RED, '주정강화 스위트', 'languedoc', (2.35, 42.62, 'end')),
        ('provence', '프로방스', ROSE, '로제', 'provence', (6.35, 42.72, 'middle')),
        ('corse', '코르스', ROSE, '니엘루초', 'corse', (8.62, 42.12, 'end')),
    ]
    P = lambda lon, lat: pt('france', lon, lat)
    km = GEO['france']['proj']['pxkm']
    # 남서부는 흩어진 여덟 조각. 이름은 가운데 조각 아래에 두고 나머지는 화살표로 연결.
    SW = {'gas': (0.25, 43.85, 34, 18), 'berg': (0.50, 44.82, 20, 14), 'cah': (1.20, 44.47, 18, 12), 'gai': (1.90, 43.92, 16, 13),
          'mad': (-0.05, 43.55, 14, 11), 'jur': (-0.42, 43.25, 12, 9), 'buz': (0.30, 44.38, 13, 9), 'iro': (-1.28, 43.18, 7, 6)}

    def edge(k, ux, uy, pad=1.5):
        """조각 k의 중심에서 (ux,uy) 방향으로 가장자리까지의 거리(px)."""
        _, _, a, b = SW[k]
        a, b = a * km, b * km
        return 1 / math.sqrt((ux / a) ** 2 + (uy / b) ** 2) + pad

    def arrow(a, b):
        (x1, y1), (x2, y2) = P(*SW[a][:2]), P(*SW[b][:2])
        d = math.hypot(x2 - x1, y2 - y1)
        ux, uy = (x2 - x1) / d, (y2 - y1) / d
        s0 = edge(a, ux, uy)
        s1 = d - edge(b, ux, uy, 2)
        sx, sy, ex, ey = x1 + ux * s0, y1 + uy * s0, x1 + ux * s1, y1 + uy * s1
        hx, hy = ex - ux * 5.2, ey - uy * 5.2
        head = f'M{ex:.1f},{ey:.1f} L{hx - uy * 2.7:.1f},{hy + ux * 2.7:.1f} L{hx + uy * 2.7:.1f},{hy - ux * 2.7:.1f} Z'
        return (f'<path d="M{sx:.1f},{sy:.1f} L{hx:.1f},{hy:.1f}" stroke="#fff" stroke-width="3.2" stroke-linecap="round" opacity=".9"/>'
                f'<path d="M{sx:.1f},{sy:.1f} L{hx:.1f},{hy:.1f}" stroke="{INK2}" stroke-width="1.2" stroke-linecap="round"/>'
                f'<path d="{head}" fill="{INK2}" stroke="#fff" stroke-width=".5"/>')

    arrows = ''.join([arrow('gas', 'buz'), arrow('buz', 'berg'), arrow('gas', 'cah'), arrow('gas', 'gai'),
                      arrow('gas', 'mad'), arrow('mad', 'jur'), arrow('jur', 'iro')])

    def tap(to, name, inner, key=True):
        """누르면 설명이 열리는 묶음. key: 키보드로도 닿는 쪽(지도 글자)."""
        if '#' in to:
            return f'<a class="tap" href="{to}"{"" if key else " tabindex=-1"} aria-label="{name} 설명으로 이동">{inner}</a>'
        return (f'<g class="tap" role="button" data-pop="{to}" data-g="fr"{" tabindex=0" if key else ""} aria-label="{name} 설명 열기">{inner}</g>')

    reg = GEO['france']['regions']
    under = ''.join(tap(to, name, f'<path d="{reg[i]["d"]}" fill="{c}" fill-opacity=".78" stroke="#fff" stroke-width=".9"/>', False) for i, name, c, _, to, _ in R)
    names = ''
    for i, name, c, _, to, (lon, lat, an) in R:
        x, y = P(lon, lat)
        w = 21 * len(name.replace(' ', '')) + 6 * name.count(' ')
        x0 = x - (w / 2 if an == 'middle' else w if an == 'end' else 0)
        names += tap(to, name, f'<rect x="{x0 - 6:.1f}" y="{y - 25:.1f}" width="{w + 12}" height="38" fill="#fff" fill-opacity="0"/>'
                     + T(x, y, name, 21, 600, INK, an, True, SANS))
    svg = gmap('france', under=under,
               labels=[(2.35, 48.86, '파리', dict(size=15, weight=400, fill=INK2, anchor='middle')),
                       (-4.5, 46.2, '대서양', dict(size=16, weight=400, fill='#7FA3B5', halo=False)),
                       (4.0, 42.45, '지중해', dict(size=16, weight=400, fill='#7FA3B5', halo=False))],
               extra='<circle cx="%.1f" cy="%.1f" r="2.6" fill="%s"/>' % (*P(2.35, 48.6), INK2) + arrows + names, cls='gmap fit',
               aria='프랑스 와인 산지 지도. 북쪽은 스파클링과 화이트, 남쪽은 레드와 로제가 중심. 산지를 누르면 설명.').replace('role="img"', 'role="group"', 1)

    def item(name, c, sub, to):
        b = (f'<a href="{to}">{name}</a>' if '#' in to else f'<button type="button" class="pn" data-pop="{to}" data-g="fr">{name}</button>')
        return f'<li><i class="sw" style="background:{c}"></i><span>{b}<small>{sub}</small></span></li>'
    side = '<ul class="lk">' + ''.join(item(name, c, sub, to) for _, name, c, sub, to, _ in R) + '</ul>'
    leg = legend([('레드 중심', RED), ('화이트 중심', WHITE), ('로제 중심', ROSE), ('스파클링', SPARK), ('브랜디용', FORT)])
    return mapbox(svg, side, below=leg + '<p class="note">색은 그 산지에서 가장 많이 만드는 종류. 산지 모양과 위치는 대략의 표시. '
                  '샹파뉴의 아래쪽 조각은 남부 코트 데 바르, 루아르의 오른쪽 조각은 상류 상세르 일대, 남서부는 흩어진 여덟 곳이라 화살표로 연결. '
                  '샤블리 설명은 부르고뉴 안, 사부아는 쥐라와 한 창, 루시용은 랑그도크와 한 창. 코냑은 브랜디와 코냑 쪽으로 이동.</p>')


def first_growths():
    """1855년 1등급 다섯: 접지 않고 바로 보이는 표."""
    rows = [('샤토 라피트 로칠드', 'Château Lafite Rothschild', '포이약', '1855'), ('샤토 라투르', 'Château Latour', '포이약', '1855'),
            ('샤토 마고', 'Château Margaux', '마고', '1855'), ('샤토 오브리옹', 'Château Haut-Brion', '페삭(그라브)', '1855'),
            ('샤토 무통 로칠드', 'Château Mouton Rothschild', '포이약', '1973')]
    return chart('1855년 1등급 다섯 와인', table(['와인', '마을', '1등급이 된 해'], [[f'{a}<small lang="fr">{b}</small>', v, (y, 'n')] for a, b, v, y in rows], 'show'),
                 '보르도 좌안의 레드. 1855년에는 넷, 무통 로칠드는 1973년에 승격')


def famous_table():
    """이름난 와인을 링크도 누르기도 없이 한 표로."""
    F = [  # 묶음, [(산지, 색, 종류 · 주 품종, 와인들, 덧말)]
        ('보르도', [('좌안', RED, '레드 · 카베르네 소비뇽', ['샤토 라피트 로칠드', '샤토 라투르', '샤토 마고', '샤토 오브리옹', '샤토 무통 로칠드'], '1855년 1등급 다섯'),
                 ('우안', MERLOT, '레드 · 메를로', ['페트뤼스', '르 팽', '샤토 피자크', '샤토 파비', '샤토 슈발 블랑', '샤토 오존', '샤토 앙젤뤼스'], ''),
                 ('소테른', SWEET, '스위트 · 세미용', ['샤토 디켐'], '1855년 특1등급')]),
        ('부르고뉴', [('코트 드 뉘', RED, '레드 · 피노 누아', ['로마네 콩티', '라 타슈', '클로 드 부조'], ''),
                  ('코트 드 본', WHITE, '화이트 · 샤르도네', ['몽라셰'], ''),
                  ('샤블리', WHITE, '화이트 · 샤르도네', ['그랑 크뤼 레 클로'], '')]),
        ('샹파뉴', [('하우스', SPARK, '스파클링', ['모엣 & 샹동', '뵈브 클리코', '볼랭제', '크뤼그'], ''),
                 ('최고급 퀴베', SPARK, '스파클링', ['동 페리뇽', '루이 로드레 크리스탈', '살롱', '테탱제 콩트 드 샹파뉴', '폴 로제 서 윈스턴 처칠'], '')]),
        ('론', [('북부', RED, '레드 · 시라', ['에르미타주 라 샤펠', '기갈 코트 로티', '장 루이 샤브 에르미타주', '샤푸티에 레르미트'], ''),
               ('남부', RED, '레드 · 그르나슈', ['샤토 라야스', '샤토 드 보카스텔', '비유 텔레그라프'], ''),
               ('타벨', ROSE, '로제 · 그르나슈', ['타벨'], '로제만 만드는 산지')]),
        ('그 밖의 산지', [('루아르', WHITE, '화이트 · 슈냉 블랑', ['쿨레 드 세랑', '도멘 위에 부브레'], ''),
                    ('알자스', WHITE, '화이트 · 리슬링', ['트림바크 클로 생트 윈'], ''),
                    ('보졸레', RED, '레드 · 가메', ['조르주 뒤뵈프 보졸레 누보'], ''),
                    ('쥐라', WHITE, '뱅 존 · 사바냉', ['샤토 샬롱'], ''),
                    ('프로방스', RED, '레드 · 무르베드르', ['도멘 탕피에 방돌'], ''),
                    ('랑그도크', RED, '레드 · 카베르네 소비뇽', ['마스 드 도마스 가삭'], ''),
                    ('남서부', RED, '레드 · 타나', ['샤토 몽튀스', '샤토 부스카세'], ''),
                    ('코르스', ROSE, '토착 품종', ['도멘 콩트 아바투치'], '')]),
    ]
    o = '<div class="tbl-wrap"><table class="cmp show fame">'
    for g, rows in F:
        o += f'<tbody><tr><th colspan="2" scope="colgroup">{g}</th></tr>'
        for name, c, kind, wines, sub in rows:
            ws = ', '.join('<span>' + w.replace('&', '&amp;') + '</span>' for w in wines)
            o += (f'<tr><th scope="row"><i class="sw" style="background:{c}"></i>{name}<small>{kind}</small></th>'
                  f'<td>{ws}{f"<small>{sub}</small>" if sub else ""}</td></tr>')
        o += '</tbody>'
    return o + '</table></div>'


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
                 '이름만으로 스타일을 알 수 있기 때문. 지도의 산지나 이름을 누르면 설명.'))
    b.append(region_map())
    bassin = [('랑그도크·루시용', 20.7), ('론·프로방스', 11.3), ('보르도', 11.2), ('샤랑트·코냑', 9.7), ('루아르', 5.5), ('부르고뉴·보졸레·사부아·쥐라', 5.2),
              ('남서부', 4.3), ('샹파뉴', 3.2), ('알자스', 1.6), ('코르스', 0.6)]
    b.append('<div class="g2">'
             + chart('산지 권역별 포도밭', hbar([(n, v, FORT if n == '샤랑트·코냑' else C, '브랜디용' if n == '샤랑트·코냑' else None) for n, v in bassin],
                                         d=1, lw='13em'), '2024 · 만 ha',
                     '프랑스 농수산물청(FranceAgriMer)의 권역 구분. 색이 다른 샤랑트·코냑은 와인이 아니라 코냑을 증류할 포도를 기르는 권역.')
             + '<div class="stk">'
             + chart('포도밭은 무엇을 위해 쓰이나', share([('AOP', 55, C), ('IGP', 27, '#7E93CF'), ('코냑·아르마냑 증류용', 13, FORT), ('산지 표시 없는 와인', 5, '#B9BEC4')]),
                     '2024 · 면적 %',
                     '수확하는 밭 73만 4천 ha의 쓰임새(심긴 밭 전체는 76만 7천 ha). 절반 이상인 40만 ha가 가장 엄격한 AOP 밭. '
                     '8분의 1인 9만 ha는 와인이 아니라 코냑·아르마냑을 증류할 포도밭.')
             + chart('가장 넓게 심은 품종', hbar([('위니 블랑', 10.0, FORT, '주로 브랜디용'), ('메를로', 9.3, RED), ('그르나슈', 7.4, RED), ('시라', 6.0, RED),
                                          ('샤르도네', 4.6, WHITE), ('카베르네 소비뇽', 3.7, RED)], d=1, lw='8.6em'), '2024 · 만 ha',
                     '브랜디용 밭은 8분의 1뿐인데 품종 1위는 코냑용 청포도 위니 블랑. 브랜디용 밭은 거의 한 품종이기 때문: '
                     '코냑 밭 8만 7,648 ha의 98% 이상이 위니 블랑(코냑 협회 BNIC). 와인용 밭은 여러 품종이 나눠 가져, 가장 넓은 메를로도 전체의 12%. '
                     '위니 블랑은 산도가 높고 도수가 8~9%로 낮은 와인이 되어 증류에 알맞음. 보르도 좌안의 주력 카베르네 소비뇽은 여섯 번째.')
             + '</div>'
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
             + first_growths()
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
    b.append(bordeaux_inside())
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
    b.append(flow([('북 → 남', C, [('샤블리', '맨 북쪽'), ('뉘', '코트 도르', 1), ('본', '코트 도르', 1), ('샬로네즈', '가운데'), ('마코네', '남쪽'), ('보졸레', '가메')])]))
    b.append('<p class="note">뉘와 본은 코트 드 뉘와 코트 드 본, 둘을 합쳐 코트 도르(황금 언덕). 보졸레는 행정상 부르고뉴와 묶이지만 품종이 가메로 달라 따로 분류.</p>')
    brg = ('<div class="g2">'
           + f'<div style="--fc:{RED};--fs:{SOFT[RED]}">' + winelist([
               ('로마네 콩티', 'Romanée-Conti', '본 로마네의 그랑 크뤼. 1.81 ha 전체를 도멘 드 라 로마네 콩티(DRC)가 단독 소유. 한 해 3,000병에서 8,000병 남짓'),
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
    b.append(bourgogne_inside())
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
    b.append(champagne_inside())
    b.append('</section>')

    # 06 그 밖의 산지
    b.append(sec('06', 'regions', '그 밖의 산지', '세 산지 말고도 프랑스에는 뚜렷한 개성을 가진 산지가 많음. 대표 품종과 이름을 짝지어 두면 라벨이 읽힘.'))
    rhone = ('<div class="g2">'
             + winelist([
                 ('에르미타주 라 샤펠', 'Hermitage La Chapelle', '폴 자불레 에네(1834년 설립, 탱 레르미타주)의 대표 레드. 2021년산부터 라벨은 도멘 드 라 샤펠. 1961년산이 특히 이름남'),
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
        dict(id='rhone', no='RHÔNE', name='론', color=RED, soft=SOFT[RED], line='북부는 시라, 남부는 그르나슈',
             spec=[('북부', '코트 로티, 에르미타주'), ('남부', '샤토뇌프 뒤 파프'), ('AOC 포도밭', '6만 ha')],
             desc='북부 레드는 가파른 비탈의 시라가 중심. 코트 로티는 비오니에를 조금 섞기도 함. 화이트는 비오니에(콩드리외). 남부는 그르나슈에 시라, 무르베드르를 블렌딩. '
                  '샤토뇌프 뒤 파프는 13개 품종 허용. 론에서 이름난 와인은 산지 이름에 생산자와 밭 이름을 더한 것.',
             body=rhone),
    ], cols=1))
    b.append(rhone_inside())
    b.append(cards([
        dict(id='loire', no='LOIRE', name='루아르', color=WHITE, soft=SOFT[WHITE], line='강을 따라 바뀌는 네 품종',
             spec=[('하류', '뮈스카데'), ('상류', '상세르, 푸이 퓌메')],
             desc='대서양 쪽 낭트는 믈롱 드 부르고뉴(뮈스카데), 앙주와 부브레는 슈냉 블랑, 시농과 부르괴유는 카베르네 프랑 레드, '
                  '가장 안쪽 상세르는 소비뇽 블랑.',
             wines=[('쿨레 드 세랑', 'Coulée de Serrant', '사브니에르의 7 ha 밭. 슈냉 블랑, 1130년 시토회 수도사들이 식재'),
                    ('도멘 위에', 'Domaine Huet', '부브레. 1928년 설립, 슈냉 블랑만 재배. 밭은 르 오 리외 · 르 몽 · 클로 뒤 부르')]),
        dict(id='alsace', no='ALSACE', name='알자스', color=WHITE, soft=SOFT[WHITE], line='프랑스에서 드물게 품종 표기',
             spec=[('그랑 크뤼', '51개 밭'), ('크레망', '생산의 약 4분의 1')],
             desc='독일과 맞닿은 산지로 병도 가늘고 긴 플루트형 사용. 리슬링, 게뷔르츠트라미너, 피노 그리, 뮈스카 네 품종을 고급으로 분류.',
             wines=[('트림바크 클로 생트 윈', 'Trimbach Clos Sainte Hune', '위나비르의 그랑 크뤼 로사케르 안 1.67 ha 밭. 리슬링 100%')]),
        dict(id='beaujolais', no='BEAUJOLAIS', name='보졸레', color=RED, soft=SOFT[RED], line='가메 한 품종',
             spec=[('가메', '약 95%'), ('크뤼', '10개 마을')],
             desc='가볍고 과일 향이 많은 레드. 햇와인 보졸레 누보는 매년 11월 셋째 목요일 출시. 모르공, 물랭 아 방 같은 10개 크뤼는 마을 이름만 표기.',
             wines=[('조르주 뒤뵈프 보졸레 누보', 'Georges Dubœuf Beaujolais Nouveau', '햇와인 출시를 해마다의 행사로 키운 생산자. 근거지는 로마네슈 토랭')]),
        dict(id='provence', no='PROVENCE', name='프로방스', color=ROSE, soft=SOFT[ROSE], line='로제의 본고장',
             spec=[('로제', '89%'), ('포도밭', '2만 7,900 ha')],
             desc='옅은 연어색의 드라이 로제. 그르나슈, 생소, 시라 사용. 레드로는 무르베드르 중심의 방돌이 유명.',
             wines=[('도멘 탕피에', 'Domaine Tempier', '방돌. 1834년부터 탕피에 가문 소유. 무르베드르의 선구자로 꼽히는 뤼시앵 페로가 1941~1982년 운영')]),
        dict(id='languedoc', no='LANGUEDOC · ROUSSILLON', name='랑그도크·루시용', color=RED, soft=SOFT[RED], line='프랑스 포도밭의 27%',
             spec=[('포도밭', '20만 7천 ha'), ('IGP 페이 도크', '12만 ha')],
             desc='가장 넓은 산지. 품종 이름을 적는 IGP 페이 도크 와인이 많아 가격 부담이 적음. 루시용은 바뉠스, 모리 같은 주정강화 스위트 와인으로도 유명.',
             wines=[('마스 드 도마스 가삭', 'Mas de Daumas Gassac', '에로주 아니안. 카베르네 소비뇽 중심 레드, 첫 빈티지 1978년. 1982년 고 에 미요가 「랑그도크의 샤토 라피트」로 소개')]),
        dict(id='sudouest', no='SUD-OUEST', name='남서부', color=RED, soft=SOFT[RED], line='말벡과 타나의 고향',
             spec=[('카오르', '말벡'), ('마디랑', '타나')],
             desc='보르도 상류의 여러 작은 산지를 묶은 이름. 아르헨티나를 대표하는 말벡이 건너간 곳. 쥐랑송은 프티 망상으로 만드는 화이트.',
             wines=[('샤토 몽튀스 · 샤토 부스카세', 'Château Montus · Château Bouscassé', '알랭 브뤼몽의 두 샤토. 부스카세는 마디랑, 타나 중심. 몽튀스는 1980년 인수')],
             chips=[('아르헨티나의 말벡', 'argentina.html')]),
        dict(id='jura', no='JURA · SAVOIE', name='쥐라·사부아', color=WHITE, soft=SOFT[WHITE], line='알프스 기슭의 작은 산지',
             spec=[('쥐라', '2,100 ha'), ('뱅 존', '6년 3개월')],
             desc='쥐라의 뱅 존(노란 와인)은 사바냉을 통에서 6년 3개월 숙성하고 620 mL 전용 병에 병입. 사부아는 자케르로 가벼운 화이트 생산.',
             wines=[('샤토 샬롱', 'Château-Chalon', '샤토가 아니라 AOC 이름. 사바냉 한 품종으로 뱅 존만 생산')]),
        dict(id='corse', no='CORSE', name='코르스', color=ROSE, soft=SOFT[ROSE], line='이탈리아 품종의 섬',
             spec=[('포도밭', '6,100 ha'), ('품종', '니엘루초')],
             desc='코르시카섬. 니엘루초는 이탈리아의 산지오베제와 같은 품종. 시아카렐루(레드·로제), 베르멘티누(화이트)도 사용.',
             wines=[('도멘 콩트 아바투치', 'Domaine Comte Abbatucci', '아작시오의 타라보 계곡. 2000년부터 바이오다이내믹 농법, 토착 품종 보존. 퀴베 포스틴(Faustine)')],
             chips=[('산지오베제', 'italy.html')]),
    ], cols=4))
    b.append(others_inside())
    b.append('</section>')

    # 07 이름난 와인
    b.append(sec('07', 'famous', '이름난 와인 한눈에',
                 '산지마다 이름난 와인을 표 하나에 정리.'))
    b.append(famous_table())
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
        search='프랑스 와인 산지 지도와 AOC 등급, 보르도 좌안과 우안, 1855년 등급, 부르고뉴 그랑 크뤼, 샹파뉴 품종과 숙성, 산지별 품종과 이름난 와인, 보르도 1등급 샤토와 샤토 디켐의 포도와 만드는 법을 그림으로 정리.',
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
            ('BNIC(코냑 협회): 코냑의 포도 품종. 위니 블랑이 98% 이상, 포도밭 8만 7,648 ha', 'https://www.cognac.fr/en/discover/the-cognac-region/cognac-grapes-varieties/'),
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
            ('샤토 라피트 로칠드: 2022년산 블렌드와 양조', 'https://winedirectory.lafite.com/en/the-wine-directory/product-UD1HTE-chateau-lafite-rothschild/'),
            ('카뤼아드 드 라피트', 'https://winedirectory.lafite.com/en/the-wine-directory/product-HE1HTE-carruades-de-lafite/'),
            ('Wikipedia: Château Latour(식재 비율, 랑클로, 둘째·셋째 와인)', 'https://en.wikipedia.org/wiki/Ch%C3%A2teau_Latour'),
            ('샤토 마고: 그랑 뱅(해마다의 블렌드, 숙성, 생산량)', 'https://chateau-margaux.com/vins/grand-vin-du-chateau-margaux'),
            ('샤토 오브리옹: 테루아', 'https://www.haut-brion.com/terroir/'),
            ('샤토 오브리옹: 양조와 숙성', 'https://www.haut-brion.com/savoir-faire/'),
            ('샤토 오브리옹: 2024년산', 'https://www.haut-brion.com/nos-vins/chateau-haut-brion-rouge/chateau-haut-brion-rouge-2024/'),
            ('샤토 오브리옹: 2022년산', 'https://www.haut-brion.com/nos-vins/chateau-haut-brion-rouge/chateau-haut-brion-rouge-2022/'),
            ('샤토 오브리옹: 와인(르 클라랑스 드 오브리옹)', 'https://www.haut-brion.com/nos-vins/'),
            ('샤토 무통 로칠드: 2024년산', 'https://www.chateau-mouton-rothschild.com/chateau-mouton-rothschild/chateau-mouton-rothschild-2024'),
            ('샤토 무통 로칠드: 포도에서 와인까지', 'https://www.chateau-mouton-rothschild.com/the-vineyard/from-vine-to-wine'),
            ('샤토 무통 로칠드: 르 프티 무통', 'https://www.chateau-mouton-rothschild.com/le-petit-mouton-de-mouton-rothschild'),
            ('샤토 무통 로칠드: 라벨', 'https://www.chateau-mouton-rothschild.com/label-art'),
            ('생테밀리옹 와인 협의회: 샤토 피자크', 'https://vins-saint-emilion.com/chateau/chateau-figeac/'),
            ('생테밀리옹 와인 협의회: 샤토 파비', 'https://vins-saint-emilion.com/chateau/chateau-pavie/'),
            ('비뇨블 페르스: 샤토 파비의 품종', 'https://vignoblesperse.com/fr/chateau-pavie/cepages'),
            ('샤토 디켐: 2023년산', 'https://2023.yquem.fr/en'),
            ('샤토 디켐: 2022년산', 'https://2022.yquem.fr/'),
            ('LVMH: 샤토 디켐', 'https://www.lvmh.com/fr/nos-maisons/vins-spiritueux/chateau-dyquem'),
            ('보르도 그랑 크뤼 연합(UGCB): 샤토 디켐', 'https://www.ugcb.net/en/node/452'),
            ('1855년 그랑 크뤼 클라세 협의회: 소테른과 바르사크의 테루아', 'https://gcc-1855.fr/sauternes/terroirGCC1855sauternes-en.pdf'),
            ('INAO: 소테른 명세서(2025년 11월 개정안)', 'https://extranet.inao.gouv.fr/fichier/2.1-CDC-Sauternes.pdf'),
            ('Decanter: 샤토 디켐', 'https://www.decanter.com/wine/producer-profiles/chateau-d-yquem-producer-profile-245936/'),
            ('Decanter China: 샤토 디켐', 'https://decanterchina.com/en/knowledge/producers/chateau-dyquem'),
            ('Berry Bros. &amp; Rudd: 샤토 디켐 방문기', 'https://blog.bbr.com/2022/03/23/behind-the-scenes-at-chateau-dyquem'),
            ('Corney &amp; Barrow: 도멘 드 라 로마네 콩티', 'https://www.corneyandbarrow.com/domaine-de-la-romanee-conti'),
            ('조제프 드루앵: 몽라셰 마르키 드 라기슈', 'https://www.drouhin.com/en_US/wine/montrachet-marquis-de-laguiche-grand-cru'),
            ('Decanter: 몽라셰', 'https://www.decanter.com/premium/exploring-montrachet-and-the-surrounding-grands-crus-464586'),
            ('윌리엄 페브르: 샤블리 그랑 크뤼 레 클로 2022', 'https://winedirectory.lafite.com/en/the-wine-directory/product-WP1NNE-grand-cru-les-clos/'),
            ('샤블리 와인 협회: 양조와 숙성', 'https://www.chablis-wines.com/explore/the-life-of-a-wine/winemaking-and-ageing/vinification-and-ageing,3231,15305.html'),
            ('루이 라투르: 클로 부조', 'https://louislatour.com/en/wines/55/clos-vougeot-grand-cru/2014'),
            ('Decanter: 클로 드 부조', 'https://www.decanter.com/premium/a-complete-guide-to-clos-de-vougeot-454819/'),
            ('모엣 & 샹동: 모엣 앵페리알', 'https://www.moet.com/en-int/moet-imperial'),
            ('뵈브 클리코: 옐로 레이블', 'https://www.veuveclicquot.com/en-us/veuve-clicquot-yellow-label-brut-champagne-11003681.html'),
            ('볼랭제: 스페셜 퀴베', 'https://www.champagne-bollinger.com/en/wine/special-cuvee'),
            ('크뤼그: 그랑드 퀴베', 'https://www.krug.com/en-int/krug-grande-cuvee'),
            ('크뤼그: 그랑드 퀴베 172번째 에디시옹', 'https://www.krug.com/sites/default/files/node/champagne/field_notes/Champagne-Notes_Krug-Grande-Cuvee-172eme-Edition.pdf'),
            ('크뤼그: 양조', 'https://www.krug.com/en-gb/craftsmanship/individuality'),
            ('The Buyer: 동 페리뇽 2015', 'https://the-buyer.net/wine/dom-perignon-2015-2006-plenitude-2'),
            ('루이 로드레: 크리스탈', 'https://louis-roederer.com/en/wine/cristal'),
            ('루이 로드레: 크리스탈 2012', 'https://www.louis-roederer.com/sites/default/files/pdf/cristal_2012_tech_sheet_en.pdf'),
            ('Decanter: 살롱', 'https://www.decanter.com/features/salon-secrets-248082/'),
            ('기갈: 라 물린', 'https://www.guigal.com/en/?p=2465'),
            ('기갈: 라 튀르크', 'https://www.guigal.com/en/wine/cote-rotie-la-turque/'),
            ('기갈: 라 랑돈', 'https://www.guigal.com/en/wine/cote-rotie-la-landonne/'),
            ('Decanter: 기갈 라 물린', 'https://www.decanter.com/wine/grape-varieties/shiraz-syrah/wine-legend-e-guigal-la-mouline-1969-331893/'),
            ('Kobrand: 라 샤펠 2021', 'https://www.kobrandwineandspirits.com/release/la-chapelle-hermitage-rouge-2021/'),
            ('The Drinks Business: 도멘 드 라 샤펠', 'https://www.thedrinksbusiness.com/2023/08/caroline-frey-brings-hermitage-la-chapelle-to-la-place-de-bordeaux/'),
            ('Decanter: 샤토 라야스', 'https://www.decanter.com/premium/chateau-rayas-the-enduring-winemaking-mysteries-behind-this-rhone-icon-573770/'),
            ('World of Fine Wine: 샤토 라야스', 'https://worldoffinewine.com/news-features/chateau-rayas-chateauneuf-du-pap'),
            ('파미유 페랭: 샤토 드 보카스텔 2020', 'https://m.familleperrin.com/410LXE/get/print'),
            ('샤토 드 보카스텔: 오마주 아 자크 페랭 2021', 'https://www.beaucastel.com/en/collections/all/products/hommage-a-jacques-perrin-chateauneuf-du-pape-rouge-2021'),
            ('샤토뇌프 뒤 파프 생산자 연합: 열세 품종', 'https://en.chateauneuf.com/appellation-chateauneuf-du-pape/13-grapes-chateauneuf-du-pape/'),
            ('INAO: 샤토뇌프 뒤 파프', 'https://inao.gouv.fr/node/2563/printable/pdf'),
            ('트림바크: 클로 생트 윈의 모든 것', 'https://www.trimbach.fr/all-about-clos-sainte-hune/'),
            ('Decanter: 도멘 위에', 'https://www.decanter.com/premium/domaine-huet-wines-profile-398890/'),
            ('Becky Wasserman: 쿨레 드 세랑', 'https://beckywasserman.com/domaines/nicolas-joly/savennieres-clos-de-la-coulee-de-serrant'),
            ('Kermit Lynch: 도멘 탕피에 방돌 2018', 'https://shop.kermitlynch.com/product/detail/18FDT03/'),
        ],
        pager=country_pager('france'))
