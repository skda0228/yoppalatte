"""욧빠라테 주제 11 — 진과 리큐르.
진은 노간주 열매로 향을 낸 증류주, 리큐르는 단맛을 넣은 증류주. 둘을 가르는 법의 단맛·도수 문턱, EU·미국·한국의 진 정의,
런던 진·플리머스·예네버르·올드 톰·슬로 진, 만드는 법과 식물, 예네버르에서 진 광풍과 런던 드라이, 진의 부활까지의 역사,
리큐르의 집안(약초·쓴맛·오렌지·아니스·견과와 과일), 예거마이스터, 판매 순위, 칵테일로 정리.
그림은 모두 여기서 직접 그린 SVG. 고장 지도와 도시마다의 술은 gin_places.py, 밑그림은 more_geo.json(Natural Earth). gin/index.html 자리에 놓인다."""
import parts
import art
import gin_places
from math import sqrt
from lib import blend
from lib import INK, INK2, INK3, RULE, SANS, MONO, SERIF, sec, chart, box, table, cards, numlist, mapbox, timeline, hbar, tint
import chap
from chap import tx, halo, ot, one, rules, key, nextcards, recipes, P, basemap, dot

PC, PS, PL, MARK = '#2F7A6B', '#E8F3F0', '#C4E0D8', '#D6ECE6'     # 이 페이지의 색: 노간주 잎의 청록
GIN, GIN_S = '#2F7A6B', '#E8F3F0'       # 진
JUN = '#4A5C9A'                         # 노간주 열매
GEN, GEN_S = '#A0782A', '#F7F0DF'       # 예네버르(맥아)
LIQ, LIQ_S = '#B0457A', '#F8E9F0'       # 리큐르
HERB, HERB_S = '#5E8A2E', '#EEF4E5'     # 약초 리큐르
BIT, BIT_S = '#B8322E', '#F9E8E7'       # 쓴맛(캄파리)
ORA, ORA_S = '#C9701E', '#FBEFE2'       # 오렌지
ANI, ANI_S = '#5E6FA6', '#ECEEF6'       # 아니스
NUT, NUT_S = '#8C5A2B', '#F4EADF'       # 견과·커피·크림
JAG, JAG_S = '#8A6A1E', '#F6F0DF'       # 예거마이스터
LAW = '#5B6B7A'


# ── 01 단맛의 문턱 ──────────────────────────────────────
def gx(v):
    """0~420 g/L를 제곱근 눈금으로."""
    return 82 + 770 * sqrt(max(v, 0) / 420)


def sugar_svg():
    tops = [('런던 진', '0.1', '런던 진, 드라이 진', '0.1 g 이하'), ('보드카', '8', '보드카', '8 g 이하'), ('럼', '20', '럼', '20 g 이하'), ('예네버르', '20', '예네버르(지리적 표시)', '20 g 이하'), ('파스티스', '100', '파스티스', '100 g 미만')]
    lows = [('체리', '70', '체리 리큐르', '70 g부터. 체리 증류주만 쓴 것'), ('용담', '80', '용담·쓴쑥 리큐르', '80 g부터'), ('일반', '100', '리큐르 일반, 노치노', '100 g부터'), ('달걀', '150', '달걀 리큐르', '150 g부터'),
            ('크렘 드', '250', '크렘 드 …, 마라스키노', '250 g부터'), ('삼부카', '350', '삼부카', '350 g부터'), ('카시스', '400', '크렘 드 카시스', '400 g 넘게')]
    b = lambda rows, a, z, l, r, aria: parts.band([dict(n=n, v=v, c=c, t=t, d=f'<p><b>1 L에 당 {d}</b></p>') for (n, v, t, d), c in zip(rows, parts.ramp(a, z, len(rows)))], l, r, aria=aria)
    return ('<h4>이보다 적게: 진 쪽 증류주</h4>' + b(tops, '#EFF3F1', '#C9DAD2', '← 달지 않게', '달게 →', '단맛 상한')
            + '<h4>이보다 많이: 도수 15% 이상의 리큐르(달걀은 14%)</h4>' + b(lows, '#F8EFDD', '#E9C48F', '← 달게', '아주 달게 →', '리큐르의 단맛 하한')
            + '<p class="memo">두 띠 사이는 빈틈. 1 L에 약 35 g인 올드 톰 진은 드라이 진도 리큐르도 아닌 술. 예거마이스터는 122 g으로 리큐르</p>')


# ── 04 만드는 법 ───────────────────────────────────────
def still_svg():
    return parts.stages([('중성 주정', '발효', LAW, '약 96%', '맛이 거의 없는 알코올'), ('물 타기', '물', '#5B8AA6', '약 50%', '식물을 넣기 전'),
                         ('향 입히기', '노간주', JUN, '우리거나 증기로', '다시 증류하며'), ('몸통 받기', '컷', '#7A6A3A', '가운데만', '처음과 끝은 뺌'),
                         ('병입', '진 ', GIN, '물로 도수 맞춤', '통에 재우지 않음')],
                        ['<b>향을 입히는 두 길.</b> 식물을 주정에 길게는 이틀 담갔다가 함께 끓이거나, 증류기 안 바구니에 담아 증기만 지나가게 함.',
                         '<b>한 번에, 또는 진하게.</b> 향을 진하게 뽑은 원액에 주정을 더해 양을 늘리기도 함. 세계에 파는 큰 상표는 대부분 이쪽.'])


# ── 그림(첫 화면 카드) ─────────────────────────────────
def gin_art():
    o = ['<svg viewBox="0 0 640 300" role="img" aria-label="노간주 가지와 열매, 맑은 진 병, 레몬 껍질을 얹은 칵테일 잔, 오렌지 조각과 허브 잎">']
    o.append(f'<path d="M20,262 H620" stroke="{tint(PC, .45)}" stroke-width="2"/>')
    # 노간주 가지
    o.append(f'<path d="M60,250 q30,-70 120,-150" stroke="#6E5A3A" stroke-width="4" fill="none" stroke-linecap="round"/>')
    for i in range(9):
        t = i / 8
        bx_, by_ = 60 + 120 * t, 250 - 150 * t + 30 * t * (1 - t) * -1
        for sgn in (-1, 1):
            o.append(f'<path d="M{bx_:.0f},{by_:.0f} l{sgn * 22:.0f},{-14 + sgn * 4:.0f}" stroke="#4E7A4E" stroke-width="2.4" stroke-linecap="round"/>')
    for (x, y) in ((104, 196), (122, 184), (114, 206), (150, 150), (166, 140), (160, 160), (86, 222)):
        o.append(f'<circle cx="{x}" cy="{y}" r="8" fill="{JUN}" stroke="#2E3A6A" stroke-width="1.2"/>')
        o.append(f'<circle cx="{x - 2.5}" cy="{y - 2.5}" r="2.2" fill="#B9C3E6"/>')
    # 병
    bx, by = 262, 62
    o.append(f'<path d="M{bx + 26},{by} h28 v40 q30,14 30,46 v104 q0,10 -10,10 h-68 q-10,0 -10,-10 v-104 q0,-32 30,-46 z" fill="#F4FAF8" stroke="{PC}" stroke-width="2.4"/>')
    o.append(f'<rect x="{bx + 24}" y="{by - 14}" width="32" height="16" rx="3" fill="{tint(PC, .6)}" stroke="{PC}" stroke-width="1.6"/>')
    o.append(f'<rect x="{bx + 4}" y="{by + 118}" width="72" height="56" rx="6" fill="#fff" stroke="{PC}" stroke-width="1.6"/>')
    o.append(tx(bx + 40, by + 143, 'GIN', 15, 900, PC, 'middle', SERIF))
    o.append(f'<path d="M{bx + 18},{by + 156} h44" stroke="{tint(PC, .5)}" stroke-width="1.6"/>')
    o.append(f'<path d="M{bx + 10},{by + 70} q-4,40 0,70" stroke="#fff" stroke-width="6" stroke-linecap="round" opacity=".9"/>')
    # 칵테일 잔
    gx_, gy = 470, 112
    o.append(f'<path d="M{gx_ - 62},{gy} H{gx_ + 62} L{gx_},{gy + 62} z" fill="#FFFDF7" stroke="{PC}" stroke-width="2.2"/>')
    o.append(f'<path d="M{gx_ - 50},{gy + 10} H{gx_ + 50} L{gx_},{gy + 56} z" fill="{tint(PC, .16)}"/>')
    o.append(f'<path d="M{gx_},{gy + 62} V{gy + 140}" stroke="{PC}" stroke-width="3"/>')
    o.append(f'<ellipse cx="{gx_}" cy="{gy + 142}" rx="38" ry="6" fill="#FFFDF7" stroke="{PC}" stroke-width="2"/>')
    o.append(f'<path d="M{gx_ + 30},{gy - 4} q16,-22 36,-14 q-6,8 -22,10" fill="#F2D35B" stroke="#C9A21E" stroke-width="1.4"/>')
    # 오렌지 조각
    ox, oy = 572, 236
    o.append(f'<path d="M{ox - 30},{oy + 22} a30,30 0 0 1 60,0 z" fill="#F7B267" stroke="{ORA}" stroke-width="2"/>')
    for k in range(5):
        a = 3.1416 * (k + .5) / 5
        from math import cos, sin
        o.append(f'<path d="M{ox},{oy + 22} L{ox - 24 * cos(a):.1f},{oy + 22 - 24 * sin(a):.1f}" stroke="#FFE3BF" stroke-width="1.6"/>')
    # 허브 잎
    for x, y, r in ((380, 246, -20), (404, 240, 25)):
        o.append(f'<path d="M{x},{y} q12,-26 30,-24 q-6,22 -30,24 z" fill="{tint(HERB, .7)}" stroke="{HERB}" stroke-width="1.4" transform="rotate({r} {x} {y})"/>')
    o.append('</svg>')
    return ''.join(o)


# ── 리큐르 카드의 작은 그림 ───────────────────────────────
def _ic(inner):
    return f'<svg class="pic" viewBox="0 0 80 80" aria-hidden="true">{inner}</svg>'


def _cherry():
    ball = lambda x, y: f'<circle cx="{x}" cy="{y}" r="13" fill="#A8283C"/><path d="M{x + 3},{y - 12.6}a13,13 0 0 1 0,25.200q9,-12 0,-25.200z" fill="#6E1526" opacity=".35"/><circle cx="{x - 5}" cy="{y - 5}" r="2.600" fill="#fff" opacity=".6"/>'
    return '<path d="M26,46Q30,24 48,14M56,50Q56,30 48,14" fill="none" stroke="#7E8F52" stroke-width="2.600" stroke-linecap="round"/><path d="M48,14Q60,6 72,14Q62,24 48,14Z" fill="#8FAA6B"/>' + ball(25, 56) + ball(56, 60)


def _lemon():
    return ('<path d="M12,44Q14,24 36,22Q50,20 58,30Q66,32 68,38Q66,44 60,46Q54,64 34,64Q16,62 12,44Z" fill="#EFCF52"/><path d="M34,64Q54,64 60,46Q66,44 68,38Q56,56 34,56Q20,56 12,46Q16,62 34,64Z" fill="#D3AC2E" opacity=".45"/>'
            '<path d="M22,36Q28,28 38,28" stroke="#fff" stroke-width="3" stroke-linecap="round" fill="none" opacity=".6"/><path d="M54,26Q56,10 72,12Q70,26 54,26Z" fill="#8FAA6B"/>')


def _kernel():
    seed = lambda x, y, r, s, c, d: f'<g transform="translate({x},{y}) rotate({r}) scale({s})"><path d="M0,-20Q15,-8 13,6Q10,20 0,20Q-10,20 -13,6Q-15,-8 0,-20Z" fill="{c}"/><path d="M0,-14V15M-6,-6Q-8,4 -5,14M6,-6Q8,4 5,14" stroke="{d}" stroke-width="1.600" fill="none" stroke-linecap="round" opacity=".6"/></g>'
    return ('<circle cx="30" cy="34" r="20" fill="#EDA65A"/><path d="M36,15a20,20 0 0 1 0,38q10,-18 0,-38z" fill="#C9702E" opacity=".3"/><path d="M30,14Q23,34 30,54" stroke="#C9702E" stroke-width="1.600" fill="none" opacity=".6"/><path d="M30,14Q38,4 50,8Q44,18 30,14Z" fill="#8FAA6B"/>'
            + seed(53, 52, 24, .86, '#B5793F', '#7A4A20') + seed(31, 62, -58, .6, '#C98F55', '#7A4A20'))


ICONS = {
    'marnier': _ic(art._bottle('decanter', '#C9822F', '#8A2F2A')),
    'kernel': _ic(_kernel()), 'cherry': _ic(_cherry()), 'lemon': _ic(_lemon()),
    'cassis': _ic(art.grapes(38, 46, .78, '#4A2A52')),
    'cream': _ic(art.cup_at(40, 70, 104, 'rocks', '#B98F66')),
}


CSS = r'''
.gn-two{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:16px}
@media (max-width:760px){.gn-two{grid-template-columns:minmax(0,1fr)}}
'''


def body_html(sul_href, vodka_href, brandy_href, wine_href):
    o = []
    # 01 진은 리큐르인가
    o.append(sec('01', 'what', '진은 리큐르인가', ''))
    o.append(one('진 = 노간주 열매로 향을 낸 <em>증류주</em>. 드라이 진과 런던 진은 단맛이 거의 없음(1 L에 0.1 g 이하).<br>'
                 '리큐르 = 향을 입히고 <em>달게 만든</em> 증류주. EU에서는 15% 이상, 1 L에 당분 100 g 이상.'))
    o.append(chart('단맛의 문턱', sugar_svg(), '1 L에 든 당, g',
                   'EU 규정 (EU) 2019/787 부속서 I(채택본). 올드 톰 약 35 g은 옥스퍼드 증류주·칵테일 사전, 예거마이스터는 스웨덴 국영 판매처의 표시.'))
    o.append(cards([
        dict(no='SPIRIT', name='진', color=GIN, soft=GIN_S, line='노간주 열매 향이 앞서는 증류주',
             desc='다른 식물을 아무리 넣어도 노간주의 향이 가장 앞서야 진. 도수는 EU에서 37.5% 이상, 미국에서 40% 이상.<br><br>단맛은 넣어도 되지만, 「드라이」라 적으려면 1 L에 0.1 g 이하로 거의 없어야 함.'),
        dict(no='LIQUEUR', name='리큐르', color=LIQ, soft=LIQ_S, line='향을 입히고 달게 만든 증류주',
             desc='증류주에 과일이나 약초의 향을 입히고 설탕을 넉넉히 더한 술.<br><br>얼마나 달아야 리큐르인지는 나라마다 다름. EU는 1 L에 100 g인데, 미국은 무게의 2.5%, 한국은 증발하지 않고 남는 성분이 2도 이상이면 되니 문턱이 훨씬 낮음.'),
        dict(no='35 %', name='예거마이스터', color=JAG, soft=JAG_S, line='1 L에 당분 122 g이니 리큐르',
             desc='알코올에 56가지 식물을 우리고 설탕을 더한 술. 도수 35%, 1 L에 당 122 g으로 EU의 두 문턱을 모두 넘음.<br><br>독일에서는 이런 술을 「크로이터리쾨르」, 약초 리큐르라 부름.'),
        dict(no='WINE', name='베르무트', color='#7B1E3A', soft='#F6E8EC', line='진도 리큐르도 아닌 와인',
             desc='네그로니와 마티니에서 늘 진 곁에 있지만 바탕이 다름. 증류주가 아니라 와인에 쑥 같은 약초로 향을 내고 알코올을 조금 더한 가향 와인.<br><br>와인이 4분의 3을 넘고, 도수도 14.5~22%로 낮음.'),
    ], cols=2))
    o.append(box('슬로 진은 진이 아니라 리큐르', '진에 자두를 닮은 슬로 열매를 담가 달게 만든 술. EU도 미국도 리큐르로 분류.'))
    o.append('</section>')

    # 02 만드는 법
    o.append(sec('02', 'make', '만드는 법: 깨끗한 주정에 식물의 향',
                 '진은 술을 처음부터 빚지 않음. <b>이미 만든 깨끗한 주정</b>에 노간주와 여러 식물의 <b>향을 입혀</b> 다시 증류. 한 상표가 쓰는 식물은 7~20가지이고, 무엇을 얼마나 넣느냐가 그 진의 비밀.'))
    o.append(chart('진이 되기까지', still_svg(), '술에 향을 입히는 길', ''))
    o.append(cards([
        dict(no='01', name='노간주 열매', color=JUN, soft='#ECEEF6', line='진의 이름이 된 열매',
             spec=[('좋다는 산지', '토스카나, 마케도니아')], desc='진의 이름이자 법이 요구하는 단 하나의 식물.'),
        dict(no='02', name='고수 씨', color='#7E8B3A', soft='#F1F3E3', line='노간주 다음으로 중요한 식물', spec=[], desc=''),
        dict(no='03', name='안젤리카 뿌리', color='#6B7A5A', soft='#EFF2EA', line='주로 독일 작센산', spec=[], desc=''),
        dict(no='04', name='붓꽃(오리스) 뿌리', color='#6B5B95', soft='#EEEBF5', line='주로 피렌체산', spec=[], desc=''),
        dict(no='05', name='레몬 · 오렌지 껍질', color=ORA, soft=ORA_S, line='주로 스페인산', spec=[], desc=''),
        dict(no='+', name='그 밖에', color=INK2, soft='#F2F2F0', line='감초, 계피, 카다멈, 아몬드 …', spec=[], desc='향신료와 견과까지.'),
    ], cols=3))
    o.append(rules([
        ('증기로 뽑는 봄베이 사파이어', '식물 10가지를 구리 바구니에 담아 증기만 지나가게 함. 식물이 끓지 않으니 익은 냄새 없이 산뜻함. 이 19세기 방식의 증류기가 카터 헤드.'),
    ]))
    o.append('</section>')

    # 03 법이 말하는 진
    o.append(sec('03', 'law', '법이 말하는 진', ''))
    o.append(chart('EU의 노간주 술 네 칸', table(
        ['', '노간주 향 증류주', '진', '증류 진', '런던 진'],
        [['대표', '예네버르', '향료만으로 만든 진', '식물과 함께 다시 증류한 진', '런던 드라이 진'],
         ['노간주', '향이 약해도 됨', '맛이 주를 이룸', '맛이 주를 이룸', '맛이 주를 이룸'],
         ['만드는 법', '곡물의 술에 향을 입힘', '향료를 섞기만 해도 됨', '깨끗한 주정을 노간주, 식물과 함께 다시 증류', '모든 식물을 한꺼번에 넣고 증류'],
         ['나중에 더하기', '', '', '주정과 향료', '물과 주정만. 색도 향료도 금지'],
         ['최소 도수', ('30%', 'n'), ('37.5%', 'n'), ('37.5%', 'n'), ('37.5%', 'n')],
         ['단맛', '갈래의 상한은 없고, 「예네버르」라는 이름에는 1 L에 20 g까지', '「드라이」는 1 L에 0.1 g까지', '「드라이」는 1 L에 0.1 g까지', '1 L에 0.1 g까지']], minw=780),
        '뒤로 갈수록 엄격',
        '규정 (EU) 2019/787 부속서 I(채택본) 19~22번.'))
    o.append(rules([
        ('한국: 일반증류주의 진', '주세법 별표: 노간주나무 열매와 식물을 넣어 증류한 것.'),
        ('미국: 이름의 조건', '알코올에 노간주를 섞기만 해도 진. 다만 「런던」, 「드라이」, 「올드 톰」은 증류로 향을 낸 진에만 붙일 수 있음.'),
    ]))
    o.append(blend([
        ('EU 진', '', '알코올, 향료, 색, 단맛을 모두 더할 수 있음. 「드라이」라 적을 때만 단맛 금지'),
        ('증류 진', '', '증류한 뒤에도 알코올과 향료를 더해도 됨. 알코올에 향료만 탄 것은 증류 진이 아님'),
        ('런던 진', '', '증류한 뒤에는 물과 알코올, 1 L에 0.1 g까지의 단맛만. <b>색 금지</b>'),
        ('EU 리큐르', '', '단맛은 1 L에 100 g 이상 꼭 넣어야 함. 색도 더할 수 있음'),
    ], 'EU 규정 2019/787 7조 3항, 부속서 I 20·21·22·33번(채택본).'))
    o.append('</section>')

    # 04 역사
    o.append(sec('04', 'history', '예네버르에서 진 광풍까지',
                 '노간주는 본디 플랑드르의 약. 15세기 말 즐기는 술 <b>예네버르</b>가 되어 바다를 건넘. 1689년 영국이 프랑스 술을 막고 곡물 증류를 풀자, 값싼 진이 넘쳐 <b>런던에 진 광풍</b>. 60년 뒤에야 가라앉음.'))
    o.append('<div class="gn-two">' + timeline([
        ('1266~1270', '약이 된 노간주', '플랑드르의 책에 실린 노간주의 약효.'),
        ('1495', '즐기는 술로', '노간주를 넣은 증류주 만드는 법이 필사본에 남음. 2년 뒤 암스테르담은 증류주에 세금.'),
        ('1552', '진이라는 말의 뿌리', '노간주를 뜻하는 「genièvre」가 증류 책에 처음 나옴.'),
        ('1575', '볼스', '암스테르담의 증류 집안이 문서에 처음 나옴. 지금도 남은 예네버르 상표.'),
        ('1585~1648', '「더치 커리지」', '네덜란드의 전쟁에 간 영국 병사들이 용기를 내려고 마신 술.'),
        ('19세기 말', '스히담', '예네버르의 도시. 증류소가 400곳 가까이.'),
    ], GEN) + timeline([
        ('1689~1690', '프랑스 술을 막음', '네덜란드에서 온 왕 윌리엄 3세. 대신 곡물 증류를 풀어 줌.'),
        ('1723', '진의 도시 런던', '한 사람이 주에 약 1파인트(0.57 L). 빈민가는 다섯 집에 한 집이 진 가게.'),
        ('1729~1751', '진 법 여덟 번', '비싼 면허와 세금으로 막으려 하자 「진이 없으면 왕도 없다」는 폭동.'),
        ('1738', '고양이가 파는 진', '길가 창의 고양이 간판에 동전을 넣고 「나비야」 하면, 안에서 「야옹」 하고 앞발 밑의 관으로 진을 흘려보냄. 파는 사람이 보이지 않아 잡지 못함.'),
        ('1743', '정점', '한 해 약 800만 갤런. 한 사람이 주에 약 2파인트.'),
        ('1751', '「진 거리」', '호가스의 판화와 새 법. 뒷골목 판매가 막혀 이듬해까지 3분의 1 넘게 줄어듦.'),
        ('1757', '흉작과 증류 금지', '곡물이 모자라 증류를 막음. 비싸진 진 대신 다시 맥주로.'),
    ], GIN) + '</div>')
    o.append(chart('진 광풍의 크기', hbar([
        ('1690', 0.5, tint(GIN, .45)), ('1713', 2, tint(GIN, .65)), ('1729', 4.3, tint(GIN, .85)), ('1743', 8, GIN, '정점')],
        unit='', maxv=9, fmt=lambda v: f'{v:g}'),
        '단위 100만 갤런(1갤런은 4 L 남짓)', '1690~1729년은 생산량(옥스퍼드 사전), 1743년은 소비량(디퍼즈 가이드).'))
    o.append(box('실비우스가 진을 만들었다?', '네덜란드 레이던대의 의학 교수 실비우스(1614년생)가 약으로 만들었다는 이야기. 그러나 노간주 술의 기록은 1495년, 볼스는 1575년으로 모두 그가 태어나기 전. 레이던대도 「미심쩍다」고 함.<br><br>'
                 '1595년에 노간주 술을 판 다른 실비우스와 뒤늦게 헷갈린 것이라는 설명이 있음.'))
    o.append('</section>')

    # 05 런던 드라이와 진의 부활
    o.append(sec('05', 'revival', '런던 드라이, 토닉, 그리고 부활',
                 '그때까지의 진은 거칠어 설탕으로 맛을 가린 술. 연속식 증류기로 깨끗한 주정이 나오자 설탕이 필요 없어져 <b>드라이 진</b>이 태어나고, 토닉과 칵테일을 만나 세계로 퍼짐. '
                 '미국에서 보드카에 밀렸다가 21세기에 작은 증류소들이 되살림.'))
    o.append(timeline([
        ('1831', '연속식 증류기', '코페이의 특허. 설탕 없이도 맛있는 드라이 진의 시작.'),
        ('1858 · 1870', '토닉워터', '말라리아 약 키니네를 넣은 쓴 물. 인도의 영국인들이 진에 타 마심.'),
        ('1876 · 1898', '이름난 상표들', '비피터가 이름을 얻고, 탱커레이와 고든스가 한 회사로.'),
        ('1920~1933', '금주법과 욕조 진', '공업용 알코올에 노간주 기름을 섞은 밀주. 몰래 들여온 영국 진은 웃돈에 팔림.'),
        ('1969', '보드카에 밀림', '미국 판매에서 보드카가 진을 앞지름.'),
        ('1987~2000', '새 얼굴의 진', '봄베이 사파이어, 헨드릭스처럼 노간주를 누그러뜨린 산뜻한 진.'),
        ('2009', '시프스미스', '런던에서 다시 시작한 작은 구리 솥. 뒤이어 작은 증류소들이 문을 엶.'),
    ], GIN))
    o.append('<div class="gn-two">' + chart('영국의 증류소 수', hbar([
        ('영국 전체 2010', 116, tint(GIN, .55)), ('영국 전체 2018', 361, GIN), ('잉글랜드 2010', 23, tint(JUN, .55)), ('잉글랜드 2018', 166, JUN),
        ('스코틀랜드 2017', 149, tint(GEN, .6)), ('스코틀랜드 2018', 160, GEN)], unit='곳'),
        '진 덕분에 잉글랜드가 위스키의 고장 스코틀랜드를 처음 앞지름', '영국 국세청(HMRC) 자료, 영국 와인·증류주 협회(WSTA) 보도 자료(2019. 1. 28.).')
             + chart('세계에서 가장 많이 팔리는 진', hbar([
                 ('히네브라 산 미겔', 40.8, GIN, '필리핀'), ('고든스', 7.2, tint(GIN, .75)), ('탱커레이', 4.5, tint(GIN, .75)),
                 ('봄베이', 4.3, tint(GIN, .75)), ('비피터', 3.3, tint(GIN, .75)), ('GSM 블루', 3.1, tint(GIN, .6), '필리핀'),
                 ('길비스', 1.4, tint(GIN, .6))], unit='', fmt=lambda v: f'{v:g}'),
                 '단위 100만 상자(한 상자는 9 L)',
                 '드링크스 인터내셔널 「밀리어네어스 클럽 2026」(2026. 6. 23.). 히네브라 산 미겔은 2012년부터 세계 1위.') + '</div>')
    o.append('</section>')

    # 06 진의 여러 얼굴
    o.append(sec('06', 'styles', '진의 여러 얼굴', ''))
    o.append(chart('예네버르의 세 얼굴', table(
        ['종류', '몰트바인 몫', '최소 도수', '단맛 상한'],
        [['용어 (jonge, 새 방식)', '1.5~15%', ('35%', 'n'), ('10 g/L', 'n')],
         ['아우더 (oude, 옛 방식)', '15% 이상', ('35%', 'n'), ('20 g/L', 'n')],
         ['코렌바인 (korenwijn)', '51% 이상', ('38%', 'n'), ('20 g/L', 'n')]], minw=520),
        '용어는 보드카에, 아우더는 위스키에 가까운 맛',
        '몰트바인은 호밀, 옥수수, 맥아로 빚어 세 번 이상 증류한 46~48%의 술. 용어는 1945년 뒤 몰트바인을 줄이면서 생긴 방식. 옥스퍼드 증류주·칵테일 사전(필립 더프).'))
    o.append(cards([
        dict(no='1810', name='올드 톰', color=GEN, soft=GEN_S, line='설탕을 넣던 시절의 진',
             desc='가게마다 물과 설탕을 타서 팔던 시절, 가장 세고 덜 타서 이름난 진. 도수 40% 넘게, 당은 1 L에 약 35 g.<br><br>1880년대 마티니의 바탕이었지만 달지 않은 술이 유행하며 사라짐. 2007년 영국의 헤이먼스가 되살림.'),
        dict(no='LONDON', name='런던 드라이 진', color=GIN, soft=GIN_S, line='설탕을 뺀 진, 지금의 표준',
             desc='깨끗한 주정 덕에 설탕 없이도 마실 만해진 진. 모든 식물을 한꺼번에 넣고 증류한 뒤 물 말고는 거의 아무것도 더하지 않은 맑은 맛.<br><br>런던에서 시작한 방식의 이름이라, 어디서 만들어도 런던 드라이.'),
        dict(no='44 %', name='플리머스 진', color='#3E7FA8', soft='#E6F0F6', line='해군 도시의 부드러운 진',
             desc='영국의 큰 해군 기지 플리머스에서 장교들이 즐겨 마시던 진. 런던 드라이보다 조금 달고 흙내가 나는 맛.<br><br>한때 지리적 표시로 지키던 이름이지만, 만드는 곳이 하나뿐이라 회사가 2014년 스스로 내려놓음.'),
        dict(no='57 %', name='네이비 스트렝스', color='#34598A', soft='#E8EEF6', line='해군의 이름을 단 센 진',
             desc='57%의 센 진. 오래된 해군의 술처럼 들리지만, 진은 해군의 배급이 아니라 장교들이 식당 돈으로 마시던 술.<br><br>1998년 플리머스가 「네이비 스트렝스」라는 이름으로 내놓으면서 하나의 갈래가 됨.'),
        dict(no='SLOE', name='슬로 진', color=LIQ, soft=LIQ_S, line='열매를 담근 붉은 리큐르',
             desc='떫은 야생 자두 같은 슬로 열매를 진에 담가 우리고 달게 한 술. 25% 이상이면 되니 진보다 순함.<br><br>스페인에서 같은 열매를 아니스 술에 담그면 파차란.'),
        dict(no='NEW', name='뉴 웨스턴 진', color=JUN, soft='#ECEEF6', line='노간주를 한발 물린 새 진',
             desc='노간주를 줄이고 감귤이나 오이, 장미 같은 다른 향을 앞세운 진. 바텐더 라이언 매거리언이 널리 알린 이름.<br><br>노간주가 앞서야 진이라는 규칙의 끝자락이라, 이것도 진인지를 두고 말이 많음.'),
    ], cols=3))
    o.append('</section>')

    # 07 리큐르의 집안
    o.append(sec('07', 'liqueurs', '리큐르의 집안',
                 '진이 향만 입힌 술이라면 리큐르는 단맛까지 더한 술. 무엇의 향이냐에 따라 집안이 갈림. 약처럼 마시던 <b>약초</b>와 <b>쓴맛</b>, 칵테일에 단맛을 주는 <b>오렌지</b>, 그리고 <b>아니스</b>, <b>견과와 크림</b>, <b>과일</b>. 고장은 대부분 프랑스와 이탈리아.'))
    o.append(chart('진과 리큐르의 고장', mapbox(gin_places.gin_map(), side=gin_places.kinds() + gin_places.place_list()),
                   '도시마다 대표 술의 이름. 점의 색은 술의 갈래',
                   '술이 시작된 곳과 지금 만드는 곳이 다르면 이름난 고장에 점을 찍음. 지도는 Natural Earth. 갈리아노의 고장은 회사 설명대로 키에리.'))
    o.append(cards([
        dict(name='샤르트뢰즈', color=HERB, soft=HERB_S, line='약초 · 수도원', chips=[],
             desc='프랑스 알프스의 수도원이 식물 130가지로 빚는 술. 비법을 아는 사람은 늘 둘뿐이라고 함.<br><br>1840년 센 약술을 마시기 좋게 다듬은 것이 55%의 녹색, 더 달고 순하게 만든 것이 43%의 노란색. '
                  '1903년 나라와 교회의 다툼으로 수도사들이 쫓겨나 스페인에서 빚다가 돌아온 술. 찾는 사람이 늘자 수도원은 2023년 더 만들지 않겠다고 알림. 늘리면 산과 기도할 시간이 줄어든다는 까닭.'),
        dict(name='베네딕틴', color=HERB, soft=HERB_S, line='약초 · 수도원 이야기',
             desc='수도원의 술처럼 보이지만 상인의 술. 1864년 르 그랑이 「1510년 수도사의 비법을 되찾았다」며 내놓았는데, 그 수도사도 문서도 확인된 적은 없음.<br><br>식물 27가지, 40%. 칵테일에 일찍부터 쓰인 리큐르로, 싱가포르 슬링에도 들어감. 뜻밖에 많이 마시는 곳이 영국 번리의 광부 클럽. 1차 대전 때 페캉 가까운 병원에서 랭커셔의 병사들이 더운물에 타 마신 것이 시작이라고 전함.'),
        dict(name='캄파리', color=BIT, soft=BIT_S, line='쓴맛 · 식전주',
             desc='1860년 가스파레 캄파리가 만든 붉고 쓴 술. 밀라노 한복판 갈레리아에 연 카페에서 팔면서, 저녁 식사 앞에 쓴 술 한 잔으로 입맛을 돋우는 「아페리티보」 문화를 대표하게 됨.<br><br>'
                  '네그로니의 붉은빛이 이 술. 그 빛은 오래도록 연지벌레에서 뽑은 물감이었고 2006년 다른 색소로 바뀜. 같은 회사의 아페롤은 더 순한 11%의 식전주.'),
        dict(name='페르네트 브랑카', color=BIT, soft=BIT_S, line='쓴맛 · 식후주',
             desc='1845년 밀라노의 술. 약국에서 팔던 약에서 나온 검고 쓴 술로, 캄파리와 반대로 식사 뒤 소화를 돕는 한 잔. 이런 술을 이탈리아말로 아마로(쓴 것)라 부름.<br><br>이탈리아 이민자를 따라 아르헨티나로 건너가, 그곳에서는 콜라에 타 마시는 술로 사랑받음.'),
        dict(name='쿠앵트로', color=ORA, soft=ORA_S, line='오렌지 · 맑은 쪽',
             desc='오렌지 리큐르의 옛 이름은 퀴라소. 1875년 프랑스 앙제의 과자 집안 쿠앵트로는 달고 쓴 오렌지 껍질의 향을 세 번에 나누어 뽑고 단맛을 줄여, 투명하고 센 40%의 술로 만듦.<br><br>덜 달고 향이 또렷해 칵테일에 넣기 좋으니, 마르가리타 같은 술의 단짝이 됨.'),
        dict(name='그랑 마르니에', color=ORA, soft=ORA_S, line='오렌지 · 코냑 쪽', icon=ICONS['marnier'],
             desc='오렌지 리큐르에 흔히 쓰던 맑은 주정 대신 코냑을 쓴 술. 코냑 증류소를 하던 집안이 19세기 말 젊은 코냑에 쓴 오렌지 껍질의 향을 입힘.<br><br>흔한 퀴라소와 구별하려고 붙인 이름이 「위대한 마르니에」.'),
        dict(name='삼부카 · 파스티스', color=ANI, soft=ANI_S, line='아니스 · 달거나 달지 않거나',
             desc='둘 다 감초 비슷한 아니스 향의 술. 이탈리아의 삼부카는 1 L에 당이 350 g 이상이라 끈적하게 단 리큐르.<br><br>프랑스의 파스티스는 100 g 미만이라 리큐르가 아님. 물을 타면 알코올에 녹아 있던 아니스 향 성분이 물에 녹지 못해 뽀얗게 흐려지는 것이 특징.'),
        dict(name='디사론노', color=NUT, soft=NUT_S, line='견과 · 살구씨', icon=ICONS['kernel'],
             desc='아몬드 향이 나지만 아몬드는 들어가지 않음. 향은 살구씨 기름에서 온 것. 그래서 회사는 견과 알레르기 걱정이 없다고 표시. 28%, 1 L에 당 340 g.<br><br>'
                  '이런 술을 아마레토(조금 쓴 것)라 부르고, 디사론노의 옛 이름도 「사론노의 아마레토」. 1525년 화가 루이니에게 모델이던 여관 주인이 선물했다는 이야기는 회사의 전설.'),
        dict(name='크렘 드 카시스', color=LIQ, soft=LIQ_S, line='과일 · 까치밥나무', icon=ICONS['cassis'],
             desc='「크렘」은 크림이 아니라 그만큼 진하게 달다는 뜻. 검은 까치밥나무 열매를 우려 1 L에 당을 400 g 넘게 넣은 술로, 리큐르 가운데 가장 달아야 하는 갈래.<br><br>부르고뉴 사람들이 집에서 담그던 것을 1841년 디종의 라구트가 팔기 시작. 부르고뉴의 화이트와인에 섞으면 키르.'),
        dict(name='마라스키노', color=LIQ, soft=LIQ_S, line='과일 · 체리', icon=ICONS['cherry'],
             desc='체리의 술인데 붉지 않고 투명. 작고 쓴 마라스카 체리를 씨와 잎까지 우려 다시 증류하기 때문. 그래서 과일 맛보다 씨에서 온 향이 앞섬.<br><br>크로아티아 자다르의 술. 룩사르도 집안은 전쟁으로 증류소를 잃고 이탈리아 파도바 곁으로 옮겨 이어 감.'),
        dict(name='리몬첼로', color=LIQ, soft=LIQ_S, line='과일 · 레몬', icon=ICONS['lemon'],
             desc='레몬의 노란 껍질만 벗겨 맑은 주정에 우리고 설탕을 더한 술. 하얀 속껍질은 써서 버림.<br><br>1990년대까지는 이탈리아 남쪽 소렌토 둘레에서나 마시던 고장의 술.'),
        dict(name='베일리스 · 깔루아', color=NUT, soft=NUT_S, line='크림 · 커피', icon=ICONS['cream'],
             desc='위스키 회사와 우유 회사를 함께 가진 기업에서 「둘을 섞으면?」 하고 시작한 술이 베일리스(1974년, 아일랜드). 크림이 상하거나 갈라지지 않게 섞는 기술이 열쇠. 17%.<br><br>'
                  '깔루아는 1936년 멕시코에서 나온 커피 리큐르. 럼에 커피를 더한 16%의 술로, 에스프레소 마티니의 재료.'),
    ], cols=2))
    o.append('</section>')

    # 08 예거마이스터
    o.append(sec('08', 'jager', '예거마이스터',
                 '사냥꾼을 위한 독일의 소화제 같은 술이, 미국의 바에서 <b>얼음처럼 찬 한 잔</b>으로 바뀌며 세계의 술이 된 이야기.'))
    o.append(timeline([
        ('1878', '식초 공장', '빌헬름 마스트가 볼펜뷔텔에서 식초와 와인으로 시작.'),
        ('1917 · 1922', '사냥꾼 아들', '사냥을 즐기던 쿠르트가 이어받아 식초를 그만둠.'),
        ('1934 · 1935', '예거마이스터', '56가지 재료, 35%. 첫해 약 35,000병.'),
        ('1964', '한 우물', '다른 술을 접고 예거마이스터만 만들기로 함.'),
        ('1975', '미국으로', '수입상 시드니 프랭크와 계약. 그때까지 미국 판매는 한 해 500상자 남짓.'),
        ('2000', '나라 밖이 더 큰 술', '수출이 독일 안의 판매를 넘어섬.'),
        ('2015', '미국 회사를 사들임', '프랭크의 회사를 인수. 지금도 가족 회사.'),
    ], JAG))
    o.append(cards([
        dict(no='56가지', name='만드는 법', color=JAG, soft=JAG_S, line='우리고, 통에 재우고, 달게',
             desc='56가지 식물을 몇 주 동안 알코올에 우린 뒤, 큰 참나무통에서 1년쯤 재움. 여기에 물과 알코올, 캐러멜과 설탕을 더해 쌉쌀하고 단 술로 마무리.<br><br>'
                  '회사가 밝힌 재료는 생강, 팔각, 정향, 감초, 오렌지 껍질뿐이라 소문이 많음. 사슴 피가 들었다는 말은 사실이 아님.'),
        dict(no='NAME', name='「사냥의 주인」', color=JAG, soft=JAG_S, line='이름의 뜻과 그림자',
             desc='예거마이스터는 「사냥의 주인」이라는 뜻이자, 독일에서 사냥을 관리하던 직책의 이름.<br><br>'
                  '하필 술이 나오기 한 해 전인 1934년 나치의 괴링이 「제국 사냥 총감」 자리에 올라, 전쟁 때 병사들은 「괴링 슈납스」라 부름. 만든 이 쿠르트 마스트가 괴링의 친구였다는 소문에는 증거가 없음.'),
        dict(no='STAG', name='사슴과 십자가', color=JAG, soft=JAG_S, line='라벨 속 사냥꾼의 성인',
             desc='사냥에 빠져 살던 후베르투스가 뿔 사이에 십자가가 빛나는 사슴을 만나 마음을 고쳐먹고 성인이 되었다는 전설. 사냥꾼의 성인을 라벨에 그린 것.<br><br>둘레의 글은 사냥감을 아끼고 바르게 사냥하라는 19세기 시의 첫머리.'),
        dict(no='USA', name='미국과 예거 밤', color=JAG, soft=JAG_S, line='약 같은 술이 파티의 술로',
             desc='시드니 프랭크가 들여왔지만 미지근하게 마시는 쓴 술은 잘 팔리지 않음. 1985년 루이지애나의 신문이 「마시는 신경안정제」로 통하는 술이라고 쓰자, 프랭크는 이 소문을 선전에 이용.<br><br>'
                  '술을 얼음처럼 차게 뽑는 기계를 바에 놓고, 「예거렛」이라는 홍보 모델들이 잔을 권하고 다님. 에너지 음료 레드불에 떨어뜨려 마시는 예거 밤까지 유행하며 젊은이의 술이 됨.'),
    ], cols=2))
    o.append(chart('예거마이스터 판매', hbar([
        ('2020', 89.5, tint(JAG, .6)), ('2021', 111.6, tint(JAG, .8)), ('2022', 120.7, JAG)], unit='', maxv=130, fmt=lambda v: f'{v:g}'),
        '단위 100만 병(0.7 L). 열 병 가운데 여덟 병이 독일 밖에서 팔림',
        '회사 보도 자료(2021)와 역사 자료(2025. 6. 19.). 150개 나라에서 판매.'))
    o.append('</section>')

    # 09 숫자
    o.append(sec('09', 'numbers', '가장 많이 팔리는 리큐르는?',
                 '업계지의 「리큐르」 순위 1위는 <b>베일리스 750만 상자</b>. 그런데 같은 업계지가 「스페셜티 스피릿」이라는 다른 목록에 넣은 <b>예거마이스터는 920만</b>. 법으로는 둘 다 리큐르이니, 실제 1위는 예거마이스터인 셈.'))
    o.append('<div class="gn-two">' + chart('「리큐르」 순위(2025)', hbar([
        ('베일리스', 7.5, LIQ, '크림'), ('말리부', 3.9, tint(LIQ, .8), '코코넛'), ('깔루아', 2.0, tint(LIQ, .7), '커피'), ('루벨스카', 1.8, tint(LIQ, .6), '폴란드'),
        ('디사론노', 1.5, tint(LIQ, .6), '살구씨'), ('초야', 1.3, tint(LIQ, .6), '일본 매실'), ('아마룰라', 1.2, tint(LIQ, .6), '남아공 크림')], unit='', maxv=10.5, fmt=lambda v: f'{v:g}'),
        '단위 100만 상자(한 상자는 9 L)', '더 스피리츠 비즈니스 「브랜드 챔피언스 2026」.')
             + chart('「스페셜티 스피릿」 순위(2025)', hbar([
                 ('아페롤', 10.0, BIT, '11% 식전주'), ('예거마이스터', 9.2, JAG, '리큐르'), ('마티니 베르무트', 8.2, '#7B1E3A', '가향 와인'), ('캄파리', 4.9, tint(BIT, .8), '리큐르'),
                 ('리카르', 4.1, ANI, '파스티스'), ('라마초티', 1.3, tint(BIT, .6), '이탈리아 아마로'), ('릴레', 1.1, tint('#7B1E3A', .6), '가향 와인')], unit='', maxv=10.5, fmt=lambda v: f'{v:g}'),
                 '여러 갈래가 섞인 목록. 단위 100만 상자', '더 스피리츠 비즈니스(2026. 6. 23.).') + '</div>')
    o.append('</section>')

    # 10 칵테일
    o.append(sec('10', 'drink', '진과 리큐르가 만나는 칵테일',
                 '진의 향, 리큐르의 단맛과 쓴맛, 레몬이나 라임의 신맛. 이 셋을 어떻게 맞추느냐가 칵테일. 진과 캄파리와 베르무트를 똑같이 섞으면 <b>네그로니</b>, 네 가지를 똑같이 섞으면 <b>라스트 워드</b>.'))
    o.append(recipes([
        ('네그로니', 'Negroni', '진 30 mL, 캄파리 30 mL, 스위트 레드 베르무트 30 mL, 오렌지 반 조각', '1919년 피렌체의 카페에서 네그로니 백작이 캄파리와 베르무트의 아메리카노에 소다 대신 진을 넣어 달라고 한 것이 시작이라는 캄파리의 이야기.'),
        ('마티니', 'Martini', '진과 베르무트', '1880년대에는 단 진과 단 베르무트의 술. 1900년 무렵부터 드라이 진에 드라이 베르무트가 주류가 되고, 베르무트는 갈수록 줄어듦.'),
        ('라스트 워드', 'Last Word', '진, 그린 샤르트뢰즈, 마라스키노, 라임즙 각 22.5 mL', '1920년 무렵 디트로이트의 클럽에서 나온 술. 약초와 체리의 센 두 리큐르를 라임이 잡아 줌.'),
        ('톰 콜린스', 'Tom Collins', '진, 레몬, 설탕, 소다', '19세기 런던 호텔의 웨이터장 존 콜린이 내던 진 펀치에서 온 이름. 올드 톰 진으로 만들어 「톰」 콜린스.'),
        ('진 토닉', 'Gin & Tonic', '진과 토닉워터', '말라리아 약이던 쓴 토닉을 19세기 후반 인도의 영국인들이 진과 함께 마신 것이 시작.'),
        ('마르가리타', 'Margarita', '테킬라, 쿠앵트로 22 mL, 라임', '쿠앵트로의 단맛이 테킬라와 라임을 이어 줌. 원조라고 나선 사람이 여섯이지만 인정된 이는 없음.'),
        ('에스프레소 마티니', 'Espresso Martini', '보드카 50 mL, 깔루아 30 mL, 설탕 시럽 10 mL, 에스프레소', '커피 리큐르와 진짜 커피를 겹친 술.'),
        ('키르', 'Kir', '크렘 드 카시스 15 mL + 부르고뉴 알리고테 100 mL', '부르고뉴의 화이트와인에 단 카시스를 더한 식전주. 디종 시장이던 신부 펠릭스 키르의 이름.'),
    ]))
    o.append('</section>')

    # 11 이어서
    o.append(sec('11', 'next', '이어지는 이야기', f'{chap.YO}의 다른 주제와 이어지는 곳.'))
    o.append(nextcards([
        (sul_href, '01 · 술이란 무엇인가', '증류주에 향과 단맛', '거꾸로 선 나무의 증류주 줄기 끝. 증류한 술에 향을 입히면 진, 달게 하면 리큐르.', '#9A4A22'),
        (vodka_href, '09 · 보드카 전쟁', '진의 바탕, 깨끗한 주정', '맛을 지운 술이 보드카. 거기에 노간주를 입히면 진.', '#34598A'),
        (brandy_href, '10 · 브랜디와 코냑', '코냑 위의 오렌지', '그랑 마르니에는 젊은 코냑에 오렌지 껍질. EU에서 「체리 브랜디」는 리큐르의 이름.', '#B4601E'),
        (wine_href, '03 · 와인의 세계', '베르무트는 와인', '네그로니와 마티니의 베르무트는 리큐르가 아닌 가향 와인. 키르의 알리고테도 와인.', '#7B1E3A'),
    ]))
    o.append('</section>')
    return ''.join(o)


SOURCES = [
    ('규정 (EU) 2019/787 부속서 I, 채택본(영국 정부 법령 사이트)', 'https://www.legislation.gov.uk/eur/2019/787/annex/I/adopted'),
    ('같은 부속서, 20번 진', 'https://www.legislation.gov.uk/eur/2019/787/annex/I/division/20/adopted'),
    ('같은 부속서, 21번 증류 진', 'https://legislation.gov.uk/eur/2019/787/annex/I/division/21/adopted'),
    ('같은 부속서, 22번 런던 진', 'https://www.legislation.gov.uk/eur/2019/787/annex/I/division/22/adopted'),
    ('규정 (EU) 2019/787, EU 관보 원문(7조, 3조 11항)', 'https://eur-lex.europa.eu/eli/reg/2019/787/oj/eng'),
    ('규정 (EU) 251/2014 2장, 가향 와인', 'https://legislation.gov.uk/eur/2014/251/chapter/II/2014-02-26'),
    ('규정 (EU) 251/2014 부속서 II', 'https://www.legislation.gov.uk/eur/2014/251/annex/II/adopted'),
    ('미국 연방 규정 27 CFR 5.144 진(eCFR)', 'https://www.ecfr.gov/current/title-27/chapter-I/subchapter-A/part-5/subpart-I/section-5.144'),
    ('미국 연방 규정 27 CFR 5.150 코디얼과 리큐르(eCFR)', 'https://www.ecfr.gov/current/title-27/chapter-I/subchapter-A/part-5/subpart-I/section-5.150'),
    ('국가법령정보센터, 주세법 [별표] 주류의 종류별 세부 내용', 'https://www.law.go.kr/LSW/flDownload.do?flSeq=136122141'),
    ('식품안전나라, 식품공전 15. 주류', 'https://www.foodsafetykorea.go.kr/popup/safefoodlife/food/foodRvlv/foodRvlvDetail.do?rvlv_no=35'),
    ('네덜란드 RVO, 예네버르 지리적 표시 문서(2017 초안)', 'https://rvo.nl/sites/default/files/2022-06/Productdossier-jenever.pdf'),
    ('영국 정부(Defra), 진 수출(2015. 6. 13.)', 'https://www.gov.uk/government/news/just-the-tonic-uk-gin-exports-up-by-a-third-as-the-gt-goes-global'),
    ('시스템볼라겟(스웨덴 국영 판매처), 예거마이스터', 'https://www.systembolaget.se/74901'),
    ('Mast-Jägermeister, 역사 자료(2025. 6. 19.)', 'https://pressemappe.mast-jaegermeister.de/download/58/downloads/2551/history_facsheet_20250619_en.pdf?lang=all'),
    ('Mast-Jägermeister, 보도 자료 영어판(2021)', 'https://pressemappe.mast-jaegermeister.de/download/66/seiten-en/1039/jagermeister-presskit-english_7-21.pdf'),
    ('Mast-Jägermeister, 보도 자료 독일어판(2021)', 'https://pressemappe.mast-jaegermeister.de/download/65/seiten-de/1038/jagermeister-presskit-deutsch_7-21.pdf'),
    ('Mast-Jägermeister, How it all began', 'https://www.mast-jaegermeister.de/en/brand-markets/jaegermeister-story/how-it-all-began/'),
    ('Mast-Jägermeister, 회사 연표', 'https://mast-jaegermeister.de/?p=6407'),
    ('Jägermeister UK, History', 'https://uk.jagermeister.com/history'),
    ('Chartreuse, 역사', 'https://www.chartreuse.fr/?p=802'),
    ('Bénédictine, Heritage', 'https://www.benedictinedom.com/heritage/'),
    ('Campari, Our history', 'https://www.campari.com/our-history/'),
    ('Campari, Negroni', 'https://www.campari.com/en-gb/our-cocktails/negroni/'),
    ('Campari Academy, Brands', 'https://campariacademy.com/brands'),
    ('Rémy Cointreau, 쿠앵트로', 'https://www.remy-cointreau.com/en/brands/cointreau/'),
    ('Sipsmith, 10 milestones', 'https://sipsmith.com/10-years-sipsmith-10-milestones-shaped-ginful-journey/'),
    ('WSTA 보도 자료(2019. 1. 28.)', 'https://wsta.co.uk/press-release/england-boasts-more-distilleries-than-scotland-for-the-first-time/'),
    ('IBA, Negroni', 'https://iba-world.com/iba-cocktail/negroni/'),
    ('IBA, Last Word', 'https://iba-world.com/iba-cocktail/last-word/'),
    ('IBA, Espresso Martini', 'https://iba-world.com/iba-cocktail/espresso-martini/'),
    ('옥스퍼드 증류주·칵테일 사전, Jägermeister', 'https://spiritsanddistilling.com/dictionary/acref-9780199311132-e-1412'),
    ('같은 사전, Frank, Sidney', 'https://www.spiritsanddistilling.com/dictionary/acref-9780199311132-e-1348'),
    ('같은 사전, Liqueurs', 'https://www.spiritsanddistilling.com/dictionary/acref-9780199311132-e-1393'),
    ('같은 사전, Kräuterlikör', 'https://www.spiritsanddistilling.com/dictionary/acref-9780199311132-e-1119'),
    ('같은 사전, Herbal liqueur', 'https://www.spiritsanddistilling.com/dictionary/acref-9780199311132-e-1107'),
    ('같은 사전, Cordials', 'https://www.spiritsanddistilling.com/dictionary/id/acref-9780199311132-e-1224'),
    ('같은 사전, Curaçao', 'https://www.spiritsanddistilling.com/dictionary/acref-9780199311132-e-1075'),
    ('같은 사전, Gin', 'https://www.spiritsanddistilling.com/dictionary/id/acref-9780199311132-e-1093'),
    ('같은 사전, Genever', 'https://www.spiritsanddistilling.com/dictionary/acref-9780199311132-e-1113'),
    ('같은 사전, Old Tom gin', 'https://www.spiritsanddistilling.com/dictionary/acref-9780199311132-e-1099'),
    ('같은 사전, Plymouth gin', 'https://www.spiritsanddistilling.com/dictionary/acref-9780199311132-e-1100'),
    ('같은 사전, Carter-head still', 'https://www.spiritsanddistilling.com/dictionary/acref-9780199311132-e-678'),
    ('같은 사전, Sloe gin', 'https://www.spiritsanddistilling.com/dictionary/acref-9780199311132-e-1187'),
    ('같은 사전, Martini', 'https://www.spiritsanddistilling.com/dictionary/acref-9780199311132-e-361'),
    ('같은 사전, Collins', 'https://www.spiritsanddistilling.com/dictionary/acref-9780199311132-e-288'),
    ('같은 사전, Margarita', 'https://www.spiritsanddistilling.com/dictionary/acref-9780199311132-e-360'),
    ('같은 사전, Chartreuse', 'https://www.spiritsanddistilling.com/dictionary/acref-9780199311132-e-111'),
    ('같은 사전, Bénédictine', 'https://www.spiritsanddistilling.com/dictionary/acref-9780199311132-e-96'),
    ('같은 사전, Cointreau', 'https://www.spiritsanddistilling.com/dictionary/acref-9780199311132-e-114'),
    ('같은 사전, Grand Marnier', 'https://www.spiritsanddistilling.com/dictionary/acref-9780199311132-e-131'),
    ('같은 사전, Crème de cassis', 'https://www.spiritsanddistilling.com/dictionary/acref-9780199311132-e-1061'),
    ('같은 사전, Kir', 'https://www.spiritsanddistilling.com/dictionary/acref-9780199311132-e-351'),
    ('같은 사전, Maraschino', 'https://www.spiritsanddistilling.com/dictionary/acref-9780199311132-e-1128'),
    ('같은 사전, Limoncello', 'https://www.spiritsanddistilling.com/dictionary/acref-9780199311132-e-1125'),
    ('같은 사전, Fernet', 'https://www.spiritsanddistilling.com/dictionary/acref-9780199311132-e-1085'),
    ('같은 사전, Galliano', 'https://www.spiritsanddistilling.com/dictionary/acref-9780199311132-e-1350'),
    ('Disaronno, Dis is our tradition', 'https://www.disaronno.com/en/?p=222'),
    ('Disaronno, 제품 소개(견과 알레르기 표시)', 'https://www.disaronno.com/en/?p=10'),
    ('Difford’s Guide, Disaronno Originale', 'https://www.diffordsguide.com/beer-wine-spirits/1209/disaronno-originale-amaretto'),
    ('Difford’s Guide, Disaronno legend', 'https://www.diffordsguide.com/producer/1276/disaronno/legend'),
    ('The Nibble, 아마레토의 역사(2017. 4. 19.)', 'https://blog.thenibble.com/2017/04/19/food-101-the-history-of-amaretto/'),
    ('Galliano, Heritage', 'https://galliano.com/heritage/'),
    ('Lucas Bols, Galliano Brand Bible USA(2025. 8.)', 'https://trade.lucasbols.com/wp-content/uploads/2025/08/Galliano-Brand-Bible-USA.pdf'),
    ('Campari Group, 노비 리구레 공장 증설(2024. 4. 19.)', 'https://camparigroup.com/en/news/2024-04-19/campari-group-doubles-production-capacity-aperol-expanding-novi-ligure-plant-groups'),
    ('Fratelli Branca, The company', 'https://www.brancadistillerie.com/en/the-company'),
    ('Cointreau, Visit', 'https://www.cointreau.com/int/en/art-cointreau/visit'),
    ('Difford’s Guide, Grand Marnier history', 'https://www.diffordsguide.com/producer/1126/grand-marnier/history'),
    ('Difford’s Guide, Grand Marnier elaboration', 'https://www.diffordsguide.com/producer/1126/grand-marnier/elaboration'),
    ('Difford’s Guide, Distillerie Chartreuse Aiguenoire', 'https://www.diffordsguide.com/producers/14/distillerie-chartreuse-aiguenoire'),
    ('고미요, Bénédictine: le renouveau', 'https://fr.gaultmillau.com/en/news/benedictine-le-renouveau'),
    ('INAO, Cassis de Dijon', 'https://inao.gouv.fr/node/4548/printable/pdf'),
    ('Difford’s Guide, Lejay-Lagoute', 'https://www.diffordsguide.com/producers/783/lejay-lagoute-sas'),
    ('Difford’s Guide, Ricard Pastis de Marseille', 'https://www.diffordsguide.com/beer-wine-spirits/188/ricard-pastis'),
    ('Molinari, Sambuca history', 'https://molinari.it/en/sambuca-history'),
    ('감베로 로소, Sambuca Molinari', 'https://www.gamberorossointernational.com/?p=314486'),
    ('Luxardo, 역사', 'https://www.luxardo.it/?p=388'),
    ('Difford’s Guide, Girolamo Luxardo', 'https://www.diffordsguide.com/en-au/producer/1181/girolamo-luxardo'),
    ('In Your Pocket Zadar, Maraschino', 'https://inyourpocket.com/zadar/Maraschino-liqueur_116395v'),
    ('Diageo, Baileys', 'https://www.diageo.com/en/our-brands/liqueurs/baileys'),
    ('Difford’s Guide, Baileys', 'https://www.diffordsguide.com/beer-wine-spirits/526/baileys-original-irish-cream-liqueur-'),
    ('Kahlúa, About', 'https://www.kahlua.com/us/about/'),
    ('Kahlúa, Original coffee liqueur', 'https://www.kahlua.com/en-us/products/original-coffee-liqueur/'),
    ('Difford’s Guide, How is gin made(2014)', 'https://www.diffordsguide.com/encyclopedia/238/bws/how-is-gin-made'),
    ('Difford’s Guide, Gin production', 'https://www.diffordsguide.com/g/1108/gin/production'),
    ('Difford’s Guide, Gin styles', 'https://www.diffordsguide.com/g/1108/gin/gin-styles'),
    ('Difford’s Guide, New Western dry gins', 'https://www.diffordsguide.com/g/1108/gin/new-western-dry-gins'),
    ('Difford’s Guide, Gin botanicals', 'https://www.diffordsguide.com/g/1108/gin/gin-botanicals'),
    ('Difford’s Guide, History of gin 1100s–mid 1500s', 'https://www.diffordsguide.com/en-au/g/1108/gin/history-of-gin-1100s-mid-1500s'),
    ('Difford’s Guide, History of gin 1572–early 1600s', 'https://www.diffordsguide.com/g/1108/gin/history-of-gin-1572-early-1600s'),
    ('Difford’s Guide, History of gin 1638–1726', 'https://www.diffordsguide.com/g/1108/gin/history-of-gin-1638-1726'),
    ('Difford’s Guide, London’s gin craze 1728–1794', 'https://www.diffordsguide.com/en-au/encyclopedia/1058/bws/history-of-gin-1728-1794-londons-gin-craze'),
    ('Difford’s Guide, History of gin 1831–1953', 'https://www.diffordsguide.com/en-au/g/1108/gin/history-of-gin-1831-1953'),
    ('Difford’s Guide, History of gin cocktails', 'https://www.diffordsguide.com/g/1108/gin/history-of-gin-cocktails'),
    ('Difford’s Guide, Sipsmith history', 'https://www.diffordsguide.com/producers/185/sipsmith-distillery/history'),
    ('Difford’s Guide, Bombay Sapphire production', 'https://www.diffordsguide.com/en-au/producer/1166/bombay-sapphire-distillery/production'),
    ('레이던대, The dubious Leiden roots of genever and gin(2016. 6. 16.)', 'https://www.universiteitleiden.nl/en/news/2016/06/the-dubious-leiden-roots-of-genever-and-gin'),
    ('런던 박물관, Gin Craze', 'https://www.londonmuseum.org.uk/collections/london-stories/gin-craze-ruin-1700s-london/'),
    ('Drinks International, Millionaires’ Club 2026: gin(2026. 6. 23.)', 'https://drinksint.com/the-millionaires-clubs-2026-the-worlds-bestselling-gin-brands/'),
    ('The Spirits Business, 리큐르 Brand Champions 2026', 'https://www.thespiritsbusiness.com/?p=914831'),
    ('The Spirits Business, 스페셜티 스피릿 Brand Champions 2026(2026. 6. 23.)', 'https://www.thespiritsbusiness.com/2026/06/top-best-selling-speciality-spirits-brand-champions/'),
    ('The Spirits Business, 플리머스 진 지리적 표시(2014. 11.)', 'https://www.thespiritsbusiness.com/2014/11/plymouth-gin-to-ditch-its-geographical-indication/'),
    ('New York Sun, 시드니 프랭크 부고(2006. 1. 12.)', 'https://nysun.com/article/obituaries-sidney-frank-86-impresario-of-liquor'),
    ('FSB / CNN Money, 시드니 프랭크(2006)', 'https://money.cnn.com/magazines/fsb/fsb_archive/2006/03/01/8370325/index.htm'),
]

TOC = [('what', '진은 리큐르인가', PC), ('make', '만드는 법', JUN), ('law', '법의 정의', LAW), ('history', '진 광풍', GIN),
       ('revival', '진의 부활', GIN), ('styles', '진의 여러 얼굴', GEN), ('liqueurs', '리큐르의 집안', LIQ), ('jager', '예거마이스터', JAG), ('numbers', '숫자', LAW), ('drink', '칵테일', BIT),
       ('next', '이어서', INK2), ('sources', '출처', INK3)]

SEARCH = ('욧빠라테(SK YOPPALATTE LAB)의 열한 번째 주제 진과 리큐르. gin, liqueur, likör, 노간주 열매 juniper, EU 규정 2019/787 19·20·21·22·33·34·35번, 미국 27 CFR 5.144 5.150, '
          '한국 주세법 일반증류주 리큐르 불휘발분, 런던 드라이 진, 증류 진, 플리머스 진, 네이비 스트렝스, 예네버르 jenever genever 몰트바인, 올드 톰, 슬로 진, 파차란, 콜드 컴파운드, '
          '증기 바구니 카터 헤드, 원샷 멀티샷, 고수 안젤리카 오리스, 진 광풍 gin craze, 진 법, 호가스 진 거리, 실비우스, 볼스, 코페이, 토닉, 배스텁 진, 시프스미스, 봄베이 사파이어, '
          '히네브라 산 미겔, 고든스, 탱커레이, 비피터, 예거마이스터 Jägermeister 56가지 크로이터리쾨르 볼펜뷔텔 시드니 프랭크 예거 밤, 샤르트뢰즈, 베네딕틴, 캄파리, 아페롤, 페르네트 브랑카, '
          '쿠앵트로, 그랑 마르니에, 퀴라소, 트리플 섹, 삼부카, 파스티스, 크렘 드 카시스, 키르, 마라스키노, 리몬첼로, 디사론노 Disaronno 아마레토 사론노, 갈리아노, 베일리스, 깔루아, 베르무트, 네그로니, 마티니, 라스트 워드, 톰 콜린스.')


def build(home='../index.html', sul_href='../sul/index.html', vodka_href='../vodka/index.html', brandy_href='../brandy/index.html', wine_href='../wine/index.html'):
    facts = [('37.5', '%', 'EU 진의 최소 도수'), ('100', 'g/L', 'EU 리큐르의 최소 당분'),
             ('56', '가지', '예거마이스터의 재료'), ('40.8', '백만 상자', '세계 1위 진, 필리핀의 히네브라\u00a0산\u00a0미겔')]
    html = chap.page(key='gin', no='11', title='진과 리큐르: 향을 입힌 술, 달게 만든 술', h1='진과 <em>리큐르</em>',
                     sub='진은 노간주 열매로 향을 낸 <b>증류주</b>, 리큐르는 단맛을 넣은 <b>증류주</b>. 둘을 가르는 법의 단맛 문턱, 런던 드라이와 예네버르, 만드는 법, '
                         '진 광풍과 부활, 약초·쓴맛·오렌지 리큐르, 예거마이스터, 판매 순위와 칵테일까지 정리.',
                     facts=facts, toc=TOC, body=body_html(sul_href, vodka_href, brandy_href, wine_href), sources=SOURCES,
                     src_lead='모두 직접 열어 본 자료. EU·미국·한국 법령과 네덜란드·영국 정부 자료를 먼저, 회사 자료는 회사의 주장으로, 사전(옥스퍼드 증류주·칵테일 사전)과 업계지는 그렇다고 밝혀 적음. '
                              '자료끼리 다른 곳은 둘 다 적음.',
                     search=SEARCH, colors=(PC, PS, PL, MARK), css=CSS)
    return html.replace('</body>', gin_places.pops() + '\n</body>', 1)      # 고장 지도의 창


def door(href):
    return chap.door(href, no='11', tag='GIN · LIQUEUR', title='진과 리큐르',
                     desc='진은 리큐르가 아님. <b>노간주 향의 증류주</b>와 <b>달게 만든 증류주</b>를 가르는 단맛의 문턱, 런던 드라이와 예네버르, 진 광풍, 샤르트뢰즈·캄파리·예거마이스터까지 정리.',
                     facts=[('0.1', 'g/L', '런던 진 당분 상한'), ('100', 'g/L', '리큐르 당분 하한'), ('56', '가지', '예거마이스터 재료')],
                     keyline='노간주 가지와 맑은 병, 칵테일 잔.', keys=[('진', GIN), ('노간주', JUN), ('리큐르', LIQ)],
                     go='진과 리큐르로', art=gin_art(), colors=(PC, PS, PL))


ART_WORDS = ('노간주', '칵테일 잔')

NEXT = (PC, '증류주 줄기 · 향과 단맛을 입힌 술', '진과 리큐르', '노간주 향의 증류주 진과 단맛을 넣은 리큐르. 법의 단맛 문턱, 런던 드라이와 예네버르, 진 광풍, 예거마이스터와 캄파리.')


if __name__ == '__main__':
    import os, sys
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(chap.HERE, '..', 'gin', 'index.html')
    html = build()
    with open(out, 'w', encoding='utf-8') as f:
        f.write(html)
    print(out, f'{len(html.encode()) / 1024:.0f} KB')
