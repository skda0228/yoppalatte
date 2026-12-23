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
            + '<h4>이보다 많이: 도수 15% 이상의 리큐르</h4>' + b(lows, '#F8EFDD', '#E9C48F', '← 달게', '아주 달게 →', '리큐르의 단맛 하한')
            + '<p class="memo">올드 톰 진은 약 35 g으로 드라이 진도 리큐르도 아닌 빈틈, 예거마이스터는 122 g(스웨덴 국영 판매처 표시)</p>')


# ── 04 만드는 법 ───────────────────────────────────────
def still_svg():
    return parts.stages([('중성 주정', '발효', LAW, '약 96%', '이미 만든 주정'), ('물 타기', '물', '#5B8AA6', '약 50%', '식물을 넣기 전'),
                         ('향 입히기', '노간주', JUN, '우리거나 증기로', '다시 증류하며'), ('몸통 받기', '컷', '#7A6A3A', '가운데만', '머리와 꼬리는 버림'),
                         ('병입', '진 ', GIN, '물로 도수 맞춤', '원샷 또는 멀티샷')],
                        ['<b>향 입히기 두 가지.</b> 우리기: 식물을 담가 최대 48시간, 그다음 단식 증류기. 증기: 증류기 안 바구니에 식물, 증기만 지나감.',
                         '<b>원샷과 멀티샷.</b> 원샷: 정한 비율로 증류해 물만 더함. 멀티샷: 진한 원액을 증류해 중성 주정으로 늘림. 국제 브랜드 대부분.',
                         '<b>콜드 컴파운드 진.</b> 증류 없이 추출물이나 우림으로 향. 흔히 35~47%. EU로 치면 20번 「진」이고 증류 진은 아님(이 페이지의 해석).'])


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
    o.append(sec('01', 'what', '진은 리큐르인가',
                 '아님. EU·미국·한국 법 모두 <b>진은 증류주</b>, <b>리큐르는 단맛을 넣은 증류주</b>로 따로 둠. 가르는 기준은 <b>단맛</b>. 진은 노간주 열매의 향, 리큐르는 1 L에 100 g 넘는 당분.'))
    o.append(one('진 = 노간주 열매로 향을 낸 <em>증류주</em>. 드라이 진과 런던 진은 단맛이 거의 없음(1 L에 0.1 g 이하).<br>'
                 '리큐르 = 향을 입히고 <em>달게 만든</em> 증류주. EU에서는 15% 이상, 1 L에 당분 100 g 이상.'))
    o.append(chart('단맛의 문턱', sugar_svg(), '1 L에 든 당, g',
                   'EU 규정 (EU) 2019/787 부속서 I 채택본(영국 정부 법령 사이트, 이후 개정은 반영 안 됨). 올드 톰 약 35 g은 옥스퍼드 증류주·칵테일 사전(디퍼즈 가이드는 2~6%로 적음). '
                   '예거마이스터는 스웨덴 국영 판매처 시스템볼라겟의 100 mL당 12.2 g. 빈틈 표시는 이 페이지의 해석.'))
    o.append(cards([
        dict(no='SPIRIT', name='진', color=GIN, soft=GIN_S, line='노간주 열매 향의 증류주',
             spec=[('EU', '37.5% 이상, 단맛 하한 없음'), ('미국', '40% 이상, 주된 향이 노간주 열매'), ('한국', '일반증류주(불휘발분 2도 미만)')],
             desc='EU 20번 「진」: 농업 기원 에틸알코올에 노간주 열매(Juniperus communis)로 향을 냄. “드라이”라 적으려면 1 L에 0.1 g 이하.'),
        dict(no='LIQUEUR', name='리큐르', color=LIQ, soft=LIQ_S, line='단맛을 넣은 증류주',
             spec=[('EU', '15% 이상, 당분 100 g/L 이상'), ('미국', '당분이 무게로 2.5% 이상'), ('한국', '불휘발분 2도 이상')],
             desc='옥스퍼드 사전: “향을 입히고 많이 달게 한 증류주”. 미국은 “코디얼”이라고도 하지만 영국에서 코디얼은 술이 아닌 음료.'),
        dict(no='35 %', name='예거마이스터', color=JAG, soft=JAG_S, line='약초 리큐르(크로이터리쾨르)',
             spec=[('도수', '35%'), ('당분', '1 L에 122 g(판매처 표시)'), ('회사 표현', '“Kräuterlikör”')],
             desc='두 EU 문턱(15%, 100 g/L)을 모두 넘으므로 리큐르로 봄. 다만 라벨에 적힌 법적 이름은 확인하지 못함.'),
        dict(no='WINE', name='베르무트', color='#7B1E3A', soft='#F6E8EC', line='진도 리큐르도 아닌 와인',
             spec=[('EU 규정', '(EU) 251/2014 가향 와인'), ('와인', '부피의 75% 이상'), ('도수', '14.5% 이상 22% 미만')],
             desc='쑥(Artemisia) 무리로 향을 내고 알코올을 더한 가향 와인. 네그로니와 마티니에 들어가지만 리큐르는 아님.'),
    ], cols=2))
    o.append(box('슬로 진은 진이 아니라 리큐르', 'EU 35번 「슬로 진」은 “진에 슬로 열매를 담가 만든 리큐르”, 25% 이상. 미국 규정도 리큐르의 한 종류로 둠. '
                 '반대로 아페롤(11%)은 EU 리큐르의 15% 문턱 아래(이 페이지의 계산). 이름과 법의 분류가 늘 맞지는 않음.'))
    o.append('</section>')

    # 02 법이 말하는 진
    o.append(sec('02', 'law', '법이 말하는 진',
                 'EU는 노간주 향 술을 <b>네 칸</b>으로 나눔: 예네버르가 드는 19번, 향만 입힌 20번 「진」, 다시 증류한 21번 「증류 진」, 가장 엄격한 22번 「런던 진」. <b>“런던”은 땅이 아니라 방법</b>의 이름.'))
    o.append(chart('EU의 노간주 술 네 칸', table(
        ['', '19 노간주 향 증류주', '20 진', '21 증류 진', '22 런던 진'],
        [['대표', '예네버르(법적 이름 “Wacholder”, “genebra”도 가능)', '향료만으로 만든 진', '식물째 다시 증류한 진', '런던 드라이 진'],
         ['노간주', 'J. communis 또는 J. oxycedrus, 향이 약해도 됨', '노간주 맛이 주를 이룸', '노간주 맛이 주를 이룸', '노간주 맛이 주를 이룸'],
         ['만드는 법', '곡물 주정·증류액에 향', '향료(천연·조제)만 넣어도 됨', '96% 이상 알코올을 노간주와 식물째 다시 증류', '모든 식물을 함께 넣고 한 번 증류, 증류액 70% 이상'],
         ['나중에 더하기', '', '', '같은 알코올, 20번 향료', '물과 같은 기준의 알코올만, 색 금지'],
         ['최소 도수', ('30%', 'n'), ('37.5%', 'n'), ('37.5%', 'n'), ('37.5%', 'n')],
         ['단맛', '정하지 않음', '“드라이”는 0.1 g/L 이하', '“드라이”는 0.1 g/L 이하', '0.1 g/L 이하(의무)'],
         ['그 밖', '', '', '향료만 넣은 진은 증류 진 아님', '메탄올 100% 알코올 1 hL에 5 g 이하']], minw=780),
        '빈 칸은 그 범주에 따로 적지 않은 것',
        '규정 (EU) 2019/787 부속서 I 채택본(영국 정부 법령 사이트의 19~22번). 22번은 어디서 만드는지를 말하지 않음. EU의 44개 범주 이름에 “네이비 스트렝스”는 없음.'))
    o.append(rules([
        ('미국: 세 가지 길', '발효액에서 처음부터 증류, 다시 증류, 중성 주정과 노간주 열매를 섞기. 진과 중성 주정의 혼합도 진. 참나무 숙성도 됨(27 CFR 5.144).'),
        ('미국: 붙여도 되는 말', '처음 증류나 다시 증류로 만든 진만 “distilled”, “Dry”, “London”, “Old Tom”. 미국 조문은 이 말들에 당분 수치를 붙이지 않음.'),
        ('한국: 일반증류주의 진', '주세법 별표: 증류한 주류에 “노간주나무열매 및 식물을 첨가하여 증류한 것”. 일반증류주는 불휘발분 2도 미만. 식품공전도 진을 일반증류주의 예로 듦.'),
        ('한국: 리큐르', '주세법 별표: 증류주에 대통령령으로 정하는 재료를 첨가한 것, 불휘발분 2도 이상. 그 재료 목록과 별표의 개정일은 확인하지 못함.'),
    ]))
    o.append(blend([
        ('EU 진', 'EU 규정의 15번 이후 범주(보드카·진·리큐르 등)는 각 범주 규칙 안에서 알코올·향·색·단맛을 더할 수 있는 술',
         '향료로 노간주 향이 주가 되게. “드라이”가 아닌 진은 단맛과 색을 더할 수 있음'),
        ('증류 진', '', '증류한 뒤에도 같은 기준의 알코올과 향료를 더해도 됨. 알코올에 향료만 탄 진은 증류 진이 아님'),
        ('런던 진', '', '증류한 뒤에는 물, 같은 기준의 알코올, 1 L에 0.1 g 이하의 단맛만. <b>색 금지</b>'),
        ('EU 리큐르', '', '단맛 1 L에 100 g 이상(체리 증류주만 쓴 체리 리큐르 70 g, 용담·쑥 리큐르 80 g). 색을 더할 수 있음'),
    ], 'EU 규정 2019/787 7조 3항(관보 원문), 부속서 I 20·21·22·33번(채택본). 채택 뒤 개정은 확인하지 않음.'))
    o.append('</section>')

    # 03 진의 여러 얼굴
    o.append(sec('03', 'styles', '진의 여러 얼굴',
                 '맥아 향의 <b>예네버르</b>, 단맛 없는 <b>런던 드라이</b>, 단 <b>올드 톰</b>, 이름만 진인 <b>슬로 진</b>. 한때 지리적 표시였던 <b>플리머스</b>와 57%의 <b>네이비 스트렝스</b>.'))
    o.append(cards([
        dict(no='LONDON', name='런던 드라이 진', color=GIN, soft=GIN_S, line='방법의 이름',
             spec=[('“London dry”', '적어도 1833년부터 쓰임'), ('주류가 된 때', '1880년대'), ('바탕', '1831년 코페이 연속식 증류기의 깨끗한 주정')],
             desc='EU 22번: 모든 식물을 넣고 한 번 증류, 색과 향료를 더하지 않음, 단맛 0.1 g/L 이하. 어디서 만들어도 됨.'),
        dict(no='44 %', name='플리머스 진', color='#3E7FA8', soft='#E6F0F6', line='한때의 지리적 표시',
             spec=[('지리적 표시', '2008년(디퍼즈 가이드), 2014년 포기'), ('표준 도수', '44%'), ('주인', '2008년부터 페르노리카')],
             desc='페르노리카는 지리적 표시가 한 브랜드가 아닌 여러 브랜드를 위한 것이라며 내려놓음(더 스피리츠 비즈니스 2014). “1793년부터”는 1882년 광고에서 나온 근거 없는 주장(옥스퍼드 사전).'),
        dict(no='57 %', name='네이비 스트렝스', color='#34598A', soft='#E8EEF6', line='해군의 진?',
             spec=[('도수', '57%'), ('근거', '플리머스가 “가끔 만들었을 수도”'), ('EU 범주', '없음')],
             desc='옥스퍼드 사전은 해군이 공식으로 산 술은 럼뿐이라고 적음. 화약에 얽힌 이야기는 확인하지 못함.'),
        dict(no='1810', name='올드 톰', color=GEN, soft=GEN_S, line='단맛 있는 영국 진',
             spec=[('첫 인쇄', '1810년'), ('단맛', '약 35 g/L(옥스퍼드) 또는 2~6%(디퍼즈)'), ('도수', '40% 넘게')],
             desc='호지스의 토머스 체임벌린과 이어진 이름. 헤이먼스(2007), 랜섬(2008)이 되살림. 1738년 브래드스트리트 선장의 고양이 간판은 이름의 기원과 관계없음(디퍼즈 가이드).'),
        dict(no='SLOE', name='슬로 진', color=LIQ, soft=LIQ_S, line='진에 슬로 열매를 담근 리큐르',
             spec=[('EU 35번', '리큐르, 25% 이상, 천연 향료만'), ('언론에', '1830년대부터'), ('만드는 곳', '고든스, 플리머스, 시프스미스, 헤이먼스')],
             desc='스페인의 파차란은 다른 범주(32번): 25% 이상, 당분 80~250 g/L, 1 L에 슬로 125 g 이상.'),
        dict(no='COLD', name='콜드 컴파운드 · 뉴 웨스턴', color=JUN, soft='#ECEEF6', line='증류 없이, 또는 노간주를 덜',
             spec=[('콜드 컴파운드', '추출물·우림, 흔히 35~47%'), ('뉴 웨스턴', '라이언 매거리언의 말')],
             desc='낮은 쪽 35%는 EU 진의 최소 37.5%보다 낮음(이 페이지의 계산).'),
    ], cols=3))
    o.append(chart('예네버르의 세 얼굴', table(
        ['종류', '몰트바인 몫', '최소 도수', '단맛 상한'],
        [['용어 (jonge)', '1.5~15%', ('35%', 'n'), ('10 g/L', 'n')],
         ['아우더 (oude)', '15% 이상', ('35%', 'n'), ('20 g/L', 'n')],
         ['코렌바인 (korenwijn)', '51% 이상', ('38%', 'n'), ('20 g/L', 'n')]], minw=520),
        '“아우더(옛)”는 나이가 아니라 옛 방식의 뜻. 어떤 예네버르도 숙성 의무는 없음',
        '옥스퍼드 증류주·칵테일 사전(필립 더프). 몰트바인은 통곡물로만, 세 번 이상 증류해 46~48%. 지리적 표시(네덜란드 RVO 문서, 2017 초안): 벨기에, 네덜란드, 프랑스 노르·파드칼레, 독일 노르트라인베스트팔렌·니더작센, 30% 이상, 몰트바인이 순알코올의 1.5% 이상, 당분 20 g/L 이하.'))
    o.append('</section>')

    # 04 만드는 법
    o.append(sec('04', 'make', '만드는 법: 중성 주정에 식물의 향',
                 '진은 대개 <b>이미 만든 중성 주정</b>에 노간주와 식물의 향을 입혀 다시 증류. <b>담가서 끓이거나</b>, <b>증기만 지나가게</b> 하거나. 한 브랜드가 쓰는 식물은 7~20가지, 업계 전체로는 100가지 넘게.'))
    o.append(chart('진이 되기까지', still_svg(), '직접 그린 흐름도',
                   '디퍼즈 가이드 「How is gin made」(2014)와 「Gin production」, 「Gin styles」. 수치는 모두 이 자료의 설명을 옮김.'))
    o.append(cards([
        dict(no='01', name='노간주 열매', color=JUN, soft='#ECEEF6', line='Juniperus communis',
             spec=[('좋다는 산지', '토스카나, 마케도니아')], desc='진의 이름이자 법이 요구하는 단 하나의 식물.'),
        dict(no='02', name='고수 씨', color='#7E8B3A', soft='#F1F3E3', line='두 번째로 중요한 식물', spec=[], desc=''),
        dict(no='03', name='안젤리카 뿌리', color='#6B7A5A', soft='#EFF2EA', line='주로 작센', spec=[], desc=''),
        dict(no='04', name='붓꽃(오리스) 뿌리', color='#6B5B95', soft='#EEEBF5', line='주로 피렌체', spec=[], desc=''),
        dict(no='05', name='레몬 · 오렌지 껍질', color=ORA, soft=ORA_S, line='주로 스페인', spec=[], desc=''),
        dict(no='+', name='그 밖에', color=INK2, soft='#F2F2F0', line='감초, 카시아, 계피, 카다멈, 아몬드 …', spec=[], desc='큐베브, 그레인 오브 파라다이스, 육두구도.'),
    ], cols=3))
    o.append(rules([
        ('카터 헤드 증류기', '19세기의 증류기. 식물 바구니가 따로 있어 증기로 향을 입힘(옥스퍼드 사전).'),
        ('봄베이 사파이어', '1800년대 카터 헤드 두 대 “토머스와 메리”, 구리 바구니 21개, 프랑스산 96.3% 밀 주정, 증류액 약 86%, 식물 10가지. 래버스토크 증류소 2013년. 1761년 레시피는 회사의 주장.'),
        ('머리와 꼬리', '처음과 끝은 버리고 몸통(하트)만 씀.'),
        ('진공 증류', '낮은 온도에서 증류하는 곳도 있음.'),
    ]))
    o.append('</section>')

    # 05 역사
    o.append(sec('05', 'history', '예네버르에서 진 광풍까지',
                 '노간주 약술은 13세기 플랑드르에서, 즐기는 술 예네버르는 15세기 말. 1689년 영국이 프랑스 술을 막고 곡물 증류를 풀자 <b>런던에 진 광풍</b>(1690~1760). 1751년에야 가라앉음.'))
    o.append('<div class="gn-two">' + timeline([
        ('1266~1270', '노간주의 약효', '야코프 판 마를란트의 책. 해는 자료마다 1266(RVO), 1269(디퍼즈·옥스퍼드), 1270 무렵(레이던대).'),
        ('1495', '즐기는 노간주 증류주', '필사본 「Gebrande Wyn Te Maken」. 암스테르담이 1497년 증류주에 세금.'),
        ('1552', '“genièvre”가 처음 글로', '「Constelijck Distilleer Boek」.'),
        ('1575', '볼스', '“문서로 남은 첫 해”. 근거는 1763년의 집안 성경(디퍼즈 가이드).'),
        ('1585~1648', '“더치 커리지”', '네덜란드에 간 영국 병사들. 디퍼즈는 30년 전쟁과 엮음.'),
        ('19세기 말', '스히담', '증류소가 400곳 가까이.'),
    ], GEN) + timeline([
        ('1689~1690', '프랑스 술 금지, 곡물 증류 장려', '오라녜공 빌럼(윌리엄 3세)의 즉위. 1690년 곡물 증류 장려법, 1702년 증류업 조합 특허 취소.'),
        ('1723', '런던 사람 한 명이 주에 약 1파인트', '세인트 자일스는 다섯 집에 한 집이 진 가게(런던 박물관).'),
        ('1729~1751', '진 법 다섯 번', '1736년 면허 50파운드와 1갤런에 1파운드 세금, 폭동 “진이 없으면 왕도 없다”. 1734년 주디스 디푸어 사건.'),
        ('1743', '정점', '한 해 약 800만 갤런, 한 사람이 주에 약 2파인트(디퍼즈).'),
        ('1751', '「진 거리」와 티플링 법', '헨리 필딩의 캠페인 속에 나온 판화 「진 거리」. 면허 2파운드, 세 번째 불법 판매는 유형. 1752년까지 세금 낸 양이 3분의 1 넘게 줆.'),
        ('1757', '곡물 증류 금지', '부스 1740, 고든스 1769, 플리머스 1793(다툼 있는 해).'),
    ], GIN) + '</div>')
    o.append(chart('진 광풍 시대의 생산량과 정점', hbar([
        ('1690', 0.5, tint(GIN, .45)), ('1713', 2, tint(GIN, .65)), ('1729', 4.3, tint(GIN, .85)), ('1743', 8, GIN, '진 소비, 정점(다른 자료)')],
        unit='', maxv=9, fmt=lambda v: f'{v:g}'),
        '단위 100만 갤런', '1690·1713·1729년은 옥스퍼드 사전의 생산량, 1743년은 디퍼즈 가이드의 진 소비 “약 800만 갤런”. 기준이 서로 다름.'))
    o.append(box('실비우스가 진을 만들었다?', '레이던대 교수 프란시스퀴스 실비우스(1614년생, 1658~1672 교수)가 예네버르를 만들었다는 이야기를 레이던대는 “미심쩍다”고 함(2016). '
                 '디퍼즈 가이드는 1595년 노간주 몰트바인을 판 실비우스 더 바우버와 “뒤늦게 헷갈린” 것으로 봄. 1495년 필사본, 1552년 “genièvre”, 1575년 볼스가 모두 그가 태어나기 전.'))
    o.append('</section>')

    # 06 런던 드라이와 진의 부활
    o.append(sec('06', 'revival', '런던 드라이, 토닉, 그리고 부활',
                 '연속식 증류기가 <b>드라이 진</b>을, 인도의 키니네 토닉이 <b>진 토닉</b>을 낳음. 1969년 미국에서 보드카에 밀렸다가 1987년 봄베이 사파이어, 2009년 시프스미스로 이어진 <b>크래프트 붐</b>.'))
    o.append(timeline([
        ('1831', '코페이 연속식 증류기', '깨끗한 주정 → 드라이 진 → 런던 드라이 진.'),
        ('1858 · 1870', '토닉워터', '1858년 이래즈머스 본의 첫 토닉, 1870년 슈웹스의 “인디언 토닉 워터”. 진 토닉은 19세기 후반 인도에서.'),
        ('1876 · 1898', '비피터, 탱커레이 고든', '1820년 존 테일러 앤드 선, 1863년 인수, 1876년 비피터라는 이름. 1898년 탱커레이와 고든스가 합침.'),
        ('1920~1933', '금주법과 배스텁 진', '공업용 알코올에 노간주 기름과 글리세린. 1933. 12. 5. 금주법 폐지.'),
        ('1969', '보드카가 진을 앞섬', '미국 전국 판매에서.'),
        ('1987~2000', '프리미엄 진', '봄베이 사파이어 1987, 주니페로 1996, 헨드릭스와 탱커레이 넘버 텐 2000.'),
        ('2009', '시프스미스', '2008년 12월 면허, 구리 단식 증류기 “프루던스”(크리스티안 카를 제작), 2009. 5. 14. 레시피 확정. 회사는 “런던에서 거의 200년 만의 첫 소량 구리 단식 진 증류소”라 함.'),
    ], GIN))
    o.append('<div class="gn-two">' + chart('영국의 증류소 수', hbar([
        ('영국 전체 2010', 116, tint(GIN, .55)), ('영국 전체 2018', 361, GIN), ('잉글랜드 2010', 23, tint(JUN, .55)), ('잉글랜드 2018', 166, JUN),
        ('스코틀랜드 2017', 149, tint(GEN, .6)), ('스코틀랜드 2018', 160, GEN)], unit='곳'),
        '2018년 처음으로 잉글랜드가 스코틀랜드보다 많음', '영국 국세청(HMRC) 자료, 영국 와인·증류주 협회(WSTA) 보도 자료(2019. 1. 28.). 같은 자료: 영국 진 6,600만 병 넘게(+41%), 19억 파운드 넘게, 수출 5억 3,200만 파운드.')
             + chart('세계에서 가장 많이 팔리는 진', hbar([
                 ('히네브라 산 미겔', 40.8, GIN, '필리핀, 39.8에서'), ('고든스', 7.2, tint(GIN, .75), '−6.5%'), ('탱커레이', 4.5, tint(GIN, .75), '+3%'),
                 ('봄베이', 4.3, tint(GIN, .75), '−2.3%'), ('비피터', 3.3, tint(GIN, .75), '그대로'), ('GSM 블루', 3.1, tint(GIN, .6), '3.8에서'),
                 ('길비스', 1.4, tint(GIN, .6), '+40%')], unit='', fmt=lambda v: f'{v:g}'),
                 '단위 100만 상자(9 L). 자료의 해는 적혀 있지 않음(2025년으로 보임)',
                 '드링크스 인터내셔널 「밀리어네어스 클럽 2026」(2026. 6. 23.) 본문. 100만 상자 넘는 진을 다 합쳐 6,890만 상자(6,880만에서). 히네브라 산 미겔은 2012년부터 세계 1위(옥스퍼드 사전).') + '</div>')
    o.append(box('영국 진 수출', '2014년 3억 9,000만 파운드로 기록, 5년 사이 37% 늘고 139개 시장, 생산의 70%를 수출. 영국은 세계 최대의 진 수출국(영국 정부 보도 자료, 2015. 6. 13.).'))
    o.append('</section>')

    # 07 리큐르의 집안
    o.append(sec('07', 'liqueurs', '리큐르의 집안',
                 '약초를 담가 시럽을 더한 <b>약초·수도원 리큐르</b>, 쓴맛의 <b>아마로·아페리티보</b>, <b>오렌지</b>, <b>아니스</b>, 그리고 <b>견과·커피·크림·과일</b>. 고장은 대부분 프랑스와 이탈리아.'))
    o.append(chart('진과 리큐르의 고장', mapbox(gin_places.gin_map(), side=gin_places.kinds() + gin_places.place_list()),
                   '도시마다 대표 술의 이름. 점의 색은 술의 갈래',
                   '술이 시작된 곳과 지금 만드는 곳이 다르면 이름난 고장에 점을 찍고, 두 곳을 창에 나누어 적음. 멕시코의 깔루아는 지도 밖. 지도는 Natural Earth. 도시는 회사 누리집, 디퍼즈 가이드, 옥스퍼드 사전에서 확인. 갈리아노는 회사가 키에리, 옥스퍼드 사전이 리보르노라 해 회사와 지금의 증류소를 따름.'))
    o.append(cards([
        dict(name='샤르트뢰즈', color=HERB, soft=HERB_S, line='약초 · 수도원', chips=[],
             spec=[('식물', '130가지(회사)'), ('녹색', '1840년, 55°'), ('노란색', '1838년 예고, 1840년 이름, 43°')],
             desc='1605년 필사본은 “브랜드의 전설”(옥스퍼드). 엘릭시르는 1764년부터. 1903. 4. 13. 추방되어 타라고나로(옥스퍼드: 1989년까지), 1929년 상표 회복, 1935년 산사태로 부아롱으로, 2018. 8. 30. 에귀누아르 증류소. 비법을 아는 사람은 둘(회사).'),
        dict(name='베네딕틴', color=HERB, soft=HERB_S, line='약초 · 수도원 이야기',
             spec=[('식물', '27가지'), ('도수', '40%'), ('출시', '1864년')],
             desc='1510년 수도사 빈첼리가 “만들었다고 함”, 1863년 르 그랑이 “되찾음”(회사). 옥스퍼드: 빈첼리의 독립된 흔적은 없음. 궁전 1898년, B&B는 1930년대.'),
        dict(name='캄파리', color=BIT, soft=BIT_S, line='쓴맛 · 아페리티보',
             spec=[('시작', '1860년 가스파레 캄파리'), ('밀라노', '1867년 카페 캄파리, 1915년 카파리노'), ('공장', '1904년 세스토 산 조반니, 지금은 노비 리구레')],
             desc='같은 그룹: 아페롤(1919 파도바, 바르비에리 형제, 11%, 2003년부터), 키나르(아티초크와 허브 13가지, 16.5%, 1952), 브라울리오(1875), 캄파리 소다(10%, 1932).'),
        dict(name='페르네트 브랑카', color=BIT, soft=BIT_S, line='쓴맛 · 아마로',
             spec=[('시작', '1845년 밀라노'), ('마시는 곳', '아르헨티나에서 콜라와')],
             desc='“페르네트 박사” 이야기는 “거의 있을 법하지 않음”(옥스퍼드). 독일어 “크로이터리쾨르”는 예거마이스터 같은 약초 리큐르, 주로 식후주.'),
        dict(name='쿠앵트로', color=ORA, soft=ORA_S, line='오렌지 · 껍질',
             spec=[('시작', '1849 앙제, 1875 레시피'), ('도수', '40%, 사탕무 주정')],
             desc='달고 쓴 오렌지 껍질을 증류. 1960년대 라벨에서 “트리플 섹”을 뺌. 트리플 섹은 “1850년대 프랑스의 발명”. 오렌지 리큐르의 옛 이름 퀴라소는 라라하 오렌지에서, 파란 퀴라소는 1912년 볼스에서.'),
        dict(name='그랑 마르니에', color=ORA, soft=ORA_S, line='오렌지 · 코냑', icon=ICONS['marnier'],
             spec=[('재료', '젊은 코냑에 비터 오렌지 껍질'), ('시작', '1827 라포스톨의 증류소, 1876 마르니에 집안')],
             desc='리큐르가 나온 해는 1880년(캄파리 아카데미)과 1891년 고급 퀴라소(옥스퍼드)로 자료마다 다름. 코냑 지방 부르샤랑트에서 섞어 익힘.'),
        dict(name='삼부카 · 파스티스', color=ANI, soft=ANI_S, line='아니스',
             spec=[('삼부카', '리큐르, 당분 350 g/L 이상, 38% 이상, 무색'), ('파스티스', '리큐르 아님, 40% 이상, 당분 100 g/L 미만'), ('우조', 'EU 부속서에 이름 없음')],
             desc='미국 규정은 우조, 아니스, 아니세트, 삼부카를 모두 리큐르 종류로 둠. 압생트도 EU 범주가 아님. 갈리아노(1896, 바닐라와 아니스)는 하비 월뱅어로 이름남.'),
        dict(name='디사론노', color=NUT, soft=NUT_S, line='견과 · 살구씨', icon=ICONS['kernel'],
             spec=[('고장', '밀라노 북서쪽 사론노. 지금도 이곳에서'), ('향', '아몬드가 아니라 살구씨 기름. 회사는 견과 알레르기 걱정이 없다고 표시'), ('도수', '28%, 당분 340 g/L'),
                   ('이름', '옛 이름은 “사론노의 아마레토”. 2001년부터 「디사론노 오리지날레」'),
                   ('아마레토?', '그렇게 불러도 되는 술. 미국 규정의 아마레토는 “아몬드 향 리큐르”, EU에는 아마레토라는 갈래가 따로 없음'),
                   ('전설', '1525년 사론노의 성당에 벽화를 그리던 루이니에게 모델이던 여관 주인이 선물했다는 회사의 이야기. 판매는 1900년 무렵 레이나 집안부터')],
             desc='같은 견과 집안: 프란젤리코(피에몬테 헤이즐넛), 노치노(푸른 호두, 30%).'),
        dict(name='크렘 드 카시스', color=LIQ, soft=LIQ_S, line='과일 · 까치밥나무', icon=ICONS['cassis'],
             spec=[('재료', '검은 까치밥나무 열매, 당분 400 g/L 넘게'), ('시작', '1841년 디종의 라구트'), ('이름', '「카시스 드 디종」은 디종 시 안에서 만든 것만')],
             desc='부르고뉴의 알리고테 와인에 섞으면 키르.'),
        dict(name='마라스키노', color=LIQ, soft=LIQ_S, line='과일 · 체리', icon=ICONS['cherry'],
             spec=[('재료', '마라스카 체리. 당분 250 g/L 이상, 24% 이상, 무색'), ('고장', '자다르. 룩사르도 1821 → 파도바')],
             desc='일본의 매실 리큐르 초야 우메슈도 과일 집안. 세계 리큐르 순위 6위.'),
        dict(name='리몬첼로', color=LIQ, soft=LIQ_S, line='과일 · 레몬', icon=ICONS['lemon'],
             spec=[('고장', '소렌토 반도'), ('이야기', '1990년대까지 지역 술')], desc='레몬 껍질을 주정에 우려 설탕 시럽을 더한 술.'),
        dict(name='베일리스 · 깔루아', color=NUT, soft=NUT_S, line='크림 · 커피', icon=ICONS['cream'],
             spec=[('베일리스', '1974년 아일랜드, 위스키와 크림, 17%. 세계에서 가장 많이 팔리는 리큐르'), ('깔루아', '1936년 멕시코, 럼과 아라비카 커피, 20%(미국 판매 제품)'), ('말리부', '럼 바탕 코코넛')],
             desc='EU는 우유 리큐르에 “크림”이라는 말을 허용. 달걀 리큐르는 노른자 140 g/L에 14%로, 유일하게 15% 아래.'),
    ], cols=2))
    o.append('</section>')

    # 08 예거마이스터
    o.append(sec('08', 'jager', '예거마이스터',
                 '1878년 식초 공장에서 시작해 1935년 사냥꾼을 위한 약초 리큐르로. <b>56가지 재료</b>, 참나무통 약 1년, <b>35%</b>. 미국의 시드니 프랭크가 <b>영하 18도의 샷</b>으로 세계 술로 만듦.'))
    o.append(timeline([
        ('1878', '빌헬름 마스트', '7월 23일 본가를 사들임. 처음에는 식초 만들기와 와인 판매.'),
        ('1917 · 1922', '쿠르트 마스트', '1917년 이어받음, 1922년 식초를 그만둠. 1920년 첫 사냥터를 빌림.'),
        ('1934 · 1935', '레시피와 출시', '1934년 56가지 약초·꽃·뿌리·과일과 35%. 1935년 출시, 그해 약 35,000병.'),
        ('1964', '한 가지 제품만', ''),
        ('1975', '시드니 프랭크', '미국 수입상과 첫 유통 계약. 그 전 미국 판매는 한 해 500상자 남짓.'),
        ('2000', '수출이 독일을 넘음', ''),
        ('2015', '시드니 프랭크 임포팅 인수', '5대째 가족 회사, 직원 약 1,000명.'),
    ], JAG))
    o.append(cards([
        dict(no='NAME', name='“사냥의 주인”', color=JAG, soft=JAG_S, line='Jägermeister',
             spec=[('회사', '“Master Hunter”'), ('옥스퍼드', '“master of the hunt”')],
             desc='옥스퍼드 사전은 이름을 1935년 독일 사냥법과 엮고, 괴링이 “제국 사냥 총감”을 칭한 일, 병사들이 “괴링 슈납스”라 부른 일을 적음. 마스트가 괴링의 친구였다는 증거는 없음. 회사 페이지에는 이 이야기가 없음.'),
        dict(no='STAG', name='사슴과 십자가', color=JAG, soft=JAG_S, line='성 후베르투스',
             spec=[('라벨', '쿠르트 마스트와 귄터 클라우젠'), ('그림', '뿔 사이에 빛나는 십자가의 사슴')],
             desc='사냥꾼의 성인 후베르투스(7세기, 독일어 자료는 657년 무렵 출생). 라벨의 시 “Das ist des Jägers Ehrenschild …”는 오스카 폰 리젠탈(1830~1898)의 사냥 시 첫 연.'),
        dict(no='56', name='만드는 법', color=JAG, soft=JAG_S, line='우리고, 통에 재우고, 달게',
             spec=[('재료', '56가지, 회사가 밝힌 것은 생강, 팔각, 정향, 감초, 오렌지 껍질'), ('숙성', '몇 주 우린 뒤 참나무통 약 400개에서 약 1년'), ('마무리', '물, 알코올, 캐러멜, 액상 설탕. 품질 검사 383번')],
             desc='회사 권장은 “영하 18도의 차가운 샷”. 사슴 피가 들었다는 말은 “쉽게 반박되는” 소문(옥스퍼드). 프리미엄 “마니페스트”는 38%.'),
        dict(no='USA', name='미국과 예거 밤', color=JAG, soft=JAG_S, line='시드니 프랭크의 판촉',
             spec=[('1985', '배턴루지 지역 신문이 “liquid Valium”이라 씀'), ('판촉', '바에 얼음처럼 차게 내는 기계, “예거렛”'), ('예거 밤', '예거마이스터와 레드불')],
             desc='프랭크는 뒤에 그레이 구스를 2004년 바카디에 20억 달러 넘게 팔았고 2006년 1월 86세로 세상을 떠남. 예거 밤이 언제 어디서 시작됐는지는 확인하지 못함.'),
    ], cols=2))
    o.append(chart('예거마이스터 판매', hbar([
        ('2020', 89.5, tint(JAG, .6)), ('2021', 111.6, tint(JAG, .8)), ('2022', 120.7, JAG)], unit='', maxv=130, fmt=lambda v: f'{v:g}'),
        '단위 100만 병(0.7 L). 150개 나라, 80% 넘게 독일 밖에서 판매(2021)',
        '회사 보도 자료(2021 독일어·영어판)와 역사 자료(2025. 6. 19.). 가장 큰 시장은 독일, 미국, 중국, 러시아(2021). 회사는 “가장 많이 팔리는 약초 리큐르 브랜드”라 함. '
        '2022년 1억 2,070만 병은 약 940만 상자로, 업계지 수치(940만)와 맞음(이 페이지의 계산).'))
    o.append('</section>')

    # 09 숫자
    o.append(sec('09', 'numbers', '가장 많이 팔리는 리큐르는?',
                 '업계지의 “리큐르” 순위 1위는 <b>베일리스 750만 상자</b>. 그런데 같은 업계지가 “스페셜티 스피릿”으로 따로 묶은 <b>예거마이스터(920만)와 아페롤(1,000만)</b>이 더 많이 팔림. 누구의 목록인지에 따라 답이 다름.'))
    o.append('<div class="gn-two">' + chart('“리큐르” 순위 (2025)', hbar([
        ('베일리스', 7.5, LIQ, '−9.9%'), ('말리부', 3.9, tint(LIQ, .8), '−9.5%'), ('깔루아', 2.0, tint(LIQ, .7), '+2.3%'), ('루벨스카', 1.8, tint(LIQ, .6), '−8.3%'),
        ('디사론노', 1.5, tint(LIQ, .6), '+2.1%'), ('초야', 1.3, tint(LIQ, .6), '−13.5%'), ('아마룰라', 1.2, tint(LIQ, .6), '−0.8%')], unit='', maxv=10.5, fmt=lambda v: f'{v:g}'),
        '단위 100만 상자(9 L)', '더 스피리츠 비즈니스 「브랜드 챔피언스 2026」 리큐르(2026). 베일리스는 2021~2022년 880만 상자.')
             + chart('“스페셜티 스피릿” 순위 (2025)', hbar([
                 ('아페롤', 10.0, BIT, '+1.0%'), ('예거마이스터', 9.2, JAG, '+7.8%'), ('마티니 베르무트', 8.2, '#7B1E3A', '−10.8%'), ('캄파리', 4.9, tint(BIT, .8), '+2.1%'),
                 ('리카르', 4.1, ANI, '−3.1%'), ('라마초티', 1.3, tint(BIT, .6), '+9.2%'), ('릴레', 1.1, tint('#7B1E3A', .6), '−14.2%')], unit='', maxv=10.5, fmt=lambda v: f'{v:g}'),
                 '단위 100만 상자(9 L)', '더 스피리츠 비즈니스(2026. 6. 23.). 이 목록에는 리큐르(예거마이스터, 캄파리), 가향 와인(마티니, 릴레), 리큐르 문턱 아래(아페롤), 파스티스(리카르)가 섞여 있음.') + '</div>')
    o.append('</section>')

    # 10 칵테일
    o.append(sec('10', 'drink', '진과 리큐르가 만나는 칵테일',
                 '진과 캄파리와 베르무트를 똑같이 섞은 <b>네그로니</b>, 진과 베르무트의 <b>마티니</b>, 네 가지를 똑같이 섞은 <b>라스트 워드</b>. 기원 이야기는 자료마다 엇갈림.'))
    o.append(recipes([
        ('네그로니', 'Negroni', '진 30 mL, 캄파리 30 mL, 스위트 레드 베르무트 30 mL, 오렌지 반 조각(IBA)', '캄파리의 이야기: 1919년 피렌체 카페 카소니의 포스코 스카르셀리가 네그로니 백작을 위해 아메리카노의 소다 대신 진. 캄파리 레시피는 25 mL씩.'),
        ('마티니', 'Martini', '진과 베르무트', '마르티네스 마을 기원설은 받아들여지지 않음. 1883년 기사에 진과 베르무트의 술, 1884년 바이런의 「마르티네스」, 1896년 “드라이 마티니”, 1900년쯤 드라이가 주류(옥스퍼드).'),
        ('라스트 워드', 'Last Word', '진, 그린 샤르트뢰즈, 룩사르도 마라스키노, 라임즙 각 22.5 mL(IBA)', '디트로이트 애슬레틱 클럽, “1920년 무렵”(디퍼즈 가이드).'),
        ('톰 콜린스', 'Tom Collins', '진, 레몬, 설탕, 소다', '리머스의 존 콜린 1807년부터, 진 펀치 1834년, “톰 콜린스”는 1872년 델모니코스(옥스퍼드). 디퍼즈는 1874년의 장난과 엮음.'),
        ('진 토닉', 'Gin & Tonic', '진과 토닉워터', '19세기 후반 인도에서(디퍼즈 가이드).'),
        ('마르가리타', 'Margarita', '테킬라, 쿠앵트로 22 mL, 라임', '1937년 「피카도르」로 처음, 이름은 1953년 9월 인쇄. 자칭 원조 여섯, 인정된 이는 없음(옥스퍼드).'),
        ('에스프레소 마티니', 'Espresso Martini', '보드카 50 mL, 깔루아 30 mL, 설탕 시럽 10 mL, 에스프레소(IBA)', 'IBA “뉴 에라” 목록.'),
        ('키르', 'Kir', '크렘 드 카시스 15 mL + 부르고뉴 알리고테 100 mL', '디종 시장 펠릭스 키르(1945~1968)의 이름(옥스퍼드).'),
    ]))
    o.append(box('그 밖의 진 칵테일 해', '김렛 1867년(로즈의 라임 코디얼), 싱가포르 슬링 1911~1915년, 프렌치 75 1919년, 브램블 1980년대 중반(디퍼즈 가이드). 아페롤 스프리츠의 IBA 레시피는 확인하지 못함.'))
    o.append('</section>')

    # 11 이어서
    o.append(sec('11', 'next', '이어지는 이야기', f'{chap.YO}의 다른 주제와 이어지는 곳.'))
    o.append(nextcards([
        (sul_href, '01 · 술이란 무엇인가', '증류주에 향과 단맛', '거꾸로 선 나무의 증류주 줄기 끝. 증류한 술에 향을 입히면 진, 달게 하면 리큐르.', '#9A4A22'),
        (vodka_href, '09 · 보드카 전쟁', '진의 바탕, 중성 주정', '거의 향 없는 주정. 여기에 노간주를 입히면 진. 1969년 미국에서 진을 앞지른 술.', '#34598A'),
        (brandy_href, '10 · 브랜디와 코냑', '코냑 위의 오렌지', '그랑 마르니에는 젊은 코냑에 오렌지 껍질. EU에서 “체리 브랜디”는 리큐르의 이름.', '#B4601E'),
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

TOC = [('what', '진은 리큐르인가', PC), ('law', '법의 정의', LAW), ('styles', '진의 여러 얼굴', GEN), ('make', '만드는 법', JUN), ('history', '진 광풍', GIN),
       ('revival', '진의 부활', GIN), ('liqueurs', '리큐르의 집안', LIQ), ('jager', '예거마이스터', JAG), ('numbers', '숫자', LAW), ('drink', '칵테일', BIT),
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
