"""위스키 나라별: 대만. 카발란 솔리스트 특집(whisky_more.kavalan_solist)을 옮겨 오고 카발란의 다른 병과 난터우 오마르를 더함."""
from whisky_lands import *

C = INFO['taiwan']['c']
OM = '#5F6E3A'
MOM, TWE = 'https://www.masterofmalt.com/whiskies/', 'https://www.thewhiskyexchange.com/p/'

KAV = [
    w('클래식 싱글 몰트', 'Kavalan Classic', '카발란 · 싱글 몰트', ('통', '<b>2008년, 카발란의 첫 술.</b> 버번 통과 셰리 통에 와인 통을 조금 섞어, 난초 꽃과 망고 같은 열대의 향이라는 이 집의 얼굴을 보임'), ('도수', '연수 없음, 40%'),
      src=[TWE + '18083/kavalan-classic', 'https://whiskymag.com/articles/the-jewel-of-taiwan']),
    w('콘서트마스터', 'Concertmaster Port Finish', '카발란 · 싱글 몰트', ('통', '미국 오크에서 익힌 뒤, 달콤한 와인 포트를 담았던 <b>포르투갈 통</b>으로 옮겨 마무리. 그래서 붉은 포도와 딸기잼의 단맛'), ('도수', '연수 없음, 40%'),
      src=[MOM + 'kavalan/kavalan-concertmaster-port-cask-finish-whisky/']),
    w('킹카 컨덕터', 'King Car Conductor', '카발란 · 싱글 몰트', ('이야기', '모회사 킹카의 이름을 처음 단 술. 지휘자라는 이름처럼, 이 증류소가 낼 수 있는 맛의 폭을 한 병에 모아 보이려는 뜻'), ('도수', '연수 없음, 46%'),
      src=[MOM + 'king-car/king-car-whisky-conductor-whisky', TWE + '18087/kavalan-king-car-conductor']),
    w('포디움', 'Kavalan Podium', '카발란 · 싱글 몰트', ('통', '되쓴 통에 <b>새 미국 오크통</b>을 더한 술. 새 나무가 들어가 삼나무와 캐러멜처럼 나무의 향이 앞섬'), ('도수', '연수 없음, 46%'),
      src=[MOM + 'kavalan/kavalan-podium-whisky']),
    w('엑스 버번 오크', 'ex-Bourbon Oak', '카발란 · 싱글 몰트', ('통', '솔리스트 버번을 샘물로 낮춰 마시기 편하게 한 술. 버번 통만 써서 바닐라와 코코넛, 바나나의 단 향'), ('도수', '연수 없음, 46%'),
      src=[MOM + 'king-car/kavalan-ex-bourbon-oak-whisky', 'https://www.hotalingandco.com/portfolio/kavalan/']),
    w('올로로소 셰리 오크', 'Oloroso Sherry Oak', '카발란 · 싱글 몰트', ('이야기', '솔리스트에 쓰는 것과 같은 셰리 통의 술을 46%로 낮춤. 견과 향이 나는 드라이 셰리, 올로로소를 담았던 통이라 말린 과일과 견과의 맛'), ('도수', '연수 없음, 46%'),
      src=[TWE + '33025/kavalan-oloroso-sherry-oak']),
    w('트리플 셰리 캐스크', 'Triple Sherry Cask', '카발란 · 싱글 몰트', ('통', '드라이한 올로로소에 아주 단 페드로 히메네스와 모스카텔까지, <b>세 셰리 통</b>을 겹친 술. 그래서 초콜릿 브라우니와 꿀처럼 달콤함'), ('도수', '연수 없음, 40%'),
      src=['https://www.prnewswire.com/news-releases/kavalan-launches-triple-sherry-cask-301418193.html']),
    w('디스틸러리 셀렉트 No.1 · No.2', 'Distillery Select', '카발란 · 싱글 몰트', ('이야기', '입문용 두 가지. 되쓴 통을 써 나무의 맛을 줄이고 대만의 기후가 만든 맛을 앞세움. No.1은 열대 과일과 토피, No.2는 꽃과 허브'), ('도수', '연수 없음, 40%'),
      src=['https://www.prnewswire.com/ru/press-releases/kavalan-creates-entry-level-range-to-capture-broad-market-813591179.html', 'https://www.prnewswire.com/in/news-releases/its-time-to-experience-kavalan-with-distillery-select-701313461.html']),
    w('15년 2025 에디션', 'Kavalan 15 Years', '카발란 · 싱글 몰트', ('이야기', '8년쯤이면 정점이라는 더운 섬에서 15년을 익힌 술. 카발란이 라벨에 <b>햇수를 적은 첫 병</b>. 2025년 3만 병'), ('통', '버번, 올로로소, 루비 포트, 펀천(500 L 안팎의 큰 통)'), ('도수', '15년, 43%'),
      src=['https://sg.finance.yahoo.com/news/kavalan-releases-limited-15-years-000000625.html']),
]
OMAR = [
    w('오마르 버번 캐스크', 'OMAR Bourbon Cask', '난터우 · 싱글 몰트', ('통', '버번 통 하나로 익힌 오마르의 기본. 레몬과 오렌지 껍질, 바나나처럼 밝은 맛'), ('도수', '연수 없음, 46%'),
      src=[MOM + 'nantou-distillery/omar-single-malt-whisky-bourbon-cask-whisky']),
    w('오마르 셰리 캐스크', 'OMAR Sherry Cask', '난터우 · 싱글 몰트', ('통', '같은 도수에 통만 셰리로. 감귤 대신 건포도와 붉은 포도, 초콜릿의 맛'), ('도수', '연수 없음, 46%'),
      src=[MOM + 'nantou-distillery/omar-single-malt-whisky-sherry-cask-whisky/']),
    w('오마르 과일주 통 마무리', 'OMAR Liqueur Barrel Finish', '난터우 · 캐스크 스트렝스', ('통', '버번 통에서 3~4년 익힌 뒤, 제 와이너리의 <b>리치주, 매실주, 오렌지 브랜디, 흑후 포도 와인</b>을 담았던 통으로 옮김. 과일주도 함께 빚는 국영 와이너리라서 할 수 있는 마무리'), ('도수', '배치마다 53~56%쯤'), ('맛', '오렌지 통은 마멀레이드와 바닐라, 흑후 통은 포도즙과 말린 자두'),
      src=['https://www.mirrormedia.mg/story/20230109wine021', 'https://mark-bylok-8ieh.squarespace.com/blog/omar-cask-strength-single-malt-whisky-lychee-liqueur-barrel-finished', 'https://www.nicks.com.au/products/nantou-distillery-omar-orange-brandy-barrel-finish-cask-strength-single-malt-taiwanese-whisky-700ml', 'https://www.theliquorshop.com.sg/products/omar-black-queen-wine-barrel-finish-cask-strength-single-malt-abv-53-700ml']),
]
EXTRA = [
    ('타이베이 타임스(2010.1.27), 스코틀랜드 리스의 눈가림 시음에서 카발란 1위', 'https://www.taipeitimes.com/News/lang/archives/2010/01/27/2003464454'),
    ('위스키 매거진, STR 통: 깎고 굽고 다시 태우는 까닭', 'https://whiskymag.com/articles/shaved-toasted-recharred-the-cask-that-made-kavalan/'),
    ('대만 재정부, 담배주류관리법 시행세칙 3조: 위스키의 정의', 'https://law-out.mof.gov.tw/EngLawContent.aspx?id=3&lan=C'),
    ('스피리츠 비즈니스, 카발란 연표', 'https://www.thespiritsbusiness.com/2020/05/kavalan-a-brand-history/'),
    ('위스키 매거진, 카발란 20년(카발란 협찬)', 'https://whiskymag.com/articles/kavalan-celebrating-20-years-of-sub-tropical-single-malt-whisky/'),
    ('디스틸란도, 카발란: 증류기 20대', 'https://distilando.com/kavalan'),
    ('파인 앤드 레어, 이언 창', 'https://www.frw.co.uk/editorial/ian-chang-the-humble-student'),
    ('카발란 보도자료, IWC 2025 올해의 위스키·증류소·마스터 디스틸러', 'https://www.prnewswire.com/in/news-releases/kavalan-blitzes-iwc-2025-taking-trio-of-whisky-distillery-and-master-distiller-of-the-year-prizes-302493144.html'),
    ('미러 미디어, 난터우 증류소와 오마르(2025)', 'https://www.mirrormedia.mg/story/20250108-watch-luxury-spirits-and-wine-2025-special-report-omar'),
    ('위스키 익스체인지, 오마르', 'https://www.thewhiskyexchange.com/b/305/omar-rest-of-the-world-whisky'), ('드링크 매거진 아시아, 난터우(협찬)', 'https://www.drinkmagazine.asia/?p=38089'),
]


def build():
    import whisky as wk
    o = [sec('01', 'map', '섬나라의 두 증류소', '나라가 쥐고 있던 술 빚기가 2002년 WTO 가입으로 민간에 풀림. 음료 회사 킹카가 북동쪽 이란현에 <b>카발란</b>을 세우고, 국영 대만담배주류공사도 한가운데 <b>난터우</b>에서 위스키를 시작. 더운 섬이라 통에서 날아가는 술이 스코틀랜드의 두세 배가 넘지만, 그만큼 빨리 익음.')]
    m = pinmap('taiwan', [(1, 121.63, 24.73, 26, -8), (2, 120.68, 23.90, -26, 6)], C, '대만 지도. 1 카발란(이란현), 2 난터우 증류소(난터우현).', focus=('TWN',),
               fills={'Yilan': tint(C, .32), 'Nantou': tint(OM, .32), **{k: '#F6F2E8' for k in LG['taiwan']['admin'] if k not in ('Yilan', 'Nantou')}},
               labels=[(121.7, 24.45, '이란', 13, C), (120.95, 23.75, '난터우', 13, OM), (121.55, 25.08, '타이베이', 11, INK3)])
    side = numlist([(1, C, pn('kavalan'), '2005년 완공, 2006년 첫 원액 · 킹카 그룹 · 이란현'), (2, C, pn('nantou', '난터우 증류소'), '2008년 증류 시작 · 술 이름은 오마르(OMAR) · 난터우현')])
    side += ('<div class="wk-side">' + box('더운 곳의 시간', '스코틀랜드에서 30년 가까이 걸리는 변화가 이곳에서는 8년쯤이면 온다는 설명. 그래서 햇수만으로는 견줄 수 없음. <a href="index.html#climate">기후와 시간</a>')
             + box('대만 법의 위스키', '<b>나무통에서 2년 이상</b>, 40% 이상이면 위스키. 스코틀랜드와 일본 기준의 3년보다 짧고 한국의 1년보다 긺.') + '</div>')
    o.append(chart('증류소의 자리', mapbox(m, side, cls='mid'), '이름을 누르면 설명 창', '날아가는 몫은 자료에 따라 스코틀랜드(한 해 약 2%)의 2~3배에서 약 15%까지.'))
    o.append('</section>')
    o.append(sec('02', 'kavalan', '카발란의 병들', '2010년 스코틀랜드에서 상표를 가리고 연 시음에서, 문을 연 지 5년도 안 된 카발란이 스코틀랜드 술 셋과 잉글랜드 술 하나를 누르고 <b>1위</b>. 더운 땅에서도 좋은 위스키가 나온다는 것을 보임. 2025년에는 국제위스키대회(IWC)가 올해의 위스키와 증류소로 뽑음.'))
    o.append(shelf(KAV, C) + '</section>')
    o.append(wm.kavalan_section(sec, '03', 'solist'))
    o.append(sec('04', 'omar', '난터우의 오마르', '1970년대 말부터 포도와 과일로 술을 빚던 국영 와이너리. 1999년 대지진에 술 창고가 무너지고 불타 20~30년 묵힌 브랜디까지 잃음. 다시 세운 와이너리가 2008년 새로 채우기 시작한 술이 위스키이고, 2013년에 낸 이름 오마르는 게일어로 <b>호박 보석</b>. 그래서 다른 곳에 없는 것이 하나. 제 손으로 빚은 <b>과일주를 담았던 통</b>.'))
    o.append(shelf(OMAR, OM) + '</section>')
    old = [s for s in wm.SOURCES if any(k in s[1] for k in ('worldwhiskies', 'kyodo', 'spiritsbusiness', 'bevnet', 'shaved'))] + [s for s in wk.SOURCES if any(k in s[1] for k in ('kavalan', 'naturalearth'))]
    return page('taiwan', title='대만 위스키', h1='아열대의 속도<br><em>카발란</em>과 오마르',
                sub='더운 섬에서 빨리 익는 위스키. 카발란의 기본 병 아홉 가지와 <b>솔리스트</b>, 리치주와 매실주를 담았던 통까지 쓰는 난터우의 오마르.',
                facts=[('2005', '년', '카발란 완공'), ('20', '대', '카발란의 단식 증류기'), ('900', '만 L', '한 해 생산 능력(순수 알코올)'), ('2', '년', '대만 법의 최소 숙성')],
                toc=[('map', '지도와 기후', C), ('kavalan', '카발란', C), ('solist', '솔리스트와 STR 통', '#B8243B'), ('omar', '오마르', OM)],
                body=''.join(o), sources=EXTRA + srcs_of(KAV, OMAR) + old,
                search='대만 위스키 나라별 페이지. 카발란 클래식, 콘서트마스터, 킹카 컨덕터, 포디움, 엑스 버번 오크, 올로로소 셰리 오크, 트리플 셰리 캐스크, 디스틸러리 셀렉트, 15년, 솔리스트 비뉴 바리크와 셰리 일곱 가지, STR 통, 난터우 증류소 오마르, 대만 법의 위스키 정의, 천사의 몫.')
