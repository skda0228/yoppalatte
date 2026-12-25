"""욧빠라테 주제 09 — 보드카 전쟁.
언론이 "보드카 전쟁"이라 부른 EU 정의 싸움(2005~2008)을 줄기로, 보드카 벨트와 와인 벨트, 법이 말하는 보드카(EU·미국·폴란드·한국),
만드는 법, 근거 없는 세 이야기(폴란드-소련 재판, 이시도르 수도사, 멘델레예프 40도), 국가의 술 러시아, 상표와 제재의 싸움, 숫자, 칵테일로 정리.
그림은 모두 여기서 직접 그린 SVG. 지도 좌표는 more_geo.json(Natural Earth, 퍼블릭 도메인). vodka/index.html 자리에 놓인다."""
import parts
from lib import blend
from lib import INK, INK2, INK3, RULE, SANS, MONO, SERIF, sec, chart, box, table, cards, numlist, mapbox, timeline, hbar, tint
import chap
from chap import tx, halo, ot, one, rules, key, nextcards, recipes, P, basemap, dot

PC, PS, PL, MARK = '#34598A', '#EBF0F8', '#C8D6EA', '#D4E0F1'     # 이 페이지의 색: 서늘한 청색
BELT, BELT_S = '#2C7387', '#E3F0F3'      # 보드카 벨트(제한하자는 쪽)
LIB, LIB_S = '#9A3B52', '#F6E7EB'        # 영국이 이끈 쪽(그대로 두자는 쪽)
RUS, RUS_S = '#5B4F8E', '#ECEAF5'        # 러시아·소련
GRAIN = '#A9812A'                        # 곡물·감자
LAW = '#5B6B7A'
POLC = '#B5453A'                         # 폴란드


# ── 02 지도 ────────────────────────────────────────────
GIS = [  # 번호, 이름, 나라, 경도, 위도, 덧말, (dx, dy, 정렬)
    (1, 'Polska Wódka', '폴란드', 19.4, 52.0, '보드카, 가향 보드카 둘 다', (16, 5, 'start')),
    (2, 'Svensk Vodka', '스웨덴', 15.0, 59.6, '스웨덴 보드카', (-16, 5, 'end')),
    (3, 'Suomalainen Vodka', '핀란드', 25.5, 62.4, '핀란드 보드카', (16, 5, 'start')),
    (4, 'Estonian vodka', '에스토니아', 25.6, 58.7, '에스토니아 보드카', (16, -6, 'start')),
    (5, 'Originali lietuviška degtinė', '리투아니아', 23.9, 55.3, '리투아니아 보드카, 가향도', (16, 10, 'start')),
    (6, 'Żubrówka', '폴란드 북포들라시에', 23.2, 53.1, '들소풀로 향을 낸 보드카', (16, 14, 'start')),
]


def belt_map():
    fills = {k: tint(BELT, .55) for k in ('POL', 'FIN', 'SWE', 'EST', 'LVA', 'LTU')}
    fills['DEU'] = tint(BELT, .22)
    fills.update({k: tint(LIB, .45) for k in ('GBR', 'IRL', 'NLD', 'FRA')})
    fills.update({k: tint(LIB, .16) for k in ('AUT', 'HUN', 'ITA', 'ESP')})
    fills.update({k: tint(RUS, .16) for k in ('RUS', 'UKR', 'BLR')})
    W, H, base = basemap('europe', fills=fills, base='#F3F1EA', stroke='#C9C3B4')
    o = [f'<svg class="ch-map" viewBox="0 0 {W} {H}" role="img" aria-label="2005~2008 EU 보드카 정의 싸움의 두 편. 보드카를 감자·곡물로만 만들자는 쪽은 폴란드, 핀란드, 스웨덴, 발트 세 나라(한 자료는 독일도), '
         f'그대로 두자는 쪽은 영국이 이끌고 아일랜드, 네덜란드, 프랑스 등(자료마다 다름). 러시아, 우크라이나, 벨라루스는 EU 밖. 번호는 EU 보드카 지리적 표시.">']
    o.append(base)
    for x, y, s, c, an in [(468, 200, '보드카 벨트', BELT, 'middle'), (172, 470, '영국이 이끈 쪽', LIB, 'middle'), (780, 470, 'EU 밖', RUS, 'middle')]:
        o.append(halo(x, y, s, 22, 900, c, an, SERIF))
    o.append(halo(338, 500, '독일(보도마다 다름)', 13, 700, BELT, 'middle'))
    o.append(halo(125, 770, '연한 색: 보도마다 다른 나라', 13, 700, LIB, 'middle'))
    for n, nm, _c, lon, lat, _d, (dx, dy, an) in GIS:
        x, y = P('europe', lon, lat)
        o.append(dot(x, y, n, BELT, 12))
    o.append('</svg>')
    return ''.join(o)


def gi_list():
    return numlist([(n, BELT, nm, f'{c} · {d}') for n, nm, c, _x, _y, d, _p in GIS])


# ── 03 2008년의 타협 ───────────────────────────────────
def routes_svg():
    return parts.fork(('보드카', '보드카', PC, '무엇이든 발효해 맛을 지우도록 증류'),
                      [('감자·곡물', '감자', GRAIN, '라벨에 「보드카」', ''), ('그 밖의 농산물', '사과', LIB, '곁에 「○○로 만듦」', '당밀, 포도, 사과')])



# ── 04 한국 법: 숯 한 겹 ─────────────────────────────────
def korea_svg():
    return (parts.fork(('주정', '발효', PC, '85도 이상으로 증류한 순한 알코올'),
                       [('소주', '물', '#3F7590', '물을 탐', '희석식 소주'), ('일반증류주', '숯', BELT, '자작나무 숯으로 거름', '보드카가 드는 갈래')])
            + '<p class="memo">희석식 소주도 보드카도 깨끗한 알코올에 물을 타는 술. 그래서 한국의 주세법은 자작나무 숯으로 걸렀는지로 둘을 가름. 법에 「보드카」라는 낱말은 없음.</p>')


# ── 05 만드는 법 ───────────────────────────────────────
def make_svg():
    return parts.stages([('원료', '감자', GRAIN, '곡물·감자·포도 …', ''), ('발효', '발효', '#8A7A4A', '효모로 알코올', ''), ('연속식 증류', '연속식', PC, '95~97%까지', ''),
                         ('여과', '숯', BELT, '숯·은·석영 …', ''), ('희석', '물', '#3F7590', '물로 40% 안팎', '')],
                        ['통에서 색과 향을 얻는 위스키와 반대로, 나무통에 재우지 않음. 미국은 나무통 숙성을, EU는 색을 넣는 일을 아예 금지.'])


# ── 첫 화면 그림 ───────────────────────────────────────
def vd_art(W=640, H=300):
    """서리 낀 병, 작은 잔 두 개, 호밀 이삭, 감자. 직접 그린 그림."""
    o = [f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="서리 낀 투명한 보드카 병, 작은 잔 두 개, 호밀 이삭과 감자 그림">']
    o.append(f'<line x1="10" y1="262" x2="{W - 10}" y2="262" stroke="#41587A" stroke-width="2"/>')
    # 호밀 이삭
    for k, x in enumerate((70, 96, 122)):
        o.append(f'<path d="M{x},262 q{-6 + k * 6},-90 {-2 + k * 4},-170" fill="none" stroke="#B4914A" stroke-width="2.4"/>')
        for j in range(7):
            yy = 104 + j * 13 - k * 4
            xx = x - 2 + k * 2 + (j * .4)
            o.append(f'<ellipse cx="{xx - 6:.1f}" cy="{yy}" rx="5" ry="8" transform="rotate(-25 {xx - 6:.1f} {yy})" fill="#DDBB6E" stroke="#A9812A" stroke-width="1"/>')
            o.append(f'<ellipse cx="{xx + 6:.1f}" cy="{yy + 5}" rx="5" ry="8" transform="rotate(25 {xx + 6:.1f} {yy + 5})" fill="#E6C77E" stroke="#A9812A" stroke-width="1"/>')
    # 감자
    for cx, cy, rx in ((180, 244, 30), (226, 250, 22)):
        o.append(f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{rx * .62:.0f}" fill="#D7B585" stroke="#8E6B3E" stroke-width="1.6"/>')
        o.append(f'<circle cx="{cx - rx / 3:.0f}" cy="{cy - 4}" r="1.8" fill="#8E6B3E"/><circle cx="{cx + rx / 3:.0f}" cy="{cy + 3}" r="1.8" fill="#8E6B3E"/>')
    # 병
    bx = 330
    o.append(f'<path d="M{bx - 16},38 h32 v50 q34,16 34,56 v108 q0,10 -10,10 h-80 q-10,0 -10,-10 v-108 q0,-40 34,-56 z" fill="#EEF4FA" stroke="{PC}" stroke-width="2.2"/>')
    o.append(f'<rect x="{bx - 18}" y="26" width="36" height="18" rx="4" fill="{PC}"/>')
    o.append(f'<path d="M{bx - 40},120 q-8,40 -4,120" stroke="#fff" stroke-width="8" stroke-linecap="round" opacity=".9"/>')
    for i in range(14):
        o.append(f'<circle cx="{bx - 38 + (i * 37) % 76}" cy="{132 + (i * 53) % 110}" r="{1.2 + (i % 3) * .6:.1f}" fill="#fff" opacity=".9"/>')
    o.append(f'<rect x="{bx - 34}" y="160" width="68" height="46" rx="4" fill="#fff" stroke="{PC}" stroke-width="1.2"/>')
    o.append(f'<line x1="{bx - 24}" y1="176" x2="{bx + 24}" y2="176" stroke="{PC}" stroke-width="3"/>')
    o.append(f'<line x1="{bx - 18}" y1="190" x2="{bx + 18}" y2="190" stroke="{tint(PC, .5)}" stroke-width="2"/>')
    # 잔 두 개
    for gx in (470, 540):
        o.append(f'<path d="M{gx - 22},196 h44 l-6,62 q-16,6 -32,0 z" fill="#F7FAFD" stroke="{PC}" stroke-width="1.8"/>')
        o.append(f'<path d="M{gx - 19},214 h38 l-4,40 q-15,5 -30,0 z" fill="#E1ECF6"/>')
    o.append('</svg>')
    return ''.join(o)


CSS = r'''
.vd-two{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:16px}
@media (max-width:760px){.vd-two{grid-template-columns:minmax(0,1fr)}}
.vd-q{margin:0 0 18px;padding:14px 18px;border-left:4px solid var(--c);background:var(--s);border-radius:0 12px 12px 0;font-family:var(--serif);font-size:16.5px;line-height:1.65;color:var(--ink)}
.vd-q small{display:block;margin-top:6px;font-family:var(--sans);font-size:12.5px;color:var(--ink-3)}
'''


def quote(text, who, c=BELT, s=BELT_S):
    return f'<blockquote class="vd-q" style="--c:{c};--s:{s}">{text}<small>{who}</small></blockquote>'


def body_html(sul_href, jeontongju_href, rum_href, whisky_href):
    o = []
    # 01 보드카 전쟁이라는 말
    o.append(sec('01', 'wars', '「보드카 전쟁」이라 불린 싸움',
                 '2005~2008년 유럽연합이 보드카의 뜻을 법으로 정하면서 벌어진 일. 북쪽은 감자와 곡물로 빚은 것만 보드카라 하고, 나머지는 포도나 당밀로 만들어도 보드카라 함. '
                 '비슷한 이름으로 불리는 이야기가 둘 더 있지만, 하나는 <b>없던 일</b>이고 하나는 원료가 아닌 <b>상표</b>의 다툼.'))
    o.append(one('보드카 전쟁 = 「무엇으로 만들어야 <em>보드카</em>인가」를 두고 유럽이 둘로 갈린 싸움.<br>'
                 '결과는 2008년의 타협: 무엇으로 만들어도 보드카, 다만 감자·곡물이 아니면 <em>원료를 표시</em>.'))
    o.append(cards([
        dict(no='2005 – 2008', name='EU 정의 싸움', color=BELT, soft=BELT_S, line='무엇으로 만들어야 하는가. 언론이 「보드카 전쟁」이라 부른 일', spec=[], desc=''),
        dict(no='1977 – 1982', name='폴란드와 소련의 「재판」', color=RUS, soft=RUS_S, line='어느 나라 술인가. 유명하지만 열린 적 없는 재판', spec=[], desc=''),
        dict(no='1972 – 2022', name='상표와 무역의 다툼', color=LIB, soft=LIB_S, line='이름의 주인은 누구인가. 스미르노프와 스톨리치나야', spec=[], desc=''),
    ], cols=3))
    o.append('</section>')

    # 02 만드는 법
    o.append(sec('02', 'make', '만드는 법: 맛을 덜어 내는 증류',
                 '싸움의 뿌리는 만드는 법에 있음. 발효한 액을 탑처럼 높은 연속식 증류기에서 95% 넘게 증류하면 <b>원료의 맛은 대부분 사라짐</b>. 숯으로 한 번 더 거르고 물을 타면 보드카. '
                 '맛만으로는 알기 어려우니, 무엇으로 만들었는지를 따지게 됨.'))
    o.append(chart('보드카가 되기까지', make_svg(), '맛을 차례로 지우는 길', ''))
    o.append(cards([
        dict(no='RAW', name='원료', color=GRAIN, soft='#F7F0DE', line='감자든 포도든 맛은 지워짐',
             desc='전통의 원료는 호밀, 밀, 감자, 그리고 사탕무에서 설탕을 뽑고 남은 시럽인 당밀. 약 96%까지 증류하면 원료의 맛이 대부분 사라지니, 뒤에는 옥수수와 쌀, 과일, 우유로 만든 보드카까지 나옴.<br><br>'
                  '프랑스의 시락은 포도로 만드는 보드카. 이런 술도 보드카인지가 싸움의 쟁점.'),
        dict(no='FILTER', name='여과', color=BELT, soft=BELT_S, line='증류로 못 지운 것을 숯이 붙잡음',
             desc='증류하고도 남은 기름기와 잡맛을 숯이 빨아들여 매끈해짐. 가장 흔한 것은 자작나무 숯이고, 은이나 석영으로 거르기도 함.<br><br>'
                  '러시아는 1785년 숯이 액체의 불순물을 붙잡는 것을 알아낸 화학자 로비츠를 숯 여과의 발명자로 꼽지만, 스웨덴과 폴란드도 저마다 먼저라고 주장.'),
        dict(no='POLUGAR', name='폴루가르', color=RUS, soft=RUS_S, line='맛을 지우기 전의 옛 보드카',
             desc='연속식 증류기가 퍼지기 전 러시아 사람들이 마시던 술. 솥으로 증류해 곡물의 맛이 남음.<br><br>'
                  '1890년대에 나라가 판매를 독점하면서 높은 도수로 깨끗하게 뽑은 술이 표준이 되고, 옛 방식은 금지됨. 근래에 되살리는 사람들이 나옴.'),
    ], cols=3))
    o.append('</section>')

    # 03 보드카 벨트
    o.append(sec('03', 'belt', '보드카 벨트와 와인 벨트',
                 '<b>보드카 벨트</b>는 감자와 곡물로 보드카를 빚어 온 북쪽 띠. 폴란드, 핀란드, 스웨덴, 발트 세 나라. 포도, 사탕무, 당밀로도 보드카를 만들던 나머지 나라는 <b>영국</b>을 앞세워 맞섬. '
                 '북쪽은 전통을, 나머지는 이미 팔고 있는 술의 이름을 지키려 한 싸움.'))
    o.append(quote('「보드카 벨트와 와인 벨트의 싸움이고, 그 사이에 맥주 벨트가 있다. 결정은 맥주 벨트가 한다.」',
                   '핀란드 유럽의회 의원 라세 레흐티넨(2007). 표를 쥔 것은 보드카도 와인도 아닌 가운데 나라들이라는 뜻'))
    o.append(chart('두 편으로 갈린 유럽', mapbox(belt_map(), side=gi_list()),
                   '진한 색은 여러 보도가 함께 꼽은 나라, 연한 색은 보도마다 다른 나라. 번호는 EU가 그 고장의 이름으로 지켜 주는 보드카',
                   '편 가르기는 아이리시 타임스(2007), BeverageDaily(2006·2007), NBC(2006), RFE/RL(2007). '
                   '이름은 EU 지리적 표시 목록(규정 110/2008 부속서 III, 2020. 1. 31. 판). 점의 위치는 그림용.'))
    o.append(chart('두 편의 말', table(
        ['', '감자·곡물로만', '그대로 두자'],
        [['목표', '위스키나 진처럼 원료를 못 박은 정의', '포도와 사탕무도 허용하던 규칙 그대로'],
         ['까닭', 'EU 보드카의 약 70%를 만드는 곳이 이 나라들', '원료를 아는 소비자는 100명에 한 명'],
         ['걱정', '보드카가 「알코올 쓰레기통」이 되는 일', '팔던 술이 보드카라는 이름을 잃는 일']], minw=640),
        '숫자와 말은 각 편의 주장',
        '아이리시 타임스(2007. 6. 20.), BeverageDaily(2006. 6. 28., 2007. 6. 20.), NBC 뉴스(2006). 유럽보드카연맹은 스웨덴이 1958년, 핀란드가 1965년에야 첫 「보드카」를 냈고 스미르노프는 1952년부터 영국에서 만들었다고 반박.'))
    o.append('</section>')

    # 04 EU 정의 싸움
    o.append(sec('04', 'eu', 'EU 정의 싸움의 경과',
                 '원료를 제한하면 팔던 술이 이름을 잃고, 그냥 두면 북쪽의 전통이 묻힘. 3년의 줄다리기 끝에 찾은 답이 <b>「원료는 자유, 표시는 의무」</b>.'))
    o.append(timeline([
        ('2005. 12.', '첫 규정안', '유럽연합의 정부 격인 집행위원회가 새 증류주 규정을 내놓음. 농산물로 만든 알코올이면 보드카라는 예전 규칙을 거의 그대로 둔 안.'),
        ('2006. 6.', '갈라진 유럽', '폴란드가 스웨덴, 핀란드, 발트 나라들과 함께 감자와 곡물만 인정하자고 주장. 영국과 네덜란드, 아일랜드는 반대편에 섬. 언론에 「보드카 전쟁」이라는 말이 등장.'),
        ('2007. 1.', '표시라는 해법', '유럽의회 환경위원회의 안. 감자, 곡물, 당밀이 아니면 술 이름 곁에 「○○로 만듦」이라고 적게 하자는 것. 금지 대신 표시.'),
        ('2007. 6. 18.', '표결 전날의 한 잔', '폴란드 쪽이 의회 로비에서 의원과 직원에게 보드카를 무료로 돌림.'),
        ('2007. 6. 19.', '의회의 타협', '찬성 522, 반대 148, 기권 15. 이제 당밀도 표시 대상. 다만 글자를 얼마나 크게 적을지는 정하지 않음.'),
        ('2008', '법이 됨', '회원국 정부들의 표결에서 폴란드와 스웨덴은 끝까지 반대했지만 통과. 5월 20일부터 적용.'),
        ('2013', '폴란드의 답', 'EU의 정의를 못 바꾼 대신 제 이름을 좁힘. 「폴스카 부트카(Polska Wódka)」는 폴란드산 곡물과 감자로, 모든 공정을 폴란드에서 마친 술에만.'),
        ('2019', '지금의 규정', '증류주 규정을 새로 쓰면서도 2008년의 타협은 그대로.'),
    ], BELT))
    o.append(chart('2008년의 타협: 두 갈래 길', routes_svg(), '무엇으로 만들어도 보드카, 라벨이 다름',
                   '원료 이름은 「보드카」라는 이름과 한눈에 보이는 자리에 적음.'))
    o.append(chart('2007년 유럽의회 표결', hbar([
        ('찬성', 522, BELT), ('반대', 148, LIB), ('기권', 15, INK3)], unit='표'),
        '이사회와 합의한 타협안', '유럽의회 입법관측소(OEIL). BeverageDaily는 반대를 128로 적었으나 의회 기록을 따름.'))
    o.append(box('미국까지 번진 걱정', '미국에는 메이플 시럽 같은 재료로 만든 보드카도 있음. EU가 이런 술에서 보드카라는 이름을 빼앗으면 미국이 보복하고, 세계무역기구(WTO)의 분쟁이 될 수 있다는 것이 영국 쪽의 경고. '
                 '미국은 EU 보드카를 한 해 5억 유로어치 사 가던 큰 손님.'))
    o.append('</section>')

    # 05 법이 말하는 보드카
    o.append(sec('05', 'law', '법이 말하는 보드카',
                 '그래서 지금의 법은 대개 원료보다 <b>맛을 얼마나 지웠는가</b>를 봄. EU는 원료의 맛을 줄이는 증류, 미국은 95% 이상의 증류, 한국은 자작나무 숯. 원료까지 못 박은 것은 폴란드가 제 이름에 건 조건뿐.'))
    o.append(chart('네 곳의 정의', table(
        ['', 'EU', '미국', '폴란드 「폴스카 부트카」', '한국'],
        [['원료', '감자·곡물 또는 그 밖의 농산물', '어떤 재료든', '폴란드산 호밀·밀·보리·귀리·트리티케일(밀과 호밀의 잡종)·감자', '주정 등 알코올이 든 재료'],
         ['증류', '원료의 맛을 골라서 줄이도록', '95% 이상으로', '88% 이상으로', '증류한 뒤 자작나무 숯으로 걸러 색 없이 맑게'],
         ['최소 도수', ('37.5%', 'n'), ('40%', 'n'), ('37.5~55%', 'n'), ''],
         ['단맛', '1 L에 8 g 이하', '1 L에 설탕 2 g, 구연산 1 g까지', '', ''],
         ['색과 통', '색을 넣을 수 없음', '나무통에 재우거나 보관할 수 없음', '', ''],
         ['이름 표시', '감자·곡물이 아니면 원료를 적음', '', '모든 공정을 폴란드에서', '법에 「보드카」라는 낱말은 없고, 일반증류주에 듦']], minw=760),
        '무엇으로, 얼마나 지웠는가',
        '규정 (EU) 2019/787 부속서 I 15번(채택본), 27 CFR 5.142, 폴란드 2006년 증류주법 제38조와 지리적 표시 명세서, 한국 주세법 별표.'))
    o.append(box('미국, 2020년에 「무색무취」를 지움', '예전 미국 규정은 보드카를 뚜렷한 특성도, 향도, 맛도, 색도 없는 술로 정의. '
                 '주류를 맡는 관청은 이 문구가 「더는 소비자의 기대를 반영하지 않는다」며 삭제. 대신 설탕과 구연산을 조금 넣어도 된다고 적음.'))
    o.append(box('「러시아 보드카」라는 이름', '러시아 안에서 만든 보드카만 쓸 수 있도록 러시아 특허청이 원산지 명칭으로 등록한 이름. 권리를 가진 회사는 여럿.'))
    o.append(chart('한국 법에서 소주와 보드카를 가르는 것', korea_svg(), '숯 한 겹의 차이', ''))
    o.append(blend([
        ('EU', '', '색은 넣을 수 없고, 향도 원료에서 저절로 생긴 것만. 단맛은 맛을 둥글게 하는 만큼, 1 L에 8 g 이하'),
        ('미국', '', '설탕 1 L에 2 g, 구연산 1 g까지. 나무통 숙성은 금지'),
    ], 'EU 규정 2019/787 부속서 I 15번(채택본), 미국 27 CFR 5.142.'))
    o.append('</section>')

    # 06 세 가지 이야기
    o.append(sec('06', 'myths', '근거 없는 세 이야기', ''))
    o.append(cards([
        dict(no='1977 – 1982', name='폴란드 대 소련, 보드카 재판', color=RUS, soft=RUS_S, line='「국제 재판에서 소련이 이겼다」',
             desc='두 나라가 보드카라는 이름을 두고 국제 재판을 벌여 1982년 소련이 이겼다는 이야기. 소련의 저술가 포흘료프킨이 『보드카의 역사』에 쓰면서 퍼짐.<br><br>'
                  '그러나 헤이그의 국제 재판소는 그런 사건을 다룬 적이 없고, 연구를 맡겼다는 소련의 수출 관리들도 부인. 보드카의 역사를 쓴 학자 마크 슈라드는 이 책의 상당 부분을 「완전한 날조」로 평가.'),
        dict(no='1430년대', name='크렘린의 수도사 이시도르', color=PC, soft=PS, line='「수도원에서 첫 러시아 보드카」',
             desc='모스크바 크렘린의 추도프 수도원에서 수도사 이시도르가 보드카를 처음 만들었다는 이야기. 재판 이야기와 같은 책에서 나왔고, 뒷받침하는 기록은 하나도 없음.'),
        dict(no='1865', name='멘델레예프의 40도', color=LIB, soft=LIB_S, line='「주기율표의 화학자가 40도를 정했다」',
             desc='주기율표를 만든 멘델레예프의 박사 논문이 마침 알코올과 물의 결합을 다룬 데서 생긴 이야기. 논문 어디에도 40도가 가장 좋다는 말은 없음.<br><br>'
                  '20세기 초에 생겨 책과 텔레비전으로 퍼짐. 40도를 실제로 누가 정했는지는 알려지지 않음.'),
    ], cols=3))
    o.append(box('기원은 아직 모름', '증류는 약을 만들던 기술. 1290년 무렵부터 제노바 상인의 길을 따라 북쪽으로 전해졌을 것으로 봄. 어느 나라에서 먼저 보드카가 되었는지는 기록이 없어, 러시아와 폴란드의 원조 다툼도 끝나지 않음.'))
    o.append('</section>')

    # 07 국가의 술
    o.append(sec('07', 'state', '두 나라의 보드카 역사',
                 '기록으로 남은 첫 보드카(<i>wódka</i>)는 1405년 폴란드의 법원 문서. 다만 그때는 <b>약</b>의 이름. 러시아에서는 나라가 술집과 판매를 쥐고 돈을 거두어, 보드카가 <b>국가 재정의 기둥</b>이 됨. 그러면서 표트르 대제는 술꾼에게 7 kg쯤 되는 쇠 훈장을 한 주 내내 목에 걸게 했다고 전함. 마시라고 팔면서 마셨다고 벌을 준 셈. '
                 '나라가 혼자 파는 전매를 하다 풀고, 금주령을 내렸다가 되돌린 것이 러시아 보드카의 역사.'))
    o.append(chart('러시아 국가 수입 가운데 보드카', hbar([
        ('1724년', 11, tint(RUS, .55)), ('1795년', 30, tint(RUS, .8)), ('1914년 무렵', 33, RUS)], unit='%', maxv=40),
        '끊지 못한 까닭', '역사학자 허릴리와 슈라드. 소련 때도 4분의 1을 보드카로 채웠다는 설명.'))
    o.append(chart('폴란드: 약에서 술로', timeline([
        ('1405', '「wódka」의 첫 기록', '법원 문서. 술이 아니라 증류한 약을 가리킨 말로 봄.'),
        ('1534', '약초와 보드카의 책', '약초의 효능을 다룬 책에 보드카가 함께 나옴.'),
        ('1580년대', '포즈난에 증류소 49곳', '크라쿠프에 이어 포즈난에서도 대규모로 만듦. 약을 넘어 마시는 술이 됨.'),
        ('19세기 초', '감자 보드카', '곡물에 더해 감자로도 만들기 시작.'),
    ], POLC), '1405년부터 19세기까지', '폴란드 지리적 표시 명세서와 슈라드의 옥스퍼드 증류주·칵테일 사전 「vodka」 항목.'))
    o.append(chart('러시아: 열고 닫은 전매', timeline([
                 ('16세기 초', '식사 첫머리의 술', '증류한 포도주가 모스크바에 들어와 귀족의 식탁에 오름.'),
                 ('1552', '나라가 연 술집', '이반 4세가 나라의 술집 「카박」을 엶. 1649년에는 카박 밖에서 사고파는 일을 금지.'),
                 ('1863', '전매를 풀고 세금으로', '술 팔 권리를 산 업자가 세금을 대신 걷던 방식을 없애고, 술에 세금을 매김.'),
                 ('1894', '다시 전매', '재무대신 비테가 나라의 독점을 시작.'),
                 ('1914', '금주령', '전쟁에 나갈 병사를 모으며 판매를 금지. 나라는 수입의 3분의 1을 스스로 끊은 셈.'),
                 ('1925', '되살린 독점', '스탈린 때 나라가 다시 보드카를 팖.'),
                 ('1985~1992', '절주 운동과 독점 폐지', '고르바초프의 절주 운동으로 재정이 또 줄고, 소련이 무너진 뒤 1992년 독점도 사라짐.'),
             ], RUS), '16세기부터 1992년까지', '허릴리 「주류 독점」(러시아사 백과사전), 슈라드(옥스퍼드 사전, TIME 2021).'))
    o.append('</section>')

    # 08 상표와 제재
    o.append(sec('08', 'brands', '상표와 제재의 싸움',
                 '1917년 혁명 뒤 보드카 집안은 <b>이름</b>을 들고 해외로 나감. 소련은 콜라값을 보드카로 치렀고, 소련이 무너진 뒤에는 나라가 쓰던 상표의 주인이 누구인지를 다툼. 이름은 하나인데 주인이 둘인 술이 생긴 까닭.'))
    o.append(cards([
        dict(no='1864 → 1938', name='스미르노프에서 스미르노프로', color=PC, soft=PS, line='망명한 아들이 판 이름이 세계 1위로',
             desc='1864년 표트르 스미르노프가 모스크바에 세운 보드카 회사(Smirnov). 황제의 궁정에도 술을 댐. 혁명 뒤 프랑스로 망명한 아들 블라디미르가 철자를 Smirnoff로 바꾸고, 1933년 미국의 쿠네트에게 이름을 팖.<br><br>'
                  '1938년 이를 사들인 미국 회사 휴블라인이 맛도 냄새도 없는 술이라 알려 크게 성공. 맞는 마개가 없어 「위스키」라 적힌 마개로 막았더니, 한 도매상이 「하얀 위스키, 냄새도 맛도 없음」이라 내건 것이 시작이라고 사장이 전함. 지금은 영국 디아지오의 상표로, 세계에서 가장 많이 팔리는 보드카.'),
        dict(no='1972 · 1989', name='펩시와 스톨리치나야', color=LIB, soft=LIB_S, line='콜라값으로 받은 보드카',
             desc='소련 돈 루블은 나라 밖에서 쓸 수 없는 돈. 그래서 펩시는 1972년 콜라값을 스톨리치나야 보드카로 받아 미국에서 팖.<br><br>'
                  '1989년에는 콜라를 더 팔려고 배까지 받는 약 26억 달러짜리 계약을 맺음. 고철로 넘긴 잠수함 17척도 이때의 일. 「펩시가 세계 6위의 해군」이라는 우스개는 여기서 나왔지만, 펩시가 배를 직접 넘겨받은 적은 없음.'),
        dict(no='2021', name='스톨리치나야의 주인', color=RUS, soft=RUS_S, line='나라마다 다른 주인',
             desc='소련의 대표 상표였던 스톨리치나야를 두고 러시아 국영기업과, 나라 밖에서 이 술을 팔아 온 SPI 그룹이 다툼.<br><br>'
                  '2021년 헤이그 법원은 나라마다 그 나라 법으로 따져, 영국과 스웨덴, 이탈리아 등 6개국은 러시아 쪽, 스위스와 프랑스, 폴란드 등 7개국은 SPI 쪽으로 판결. 같은 이름의 주인이 국경마다 달라짐.'),
        dict(no='2022', name='수입 금지와 「스톨리」', color=BELT, soft=BELT_S, line='전쟁과 함께 바뀐 이름',
             desc='러시아가 우크라이나를 침공하자 미국과 EU가 러시아 보드카의 수입을 막음. 그런데 SPI의 스톨리치나야는 라트비아에서 만드는 술.<br><br>'
                  '러시아 술로 여겨지지 않으려고, 침공에 대한 「직접적 대응」이라며 이름을 스톨리(Stoli)로 바꿈.'),
    ], cols=2))
    o.append(box('이름 하나의 값', '2004년 바카디가 프랑스의 그레이 구스를 약 20억 달러에, 2008년 페르노리카가 스웨덴 정부의 앱솔루트를 56.9억 유로에 사들임.'))
    o.append('</section>')

    # 09 숫자
    o.append(sec('09', 'numbers', '숫자로 보는 보드카',
                 '망명지에서 팔린 이름 <b>스미르노프</b>가 세계 1위. 2위 앱솔루트의 두 배 가까움. 가장 많이 마시는 나라는 러시아(2012년 조사). 미국에서도 테킬라를 누르고 한 갈래로는 <b>매출이 가장 큰 증류주</b>. 위스키는 여러 나라 것을 모두 합쳐야 보드카를 앞섬.'))
    o.append(chart('가장 많이 팔린 보드카(2025)', hbar([
        ('스미르노프', 23.4, PC, '디아지오'), ('앱솔루트', 12.3, PC, '페르노리카'), ('호르티챠', 11.7, BELT, '글로벌 스피리츠'), ('모로샤', 11.2, BELT, '글로벌 스피리츠'),
        ('흘리브니 다르', 10.5, BELT, '바야데라'), ('주브루프카', 9.2, POLC, '마스펙스'), ('매직 모먼츠', 8.2, GRAIN, '라디코 카이탄'), ('프셰니치나 슬료자', 6.1, BELT, '글로벌 스피리츠'),
        ('뉴 암스테르담', 4.95, PC, '갤로'), ('아르한겔스카야', 4.9, RUS, '노바베브')], unit='', fmt=lambda v: f'{v:g}'),
        '단위 100만 상자(한 상자는 9 L). 작은 글씨는 회사', '더 스피리츠 비즈니스 「Brand Champions 2026」(2026. 6. 10.).'))
    o.append('<div class="vd-two">' + chart('미국 증류주 매출(2025)', hbar([
        ('보드카', 7009, PC), ('테킬라·메스칼', 6441, '#17806D'), ('아메리칸 위스키', 5129, '#9A5B2E'), ('캔 칵테일', 3839, INK3)], unit='', fmt=lambda v: f'{v:,}'),
        '단위 100만 달러. 매출 상위 네 갈래', '미국증류주협회(DISCUS) 2025년 연간 자료(2026. 2.).')
             + chart('보드카를 가장 많이 마신 나라(2012)', hbar([
                 ('러시아', 1370, RUS), ('미국', 622.8, PC), ('폴란드', 281.2, '#B5453A'), ('우크라이나', 242.5, BELT), ('벨라루스', 147.9, RUS)], unit='', fmt=lambda v: f'{v:,}'),
                 '단위 100만 L', '유로모니터 2012년 조사, 더 스피리츠 비즈니스(2014. 1. 30.) 인용.') + '</div>')
    o.append('</section>')

    # 10 마시는 법
    o.append(sec('10', 'drink', '마시는 법과 칵테일',
                 '러시아에서는 식사 첫머리에 그대로 마시는 술. 미국에서는 맛을 지운 술이라 무엇과도 섞이는 <b>칵테일의 바탕</b>. 1950년대 미국에서 보드카를 키운 것도 모스크바 뮬과 블러디 메리. 광고 문구는 「숨이 멎을 만큼」. 반했다는 말이면서 입에서 술 냄새가 나지 않는다는 말장난. 1976년에는 미국에서 위스키를 앞지름.'))
    o.append(recipes([
        ('모스크바 뮬', 'Moscow Mule', '보드카 60 mL, 라임즙 15 mL, 진저비어 90 mL, 구리 머그', '보드카가 낯설던 미국에서 스미르노프를 팔던 존 마틴과 진저비어를 만들던 잭 모건이 함께 퍼뜨린 칵테일. 1941년 로스앤젤레스의 술집에서 나왔다는 설과 뉴욕이 먼저라는 설이 있음.'),
        ('블러디 메리', 'Bloody Mary', '보드카, 토마토 주스, 양념', '이름과 재료가 함께 나온 첫 기록은 1939년 뉴욕의 21 클럽. 원조라고 나선 사람은 많지만 당시의 증거는 없음.'),
        ('보드카 마티니', 'Vodka Martini', '보드카, 베르무트', '진 대신 보드카를 넣은 마티니. 1962년 영화 『닥터 노』에서 숀 코너리의 제임스 본드가 스미르노프로 마시며 유명해짐.'),
        ('에스프레소 마티니', 'Espresso Martini', '보드카, 에스프레소', '런던의 바텐더 딕 브래드셀이 만든 커피 칵테일.'),
    ]))
    o.append(rules([
        ('식사의 첫 잔', '1510~1520년대 모스크바를 찾은 외교관 헤르베르슈타인이 귀족들이 식사 첫머리에 마시는 모습을 기록.'),
        ('향을 더한 보드카', '폴란드 북포들라시에의 들소풀 보드카, 주브루프카.'),
        ('약병을 닮은 병', '16~17세기의 보드카는 약국에서 팔던 약. 스웨덴의 앱솔루트가 약병 모양인 것도 그 흔적.'),
    ]))
    o.append('</section>')

    # 11 이어서
    o.append(sec('11', 'next', '이어지는 이야기', f'{chap.YO}의 다른 주제와 이어지는 곳.'))
    o.append(nextcards([
        (sul_href, '01 · 술이란 무엇인가', '증류주의 가지', '거꾸로 선 나무에서 곡식·감자의 증류주. 보드카는 원료보다 증류가 이름을 정하는 술.', '#9A4A22'),
        (jeontongju_href, '08 · 한국 전통주', '희석식 소주와 주정', '주정에 물을 탄 소주와 자작나무 숯으로 거른 보드카. 한국 법은 숯 한 겹으로 둘을 가름.', '#8C5A24'),
        (whisky_href, '04 · 위스키의 풍미', '원료를 정한 증류주', '보드카 벨트가 본보기로 든 위스키의 정의. 통 숙성이 맛을 만드는 반대쪽 끝.', '#9A5B2E'),
        (rum_href, '07 · 열대의 술', '당밀의 증류주', '보드카에서는 원료를 적어야 하는 당밀. 럼은 그 당밀의 맛을 살리는 술.', '#17806D'),
    ]))
    o.append('</section>')
    return ''.join(o)


SOURCES = [
    ('규정 (EU) 2019/787 부속서, 채택본(영국 정부 법령 사이트)', 'https://legislation.gov.uk/eur/2019/787/annexes/adopted'),
    ('규정 (EU) 2019/787(EUR-Lex, 조문)', 'https://eur-lex.europa.eu/eli/reg/2019/787/oj/eng'),
    ('규정 (EC) No 110/2008 채택본 PDF', 'https://www.legislation.gov.uk/eur/2008/110/pdfs/eur_20080110_adopted_en.pdf'),
    ('규정 (EC) No 110/2008 부속서 III, 2020. 1. 31. 판', 'https://legislation.gov.uk/eur/2008/110/annex/III/2020-01-31'),
    ('유럽의회 입법관측소, 환경위원회안(2007. 1. 30.)', 'https://oeil.europarl.europa.eu/oeil/en/document-summary?id=981316'),
    ('유럽의회 입법관측소, 본회의 채택(2007. 6. 19.)', 'https://oeil.europarl.europa.eu/oeil/en/document-summary?id=1000469'),
    ('유럽의회 입법관측소, 최종 법률(2008. 1. 15.)', 'https://oeil.europarl.europa.eu/oeil/en/document-summary?id=1027544'),
    ('미국 연방관보, TTB 최종 규칙(2020. 4. 2.)', 'https://www.govinfo.gov/content/pkg/FR-2020-04-02/html/2020-05939.htm'),
    ('TTB, 최종 규칙 공지(2020. 4. 1.)', 'https://www.ttb.gov/public-information/news/alcohol-beverage-labeling-and-advertising-regulations-final-rule'),
    ('코넬 법률정보원, 27 CFR 5.142', 'https://www.law.cornell.edu/cfr/text/27/5.142'),
    ('미국 연방관보, 행정명령 14068(2022. 3. 15.)', 'https://www.govinfo.gov/content/pkg/FR-2022-03-15/html/2022-05554.htm'),
    ('유럽연합 집행위원회, 5차 대러 제재(2022. 4. 8.)', 'https://enlargement.ec.europa.eu/news/ukraine-eu-agrees-fifth-package-restrictive-measures-against-russia-2022-04-08_en'),
    ('폴란드 의회, 2006년 증류주법 통합본(Dz.U. 2013 poz. 144)', 'https://api.sejm.gov.pl/eli/acts/DU/2013/144/text/T/D20130144L.pdf'),
    ('“Polska Wódka / Polish Vodka” 명세서(영국 정부 게시)', 'https://assets.publishing.service.gov.uk/media/6777d0bbd484a03c2f50c8f1/Polska_W%C3%B3dka_Polish_Vodka_product_specification.pdf'),
    ('헤이그 지방법원, 스톨리치나야·모스콥스카야 판결 보도(2021. 6. 16.)', 'https://www.rechtspraak.nl/organisatie-en-contact/organisatie/rechtbanken/rechtbank-den-haag/nieuws/2021/06/russian-state-owned-company-fkp-proprietor-of-vodka-brands-stolichnaya-and-moskovskaya-in-six-european-countries'),
    ('국가법령정보센터, 주세법 [별표] 주류의 종류별 세부 내용', 'https://www.law.go.kr/LSW/flDownload.do?flSeq=136122141'),
    ('식품안전나라, 주류 분류', 'https://www.foodsafetykorea.go.kr/portal/healthyfoodlife/alType.do'),
    ('Mark L. Schrad, “vodka”, The Oxford Companion to Spirits & Cocktails', 'https://www.spiritsanddistilling.com/dictionary/acref-9780199311132-e-1199'),
    ('Jason Horn, “Smirnoff”, Oxford Companion', 'https://www.spiritsanddistilling.com/dictionary/acref-9780199311132-e-181'),
    ('Paul Clarke, “The Moscow Mule”, Oxford Companion', 'https://www.spiritsanddistilling.com/dictionary/acref-9780199311132-e-371'),
    ('David Wondrich, “The Bloody Mary”, Oxford Companion', 'https://spiritsanddistilling.com/dictionary/acref-9780199311132-e-258'),
    ('Mark Schrad, Vodka Politics 발췌, Salon(2013. 8. 24.)', 'https://www.salon.com/2013/08/24/murder_intrigue_and_the_mysterious_origins_of_vodka'),
    ('Mark Lawrence Schrad, TIME(2021. 7. 20.)', 'https://time.com/6082058/russian-revolution-vodka/'),
    ('Patricia Herlihy, “Alcohol Monopoly”, Encyclopedia of Russian History', 'https://encyclopedia.com/history/encyclopedias-almanacs-transcripts-and-maps/alcohol-monopoly'),
    ('Vladimir Shiltsev, “Dmitri Mendeleev and the science of vodka”, Physics Today(2019)', 'https://physicstoday.aip.org/news/dmitri-mendeleev-and-the-science-of-vodka'),
    ('Paul Musgrave, Foreign Policy, 펩시 해군 이야기(2021)', 'https://foreignpolicy.com/2021/11/27/pepsi-navy-soviet-ussr'),
    ('The Irish Times, “Poles vanquished in ‘vodka war’”(2007. 6. 20.)', 'https://www.irishtimes.com/news/poles-vanquished-in-vodka-war-as-meps-vote-for-status-quo-1.1211200'),
    ('The Irish Times, “Where does vodka come from”(2005. 8. 6.)', 'https://www.irishtimes.com/life-and-style/where-does-vodka-come-from-1.477379'),
    ('NBC News, “Spirited ‘vodka war’ erupts in Europe”(2006)', 'https://www.nbcnews.com/id/wbna14063073'),
    ('NBC News, 바카디의 그레이 구스 인수(2004)', 'https://www.nbcnews.com/id/wbna5256874'),
    ('RFE/RL(2007. 6. 19.)', 'https://rferl.org/a/1077213.html'),
    ('Agence Europe(2007. 6. 20.)', 'https://agenceurope.eu/en/bulletin/article/9449/14/compromise-on-labelling-of-spirit-drinks'),
    ('CNBC, 페르노리카의 앱솔루트 인수(2008)', 'https://www.cnbc.com/id/23872666'),
    ('NPR, 스톨리치나야의 “Stoli” 개명(2022)', 'https://www.npr.org/2022/03/07/1085053999/stolichnaya-vodka-stoli-ukraine-russia'),
    ('The Moscow Times, Tartakovsky “The National Drink”(2006)', 'https://www.themoscowtimes.com/2006/04/17/the-national-drink-a205572'),
    ('The Moscow Times, Eremeeva “Russia and Vodka”(2018)', 'https://www.themoscowtimes.com/2018/07/20/russia-and-vodka-a-history-primer-a62258/pdf'),
    ('The Moscow Times / EurasiaNet, Weitz(2014)', 'https://www.themoscowtimes.com/2014/08/26/in-russia-vodka-and-autocracy-are-historically-linked-a38755'),
    ('The Moscow Times, How Pyotr Smirnov became the king of vodka', 'https://www.themoscowtimes.com/archive/how-pyotr-smirnov-became-the-king-of-vodka'),
    ('The Moscow Times, 스톨리치나야 상표 항소심(2016)', 'https://www.themoscowtimes.com/archive/us-court-revives-russian-claim-to-stolichnaya-vodka-trademarks'),
    ('Intellectual Property Watch, Daria Kim(2012)', 'https://kait2.ip-watch.org/?p=23113'),
    ('BeverageDaily, “Vodka war splits EU”(2006. 6. 28.)', 'https://www.beveragedaily.com/Article/2006/06/28/Vodka-war-splits-EU/'),
    ('BeverageDaily, “EU welcomes vodka vote compromise”(2007. 6. 20.)', 'https://www.beveragedaily.com/Article/2007/06/20/EU-welcomes-vodka-vote-compromise'),
    ('The Spirits Business, 보드카 Brand Champions 2026(2026. 6. 10.)', 'https://www.thespiritsbusiness.com/?p=914117'),
    ('The Spirits Business, 티토스가 스미르노프를 앞섬(2020. 1. 14.)', 'https://www.thespiritsbusiness.com/2020/01/titos-overtakes-smirnoff-as-top-selling-spirit-in-us/'),
    ('The Spirits Business, 세계 최대 보드카 시장(2014. 1. 30.)', 'https://www.thespiritsbusiness.com/2014/01/worlds-largest-vodka-markets/'),
    ('The Spirits Business, 딕 브래드셀(2016. 2. 29.)', 'https://www.thespiritsbusiness.com/?p=65900'),
    ('미국증류주협회(DISCUS), 2025 지원 표(2026. 2.)', 'https://distilledspirits.org/wp-content/uploads/2026/02/Support-tables-2025-2.5.2026-1.pdf'),
    ('미국증류주협회(DISCUS), 2025년 연간 매출: 보드카가 갈래별 1위', 'https://distilledspirits.org/news/distilled-spirits-council-annual-economic-briefing-2025/'),
    ('페르노리카·V&S 보도자료(2008. 7. 24.)', 'https://news.cision.com/v-s-group/r/pernod-ricard-s-completed-acquisition-of-v-s,c369369'),
    ('앱솔루트 회사, 병과 상표 이야기', 'https://theabsolutcompany.com/legacy/post/lo-smith-english/the-story-of-the-absolut-bottle-and-brand/'),
    ('Difford’s Guide, 보드카 여과', 'https://www.diffordsguide.com/g/1171/vodka/vodka-production-filtration'),
]

TOC = [('wars', '보드카 전쟁', PC), ('make', '만드는 법', GRAIN), ('belt', '보드카 벨트', BELT), ('eu', 'EU 싸움', LIB), ('law', '법의 정의', LAW),
       ('myths', '세 이야기', RUS), ('state', '역사', '#B5453A'), ('brands', '상표·제재', LIB), ('numbers', '숫자', PC), ('drink', '칵테일', BELT),
       ('next', '이어서', INK2), ('sources', '출처', INK3)]

SEARCH = ('욧빠라테(SK YOPPALATTE LAB)의 아홉 번째 주제 보드카 전쟁. vodka war, EU 보드카 정의 싸움 2005~2008, 보드카 벨트와 와인 벨트, 폴란드, 핀란드, 스웨덴, 발트, 영국, 유럽보드카연맹, '
          '유럽의회 표결 522, 규정 110/2008과 2019/787, produced from 원료 표시, Polska Wódka 지리적 표시, 미국 27 CFR 5.142, 2020년 무색무취 조항 삭제, 한국 주세법 일반증류주 자작나무숯 여과와 희석식 소주, '
          '연속식 증류 95%, 숯 여과, 폴루가르, 포흘료프킨, 폴란드-소련 보드카 재판, 이시도르 수도사, 멘델레예프 40도 신화, 카박, 비테의 독점, 1914년 금주령, 스미르노프(Smirnoff), '
          '펩시와 스톨리치나야, Stoli, 앱솔루트, 그레이 구스, 티토스, 2022년 러시아 보드카 수입 금지, 모스크바 뮬, 블러디 메리.')


def build(home='../index.html', sul_href='../sul/index.html', jeontongju_href='../jeontongju/index.html', rum_href='../rum/index.html', whisky_href='../whisky/index.html'):
    facts = [('522', '표', '2007년 유럽의회 찬성, 원료는 자유·표시는 의무'), ('37.5', '%', 'EU 보드카의 최소 도수(미국은 40%)'),
             ('1405', '년', '폴란드 문서에 「wódka」가 처음 나온 해'), ('23.4', '백만 상자', '세계 1위 스미르노프의 2025년 판매')]
    return chap.page(key='vodka', no='09', title='보드카 전쟁: 무엇으로 만들어야 보드카인가', h1='보드카 <em>전쟁</em>',
                     sub='무엇으로 만들어야 보드카인가. 2005~2008년 유럽은 이 질문으로 <b>「보드카 전쟁」</b>을 치름. 보드카 벨트와 영국이 이끈 쪽의 싸움, 법마다 다른 보드카의 정의, '
                         '맛을 덜어 내는 증류, 근거 없는 세 이야기, 국가의 술 러시아, 상표와 제재의 싸움, 칵테일까지 정리.',
                     facts=facts, toc=TOC, body=body_html(sul_href, jeontongju_href, rum_href, whisky_href), sources=SOURCES,
                     src_lead='모두 직접 열어 본 자료. EU·미국·폴란드·한국의 법령과 유럽의회 기록을 먼저, 학술 사전과 언론, 업계 자료는 그렇다고 밝혀 적음. '
                              '기사 속 인용은 기사가 옮긴 말을 다시 우리말로 옮긴 것.',
                     search=SEARCH, colors=(PC, PS, PL, MARK), css=CSS)


def door(href):
    return chap.door(href, no='09', tag='VODKA', title='보드카 전쟁',
                     desc='무엇으로 만들어야 보드카인가. <b>EU의 보드카 정의 싸움</b>과 보드카 벨트, 법마다 다른 정의, 맛을 덜어 내는 증류, 근거 없는 세 이야기, 상표와 제재의 싸움까지 정리.',
                     facts=[('522', '표', '2007년 유럽의회 찬성'), ('37.5', '%', 'EU 최소 도수'), ('1405', '년', '폴란드 첫 기록')],
                     keyline='서리 낀 병, 작은 잔 두 개, 호밀 이삭과 감자.', keys=[('보드카 벨트', BELT), ('영국이 이끈 쪽', LIB), ('러시아', RUS)],
                     go='보드카 전쟁으로', art=vd_art(), colors=(PC, PS, PL))


ART_WORDS = ('호밀', '감자')

NEXT = (PC, '감자·곡식 줄기 · 원료보다 증류가 정하는 술', '보드카 전쟁', 'EU의 보드카 정의 싸움과 보드카 벨트, 법마다 다른 정의, 근거 없는 세 이야기, 상표와 제재의 싸움.')


if __name__ == '__main__':
    import os, sys
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(chap.HERE, '..', 'vodka', 'index.html')
    html = build()
    with open(out, 'w', encoding='utf-8') as f:
        f.write(html)
    print(out, f'{len(html.encode()) / 1024:.0f} KB')
