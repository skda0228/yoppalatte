"""욧빠라테 주제 10 — 브랜디와 코냑.
브랜디는 과실을 발효·증류한 술의 큰 이름, 코냑은 그 안의 한 산지 이름. 법이 말하는 브랜디(EU·미국·한국), 코냑 산지와 크뤼,
샤랑트식 두 번 증류, 나이 이름(VS·VSOP·XO), 아르마냑과 칼바도스, 세계의 브랜디(헤레스, 피스코, 그라파, 과일 증류주),
역사, 숫자와 중국 관세, 마시는 법과 칵테일로 정리.
그림은 모두 여기서 직접 그린 SVG. 프랑스 지도는 geo.json(와인의 세계와 같은 좌표). brandy/index.html 자리에 놓인다."""
import parts
from lib import blend
from lib import INK, INK2, INK3, RULE, SANS, MONO, SERIF, sec, chart, box, table, cards, numlist, mapbox, timeline, hbar, tint, gmap, pt
import chap
from chap import tx, halo, ot, one, rules, key, nextcards, recipes

PC, PS, PL, MARK = '#B4601E', '#FBF1E7', '#EED5BC', '#F5E1CC'     # 이 페이지의 색: 코냑의 호박색
COG, COG_S = '#B4601E', '#FBF1E7'        # 코냑
ARM, ARM_S = '#8A3F63', '#F6E9EF'        # 아르마냑
CAL, CAL_S = '#4E8A3A', '#EAF3E5'        # 칼바도스(사과)
JER, JER_S = '#A8862B', '#F7F1DE'        # 헤레스
PIS, PIS_S = '#2E7C8E', '#E5F1F4'        # 피스코
MARC, MARC_S = '#6B5B95', '#EEEBF5'      # 포도 찌꺼기 증류주
LAW = '#5B6B7A'
OAK = '#8C5A2B'


# ── 01 큰 이름과 작은 이름 ─────────────────────────────
def nest_svg():
    cols = [('와인으로', '와인 브랜디', COG, [('코냑', '프랑스 샤랑트'), ('아르마냑', '프랑스 가스코뉴'), ('브랜디 데 헤레스', '스페인'), ('피스코', '페루와 칠레')], '화이트'),
            ('와인을 짜고 남은 찌꺼기로', '찌꺼기 브랜디', MARC, [('그라파', '이탈리아'), ('마르', '프랑스'), ('오루호', '스페인'), ('치푸로', '그리스')], '포도'),
            ('포도가 아닌 과일로', '과일 브랜디', CAL, [('칼바도스', '사과와 배'), ('키르슈', '체리'), ('슬리보비츠', '자두'), ('팔린카', '헝가리의 과일')], '사과')]
    h = ''.join(f'<li>{parts._pic(p, c)}<b>{a}</b><span>{b}</span><ul>' + ''.join(f'<li{" class=on" if n == "코냑" else ""}>{n}{f"<small>{d}</small>" if d else ""}</li>' for n, d in it) + '</ul></li>' for a, b, c, it, p in cols)
    return f'<ul class="nest">{h}</ul>'


# ── 03 프랑스 지도 ─────────────────────────────────────
SPOTS = [  # 번호, 이름, 원어, 경도, 위도, 덧말, 색, (dx, dy)
    (1, '코냑', 'Cognac', -0.33, 45.69, '샤랑트·샤랑트마리팀 등 · 와인 증류주', COG, (0, 0)),
    (2, '아르마냑', 'Armagnac', 0.10, 43.86, '제르·랑드·로테가론 · 와인 증류주', ARM, (0, 0)),
    (3, '칼바도스', 'Calvados', 0.23, 49.15, '노르망디 등 · 사과·배 증류주', CAL, (0, 0)),
    (4, '마르 드 샹파뉴', 'Marc de Champagne', 4.0, 49.05, '포도 찌꺼기 증류주', MARC, (0, 0)),
    (5, '마르 드 부르고뉴', 'Marc de Bourgogne', 4.80, 47.05, '포도 찌꺼기 증류주', MARC, (0, 0)),
    (6, '키르슈 달자스', "Kirsch d'Alsace", 7.33, 48.30, '체리 증류주', '#A23B4B', (0, 0)),
]


def france_map():
    extra = []
    for n, nm, _o, lon, lat, _d, c, (dx, dy) in SPOTS:
        x, y = pt('france', lon, lat)
        extra.append(f'<circle cx="{x + dx:.1f}" cy="{y + dy:.1f}" r="12" fill="{c}" stroke="#fff" stroke-width="2.6"/>'
                     f'<text x="{x + dx:.1f}" y="{y + dy + 4.6:.1f}" font-family="{MONO}" font-size="13" font-weight="700" fill="#fff" text-anchor="middle">{n}</text>')
    x, y = pt('france', 2.35, 48.86)
    extra.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="2.6" fill="{INK2}"/>')
    return gmap('france', regions=[('cognac', COG, .55)], cls='ch-map',
                labels=[(2.35, 48.70, '파리', dict(size=12, weight=600, fill=INK2, anchor='middle')),
                        (-4.4, 46.3, '대서양', dict(size=13, weight=600, fill='#7FA3B5', halo=False)),
                        (-1.55, 45.30, '코냑 산지', dict(size=14, weight=800, fill=COG, anchor='end')),
                        (0.75, 43.45, '아르마냑', dict(size=14, weight=800, fill=ARM, anchor='start')),
                        (0.70, 49.55, '칼바도스', dict(size=14, weight=800, fill=CAL, anchor='start'))],
                extra=''.join(extra),
                aria='프랑스의 브랜디 산지. 서쪽 샤랑트의 코냑, 남서쪽 가스코뉴의 아르마냑, 북서쪽 노르망디의 칼바도스, 동북쪽 샹파뉴·부르고뉴의 마르, 알자스의 키르슈.')


def spot_list():
    return numlist([(n, c, f'{nm}{ot(o, "fr")}', d) for n, nm, o, _x, _y, d, c, _p in SPOTS])


# ── 02 코냑이 된 까닭 ──────────────────────────────────
def why_flow():
    """앞의 일이 다음 일의 까닭이 되는 다섯 단계."""
    return parts.stages([('묽은 와인', '화이트', '#7E8B3A', '도수 약 9%', '먼 뱃길에 오래 두기 어려움'), ('한 번 증류', '증류기', '#A08A3A', '16세기', '오래가고 부피도 줄어듦'),
                         ('다시 증류', '증류기', '#B97A2A', '17세기 초', '더 진하고 안정된 술'), ('참나무통', '오크', OAK, '배를 기다리는 사이', '통 속에서 맛이 좋아짐'),
                         ('나이가 이름', '코냑', COG, 'VS · VSOP · XO', '통에서 보낸 햇수')])


# ── 03 만드는 법 ───────────────────────────────────────
def still_svg():
    return parts.stages([('수확', '화이트', '#7E8B3A', '9~10월', '거의 모두 위니 블랑'), ('와인', '와인을 담았던', '#A08A3A', '약 9%', '설탕도 이산화황도 없이'),
                         ('1차 증류', '증류기', '#B97A2A', '28~32%', '이 술의 이름은 「브루이」'), ('2차 증류', '증류기', COG, '70~72%', '처음과 끝은 잘라 냄'),
                         ('참나무통', '오크', OAK, '2년 이상', '색과 향을 얻음'), ('병', '코냑', '#6E4A28', '40% 이상', '물을 더해 낮춤')])


# ── 04 나이 이름 ───────────────────────────────────────
def ladder(names):
    R = {'코냑': (COG, [(2, 'VS'), (4, 'VSOP'), (6, '나폴레옹'), (10, 'XO'), (14, 'XXO')]), '아르마냑': (ARM, [(1, 'VS'), (4, 'VSOP'), (6, '나폴레옹'), (10, 'XO')]),
         '칼바도스': (CAL, [(2, 'VS'), (4, 'VSOP'), (6, 'XO')])}
    return parts.dots([(n, '', [(v, f'{t} {v}년') for v, t in R[n][1]], R[n][0]) for n in names], 15, (0, 2, 4, 6, 8, 10, 12, 14), '년')


# ── 첫 화면 그림 ───────────────────────────────────────
def br_art(W=640, H=300):
    """튤립 잔, 참나무통, 포도송이, 사과. 직접 그린 그림."""
    o = [f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="호박색 코냑을 담은 튤립 잔과 위로 날아가는 김, 참나무통, 청포도 송이와 사과 그림">']
    o.append(f'<line x1="10" y1="262" x2="{W - 10}" y2="262" stroke="#6E4A28" stroke-width="2"/>')
    # 참나무통
    bx, by, bw_, bh = 40, 120, 190, 142
    o.append(f'<path d="M{bx + 12},{by} h{bw_ - 24} q16,{bh / 2} 0,{bh} h-{bw_ - 24} q-16,-{bh / 2} 0,-{bh} z" fill="#E7C9A2" stroke="{OAK}" stroke-width="2.2"/>')
    for k in (0.18, 0.5, 0.82):
        yy = by + bh * k
        o.append(f'<path d="M{bx + 5},{yy:.0f} h{bw_ - 10}" stroke="#7A5634" stroke-width="{5 if k != .5 else 3}"/>')
    for k in range(1, 6):
        xx = bx + 12 + (bw_ - 24) * k / 6
        o.append(f'<path d="M{xx:.0f},{by + 4} q{(k - 3) * 2},{bh / 2 - 4} 0,{bh - 8}" stroke="#C9A277" stroke-width="1.2" fill="none"/>')
    o.append(f'<ellipse cx="{bx + bw_ / 2}" cy="{by + bh / 2}" rx="7" ry="5" fill="#7A5634"/>')
    # 포도송이
    gx, gy = 300, 196
    for r_, row in enumerate([(-3, -1, 1, 3), (-2, 0, 2), (-1, 1), (0,)]):
        for c_ in row:
            o.append(f'<circle cx="{gx + c_ * 8.5}" cy="{gy + r_ * 14}" r="9" fill="#D8DE9A" stroke="#8C9A3E" stroke-width="1.3"/>')
    o.append(f'<path d="M{gx},{gy - 12} q2,-16 12,-22" stroke="#7A6A3A" stroke-width="2.4" fill="none"/>')
    o.append(f'<path d="M{gx + 6},{gy - 22} q18,-10 26,6 q-16,4 -26,-6 z" fill="#9DB45A" stroke="#6E8A3A" stroke-width="1.2"/>')
    # 사과
    ax, ay = 352, 246
    o.append(f'<path d="M{ax - 4},{ay - 14} q-22,-6 -20,12 q4,18 22,14 q18,4 22,-14 q2,-18 -20,-12 z" fill="#E28A6A" stroke="#A8452E" stroke-width="1.6"/>')
    o.append(f'<path d="M{ax - 2},{ay - 14} q0,-8 5,-12" stroke="#6E4A28" stroke-width="2" fill="none"/>')
    # 튤립 잔
    tx_, ty = 470, 70
    o.append(f'<path d="M{tx_ - 34},{ty} q-10,52 8,84 q14,18 26,18 q12,0 26,-18 q18,-32 8,-84 z" fill="#FFFDF9" stroke="{PC}" stroke-width="2.2"/>')
    o.append(f'<path d="M{tx_ - 37},{ty + 70} q4,26 13,32 q14,18 24,18 q10,0 24,-18 q9,-6 13,-32 z" fill="#D9822B" opacity=".9"/>')
    o.append(f'<path d="M{tx_ - 37},{ty + 70} h74" stroke="#B4601E" stroke-width="1.6"/>')
    o.append(f'<path d="M{tx_},{ty + 102} v86" stroke="{PC}" stroke-width="3"/>')
    o.append(f'<ellipse cx="{tx_}" cy="{ty + 188}" rx="42" ry="6" fill="#FFFDF9" stroke="{PC}" stroke-width="2"/>')
    o.append(f'<path d="M{tx_ - 22},{ty + 20} q-6,30 0,56" stroke="#fff" stroke-width="5" stroke-linecap="round" opacity=".9"/>')
    # 증기(천사의 몫)
    for k, (dx, dy) in enumerate(((-6, -12), (10, -28), (-2, -46))):
        o.append(f'<path d="M{tx_ + dx},{ty + dy} q8,-6 0,-12 q-8,-6 0,-12" stroke="{tint(PC, .55)}" stroke-width="2" fill="none" stroke-linecap="round"/>')
    o.append('</svg>')
    return ''.join(o)


CSS = r'''
.br-two{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:16px}
@media (max-width:760px){.br-two{grid-template-columns:minmax(0,1fr)}}
'''


def body_html(sul_href, whisky_href, nihonshu_href, vodka_href, wine_href):
    o = []
    # 01 큰 이름과 작은 이름
    o.append(sec('01', 'what', '브랜디와 코냑: 큰 이름과 작은 이름',
                 '모든 코냑은 브랜디지만, 모든 브랜디가 코냑은 아님. 브랜디라는 말은 네덜란드 말 brandwijn, 「태운 포도주」에서 온 이름. 무엇을 증류했는지에 따라 셋으로 갈리고, 코냑은 와인으로 만든 갈래의 한 산지.'))
    o.append(one('브랜디 = <em>과실로 빚은 술을 증류한 술</em>. 대개는 와인, 때로는 사과·체리·자두의 술.<br>'
                 '코냑 = 프랑스 샤랑트의 와인을 <em>두 번 증류</em>해 <em>참나무통</em>에서 2년 이상 재운 브랜디.'))
    o.append(chart('무엇을 증류했는가', nest_svg(), '브랜디의 세 갈래',
                   '갈래는 미국 연방 규정 27 CFR 5.145의 분류를 따름. 이름은 EU 지리적 표시 목록(규정 110/2008 부속서 III)에서 고름. 낱말의 뿌리는 메리엄웹스터 사전과 코냑 사양서. brant(태운, 곧 증류한) + wijn(포도주), 영어 첫 기록은 1650년.'))
    o.append('</section>')

    # 02 코냑이 된 까닭
    o.append(sec('02', 'cognac', '왜 이 땅의 와인을 증류했나',
                 '대서양에 가까운 샤랑트의 와인은 <b>시고 묽은</b> 편. 16세기의 네덜란드 상인은 이 와인을 먼 곳까지 상하지 않게 가져가려고 증류를 시작. 보관하려던 일이 한 단계씩 쌓여 코냑이 됨.'))
    o.append(chart('약점이 코냑이 되기까지', why_flow(), '앞의 일이 다음 일의 까닭',
                   '코냑 사무국(BNIC)의 역사 안내. 증류하면 오래가고 옮길 부피가 줄며, 두 번 증류한 술은 더 진하고 안정됨. 배에 싣는 일이 늦어지는 동안 이웃 리무쟁 숲의 참나무통에서 맛이 좋아지는 것을 알게 됨. 코냑 사양서도 증류의 시작을 16세기, 두 번 증류를 17세기 초로 적음.'))
    o.append(cards([
        dict(no='', name='위니 블랑', color='#7E8B3A', soft='#F1F3E3', line='병에 약해진 옛 품종의 자리를 채워, 지금 포도밭의 약 98%',
             desc='예전의 주력은 향이 좋은 폴 블랑슈. 1875년 무렵 뿌리를 먹는 벌레 필록세라가 들어와 포도밭이 28만 ha에서 4만여 ha로 줄었고, 벌레를 견디는 미국 포도 뿌리에 접붙여 다시 심음. 그 뿌리도 코냑의 하얀 석회 땅에서는 시들었는데, 1887년 프랑스 학자 비알라가 텍사스의 석회 땅에서 답을 찾아옴.<br><br>'
                  '그런데 접붙인 폴 블랑슈는 병에 약해짐. 그 자리를 곰팡이병에 비교적 강한 위니 블랑이 채움. 신맛이 높고 당이 적어 시고 묽은 와인이 되니 증류에도 알맞음.<br><br>'
                  '남은 약 2%는 콜롱바르와 폴 블랑슈 같은 옛 품종, 그리고 두 품종의 장점을 합치려고 위니 블랑과 폴 블랑슈를 교배한 폴리냥.'),
        dict(no='', name='시고 묽은 와인', color='#A08A3A', soft='#F6F1DE', line='신맛 덕에 겨울을 나고, 증류하면 향이 진하게 모임',
             desc='신맛이 높으면 이산화황을 넣지 않아도 겨울 동안 상하지 않고 증류를 기다림. 규정이 발효 중의 이산화황을 막을 수 있는 것도 이 신맛 덕분.<br><br>'
                  '도수가 낮으면 원액 한 병에 와인이 더 많이 들어가고, 와인의 향도 그만큼 진하게 모임. 설탕을 넣어 도수를 올리는 일도 금지.'),
    ], cols=2))
    o.append(chart('여섯 크뤼', table(
        ['크뤼', '땅', '원액', '포도밭 넓이'],
        [['그랑드 샹파뉴', '무른 석회암 위의 얕은 흙', '천천히 익음. 오래 재워야 제맛', ('약 13,200 ha', 'n')],
         ['프티트 샹파뉴', '같은 석회질 땅. 바다의 영향이 더 큼', '그랑드 샹파뉴와 비슷', ('약 15,200 ha', 'n')],
         ['보르드리', '겉흙에서 석회가 빠진 점토', '향이 아주 짙고 빨리 익음', ('약 4,000 ha', 'n')],
         ['팽 부아', '얇은 점토 섞인 석회암', '빨리 익음', ('약 31,200 ha', 'n')],
         ['봉 부아', '여러 지층이 섞인 땅', '곳마다 다름', ('약 9,300 ha', 'n')],
         ['부아 오르디네르', '바닷가와 두 섬', '대서양의 영향이 짙음', ('1,000 ha 못 됨', 'n')]], minw=640),
        '땅이 원액이 익는 빠르기를 가름',
        '땅과 원액은 BNIC의 크뤼 안내와 코냑 사양서, 넓이는 코냑 관광청(날짜 없음). 디퍼즈 가이드(2016)의 넓이는 크뤼마다 1~32% 더 넓음. 산지 전체는 86,182 ha(BNIC, 2023). 크뤼의 바탕은 지질학자 앙리 코캉의 1860년 무렵 흙 연구, 경계는 1938년. '
        '「핀 샹파뉴」는 그랑드 샹파뉴를 절반 이상 넣고 프티트 샹파뉴와 섞은 코냑.'))
    o.append('</section>')

    # 03 만드는 법
    o.append(sec('03', 'make', '만드는 법: 구리 솥에서 두 번',
                 '약 9%의 와인을 한 번 끓이면 28~32%, 그 술을 다시 끓이면 <b>70~72%</b>. 두 번째에는 처음과 끝에 나오는 술을 잘라 내고 <b>가운데만</b> 받음. 와인의 과일 향과 신선함을 남기는 방법.'))
    o.append(chart('포도에서 병까지', still_svg(), '와인이 겨울을 나는 동안 증류해, 이듬해 3월 31일까지 마침',
                   '솥과 기한, 숙성, 병에 담는 도수는 코냑 사양서(2025). 두 번째 증류의 도수는 법으로 73.7%까지. 28~32%와 70~72%는 실제로 흔한 도수(디캔터 2022). 수확 시기와 와인 도수는 BNIC. 사양서가 허용한 와인의 도수는 7~12%.'))
    o.append(rules([
        ('두 번째 솥은 작게', '첫 번째 증류의 솥은 140 hL까지, 가운데만 가려 받는 두 번째 솥은 30 hL까지. 둘 다 불로 직접 데우는 구리 솥.'),
        ('잘라 낸 술도 다시', '처음과 끝에 나온 술은 버리지 않고 다음 와인이나 브루이에 섞어 다시 증류.'),
        ('물로 낮추기', '70%가 넘는 원액에 물을 조금씩 더해 40% 이상에서 병에 담음.'),
        ('넣어도 되는 것', '색을 맞추는 캐러멜, 약간의 설탕, 참나무 조각을 우린 물. 셋을 합쳐 도수계의 눈금이 4도 넘게 어긋나지 않을 만큼만.'),
    ]))
    o.append('</section>')

    # 04 나이 이름
    o.append(sec('04', 'age', 'VS, VSOP, XO: 통에서 보낸 햇수',
                 '갓 증류한 원액은 투명. 색과 향의 많은 부분은 참나무통에서 얻고, 병에 담은 뒤에는 더 늙지 않음. 그래서 코냑의 나이는 <b>통에서 보낸 햇수</b>. 여러 통을 섞어 맛을 맞추므로, 라벨에는 <b>가장 어린 원액</b>의 나이를 적음. VSOP는 영어 Very Superior Old Pale, 「아주 뛰어나고 오래된 맑은 빛」. 1817년 뒷날의 영국 왕 조지 4세가 헤네시에 주문하며 쓴 말이라 함. 가장 큰 손님이 영국이라 프랑스 술의 나이가 영어로 남음.'))
    o.append(chart('코냑의 나이', ladder(['코냑']), '가장 어린 원액이 통에서 보낸 최소 햇수',
                   '코냑 사양서(2025). 나이는 증류한 해의 다음 4월 1일부터 한 해씩 셈(디퍼즈 가이드). 한 해의 포도만 쓴 빈티지 코냑도 허용.'))
    o.append(box('XO는 왜 10년이 되었나', '2018년 3월까지는 나폴레옹도 XO도 6년. 이름은 둘인데 기준이 같았던 셈. 4월 1일부터 XO를 10년으로 올려 둘을 가름. 6~9년짜리 XO는 2019년 3월 31일까지만 팔 수 있었음(더 드링크스 비즈니스 2018).'))
    o.append(box('천사의 몫', '통 속의 코냑은 해마다 조금씩 공기로 날아감. 산지 전체로 한 해 약 3,270만 병어치. 오래 재울수록 남는 술도 줄어듦.'))
    o.append(chart('라벨의 다른 이름들', table(
        ['나이', '라벨에 쓸 수 있는 이름'],
        [['2년', 'VS, Very Special, ★★★, Sélection, De Luxe'],
         ['4년', 'VSOP, Réserve, Vieux, Rare, Royal'],
         ['6년', 'Napoléon, Très Vieille Réserve, Très Vieux, Héritage'],
         ['10년', 'XO, Hors d’âge, Extra, Ancestral, Ancêtre'],
         ['14년', 'XXO, Extra Extra Old']], minw=520),
        '같은 나이를 부르는 여러 이름', '코냑 사양서(2025).'))
    o.append('</section>')

    # 05 아르마냑과 칼바도스
    o.append(sec('05', 'france', '프랑스의 다른 두 브랜디',
                 '<b>아르마냑</b>은 같은 포도로 빚고도 대부분 <b>한 번만</b> 증류. <b>칼바도스</b>는 와인이 아니라 <b>사과와 배의 술</b>을 증류. 증류 횟수나 과일 하나만 달라도 다른 이름의 술.'))
    o.append(chart('프랑스의 브랜디 산지', mapbox(france_map(), side=spot_list()),
                   '색칠한 곳이 코냑 산지',
                   '산지 모양은 대략의 표시, 4~6의 점은 이름의 고장에 찍은 위치. 지리적 표시 이름은 규정 110/2008 부속서 III(2019. 3. 20. 판). 아르마냑의 범위는 사양서, 칼바도스는 프랑스 국립원산지품질연구소(INAO)의 상품 안내.'))
    o.append(cards([
        dict(no='', name='아르마냑', color=ARM, soft=ARM_S, line='한 번만 증류해 향 성분이 더 많이 남는 술',
             desc='코냑처럼 위니 블랑을 쓰지만, 대부분 연속 증류기로 한 번만 증류. 처음과 끝을 잘라 내지 않아 향 성분이 더 많이 남음. 그 향을 참나무통에서 1년 이상 다듬음.<br><br>'
                  '여러 해를 섞어 한결같은 맛을 내는 코냑과 달리, 한 해의 포도만 담아 라벨에 그해를 적는 빈티지가 흔한 술. 2005년부터는 통에 넣지 않은 투명한 「블랑슈」도 인정.<br><br>'
                  '증류의 기록은 1310년으로 코냑보다 두 세기 앞섬.'),
        dict(no='', name='칼바도스', color=CAL, soft=CAL_S, line='사과나무가 가장 많은 노르망디의 브랜디',
             desc='온화한 노르망디는 프랑스에서 사과나무가 가장 많은 곳. 넘치는 사과를 오래 두려고 술로 빚었고, 그 술을 증류한 첫 기록은 1553년. 19세기 말 필록세라로 포도밭이 무너지자 사과 브랜디를 찾는 사람이 늘면서 이름이 널리 알려짐.<br><br>'
                  '이름은 셋. 「칼바도스」는 증류기를 가리지 않아 전체 생산의 약 70%. 「페이 도주」는 코냑처럼 구리 솥에서 두 번, 약 29%. 「동프롱테」는 배를 30% 이상 넣고 연속 증류기로, 약 1%.'),
    ], cols=2))
    o.append(chart('같은 글자, 다른 햇수', ladder(['코냑', '아르마냑', '칼바도스']), '세 술 모두 가장 어린 원액의 최소 햇수',
                   '코냑 사양서(2025), 칼바도스 사양서(2021), 아르마냑 사무국(BNIA) 안내. 아르마냑도 2018년에 XO를 10년으로 올림. 칼바도스의 XO는 6년 그대로.'))
    o.append(chart('세 브랜디의 크기', hbar([
        ('코냑', 166, COG, '2024년 출하'), ('칼바도스', 8, CAL, '한 해 생산'), ('아르마냑', 2.7, ARM, '2023년 판매')], unit='', fmt=lambda v: f'{v:g}'),
        '단위 100만 병. 해와 세는 기준이 달라 크기만 견줌',
        '코냑은 더 스피리츠 비즈니스(2025. 2. 7.)가 옮긴 BNIC 수치, 칼바도스는 칼바도스 사무국(IDAC) 보도 자료(2019 파일, 날짜 없음), 아르마냑은 BNIA 설명회(르 주르날 뒤 제르, 2024. 5. 10.)의 프랑스 114만 + 수출 156만 병.'))
    o.append('</section>')

    # 06 세계의 브랜디
    o.append(sec('06', 'world', '세계의 브랜디: 무엇이 다른가',
                 '재료나 증류 횟수, 재우는 그릇 가운데 하나가 바뀔 때마다 새 이름이 생김. 헤레스는 <b>통</b>이, 페루의 피스코는 <b>통에 두지 않는 점</b>이, 그라파와 과일 브랜디는 <b>재료</b>가 코냑과 다름.'))
    o.append(cards([
        dict(no='', name='브랜디 데 헤레스', color=JER, soft=JER_S, line='셰리가 배어든 통에서 익힌 스페인 브랜디',
             desc='강화 와인 셰리의 고장 헤레스에서, 셰리를 담았던 참나무통에 재운 브랜디. 익히는 방식도 셰리와 같은 솔레라. 오래된 통에서 조금 덜어 병에 담고, 빈자리는 덜 묵은 통의 술로 채우는 방법.<br><br>'
                  '해가 계속 섞이므로 나이도 가장 어린 원액이 아니라 평균으로 셈. 「솔레라」 6개월 넘게, 「레세르바」 1년, 「그란 레세르바」 3년. 2026년부터는 12, 15, 18, 30년 이름도 생김.'),
        dict(no='', name='피스코', color=PIS, soft=PIS_S, line='두 나라가 제 이름이라 다투는 포도 브랜디',
             desc='페루의 피스코는 와인을 한 번만 증류하고 물도 타지 않음. 나무통 대신 유리나 스테인리스 그릇에서 3개월 이상 쉬게 해, 색이 없고 포도의 향이 그대로 남음. 병에 담는 도수는 38~48%.<br><br>'
                  '칠레의 피스코는 규칙이 다름. 도수에 따라 네 등급(30·35·40·43도)이고 나무통에서 익힌 것도 있음. 서로 제 이름이라 하니, 상대의 시장에서는 「포도 증류주」라는 이름으로 팔림.'),
        dict(no='', name='그라파와 마르', color=MARC, soft=MARC_S, line='와인을 짜고 남은 찌꺼기로 한 번 더',
             desc='와인을 짜낸 껍질과 씨에도 알코올과 향이 남아 있음. 이 찌꺼기를 통째로 증류한 술이 이탈리아의 그라파, 프랑스의 마르, 스페인의 오루호, 그리스의 치푸로.<br><br>'
                  '재료가 다르니 법도 따로 묶음. EU의 이름은 「포도 찌꺼기 증류주」, 미국의 이름은 찌꺼기를 뜻하는 말을 붙인 「포마스 브랜디」.'),
        dict(no='', name='과일 브랜디', color='#A23B4B', soft='#F7E8EA', line='체리와 자두, 배를 증류한 술',
             desc='체리의 키르슈, 자두의 슬리보비츠, 헝가리의 팔린카가 모두 과일 브랜디. 통에서 색을 얻는 칼바도스와 달리, 투명하게 내는 것은 프랑스 말로 「오드비」, 생명의 물이라 부름.<br><br>'
                  '「체리 브랜디」라고 적힌 병은 조심. EU에서는 체리를 증류한 술이 아니라, 증류주에 체리와 설탕을 더한 달콤한 리큐르의 이름.'),
    ], cols=2))
    o.append('</section>')

    # 07 법이 말하는 브랜디
    o.append(sec('07', 'law', '나라마다 다른 「브랜디」',
                 '같은 술도 나라를 건너면 갈래의 이름이 바뀜. 미국은 과실을 증류한 술을 <b>모두 브랜디</b>라 부르고, EU는 <b>재료마다</b> 이름을 나눔. 그래서 코냑은 미국에서는 브랜디, EU의 법에서는 「와인 증류주」.'))
    o.append(rules([
        ('EU의 「브랜디」', '와인 증류주에 도수가 더 높은 와인 증류액을 섞어도 되는 술. 섞는 몫은 알코올의 절반까지. 브랜디 데 헤레스가 이 갈래.'),
        ('한국의 「브랜디」', '과실주나 그 지게미를 증류해 나무통에 둔 술. 얼마나 두어야 하는지는 정하지 않음.'),
        ('「코냑」이라는 이름', 'EU도 미국도 샤랑트에서 만든 술에만 허락하는 이름. 자국 브랜디를 「코냑」이라 불러 온 아르메니아도 2032년까지 내려놓기로 함.'),
    ]))
    o.append(chart('네 가지 정의', table(
        ['', 'EU 와인 증류주(4번)', 'EU 브랜디(5번)', '미국 브랜디', '한국 브랜디'],
        [['근거', '규정 (EU) 2019/787 부속서 I', '같은 규정', '27 CFR 5.145', '주세법 별표 3. 다.'],
         ['원료', '포도주', '와인 증류주 + 고도 와인 증류액(알코올의 50%까지)', '과실의 발효즙·술덧·포도주, 그 찌꺼기', '과실주(과실주지게미 포함)'],
         ['증류 도수', '86% 미만', '덧넣는 증류액 94.8% 미만', '95% 미만', ''],
         ['숙성', '의무 없음', '1,000 L 이상 참나무 1년, 미만은 6개월', '포도 브랜디는 참나무 2년 미만이면 “미숙성” 표시', '나무통에 넣어 저장'],
         ['최소 도수', ('37.5%', 'n'), ('36%', 'n'), ('40%(병입)', 'n'), ''],
         ['단맛 상한', '1 L에 20 g', '1 L에 35 g', '', ''],
         ['코냑은', '여기에 속함', '아님', '포도 브랜디의 한 종류', '따로 분류 없음']], minw=780),
        '재료, 숙성, 도수를 나란히',
        'EU는 영국 정부 법령 사이트의 채택본과 EUR-Lex 조문(이후 개정은 확인하지 않음). 미국은 eCFR 현행 조문. 한국은 국가법령정보센터 별표 첨부 파일(개정일 표시 없음, 법률 제20618호 2025. 1. 1. 시행본인지는 확인하지 못함). '
        '한국 별표의 브랜디는 불휘발분 2도 미만. 빈 칸은 해당 문서가 정하지 않았거나 확인하지 못한 값.'))
    o.append(blend([
        ('EU 브랜디 · 와인 증류주', '“블렌드”는 같은 범주의 증류주끼리, 만드는 법·증류기·숙성 기간·산지의 작은 차이만 있는 술을 합치는 것. 나이 표시는 가장 어린 원액 기준',
         '향료 금지(전통 제법은 예외). 캐러멜은 색을 맞추는 데만. 단맛은 맛을 둥글게 하는 만큼만, 와인 증류주 1 L에 20 g, 브랜디 35 g 이하'),
        ('코냑', '나이와 성격이 다른 원액의 아상블라주(assemblage)가 코냑 만들기의 본래 방법',
         '캐러멜, 설탕과 태운 설탕, 참나무 조각을 뜨거운 물에 우린 「부아제」. 셋을 합쳐 진짜 도수와 도수계 눈금의 차이가 4% vol 이하'),
        ('한국', '', '시행령 별표 1은 브랜디에 주정(물 탄 주정 포함)을 섞고 당분·산분·조미료·향료·색소를 더하는 것을 허용'),
    ], 'EU 규정 2019/787(관보 원문의 3조 11항·7조·13조 6항, 부속서 4번·5번), 코냑 AOC 사양서(2025) B.10°, 주세법 시행령 별표 1(2024. 2. 29. 개정). 설탕이나 우린 물이 녹아 있으면 도수계가 실제보다 낮게 읽힘.'))
    o.append('</section>')

    # 08 역사
    o.append(sec('08', 'history', '코냑의 역사: 바다 건너에 팔리며 자란 술',
                 '처음부터 먼 나라에 팔려고 만든 술이라, 코냑의 역사는 <b>뱃길과 조약</b>을 따라 움직임. 이름이 알려질수록 그 <b>이름을 지키는 법</b>도 필요해짐.'))
    o.append(timeline([
        ('1643', '첫 상사 오지에', '농가의 원액을 모아 북유럽으로 보내던 상인들의 시작. 마르텔은 1715년, 헤네시는 1765년.'),
        ('19세기 중반', '통 대신 병', '회사마다 상표를 알리려고 통이 아니라 병에 담아 보내기 시작.'),
        ('1860', '영국과의 통상 조약', '가장 큰 손님과 자유 무역을 약속. 1879년까지 판매가 약 세 배로.'),
        ('1875 무렵', '필록세라', '포도밭 28만 ha가 4만여 ha로. 다시 심으며 위니 블랑의 시대로.'),
        ('1909~1938', '이름을 지키는 법', '1909년 산지의 경계, 1936년 원산지 통제 명칭(AOC), 1938년 여섯 크뤼.'),
        ('2025', '중국의 관세', '유럽 브랜디에 27.7~34.9%의 관세. 다시 무역이 코냑의 운명을 가름.'),
    ], COG))
    o.append('</section>')

    # 09 숫자
    o.append(sec('09', 'numbers', '숫자로 보는 코냑: 큰 시장 둘에 흔들리는 술',
                 '값으로 97%를 프랑스 밖에 파는 술이라, 큰 손님인 미국과 중국이 흔들리면 함께 흔들림. 2021년 2억 2,320만 병으로 기록을 세운 뒤 미국의 수요가 식고 중국이 관세를 매겨, <b>4년 만에 1억 4,100만 병</b>.'))
    o.append('<div class="br-two">' + chart('코냑 출하량', hbar([
        ('2021', 223.2, COG, '기록'), ('2022', 212.5, COG), ('2023', 165.3, tint(COG, .8), '−22.2%'), ('2024', 166, tint(COG, .8)), ('2025', 141, tint(COG, .65), '−15.1%')],
        unit='', maxv=240, fmt=lambda v: f'{v:g}' if v else ''),
        '단위 100만 병', '2021 더 스피리츠 비즈니스(2022. 1. 20.), 2022·2023 BNIC 보도 자료, 2024 더 스피리츠 비즈니스(2025. 2. 7.), 2025 저스트 드링크스(2026. 3. 5.). 97%는 2024년 금액, 그해 수출은 1억 6,130만 병(BNIC).')
             + chart('북미는 병 수, 극동은 값', hbar([
                 ('북미', 56.9, COG, '7억 3,730만 유로'), ('극동', 37.7, ARM, '8억 6,110만 유로'), ('유럽', 28.2, LAW, '3억 5,950만 유로')], unit='', fmt=lambda v: f'{v:g}'),
                 '2025년, 단위 100만 병', '한 병 평균이 북미는 약 13유로, 극동은 약 23유로. 병은 적어도 비싼 코냑이 팔리는 극동이 금액으로 앞섬. 저스트 드링크스(2026. 3. 5.)의 수치로 셈한 값.') + '</div>')
    o.append(chart('코냑 수출에서 미국의 몫', hbar([
        ('2022', 53, COG), ('2023', 35, tint(COG, .6)), ('2024', 41, tint(COG, .8))], unit='%', maxv=60),
        '병 수로 친 비율', '프랑스 농식품청 증류주 자료(2026). 줄었어도 병 수로는 여전히 1위.'))
    o.append(box('중국은 왜 관세를 매겼나', '중국은 유럽 브랜디가 너무 싸게 들어온다며 2024년 1월 조사를 시작해, 2025년 7월 5일부터 5년 동안 27.7~34.9%의 반덤핑 관세를 매김. 최저 가격을 지키기로 약속한 큰 회사들은 면제. '
                 '업계는 EU가 중국 전기차에 매긴 관세의 「부수적 피해」라 부름(RTE, 차이나 데일리, 저스트 드링크스 2025).'))
    o.append('</section>')

    # 10 마시는 법
    o.append(sec('10', 'drink', '마시는 법: 산지는 그대로, 세계는 칵테일로',
                 '산지에서는 향을 모으는 <b>튤립 잔</b>에 그대로 따르기를 권함. 그런데 세계에서 팔리는 코냑의 <b>80% 가까이는</b> 칵테일로 마심.'))
    o.append(rules([
        ('튤립 잔', '입구가 좁아 향이 달아나지 않는 잔. 그대로 마실 때.'),
        ('발룬 잔', '큰 볼을 손으로 감싸 천천히 데우면 향이 피어나는 잔.'),
        ('텀블러', '얼음과 섞을 거리를 넉넉히 넣는 잔. 온 더 록과 칵테일용.'),
        ('마시는 순서', '잔을 살살 돌려 향을 깨우고, 한 모금 뒤 음식 한 입, 다시 한 모금.'),
    ]))
    o.append(recipes([
        ('사이드카', 'Sidecar', '코냑 50 mL, 트리플 섹 20 mL, 레몬즙 20 mL, 셰이크', '코냑에 오렌지 리큐르의 단맛과 레몬의 신맛을 맞춘 칵테일. 1922년의 두 책은 런던의 바텐더 맥개리를, 1948년의 책은 1차 대전 때의 파리를 기원으로 적음(디퍼즈 가이드).'),
        ('사제락', 'Sazerac', '코냑 50 mL, 압생트 10 mL, 각설탕, 페이쇼 비터스 2대시', '이름부터 코냑. 미국 뉴올리언스에 들어온 코냑 「사제락 드 포르주」에서 온 이름. 필록세라로 코냑이 귀해진 1885년부터 라이 위스키를 대신 쓰면서, 지금은 라이 위스키 칵테일로 더 알려짐(사제락사).'),
        ('알렉산더', 'Alexander', '코냑 30 mL, 갈색 크렘 드 카카오 30 mL, 크림 30 mL, 육두구', '코냑에 초콜릿 향 리큐르와 크림을 더한 디저트 같은 칵테일. IBA 공식 칵테일.'),
        ('피스코 사워', 'Pisco Sour', '피스코 60 mL, 레몬즙 30 mL, 설탕 시럽 20 mL, 달걀흰자 1개, 셰이크', '리마에 온 미국인 빅터 모리스의 바(1916년 개업)가 이름을 알린 곳. 1903년 이전의 페루 레시피도 있음(디퍼즈 가이드).'),
    ]))
    o.append(box('코냑과 미국 힙합', '아프리카계 미국인이 코냑을 즐긴 역사는 100년이 넘음. 회사들은 1980년대 초부터 이들에게 광고를 냈고, 1994년 나스의 노래와 2001년 버스타 라임스의 「Pass the Courvoisier」에 코냑이 나오면서 판매가 크게 늘었다는 보도(NPR 2009). '
                 '1차 대전의 흑인 병사가 프랑스에서 코냑을 배워 왔다는 이야기는 사실이 아니라는 연구(더 컨버세이션 2023).'))
    o.append('</section>')

    # 11 이어서
    o.append(sec('11', 'next', '이어지는 이야기', f'{chap.YO}의 다른 주제와 이어지는 곳.'))
    o.append(nextcards([
        (sul_href, '01 · 술이란 무엇인가', '과일의 증류주', '거꾸로 선 나무에서 과일 줄기의 증류주. 와인을 증류하면 브랜디.', '#9A4A22'),
        (wine_href, '03 · 와인의 세계', '코냑의 원료 와인', '와인의 세계 프랑스 지도에서 “브랜디용 · 위니 블랑”으로 표시한 산지가 코냑.', '#7B1E3A'),
        (whisky_href, '04 · 위스키의 풍미', '참나무통의 형제', '곡물을 증류해 참나무통에서 재우는 위스키. 같은 통 숙성, 다른 원료.', '#9A5B2E'),
        (vodka_href, '09 · 보드카 전쟁', '통 숙성의 반대쪽 끝', '거의 숙성하지 않고 맑게 거르는 보드카. 통에서 나이를 먹는 브랜디와 반대쪽.', '#34598A'),
    ]))
    o.append('</section>')
    return ''.join(o)


SOURCES = [
    ('규정 (EU) 2019/787(EUR-Lex, 조문)', 'https://eur-lex.europa.eu/eli/reg/2019/787/oj/eng'),
    ('규정 (EU) 2019/787 부속서, 채택본(영국 정부 법령 사이트)', 'https://legislation.gov.uk/eur/2019/787/annexes/adopted'),
    ('규정 (EC) No 110/2008 부속서 III, 2019. 3. 20. 판', 'https://legislation.gov.uk/eur/2008/110/annex/III/2019-03-20'),
    ('미국 연방 규정 27 CFR 5.145 브랜디(eCFR)', 'https://www.ecfr.gov/current/title-27/chapter-I/subchapter-A/part-5/subpart-I/section-5.145'),
    ('국가법령정보센터, 주세법 [별표] 주류의 종류별 세부 내용', 'https://www.law.go.kr/LSW/flDownload.do?flSeq=136122141'),
    ('국가법령정보센터, 주세법 시행령 [별표 1]', 'https://www.law.go.kr/LSW/flDownload.do?flSeq=159647705'),
    ('코냑 AOC 사양서(2025. 2. 20. 장관령, 농업부 공보)', 'https://info.agriculture.gouv.fr/boagri/document_administratif-284a164d-0a60-4ccf-90c0-80c0ee8c2b5d/telechargement'),
    ('아르마냑 AOC 사양서(2025. 3. 27. 장관령, 농업부 공보)', 'https://info.agriculture.gouv.fr/boagri/document_administratif-22aec213-de3a-450a-b4bb-5d17b539e5a9/telechargement'),
    ('칼바도스 AOC 사양서(2021. 12. 17. 장관령, IDAC)', 'https://www.idac-aoc.fr/images/cdc/CDC_Calvados.pdf'),
    ('INAO, 코냑 핀 샹파뉴', 'https://www.inao.gouv.fr/node/39534/printable/pdf'),
    ('INAO, 칼바도스', 'https://www.inao.gouv.fr/node/6896/printable/pdf'),
    ('INAO, 칼바도스 페이 도주', 'https://www.inao.gouv.fr/node/6199/printable/pdf'),
    ('INAO, 칼바도스 동프롱테', 'https://www.inao.gouv.fr/node/6200/printable/pdf'),
    ('INAO 상품 검색(코냑)', 'https://www.inao.gouv.fr/en/product-search?page=216'),
    ('코냑 지리적 표시 기술 문서(호주 외교통상부 게시)', 'https://www.dfat.gov.au/sites/default/files/42s.docx'),
    ('프랑스 농식품청, 증류주 자료 2026', 'https://www.franceagrimer.fr/sites/default/files/2026-02/09_FICHE_FILIERE_SPIRITUEUX_2026.pdf'),
    ('브랜디 데 헤레스 지리적 표시 사양서(2024)', 'https://brandydejerez.es/wp-content/uploads/2024/12/Pliego-Brandy-de-Jerez-2024.03.26.pdf'),
    ('칠레 피스코 원산지 명칭 규정, 법령 제521호(SAG)', 'https://www.sag.cl/sites/default/files/decreto_ndeg_521.pdf'),
    ('같은 법령(WIPO Lex)', 'https://www.wipo.int/wipolex/es/text/489592'),
    ('WIPO Lex 기록 16352', 'https://www.wipo.int/wipolex/es/legislation/details/16352'),
    ('BNIC, Cognac in figures', 'https://cognac.fr/en/cognac-in-figures'),
    ('BNIC, A protected origin', 'https://www.cognac.fr/en/discover/a-unique-spirit/a-protected-origin/'),
    ('BNIC, Cognac grape varieties', 'https://www.cognac.fr/en/discover/the-cognac-region/cognac-grapes-varieties/'),
    ('BNIC, One culture, one history', 'https://www.cognac.fr/en/discover/a-unique-spirit/one-culture-une-histoire/'),
    ('BNIC, Cognac, an exceptional spirit', 'https://www.cognac.fr/en/discover/a-unique-spirit/exceptional-spirit/'),
    ('BNIC, Cognac crus', 'https://www.cognac.fr/en/discover/the-cognac-region/cognac-crus/'),
    ('BNIC, History of Cognac', 'https://www.cognac.fr/en/history-of-cognac/'),
    ('BNIC, Origin and production process', 'https://www.cognac.fr/en/discover/expertise/production/'),
    ('BNIC, How to taste Cognac', 'https://www.cognac.fr/en/tasting/the-art-of-tasting/how-to-taste-cognac/'),
    ('BNIC, La Part des Anges', 'https://www.cognac.fr/en/la-part-des-anges/la-part-des-anges/'),
    ('BNIC 보도 자료, 2022년 출하(2023. 1. 17.)', 'https://www.cognac.fr/en/press/cognac-after-a-few-exceptional-years-shipments-returned-to-normal-in-2022-and-growth-prospects-have-been-confirmed/'),
    ('코냑 관광청, The vineyards', 'https://destination-cognac.com/en/wine-tourism/the-vineyards'),
    ('BNIA, Hors d’Age and XO', 'https://www.armagnac.fr/learn-hors-d-age-and-xo'),
    ('BNIA, Understanding a label(2016. 1. 18.)', 'http://www.armagnac.fr/en/magazine/understanding-a-label/456/0/4'),
    ('IDAC, Three appellations, three terroirs', 'https://www.idac-aoc.fr/en/les-calvados/three-appellations-three-terroirs.html'),
    ('IDAC 보도 자료', 'https://www.idac-aoc.fr/images/espace-presse/dossiers-presse/DP_IDAC_2019.pdf'),
    ('Calvados 사무국, The history of Calvados', 'https://drinkcalvados.com/en/discover/the-history-of-calvados/'),
    ('La Maison du Whisky(판매점), 아르마냑 생산', 'https://www.whisky.fr/en/menu/blog/articles-armagnac/armagnac-production'),
    ('Cognac Expert, 도수와 obscuration', 'https://blog.cognac-expert.com/?p=60826'),
    ('ADEX, 피스코 기술 요건(2009. 4. 3.)', 'https://boletines.exportemos.pe/recursos/boletin/Pisco.pdf'),
    ('Martell, 역사', 'https://www.martell.com/en-us/the-house/history/'),
    ('Martell, 코냑 내는 법', 'https://www.martell.com/en/news/expertise-cognac/cognac-how-to-serve-cognac-properly/'),
    ('Rémy Cointreau, 레미 마르탱', 'https://www.remy-cointreau.com/en/brands/remy-martin/'),
    ('Sazerac Company, Our story', 'https://sazerac.com/our-company/our-story.html'),
    ('IBA, Sidecar', 'https://iba-world.com/iba-cocktail/sidecar/'),
    ('IBA, Sazerac', 'https://iba-world.com/iba-cocktail/sazerac/'),
    ('IBA, Alexander', 'https://iba-world.com/iba-cocktail/alexander/'),
    ('IBA, Pisco Sour', 'https://iba-world.com/iba-cocktail/pisco-sour/'),
    ('La Maison du Whisky(판매점), 코냑 생산', 'https://www.whisky.fr/en/menu/blog/articles-cognac/cognac-production'),
    ('메리엄웹스터, brandy', 'https://www.merriam-webster.com/dictionary/Brandy'),
    ('메리엄웹스터, cognac', 'https://merriam-webster.com/dictionary/cognac'),
    ('메리엄웹스터, eau-de-vie', 'https://www.merriam-webster.com/dictionary/eau-de-vie'),
    ('Decanter, The complete guide to Cognac(2022. 2. 8.)', 'https://www.decanter.com/spirits/decanters-complete-guide-to-cognac-441636/'),
    ('Difford’s Guide, Cognac region & sub regions', 'https://www.diffordsguide.com/encyclopedia/998/bws/cognac-region-and-sub-regions'),
    ('Difford’s Guide, Cognac quality & age classifications', 'https://www.diffordsguide.com/encyclopedia/1001/bws/cognac-quality-age-classifications'),
    ('Difford’s Guide, Sidecar', 'https://www.diffordsguide.com/cocktails/recipe/4791/sidecar-classic-spec'),
    ('Difford’s Guide, Pisco Sour', 'https://www.diffordsguide.com/cocktails/recipe/1563/pisco-sour'),
    ('The Drinks Business, XO 10년(2018. 1. 12.)', 'https://www.thedrinksbusiness.com/2018/01/xo-classification-rises-to-10-year-minimum/'),
    ('The Drinks Business, 아르마냑 XO 10년(2018. 4.)', 'https://www.thedrinksbusiness.com/2018/04/armagnac-xo-age-requirement-increased-to-10-years/'),
    ('The Spirits Business, 2024년 코냑 수출(2025. 2. 7.)', 'https://www.thespiritsbusiness.com/?p=865635'),
    ('The Spirits Business, 2021년 코냑 판매(2022. 1. 20.)', 'https://www.thespiritsbusiness.com/2022/01/cognac-sales-jump-31-in-2021'),
    ('Just Drinks, 2025년 코냑 수출(2026. 3. 5.)', 'https://www.just-drinks.com/newsletters/cognac-export-slide-2025'),
    ('Just Drinks, 중국의 EU 브랜디 관세(2025. 7. 4.)', 'https://www.just-drinks.com/news/china-confirms-duties-on-eu-brandy-some-companies-exempt/'),
    ('RTE, 중국 브랜디 관세(2025. 7. 4.)', 'https://www.rte.ie/news/business/2025/0704/1521834-china-brandy-duties'),
    ('China Daily, EU 브랜디 최종 판정(2025. 7. 4.)', 'https://www.chinadaily.com.cn/a/202507/04/WS6867a7bba31000e9a573a3e6.html'),
    ('RFE/RL, 아르메니아 브랜디와 “코냑”(2021. 6. 21.)', 'https://www.rferl.org/a/armenian-brandy-cognac/31314620.html'),
    ('JancisRobinson.com, 피스코 전쟁(2019. 3. 19.)', 'https://www.jancisrobinson.com/articles/pisco-war-no-end-in-sight'),
    ('El Peruano, 원산지 명칭 피스코(2026. 7. 27.)', 'https://elperuano.pe/noticia/301155-el-mejor-brindis-patrio-tiene-respaldo-legal-compra-pisco-con-denominacion-de-origen'),
    ('Andina, 피스코 포도 품종(2021. 7. 25.)', 'https://andina.pe/ingles/noticia-dia-nacional-del-pisco-conoce-los-tipos-uva-dan-vida-a-nuestro-destilado-bandera-854758.aspx'),
    ('Vinetur, 브랜디 데 헤레스 새 나이 이름(2026. 1. 14.)', 'https://www.vinetur.com/2026011494759/la-union-europea-unifica-el-grado-alcoholico-minimo-del-cava-y-regula-nuevas-categorias-de-brandy-de-jerez.html'),
    ('Le Journal du Gers, BNIA 설명회(2024. 5. 10.)', 'https://www.lejournaldugers.fr/article/75518-eauze-le-bnia-fait-le-point-sur-la-production-et-la-vente-darmagnac.pdf'),
    ('VinePair, 코냑의 네 큰 상사(2022. 3. 8.)', 'https://vinepair.com/articles/four-major-cognac-houses/'),
    ('NPR, 코냑과 랩 음악(2009. 1. 2.)', 'https://www.npr.org/2009/01/02/98943891/french-cognac-makers-get-a-boost-from-rap-music'),
    ('The Conversation, From Black GIs to Puff Daddy(2023. 7. 12.)', 'https://theconversation.com/from-black-gis-to-puff-daddy-how-african-americans-fell-in-love-with-cognac-208244'),
]

TOC = [('what', '큰 이름·작은 이름', PC), ('cognac', '코냑이 된 까닭', COG), ('make', '두 번 증류', '#B97A2A'), ('age', '나이 이름', OAK),
       ('france', '아르마냑·칼바도스', ARM), ('world', '세계의 브랜디', PIS), ('law', '나라마다 다른 이름', LAW), ('history', '역사', COG), ('numbers', '숫자', LAW), ('drink', '마시는 법', CAL),
       ('next', '이어서', INK2), ('sources', '출처', INK3)]

SEARCH = ('욧빠라테(SK YOPPALATTE LAB)의 열 번째 주제 브랜디와 코냑. brandy, cognac, brandewijn, 와인 증류주, EU 규정 2019/787 4번·5번 범주, 미국 27 CFR 5.145, 한국 주세법 브랜디, '
          '코냑 AOC, 샤랑트, 그랑드 샹파뉴, 프티트 샹파뉴, 보르드리, 팽 부아, 봉 부아, 위니 블랑, 샤랑트식 단식 증류기, 브루이, 본 쇼프, 73.7%, 3월 31일, 트롱세·리무쟁 참나무, '
          'VS, VSOP, 나폴레옹, XO 10년, XXO, 콩트, 천사의 몫, 아르마냑, 블랑슈, 칼바도스, 페이 도주, 동프롱테, 브랜디 데 헤레스 솔레라, 피스코 페루 칠레, 그라파, 마르, 키르슈, 슬리보비츠, 팔린카, '
          '오지에, 마르텔, 레미 마르탱, 헤네시, 쿠르부아지에, 필록세라, 중국 반덤핑 관세, 아르메니아 코냑, 사이드카, 사제락, 알렉산더, 피스코 사워, 튤립 잔.')


def build(home='../index.html', sul_href='../sul/index.html', whisky_href='../whisky/index.html', nihonshu_href='../nihonshu/index.html',
          vodka_href='../vodka/index.html', wine_href='../wine/index.html'):
    facts = [('9', '%', '원료가 되는 시고 묽은 와인의 도수'), ('2', '번', '구리 솥에서 증류하는 횟수'),
             ('2', '년', '참나무통에서 재우는 최소 기간'), ('141', '백만 병', '2025년에 내보낸 코냑')]
    return chap.page(key='brandy', no='10', title='브랜디와 코냑: 과실의 증류주', h1='브랜디와 <em>코냑</em>',
                     sub='브랜디는 과실을 발효해 증류한 술의 큰 이름, 코냑은 그 가운데 <b>프랑스 샤랑트</b>의 이름. 법이 말하는 브랜디, 코냑의 크뤼와 두 번 증류, VS·VSOP·XO 읽는 법, '
                         '아르마냑과 칼바도스, 헤레스·피스코·그라파, 역사와 숫자, 칵테일까지 정리.',
                     facts=facts, toc=TOC, body=body_html(sul_href, whisky_href, nihonshu_href, vodka_href, wine_href), sources=SOURCES,
                     src_lead='모두 직접 열어 본 자료. EU·미국·한국의 법령과 프랑스·스페인·칠레의 원산지 사양서를 먼저, 동업 단체(BNIC, BNIA, IDAC)와 회사, 사전과 언론은 그렇다고 밝혀 적음. '
                              '자료끼리 수치가 다른 곳은 둘 다 적음.',
                     search=SEARCH, colors=(PC, PS, PL, MARK), css=CSS)


def door(href):
    return chap.door(href, no='10', tag='BRANDY', title='브랜디와 코냑',
                     desc='모든 코냑은 브랜디, 모든 브랜디가 코냑은 아님. <b>샤랑트의 두 번 증류</b>와 참나무통, VS·VSOP·XO 읽는 법, 아르마냑과 칼바도스, 피스코와 그라파까지 정리.',
                     facts=[('9', '%', '원료 와인'), ('2', '번', '구리 솥 증류'), ('2', '년', '최소 숙성')],
                     keyline='튤립 잔과 참나무통, 청포도와 사과.', keys=[('코냑', COG), ('아르마냑', ARM), ('칼바도스', CAL)],
                     go='브랜디와 코냑으로', art=br_art(), colors=(PC, PS, PL))


ART_WORDS = ('포도', '참나무통')

NEXT = (PC, '과일 줄기 · 와인을 증류한 술', '브랜디와 코냑', '과실의 증류주 브랜디와 그 안의 코냑. 샤랑트의 두 번 증류, VS·VSOP·XO, 아르마냑과 칼바도스, 피스코와 그라파.')


if __name__ == '__main__':
    import os, sys
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(chap.HERE, '..', 'brandy', 'index.html')
    html = build()
    with open(out, 'w', encoding='utf-8') as f:
        f.write(html)
    print(out, f'{len(html.encode()) / 1024:.0f} KB')
