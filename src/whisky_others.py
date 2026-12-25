"""위스키 나라별: 캐나다와 그 외 나라. 아일랜드는 whisky_ireland.py."""
from whisky_lands import *

C = INFO['others']['c']
CA, WD = '#A9483A', '#35679A'
DF, MOM, TWE = 'https://www.diffordsguide.com/beer-wine-spirits/', 'https://www.masterofmalt.com/', 'https://www.thewhiskyexchange.com/'
WA = 'https://whiskyadvocate.com/'

CANADA = [
    w('크라운 로열 디럭스', 'Crown Royal Deluxe', '매니토바 김리 · 블렌디드', ('이야기', '1939년 영국 왕 부부의 방문에 바친 술이라 이름이 크라운 로열. 따로 익힌 위스키 50가지를 섞어 크림처럼 부드러움'), ('도수', '연수 없음, 40%'),
      src=['https://www.crownroyal.com/en-ca/canadian-whisky/crown-royal-deluxe', 'https://www.crownroyal.com/en-ca/story']),
    w('크라운 로열 노던 하비스트 라이', 'Northern Harvest Rye', '매니토바 김리 · 라이', ('이야기', '호밀 90%의 라이. 평론가 짐 머레이가 2016년판 책에서 올해의 위스키로 뽑아 이름남'), ('도수', '연수 없음, 45%'), ('맛', '버터스카치, 바닐라, 부드러운 후추'),
      src=['https://www.crownroyal.com/en-ca/canadian-whisky/crown-royal-rye', DF + '6855/crown-royal-northern-harvest-rye']),
    w('캐나디안 클럽 1858', 'Canadian Club 1858', '온타리오 워커빌에서 시작 · 블렌디드', ('이야기', '처음 이름은 클럽 위스키. 1880년대 미국이 원산지를 적게 하자 「캐나디안」이 붙음. 금주법 때는 강 건너가 바로 디트로이트라, 가장 많이 밀수된 위스키로 꼽힘. 옥수수를 바탕으로 호밀과 보리의 술을 섞음'), ('통', '버번 통, 3년보다 길게'), ('맛', '새콤함, 짙은 오크, 바닐라'),
      src=['https://www.canadianclub.com/process', 'https://canadianclub.com/products/1858-blended-canadian-whisky', 'https://www.canadianclub.com/our-story']),
    w('롯 넘버 40', 'Lot No. 40', '온타리오 윈저 · 라이', ('통', '「라이」라 불러도 호밀이 적은 술이 많은 캐나다에서 <b>호밀 100%</b>. 구리 단식 증류기로 향을 남기고 새 참나무통에 익혀, 호밀빵과 후추의 맛이 또렷함'), ('도수', '연수 없음, 43%'),
      src=['https://www.pernod-ricard.com/en/brands/lot-no-40', 'https://shop.jpwisers.com/products/lot-no-40-100-pot-still-rye-whisky']),
    w('앨버타 프리미엄 캐스크 스트렝스', 'Alberta Premium Cask Strength', '앨버타 캘거리 · 라이', ('이야기', '대초원의 <b>호밀 100%</b>를 물 타지 않고 통에서 나온 그대로'), ('도수', '배치마다 63~67%쯤'), ('맛', '캐러멜, 바닐라, 옅은 초콜릿'),
      src=['https://www.bevnet.com/spirits/2021/announcing-alberta-premium-cask-strength-ryes-return-to-u-s-shelves']),
    w('앨버타 프리미엄 다크 호스', 'Dark Horse', '앨버타 캘거리 · 라이', ('원액', '6년과 12년 호밀 위스키에 <b>버번 약 8%와 셰리 조금</b>. 9.09% 규칙을 맛에 쓴 본보기로, 흑설탕과 가죽처럼 짙음'), ('도수', '45%'),
      src=['https://distiller.com/spirits/alberta-premium-dark-horse']),
    w('포티 크릭 배럴 셀렉트', 'Forty Creek Barrel Select', '온타리오 그림즈비 · 블렌디드', ('통', '호밀, 보리, 옥수수를 따로 증류해, 태운 정도가 다른 통에서 6~10년 따로 익힘. 섞은 뒤 마지막 6개월은 셰리 통. 캐나다식 섞기를 한 병에서 보는 술'), ('도수', '연수 없음, 40%'),
      src=['https://distiller.com/spirits/forty-creek-select-barrel', 'https://montecristomagazine.com/food-and-drink/forty-creek-whisky']),
]
WORLD = [
    w('펜더린 마데이라', 'Penderyn Madeira Finish', '웨일스 · 싱글 몰트', ('통', '솥 위에 탑을 얹은 <b>패러데이 증류기</b>로 한 번에 92%까지 올림. 그만큼 깨끗한 술이라, 버번 통 다음에 쓰는 마데이라 와인 통의 맛이 잘 드러남'), ('도수', '연수 없음, 46%'),
      src=[TWE + 'p/5251', 'https://www.whisky.com/whisky-database/distilleries/details/penderyn-brecon-beacons.html', 'https://www.masterofmalt.com/blog/post/jim-swan-a-legacy-of-style/']),
    w('코츠월즈 시그니처', 'Cotswolds Signature', '잉글랜드 · 싱글 몰트', ('통', '와인 통을 깎고 굽고 다시 태운 <b>STR 통</b>. 어린 술에도 붉은 과일과 꿀의 단맛을 빨리 입힘. 보리는 동네 것을 바닥에 펼쳐 싹 틔움'), ('도수', '연수 없음, 46%'),
      src=['https://www.cotswoldsdistillery.com/products/cotswolds-signature-single-malt-whisky']),
    w('아모릭 클래식', 'Armorik Classic', '프랑스 브르타뉴 · 싱글 몰트', ('이야기', '1998년에 나온 프랑스의 첫 싱글 몰트. 증류기도 코냑의 고장 샤랑트에서 만든 것'), ('통', '버번 통'), ('도수', '연수 없음, 46%'),
      src=['https://unfiltered.smws.com/unfiltered-10-2023/distillery-profile-warenghem', 'https://www.ocado.com/products/armorik-classic/550805011']),
    w('스타우닝 라이', 'Stauning Rye', '덴마크 · 라이', ('이야기', '덴마크의 <b>호밀</b>과 보리를 바닥에서 싹 틔우고, 작은 구리 솥에 불을 직접 때 두 번 증류. 호밀빵과 익은 체리의 맛. 2005년 위스키를 만들어 본 적 없는 아홉 친구가 옛 정육점에서 고기 가는 기계로 맥아를 빻으며 시작'), ('통', '새 미국 오크, 3~4년'), ('도수', '48%'),
      src=['https://www.stauningwhisky.com/products/rye-whisky']),
    w('슬리르스 클래식', 'Slyrs Classic', '독일 바이에른 · 싱글 몰트', ('통', '쓰던 통을 쓰는 스코틀랜드와 달리 새 미국 참나무통. 나무의 맛이 바로 배어 계피와 마지팬 같은 맛'), ('도수', '43%'),
      src=['https://slyrs.com/en/shop/SLYRS-Single-Malt-Whisky-Classic/100212/']),
    w('스타워드 노바', 'Starward Nova', '호주 멜버른 · 싱글 몰트', ('통', '가까운 와인 산지의 시라즈, 카베르네, 피노 누아를 담았던 <b>호주 레드 와인 통</b>만. 그래서 라즈베리와 초콜릿의 맛'), ('도수', '연수 없음, 41%'),
      src=['https://starward.com.au/pages/nova', DF + '7363/starward-nova']),
    w('설리번스 코브 프렌치 오크', 'Sullivans Cove French Oak', '호주 태즈메이니아 · 싱글 캐스크', ('이야기', '2014년 월드 위스키 어워드에서 <b>세계 최고의 싱글 몰트</b>로 뽑혀 태즈메이니아를 알린 술. 작은 증류소를 막던 옛 법이 1992년에야 풀린 섬. 낚시를 갔던 빌 라크가 「왜 아무도 여기서 몰트를 안 만들지」 하고 물은 것이 시작으로 전함'), ('통', '300 L 프랑스 오크 와인 통 하나씩'), ('도수', '47.5%'), ('맛', '구운 아몬드, 육두구, 졸인 가을 과일'),
      src=['https://worldwhiskiesawards.com/winner-whisky/worlds-best-single-malt-whisky-world-whiskies-awards-2014', MOM + 'blog/post/tasmanian-whisky-everything-you-need-to-know-part-1-sullivans-cove']),
    w('더 촨', 'The Chuan Pure Malt', '중국 쓰촨 어메이산 · 몰트', ('통', '버번 통과 셰리 통에 창바이산의 <b>중국 참나무</b> 통을 더해, 백단향과 귤껍질의 여운. 프랑스 페르노리카가 어메이산에 세운 증류소의 첫 술(2023)'), ('도수', '40%'),
      src=['https://www.pernod-ricard.com/en/media/pernod-ricard-introduces-chuan-china-s-first-prestige-malt-whisky', 'https://moredramslessdrama.com/2026/02/16/the-chuan-goalong-chinese-whiskies/', 'https://vino-joy.com/2025/12/18/could-china-become-the-worlds-next-major-whisky-producer/']),
    w('베인스', 'Bain\'s Cape Mountain', '남아프리카공화국 · 싱글 그레인', ('통', '그 고장의 노란 <b>옥수수</b> 술을 버번 통에서 3년, 다른 버번 통으로 옮겨 다시 두 해쯤. 두 번 지나 바닐라와 꿀의 맛'), ('도수', '43%'),
      src=['https://thewhiskeywash.com/whiskey-reviews/review-bains-single-grain-south-african-whisky-review-2026/', MOM + 'blog/post/qa-bains-cape-mountain-whiskys-andy-watts/']),
    w('밀크 앤드 허니 클래식', 'Milk & Honey Classic', '이스라엘 텔아비브 · 싱글 몰트', ('통', '버번 통과 새 오크, STR 레드 와인 통. 더운 텔아비브에서 어린 술에 맛을 빨리 들이려고 <b>짐 스완</b> 박사와 함께 고른 통들'), ('도수', '연수 없음, 46%'), ('맛', '꿀, 레몬 껍질, 다크 초콜릿'),
      src=[MOM + 'whiskies/milk-and-honey/milk-and-honey-classic-single-malt-whisky/', TWE + 'feature/milkandhoneyclassic']),
]
EXTRA = [
    ('위스키 애드버킷, 캐나다 위스키 입문: 바탕, 향, 9.09%', WA + 'instant-expert-canadian-whisky/'),
    ('캐나다 식품의약품 규정 B.02.023: 작은 나무통 3년, 더하는 술은 2년', 'https://laws-lois.justice.gc.ca/eng/regulations/C.R.C.%2C_c._870/section-B.02.023.html'),
    ('캐나다 식품검사청, 식품 성분 기준(40% 이상, 3년 이상)', 'https://inspection.canada.ca/en/about-cfia/transparency/consultations-and-engagement/canadian-food-compositional-standards'),
    ('위스키 매거진, 맥미라의 파산과 인수(2024)', 'https://whiskymag.com/articles/mackmyra-purchased-after-filing-for-bankruptcy/'),
    ('스뫼겐 증류소: 농장 안의 소량 생산, 2020년부터의 스웨덴 피트 보리', 'https://smogenwhisky.se/'),
    ('위스키 애드버킷, 뉴질랜드의 증류소', WA + 'new-zealand-whisky-distilleries'),
    ('Natural Earth: 지도 경계(퍼블릭 도메인)', 'https://www.naturalearthdata.com/'),
]


def build():
    o = [sec('01', 'map', '위스키의 지도는 아직 자라는 중', '섞는 솜씨로 이름난 <b>캐나다</b>, 그리고 2000년 무렵부터 제 땅의 곡물과 통으로 시작한 <b>새 산지들</b>.')]
    # (번호, 경도, 위도, dx, dy, 이름, 덧말)
    G = [(1, -3.5, 51.8, -10, 34, '웨일스', '펜더린', WD), (2, -1.6, 52.0, 18, 40, '잉글랜드', '코츠월즈', WD), (3, -3.45, 48.7, -34, 22, '프랑스', '아모릭', WD),
         (4, 8.4, 55.97, 8, -22, '덴마크', '스타우닝', WD), (5, 11.86, 47.74, 26, 12, '독일', '슬리르스', WD), (6, 34.77, 32.05, 22, 12, '이스라엘', '밀크 앤드 허니', WD), (7, 19.0, -33.64, -24, -10, '남아프리카공화국', '베인스', WD),
         (8, 103.48, 29.6, 22, -14, '중국', '더 촨', WD), (9, 144.94, -37.84, -22, -14, '호주 멜버른', '스타워드', WD), (10, 147.43, -42.84, 26, 6, '호주 태즈메이니아', '설리번스 코브', WD)]
    m = pinmap('globe', [p[:5] for p in G], C, '이 페이지에 나오는 산지의 세계 지도. 캐나다는 아래 별도 지도.', focus=('GBR', 'FRA', 'DNK', 'DEU', 'ISR', 'ZAF', 'CHN', 'AUS'), fbase=tint(C, .26))
    o.append(chart('이 페이지의 산지', mapbox(m) + numlist([(p[0], p[7], p[5], p[6]) for p in G]).replace('class="nl"', 'class="nl nl4"'), '캐나다 지도는 아래 캐나다 구역에') + '</section>')

    o.append(sec('02', 'canada', '캐나다: 따로 익혀 섞는 솜씨', '옥수수, 호밀, 보리를 <b>곡물마다 따로</b> 증류하고 익힌 다음 섞는 방식. 옛날 밀 위스키에 이민자들이 호밀을 넣어 향을 살린 뒤로, 호밀이 들었든 아니든 「라이」라 부름.'))
    CP = [(1, -97.0, 50.63, 0, -4, pn('gimli'), '매니토바 김리 · 디아지오'), (2, -83.0, 42.32, -8, -12, pn('hiramwalker'), '온타리오 윈저 · 롯 넘버 40'), (3, -114.07, 51.05, 0, -4, pn('alberta'), '앨버타 캘거리 · 산토리'), (4, -79.56, 43.2, 12, -14, '포티 크릭', '온타리오 그림즈비')]
    cm = pinmap('canada', [p[:5] for p in CP], CA, '캐나다 증류소 지도. 1 김리, 2 하이럼 워커, 3 앨버타 디스틸러스, 4 포티 크릭.', focus=('CAN',), fills={'Alberta': tint(CA, .2), 'Manitoba': tint(CA, .2), 'Ontario': tint(CA, .2)},
                labels=[(-114.6, 55.5, '앨버타', 13, CA), (-97.6, 55.5, '매니토바', 13, CA), (-86.5, 50.6, '온타리오', 13, CA)])
    o.append(chart('증류소의 자리', mapbox(cm) + numlist([(p[0], CA, p[5], p[6]) for p in CP]).replace('class="nl"', 'class="nl nl4"'), '이름을 누르면 설명 창'))
    o.append('<div class="g3">' + box('바탕 위스키', '높은 도수까지 증류해 쓰던 통에 익힌 가볍고 순한 원액.') + box('향 위스키', '낮은 도수로 증류해 곡물의 향을 남긴 원액. 호밀이 큰 몫. 이 둘을 섞은 것이 캐나다 위스키.')
             + box('9.09% 규칙', '다른 술이나 와인도 <b>9.09%</b>까지, 위스키 열에 하나꼴로 더할 수 있음. 더하는 술은 나무통에서 2년, 위스키는 3년 이상 익혀야 함.') + '</div>')
    o.append(shelf(CANADA, CA) + '</section>')

    o.append(sec('03', 'world', '새로 떠오른 산지', '와인의 나라는 와인 통으로, 호밀의 나라는 호밀로, 옥수수의 나라는 옥수수로. 저마다 <b>가까이 있는 것</b>으로 만드는 위스키. 웨일스와 잉글랜드, 이스라엘은 카발란을 도운 짐 스완 박사의 자문까지.'))
    o.append(shelf(WORLD, WD))
    o.append('<div class="g2">' + box('스웨덴 맥미라', '1999년에 시작한 스웨덴의 첫 위스키 증류소. 2024년에 파산해 옛 주주가 사들였고, 새로 증류하기보다 갖고 있던 술을 병에 담는 중.')
             + box('스웨덴 스뫼겐', '서해안의 농장 한 곳에서 증류와 숙성, 병입까지 하는 아주 작은 몰트 증류소. 2020년부터 주로 피트로 짙게 말린 스웨덴 보리를 써서, 보리의 맛 위에 연기 향이 뚜렷함.')
             + box('뉴질랜드', '1997년 마지막 증류소가 문을 닫으며 끊겼다가, 지금은 싱글 몰트 증류소가 20곳이 넘음.') + '</div></section>')
    return page('others', title='캐나다 · 그 외 위스키', h1='호밀과 와인 통<br><em>캐나다</em> 그리고 더',
                sub='크라운 로열과 롯 넘버 40의 <b>캐나다</b>, 웨일스에서 태즈메이니아까지 새 산지의 대표 병 <b>열일곱 가지</b>.',
                facts=[('17', '병', '이 페이지에서 소개하는 위스키'), ('9.09', '%', '캐나다에서 더할 수 있는 다른 술'), ('3', '년', '캐나다의 최소 숙성'), ('2023', '년', '중국 더 촨의 첫 병')],
                toc=[('map', '지도', C), ('canada', '캐나다', CA), ('world', '새 산지', WD)],
                body=''.join(o), sources=EXTRA + srcs_of(CANADA, WORLD),
                search='캐나다와 그 외 나라 위스키 페이지. 크라운 로열, 캐나디안 클럽, 롯 넘버 40, 앨버타 프리미엄, 포티 크릭, 펜더린, 코츠월즈, 아모릭, 스타우닝, 슬리르스, 스타워드, 설리번스 코브, 더 촨, 베인스, 밀크 앤드 허니.',
                css='.nl4{grid-template-columns:repeat(4,minmax(0,1fr));gap:10px 18px;margin-top:14px}@media(max-width:900px){.nl4{grid-template-columns:repeat(2,minmax(0,1fr))}}')
