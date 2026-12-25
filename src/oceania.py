"""호주·뉴질랜드 — 두 나라 한눈에, 산지 지도, 품종, 대표 와인의 병 속."""
from lib import *

C = CINFO['oceania']['c']
AU, NZ = '#C8501A', '#2F7D4A'
OIV = 'https://www.oiv.int/sites/default/files/2026-05/OIV-State_of_the_World_Wine_Sector_in_2025.pdf'


# ── 대표 와인의 병 속: 무슨 포도로 어떻게 ─────────────────────
def au_inside():
    return inside_block('여러 산지를 섞은 그랜지, 한 밭의 힐 오브 그레이스', [
        dict(name='펜폴즈 그랜지', en='Penfolds Grange', place='사우스 오스트레일리아 · 여러 산지 블렌드',
             grapes=[('시라즈', 97), ('카베르네 소비뇽', 3)], basis='2019년산',
             facts=[('명성', '보르도를 다녀온 맥스 슈버트가 20년 넘게 가는 호주 와인을 만들려고 1951년 시작. 1957년 회사가 막았지만 몰래 이어 가, 1960년에 인정받음.'),
                    ('맛', '여러 산지에서 잘 익은 시라즈만 골라 섞고, 새 미국산 오크통에서 19개월. 진한 과일 맛에 통의 달콤한 향이 겹침.')]),
        dict(name='헨쉬키 힐 오브 그레이스', en='Henschke Hill of Grace', place='이든 밸리',
             grapes=[('시라즈', 100)], basis='2021년산',
             facts=[('명성', '단일 밭 와인이 드물던 1958년부터 한 밭으로 만든 시라즈. 이름은 밭 곁의 교회 그나덴베르크(은총의 언덕)에서.'),
                    ('맛', '접붙이지 않은 1860년대의 나무라 열매가 적은 대신 맛이 진함. 해발 400 m의 서늘함이 신선함을 지키고, 새 통은 13%만 써 그 맛을 덮지 않음.')]),
        dict(name='티렐스 배트 1 세미용', en="Tyrrell's Vat 1 Semillon", place='헌터 밸리', kind=WHITE,
             grapes=[('세미용', 100)], basis='2025년산 자료',
             facts=[('명성', '1963년에 시작해 호주에서 상을 가장 많이 받은 화이트. 좋은 해의 병은 20년 넘게 좋아짐.'),
                    ('맛', '습한 땅이라 일찍 따서 도수는 10.7%로 낮고 산도는 높음. 젊을 때는 레몬처럼 날카롭지만, 그 산도 덕에 병에서 오래 버티며 오크통 없이도 구운 빵과 견과 향이 생김.')]),
        dict(name='르윈 에스테이트 아트 시리즈 샤르도네', en='Leeuwin Estate Art Series Chardonnay', place='마거릿 리버', kind=WHITE,
             grapes=[('샤르도네', 100)], basis='2019년산',
             facts=[('명성', '1980년 첫 빈티지부터 이어진 마거릿 리버의 대표 샤르도네.'),
                    ('맛', '새 프랑스 오크통에서 발효하고 앙금을 저어 진하고 부드러움. 대신 신맛을 누그러뜨리는 젖산 발효를 막아 무겁지 않게 함.')]),
        dict(name='옐로우 테일 시라즈', en='[yellow tail] Shiraz', place='사우스 이스턴 오스트레일리아',
             facts=[('명성', '2001년에 나와 이듬해 미국에서 220만 상자. 6달러 안팎의 값과 왈라비 라벨, 마시기 쉬운 맛 덕분.'),
                    ('맛', '떫은맛을 줄이고 과일 맛을 앞세우며, 당도 1 L에 8 g쯤 남김. 여러 주의 포도를 두루 섞어 늘 비슷한 맛.')]),
    ], 3, '맛을 만드는 것은, 그랜지는 새 통, 힐 오브 그레이스는 늙은 나무, 헌터 세미용은 병 속의 시간.')


def nz_inside():
    return inside_block('스테인리스의 소비뇽 블랑, 통에서 발효하는 샤르도네', [
        dict(name='클라우디 베이 소비뇽 블랑', en='Cloudy Bay Sauvignon Blanc', place='말버러 · 와이라우 밸리', kind=WHITE,
             facts=[('명성', '1985년 첫 빈티지가 영국에서 인기를 얻어 말버러 소비뇽 블랑의 길을 엶.'),
                    ('맛', '거의 스테인리스 탱크에서만 발효해 열대 과일 향과 날카로운 산도를 지킴. 밭마다 따로 발효한 80개 원액에서 61개만 섞음(2025년산).')]),
        dict(name='쿠뮤 리버 마테스 빈야드 샤르도네', en="Kumeu River Maté's Vineyard Chardonnay", place='오클랜드 · 쿠뮤', kind=WHITE,
             grapes=[('샤르도네', 100)], basis='수입사 자료',
             facts=[('명성', '라벨을 가린 런던 와인상의 시음에서 부르고뉴와 네 번 겨뤄 세 번 1위, 한 번 공동 1위.'),
                    ('맛', '부르고뉴처럼 송이째 짜서 오크통에서 발효. 젖산 발효를 끝까지 해 신맛이 둥글고, 새 통은 30%뿐이라 나무 향이 앞서지 않음.')]),
        dict(name='펠튼 로드 블록 5 피노 누아', en='Felton Road Block 5 Pinot Noir', place='센트럴 오타고 · 배넉번',
             facts=[('명성', '남쪽 끝 산지 센트럴 오타고의 피노 누아. 남반구라 볕이 드는 북향 비탈의 한 구획만 따로 담음.'),
                    ('맛', '송이의 20%를 줄기째 넣고 23일 우려 짜임새를 얻음. 새 통은 30%만 쓰고 거르지 않아 포도의 결을 남김.')]),
        dict(name='테 마타 콜레인', en='Te Mata Estate Coleraine', place='호크스 베이',
             grapes=[('카베르네 소비뇽', 84), ('메를로', 13), ('카베르네 프랑', 3)], basis='2022년산',
             facts=[('명성', '소비뇽 블랑의 나라에서 카베르네로 이름을 얻은 레드. 1892년에 처음 심은 언덕의 밭.'),
                    ('맛', '따뜻한 편인 호크스 베이라 카베르네 소비뇽도 익음. 껍질과 오래 우리고 대부분 새 오크통에서 17개월을 두어 단단한 맛.')]),
    ], 4)


# ── 01 두 나라 한눈에 ─────────────────────────────────────
def overview():
    o = ['<div class="g2">']
    for a, g, en, ko, col, line in (('australia', 'australia', 'AUSTRALIA', '호주', AU, '시라즈 · 품종 이름을 내건 라벨'),
                                    ('nz', 'newzealand', 'NEW ZEALAND', '뉴질랜드', NZ, '말버러 소비뇽 블랑')):
        o.append(f'<a class="tile ct" href="#{a}" style="--pc:{col}"><span><b>{en}</b><strong>{ko}</strong><p>{line}</p></span>{sil(g, col, 54)}</a>')
    o.append('</div>')
    two = lambda au, nz, **kw: hbar([('호주', au, AU), ('뉴질랜드', nz, NZ)], lw='4.9em', **kw)
    o.append('<div class="g3">' + chart('생산량', two(1130, 370, fmt=lambda v: f'{v:,}'), '2025 · 만 hl', '')
             + chart('수출량', two(610, 310), '2025 · 만 hl', '뉴질랜드는 370만 hl를 만들어 310만 hl를 수출.')
             + chart('수출액', two(13.0, 11.0, d=1), '2025 · 억 유로', '1 L의 값으로 나누면 뉴질랜드 약 3.5유로, 호주 약 2.1유로.') + '</div>')
    return ''.join(o)


# ── 02 호주 ───────────────────────────────────────────────
def au_map():
    m = GEO['australia']
    fills = {'South Australia': '#D9793F', 'New South Wales': '#EBB08C', 'Victoria': '#EBB08C', 'Western Australia': '#F3D2BC', 'Tasmania': '#F3D2BC',
             'Australian Capital Territory': '#EBB08C'}
    names = [('Western Australia', '웨스턴오스트레일리아', (0, -10), 10.5), ('South Australia', '사우스오스트레일리아', (0, -34), 10.5), ('New South Wales', '뉴사우스웨일스', (-6, -18), 10.5),
             ('Victoria', '빅토리아', (-10, 2), 10), ('Queensland', '퀸즐랜드', (0, 0), 10), ('Northern Territory', '노던 준주', (0, 0), 10), ('Tasmania', '태즈메이니아', (30, 16), 10)]
    ex = ''.join(T(m['admin'][k]['c'][0] + dx, m['admin'][k]['c'][1] + dy, ko, sz, 700 if k in fills else 500, INK if k in fills else INK3, 'middle') for k, ko, (dx, dy), sz in names)
    P = [(1, (138.95, -34.53), 14, -4, '바로사 밸리', '시라즈 · 1840년대에 심은 나무'), (2, (138.60, -33.83), -4, -14, '클레어 밸리 · 이든 밸리', '드라이 리슬링 · 서늘한 언덕'),
         (3, (138.55, -35.22), -14, 6, '매클래런 베일', '시라즈, 그르나슈'), (4, (140.83, -37.29), 4, 14, '쿠나와라', '카베르네 소비뇽 · 석회암 위의 붉은 흙'),
         (5, (151.30, -32.80), 12, -6, '헌터 밸리', '세미용 · 일찍 따서 오래 익히는 화이트'), (6, (145.50, -37.70), 6, 14, '야라 밸리', '피노 누아, 샤르도네'),
         (7, (115.07, -33.95), -4, -14, '마거릿 리버', '카베르네 소비뇽, 샤르도네'), (8, (147.10, -42.00), -16, 0, '태즈메이니아', '스파클링, 피노 누아')]
    svg = gmap('australia', admin=fills, admin_stroke='#fff', marks=[(n, INK, ll, dx, dy) for n, ll, dx, dy, _, _ in P],
               extra=ex + ''.join(mapdot('australia', *ll) for _, ll, _, _, _, _ in P),
               aria='호주 와인 산지 지도. 산지는 남쪽 해안을 따라 분포하고 사우스오스트레일리아주가 수확량의 절반 가까이를 차지.')
    side = numlist([(n, AU, name, sub) for n, _, _, _, name, sub in P])
    return mapbox(svg, side, below='<p class="note">산지는 서늘한 남쪽 해안에 집중. 사우스오스트레일리아주 한 곳이 2025년 수확량의 48%.</p>')


def australia():
    b = [sec('02', 'australia', '호주 — 시라즈와 품종 라벨', '산지 이름 대신 품종 이름을 크게 적는 라벨을 세계에 퍼뜨린 나라.')]
    b.append(au_map())
    cr = [('시라즈', 23, RED), ('샤르도네', 18, WHITE), ('카베르네 소비뇽', 14, '#9A3B55'), ('소비뇽 블랑', 7, '#D0B55A'), ('피노 그리', 6, '#E3D28F'), ('메를로', 5, '#B56A7C'), ('그 밖', 27, '#D8D3C6')]
    b.append('<div class="g2">'
             + chart('수확한 포도의 품종', share(cr), '2025 · 157만 t 가운데 %', '시라즈, 샤르도네, 카베르네 소비뇽 셋이 절반을 넘음. 모두 프랑스에서 건너온 품종.')
             + chart('라벨에 적으려면', hbar([('품종', 85, AU), ('빈티지', 85, AU), ('산지(GI)', 85, AU)], unit='%', maxv=100, lw='6em'), '그 포도가 최소 몇 %인가',
                     '나머지 15%는 달라도 되므로, 「시라즈」 병에 다른 포도가 조금 섞일 수 있음.')
             + '</div>')
    b.append(au_inside())
    b.append('</section>')
    return ''.join(b)


# ── 03 뉴질랜드 ───────────────────────────────────────────
def nz_map():
    P = [(1, (173.85, -41.52), 14, 2, '말버러', 30469), (2, (176.85, -39.60), 14, 0, '호크스 베이', 4605), (3, (169.30, -45.03), 14, 0, '센트럴 오타고', 2106),
         (4, (172.75, -43.05), 14, 4, '노스 캔터베리', 1497), (5, (177.95, -38.65), 6, -14, '기즈번', 1265), (6, (175.46, -41.22), 14, 4, '와이라라파', 1122),
         (7, (173.10, -41.33), -14, -4, '넬슨', 1059)]
    svg = gmap('newzealand', marks=[(n, INK, ll, dx, dy) for n, ll, dx, dy, _, _ in P],
               labels=[(175.6, -38.2, '북섬', dict(size=11, weight=500, fill=INK3, anchor='middle', halo=False)),
                       (170.6, -43.9, '남섬', dict(size=11, weight=500, fill=INK3, anchor='middle', halo=False))],
               extra=''.join(mapdot('newzealand', *ll, NZ) for _, ll, _, _, _, _ in P),
               aria='뉴질랜드 와인 산지 지도. 남섬 북쪽 끝 말버러에 포도밭의 72%가 집중.')
    bars = hbar([(f'{n} {name}', ha, NZ if n == 1 else '#7FB392') for n, _, _, _, name, ha in P] + [('그 밖의 산지', 397, '#C9CEC4')], lw='9.5em', fmt=lambda v: f'{v:,}')
    side = (chart('산지별 포도밭', bars, '2025 · ha', '전체 42,520 ha 가운데 말버러가 72%. 그 밖의 산지는 오클랜드 258 ha 등.')
            + chart('소비뇽 블랑의 비중', share([('소비뇽 블랑', 67.5, WHITE), ('그 밖의 품종', 32.5, '#D8D3C6')], d=1), '포도밭 · %',
                    '둘째는 피노 누아. 남위 45도의 센트럴 오타고가 이름난 산지.'))
    return mapbox(svg, side, cls='tall', below='<p class="note">New Zealand Winegrowers 2025. 번호 위치는 대략의 표시.</p>')


def nz():
    b = [sec('03', 'nz', '뉴질랜드 — 말버러 소비뇽 블랑', '서늘하지만 해가 길어 포도가 천천히 익는 땅.')]
    b.append(nz_map())
    b.append('<div class="g3">' + tile('1973', '말버러의 시작', '보리와 목초의 땅에 처음 크게 심은 해. 와인 회사 몬태나의 프랭크 유키치가 이사회 몰래 사들인 농지 1,600 ha가 반세기 만에 간판 산지.', NZ)
             + tile('TASTE · 맛', '풀과 열대 과일', '풀 향은 덜 익을 때, 자몽과 패션프루트 향은 익은 뒤에 남.', NZ)
             + tile('CLOSURE · 마개', '스크루캡', '대부분의 병이 돌려 따는 마개. 신선한 향을 지킴.', NZ) + '</div>')
    b.append(nz_inside())
    b.append('</section>')
    return ''.join(b)


def build():
    body = (sec('01', 'overview', '두 나라 한눈에', '나라 이름을 누르면 그 나라로 이동.') + overview() + '</section>'
            + australia() + nz())
    return page(
        key='oceania', title='호주·뉴질랜드 와인 — 와인의 세계',
        search='호주와 뉴질랜드의 와인 산지 지도, 생산량과 수출액 비교, 바로사 밸리 시라즈와 헌터 밸리 세미용, 말버러 소비뇽 블랑과 센트럴 오타고 피노 누아, 품종 이름을 내건 라벨과 85% 기준을 지도와 도표로 정리. '
               '그랜지, 힐 오브 그레이스, 클라우디 베이, 콜레인 등 대표 와인 아홉 병의 품종과 만드는 법.',
        kicker=kicker('oceania'), h1='태즈먼해의 두 나라<br><em>호주·뉴질랜드</em>',
        sub='<b>호주는 시라즈를 앞세워 여러 산지와 품종을 폭넓게, 뉴질랜드는 말버러의 소비뇽 블랑에 집중.</b> '
            '산지 지도와 품종, 대표 와인 아홉 병의 속을 나라별로 정리.',
        facts=[('1,130', '만 hl', '호주의 2025년 생산량. 뉴질랜드는 370만 hl.'), ('48', '%', '호주 수확량에서 사우스오스트레일리아주가 차지하는 비율.'),
               ('67.5', '%', '뉴질랜드 포도밭에서 소비뇽 블랑이 차지하는 비율.'), ('72', '%', '뉴질랜드 포도밭에서 말버러가 차지하는 비율.')],
        toc=[('overview', '한눈에', C), ('australia', '호주', AU), ('nz', '뉴질랜드', NZ)],
        body=body,
        sources=[
            ('OIV, State of the World Wine Sector in 2025: 생산·수출', OIV),
            ('Wine Australia, National Vintage Report 2025: 수확량·품종·산지 표시', 'https://www.wineaustralia.com/'),
            ('New Zealand Winegrowers, Annual Report 2025: 산지별 면적·품종', 'https://www.nzwine.com/'),
            ('Penfolds, The Story of Grange: 1951년 첫 실험작, 시라즈', 'https://www.penfolds.com/en/about-us/the-story-of-grange.html'),
            ('Henschke, Hill of Grace: 이든 밸리, 첫 빈티지 1958', 'https://www.henschke.com.au/vineyards/hill-of-grace'),
            ("Tyrrell's, History: 1963년 첫 Vat 1 세미용", 'https://www.tyrrells.com.au/family/history'),
            ('Decanter, Leeuwin Estate 기사: 1980년 아트 시리즈 샤르도네', 'https://www.decanter.com/features/title-246195/'),
            ('Casella Family Brands, Our Story: 2001년 [yellow tail] 출시', 'https://www.casellafamilybrands.com/our-story/'),
            ('Cloudy Bay, 40 Years in the Making: 1985년 첫 소비뇽 블랑', 'https://www.cloudybay.com/en-ww/journal/40-years-making'),
            ('Kumeu River, People, Place, Story: 브라이코비치 가문과 샤르도네', 'https://kumeuriver.co.nz/pages/people-place-story'),
            ('Wine Companion(winecompanion.com.au), Felton Road: 배넉번, 피노 누아, 1991년 설립', 'https://winecompanion.com.au/wineries/new-zealand/bannockburn/felton-road'),
            ('Te Mata Estate, Coleraine: 1982년 첫 시판 빈티지', 'https://www.temata.co.nz/coleraine-a-new-era/'),
            ('Penfolds, 그랜지 2019 자료: 시라즈 97%, 새 미국 오크 19개월', 'https://www.penfolds.com/on/demandware.static/-/Sites-twe-master-catalog/default/dwbe8c5500/tasting-notes/Penfolds%202023/PEN%202019%20Grange%20Shz%20Tasting%20Note.pdf'),
            ('Henschke, 힐 오브 그레이스 2021: 시라즈 100%, 18개월, 새 통 13%', 'https://www.henschke.com.au/products/2021-hill-of-grace'),
            ("Tyrrell's, 2025년 화이트 출시: 배트 1의 밭, 수확일, 양조", 'https://www.tyrrells.com.au/private-bin-2025-white-release'),
            ("Decanter, 티렐스 배트 1 세미용 1994: 세미용 100%, 병 숙성", 'https://www.decanter.com/learn/wine-legend-tyrrells-vat-1-semillon-1994-297945/'),
            ('Leeuwin Estate, 아트 시리즈 샤르도네 2019 자료: 새 프랑스 오크 발효, 11개월', 'https://leeuwinestate.com.au/wp-content/uploads/2022/02/2019-Art-Series-Chardonnay-Technical-and-Tasting-Notes.pdf'),
            ('Decanter, 르윈 에스테이트 아트 시리즈 샤르도네: 젖산 발효 차단', 'https://www.decanter.com/premium/leeuwin-estate-art-series-chardonnay-413228'),
            ('[yellow tail], 자주 묻는 질문: 영양 성분표(당, 도수)', 'https://yellowtailwine.com/faqs'),
            ('Cloudy Bay, 소비뇽 블랑 2024 자료: 스테인리스 중심, 오크 약 1.5%', 'https://www.cloudybay.com/drupal/sites/default/files/2025-02/Kat_selection_tasting_notes.pdf'),
            ('Cloudy Bay, 소비뇽 블랑 2020 자료: 와이라우 밸리, 오크 약 4%', 'https://www.cloudybay.com/drupal/sites/default/files/2022-12/Cloudy-Bay_Tasting-Note_Sauvignon-Blanc-2020_Landscape.pdf'),
            ('Cloudy Bay, 소비뇽 블랑 2025: 80개 원액 가운데 61개', 'https://www.cloudybay.com/en-ww/journal/sauvignon-blanc-2025-patience-rewarded'),
            ("Kumeu River, 마테스 빈야드 샤르도네: 1990년 식재, 양조 방식", 'https://kumeuriver.co.nz/products/kumeu-river-mates-vineyard-chardonnay'),
            ("Kumeu River 수입사 자료, 마테스 빈야드 2025: 멘도사 클론, 2.5 ha, 새 통 30%", 'https://images.salsify.com/images/o67xdnytlgb1kbqflcao/KR_2025_Mates_Vineyard_Chardonnay_FS.pdf'),
            ('Skurnik(미국 수입사), 펠튼 로드 블록 5 피노 누아: 송이째 20%, 16개월', 'https://www.skurnik.com/sku/pinot-noir-block-5-felton-road-4/'),
            ('Te Mata Estate, 콜레인 2022 자료: 84·13·3, 17개월', 'https://www.temata.co.nz/wp-content/uploads/2024/02/22COL-1.pdf'),
            ('Decanter, 펜폴즈 그랜지 1955: 1950년 보르도, 1957년의 중단과 몰래 만든 빈티지, 여러 산지의 블렌드', 'https://www.decanter.com/learn/wine-legend-penfolds-grange-1955-374462/'),
            ('The World of Fine Wine, 힐 오브 그레이스: 교회에서 온 이름, 단일 밭, 제 뿌리의 고목', 'https://worldoffinewine.com/uncategorized/henschke-hill-of-grace-19582008-4210507'),
            ('The Wine Society, 호주의 고목: 검역으로 막은 필록세라, 늙은 나무의 맛', 'https://www.thewinesociety.com/discover/explore/regional-guides/ancestor-vines-australias-precious-heritage/'),
            ('Decanter, 헌터 밸리 세미용이 오래 가는 까닭: 이른 수확, 낮은 도수, 높은 산도', 'https://www.decanter.com/wine/new-south-wales/a-sense-of-place-a-taste-of-time-why-hunter-valley-semillon-ages-so-well/'),
            ('VinePair, 옐로우 테일: 값, 라벨, 맛의 설계, 판매량', 'https://vinepair.com/wine-blog/how-yellow-tail-gave-america-australian-wine'),
            ('위키백과(영어), 쿠나와라: 석회암 위의 테라 로사', 'https://en.wikipedia.org/wiki/Coonawarra_wine_region'),
            ('Wine With Seth, 말버러 소비뇽 블랑: 1973년의 식재, 일조와 일교차', 'https://www.winewithseth.com/winewiki/marlborough-sauvignon-blanc/'),
            ('Jancis Robinson, 소비뇽 블랑의 풀 향과 열대 과일 향', 'https://www.jancisrobinson.com/articles/sauvignon-methoxypyrazines-v-thiols'),
            ('Decanter, 클라우디 베이 40년: 영국에서의 성공과 말버러', 'https://www.decanter.com/premium/cloudy-bay-at-40-raising-a-glass-to-a-game-changer-558089'),
            ('Decanter, 쿠뮤 리버와 부르고뉴의 블라인드 시음', 'https://www.decanter.com/wine-news/opinion/the-editors-blog/kumeu-river-versus-burgundy-chardonnay-259717/'),
        ],
        pager=country_pager('oceania'))
