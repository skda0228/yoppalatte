"""호주·뉴질랜드 — 두 나라 한눈에, 산지 지도, 품종, 대표 와인의 병 속."""
from lib import *

C = CINFO['oceania']['c']
AU, NZ = '#C8501A', '#2F7D4A'
OIV = 'https://www.oiv.int/sites/default/files/2026-05/OIV-State_of_the_World_Wine_Sector_in_2025.pdf'


# ── 대표 와인의 병 속: 무슨 포도로 어떻게 ─────────────────────
def au_inside():
    return inside_block('여러 산지를 섞는 그랜지, 한 밭의 힐 오브 그레이스', [
        dict(name='펜폴즈 그랜지', en='Penfolds Grange', place='사우스 오스트레일리아 · 여러 산지 블렌드',
             grapes=[('시라즈', 97), ('카베르네 소비뇽', 3)], basis='2019년산. 2020년산도 같은 비율',
             facts=[('밭', '한 밭이 아니라 여러 산지의 포도를 블렌딩. 2019년산은 바로사 밸리, 매클래런 베일, 쿠나와라, 클레어 밸리'),
                    ('숙성', '새 미국산 오크통(호그스헤드) 100%에서 19개월'),
                    ('연혁', '1951년 실험작부터 빠짐없이 생산. 도수 14.5%')]),
        dict(name='헨쉬키 힐 오브 그레이스', en='Henschke Hill of Grace', place='이든 밸리',
             grapes=[('시라즈', 100)], basis='2021년산 자료',
             facts=[('밭', '해발 400 m, 8 ha 가운데 시라즈 4 ha. 가장 오래된 나무는 1860년대 식재, 모두 제 뿌리. 물을 대지 않고 유기농·바이오다이내믹'),
                    ('양조', '가장 오래된 여섯 구획만 사용. 손 수확, 위가 열린 전통 발효조'),
                    ('숙성', '호그스헤드 통에서 18개월. 새 통은 13%뿐, 프랑스 오크 84%와 미국 오크 16%')]),
        dict(name='티렐스 배트 1 세미용', en="Tyrrell's Vat 1 Semillon", place='헌터 밸리', kind=WHITE,
             grapes=[('세미용', 100)], basis='Decanter(1994년산). 생산자의 2025년산 자료도 세미용만 표기',
             facts=[('밭', '쇼트 플랫 밭 중심. 가장 오래된 나무는 1923년 식재'),
                    ('양조', '2025년은 1월 11~17일에 손 수확. 살짝 눌러 흘러나온 즙만 스테인리스 탱크에서 낮은 온도로 발효, 앙금 위 6주쯤'),
                    ('특징', '도수 10.7%의 가벼운 와인. 오크통 없이 병에서 여러 해 묵혀 출시(Decanter)')]),
        dict(name='르윈 에스테이트 아트 시리즈 샤르도네', en='Leeuwin Estate Art Series Chardonnay', place='마거릿 리버', kind=WHITE,
             grapes=[('샤르도네', 100)], basis='2019년산 자료',
             facts=[('포도', '진 진(Gin Gin) 클론'),
                    ('양조', '즙 전부를 새 프랑스 오크통에서 발효, 앙금을 자주 저음. 2006년부터 젖산 발효 차단(Decanter)'),
                    ('숙성', '통에서 11개월. 2020년 8월 병입, 2022년 4월 출시. 도수 13.5%')]),
        dict(name='옐로우 테일 시라즈', en='[yellow tail] Shiraz', place='사우스 이스턴 오스트레일리아',
             facts=[('포도', '시라즈. 비율 미공개, 품종 표기 기준은 85%'),
                    ('산지', '한 지역이 아니라 여러 주에 걸친 넓은 산지 표기'),
                    ('맛', '당 100 mL당 0.8 g, 리터로는 8 g쯤. 도수 13.5%(2023년산 기준)')]),
    ], 3, '그랜지는 새 미국 오크통 100%, 힐 오브 그레이스는 대부분 쓰던 통. 헌터 세미용은 오크통 없이 병 숙성으로 맛을 만드는 와인.')


def nz_inside():
    return inside_block('스테인리스의 소비뇽 블랑, 통에서 발효하는 샤르도네', [
        dict(name='클라우디 베이 소비뇽 블랑', en='Cloudy Bay Sauvignon Blanc', place='말버러 · 와이라우 밸리', kind=WHITE,
             facts=[('포도', '소비뇽 블랑. 자료에 비율 표기는 없음'),
                    ('밭', '와이라우 밸리 바닥의 물 잘 빠지는 자갈밭'),
                    ('양조', '대부분 스테인리스 탱크. 큰 오크 발효조에서 더 따뜻하게 발효한 몫은 약 1.5%(2024년산), 2020년산은 약 4%. 일부는 야생 효모'),
                    ('블렌딩', '밭마다 따로 발효한 뒤 선별. 2025년산은 80개 원액 가운데 61개 사용')]),
        dict(name='쿠뮤 리버 마테스 빈야드 샤르도네', en="Kumeu River Maté's Vineyard Chardonnay", place='오클랜드 · 쿠뮤', kind=WHITE,
             grapes=[('샤르도네', 100)], basis='멘도사 클론만 심은 밭(미국 수입사 자료)',
             facts=[('밭', '2.5 ha. 1990년 샤르도네로 다시 식재, 1993년 첫 수확'),
                    ('양조', '손 수확, 송이째 압착. 프랑스 오크통에서 토착 효모로 발효, 젖산 발효 100%'),
                    ('숙성', '통에서 11개월, 새 통 30%(수입사 자료)')]),
        dict(name='펠튼 로드 블록 5 피노 누아', en='Felton Road Block 5 Pinot Noir', place='센트럴 오타고 · 배넉번',
             facts=[('포도', '피노 누아'),
                    ('밭', '엘름스 밭의 북향 완경사, 1993년 식재. 바이오다이내믹 인증'),
                    ('양조', '송이째 20%, 토착 효모, 껍질과 23일. 중력으로만 옮기는 양조장(2024년산, 미국 수입사 자료)'),
                    ('숙성', '프랑스 오크통 16개월, 새 통 30%. 청징과 여과 없음')]),
        dict(name='테 마타 콜레인', en='Te Mata Estate Coleraine', place='호크스 베이',
             grapes=[('카베르네 소비뇽', 84), ('메를로', 13), ('카베르네 프랑', 3)], basis='2022년산 블렌드',
             facts=[('밭', '1892년에 처음 심은 해블록 힐스의 여러 구획. 1989년부터 여러 구획의 블렌드'),
                    ('양조', '3월 12일~4월 1일 손 수확. 줄기를 떼고 따뜻하게 눌러 주며 발효, 껍질과 오래 우림'),
                    ('숙성', '대부분 새 프랑스 오크통에서 17개월. 도수 13.5%')]),
    ], 4)


# ── 01 두 나라 한눈에 ─────────────────────────────────────
def overview():
    o = ['<div class="g2">']
    for a, g, en, ko, col, line in (('australia', 'australia', 'AUSTRALIA', '호주', AU, '시라즈 · 품종 이름을 내건 라벨'),
                                    ('nz', 'newzealand', 'NEW ZEALAND', '뉴질랜드', NZ, '말버러 소비뇽 블랑')):
        o.append(f'<a class="tile ct" href="#{a}" style="--pc:{col}"><span><b>{en}</b><strong>{ko}</strong><p>{line}</p></span>{sil(g, col, 54)}</a>')
    o.append('</div>')
    two = lambda au, nz, **kw: hbar([('호주', au, AU), ('뉴질랜드', nz, NZ)], lw='4.9em', **kw)
    o.append('<div class="g3">' + chart('생산량', two(1130, 370, fmt=lambda v: f'{v:,}'), '2025 · 만 hl', '두 나라를 합쳐 1,500만 hl.')
             + chart('수출량', two(610, 310), '2025 · 만 hl', '뉴질랜드는 만든 와인의 대부분을 수출.')
             + chart('수출액', two(13.0, 11.0, d=1), '2025 · 억 유로', '뉴질랜드는 호주의 3분의 1을 만들지만 수출액은 호주의 85%쯤.') + '</div>')
    return ''.join(o)


# ── 02 호주 ───────────────────────────────────────────────
def au_map():
    m = GEO['australia']
    fills = {'South Australia': '#D9793F', 'New South Wales': '#EBB08C', 'Victoria': '#EBB08C', 'Western Australia': '#F3D2BC', 'Tasmania': '#F3D2BC',
             'Australian Capital Territory': '#EBB08C'}
    names = [('Western Australia', '웨스턴오스트레일리아', (0, -10), 10.5), ('South Australia', '사우스오스트레일리아', (0, -34), 10.5), ('New South Wales', '뉴사우스웨일스', (-6, -18), 10.5),
             ('Victoria', '빅토리아', (-10, 2), 10), ('Queensland', '퀸즐랜드', (0, 0), 10), ('Northern Territory', '노던 준주', (0, 0), 10), ('Tasmania', '태즈메이니아', (30, 16), 10)]
    ex = ''.join(T(m['admin'][k]['c'][0] + dx, m['admin'][k]['c'][1] + dy, ko, sz, 700 if k in fills else 500, INK if k in fills else INK3, 'middle') for k, ko, (dx, dy), sz in names)
    P = [(1, (138.95, -34.53), 14, -4, '바로사 밸리', '시라즈 · 1840년대에 심은 나무가 남아 있음'), (2, (138.60, -33.83), -4, -14, '클레어 밸리 · 이든 밸리', '드라이 리슬링'),
         (3, (138.55, -35.22), -14, 6, '매클래런 베일', '시라즈, 그르나슈'), (4, (140.83, -37.29), 4, 14, '쿠나와라', '카베르네 소비뇽 · 붉은 흙 테라 로사'),
         (5, (151.30, -32.80), 12, -6, '헌터 밸리', '세미용 · 오래 익히는 화이트'), (6, (145.50, -37.70), 6, 14, '야라 밸리', '피노 누아, 샤르도네'),
         (7, (115.07, -33.95), -4, -14, '마거릿 리버', '카베르네 소비뇽, 샤르도네'), (8, (147.10, -42.00), -16, 0, '태즈메이니아', '스파클링, 피노 누아')]
    svg = gmap('australia', admin=fills, admin_stroke='#fff', marks=[(n, INK, ll, dx, dy) for n, ll, dx, dy, _, _ in P],
               extra=ex + ''.join(mapdot('australia', *ll) for _, ll, _, _, _, _ in P),
               aria='호주 와인 산지 지도. 산지는 남쪽 해안을 따라 분포하고 사우스오스트레일리아주가 수확량의 절반 가까이를 차지.')
    side = numlist([(n, AU, name, sub) for n, _, _, _, name, sub in P])
    return mapbox(svg, side, below='<p class="note">산지는 서늘한 남쪽 해안에 집중. 사우스오스트레일리아주가 2025년 수확량의 48%를 차지. 법정 산지 표시(GI)는 65곳. Wine Australia.</p>')


def australia():
    b = [sec('02', 'australia', '호주 — 시라즈와 품종 라벨', '유럽처럼 산지 이름이 아니라 품종 이름을 크게 적는 라벨을 세계에 퍼뜨린 나라. 산지마다 잘하는 품종이 뚜렷함.')]
    b.append(au_map())
    cr = [('시라즈', 23, RED), ('샤르도네', 18, WHITE), ('카베르네 소비뇽', 14, '#9A3B55'), ('소비뇽 블랑', 7, '#D0B55A'), ('피노 그리', 6, '#E3D28F'), ('메를로', 5, '#B56A7C'), ('그 밖', 27, '#D8D3C6')]
    b.append('<div class="g2">'
             + chart('수확한 포도의 품종', share(cr), '2025 · 157만 t 가운데 %', '시라즈는 프랑스 론의 시라와 같은 품종. 호주에서는 더 익은 과일 맛과 묵직한 몸집이 특징.')
             + chart('라벨에 적으려면', hbar([('품종', 85, AU), ('빈티지', 85, AU), ('산지(GI)', 85, AU)], unit='%', maxv=100, lw='6em'), '그 포도가 최소 몇 %인가',
                     '세 가지 모두 85%. 여러 산지의 포도를 섞어 품질을 고르게 맞추는 블렌딩이 흔함.')
             + '</div>')
    b.append(wines(AU, '시라즈', [
        ('펜폴즈 그랜지', 'Penfolds Grange', '1951년 맥스 슈버트가 첫 실험작 양조'),
        ('헨쉬키 힐 오브 그레이스', 'Henschke Hill of Grace', '이든 밸리 · 첫 빈티지 1958, 1860년대에 심은 고목 포함'),
    ], '화이트 · 그 밖', [
        ('티렐스 배트 1 세미용', "Tyrrell's Vat 1 Semillon", '헌터 밸리 · 1963년 첫 생산'),
        ('르윈 에스테이트 아트 시리즈 샤르도네', 'Leeuwin Estate Art Series Chardonnay', '마거릿 리버 · 첫 빈티지 1980'),
        ('옐로우 테일', '[yellow tail]', '카셀라 패밀리 브랜즈가 2001년 출시'),
    ]))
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
    bars = hbar([(f'{n} {name}', ha, NZ if n == 1 else '#7FB392') for n, _, _, _, name, ha in P], lw='9.5em', fmt=lambda v: f'{v:,}')
    side = (chart('산지별 포도밭', bars, '2025 · ha', '전체 42,520 ha 가운데 말버러가 72%.')
            + chart('소비뇽 블랑의 비중', share([('소비뇽 블랑', 67.5, WHITE), ('그 밖의 품종', 32.5, '#D8D3C6')], d=1), '포도밭 · %',
                    '피노 누아가 그 뒤를 이음. 센트럴 오타고는 남위 45도로, 세계에서 가장 남쪽에 있는 산지 가운데 하나.'))
    return mapbox(svg, side, cls='tall', below='<p class="note">New Zealand Winegrowers 2025. 번호 위치는 대략의 표시.</p>')


def nz():
    b = [sec('03', 'nz', '뉴질랜드 — 말버러 소비뇽 블랑', '포도밭 셋 중 둘이 소비뇽 블랑. 만든 와인의 대부분을 수출(생산 370만 hl, 수출 310만 hl).')]
    b.append(nz_map())
    b.append('<div class="g3">' + tile('1973', '말버러의 시작', '이 해에 말버러에 포도를 본격적으로 심기 시작. 반세기 만에 나라의 간판 산지로 성장.', NZ)
             + tile('TASTE · 맛', '풀과 열대 과일', '서늘하고 해가 긴 기후에서 자몽, 패션프루트, 갓 벤 풀 향이 강함.', NZ)
             + tile('CLOSURE · 마개', '스크루캡', '대부분의 병을 코르크 대신 돌려 따는 마개 사용.', NZ) + '</div>')
    b.append(wines(NZ, '소비뇽 블랑 · 샤르도네', [
        ('클라우디 베이 소비뇽 블랑', 'Cloudy Bay Sauvignon Blanc', '말버러 · 첫 빈티지 1985'),
        ('쿠뮤 리버', 'Kumeu River', '오클랜드 근처 쿠뮤 · 브라이코비치 가문의 샤르도네'),
    ], '피노 누아 · 보르도식 블렌드', [
        ('펠튼 로드', 'Felton Road', '센트럴 오타고 배넉번 · 피노 누아, 1991년 설립'),
        ('테 마타 콜레인', 'Te Mata Estate Coleraine', '호크스 베이 · 보르도식 블렌드, 첫 시판 빈티지 1982'),
    ]))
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
        ],
        pager=country_pager('oceania'))
