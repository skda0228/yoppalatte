"""위스키 나라별: 캐나다와 그 외 나라. 아일랜드는 whisky_ireland.py."""
from whisky_lands import *

C = INFO['others']['c']
CA, WD = '#A9483A', '#35679A'
DF, MOM, TWE = 'https://www.diffordsguide.com/beer-wine-spirits/', 'https://www.masterofmalt.com/', 'https://www.thewhiskyexchange.com/'
WA = 'https://whiskyadvocate.com/'

CANADA = [
    w('크라운 로열 디럭스', 'Crown Royal Deluxe', '매니토바 김리 · 블렌디드', ('원액', '캐나다 위스키 50가지'), ('도수', '연수 표기 없음, 40%'), ('맛', '크림 같은 부드러움, 오크와 바닐라(크라운 로열)'), ('이야기', '1939년 조지 6세 부부의 캐나다 방문을 기념한 술'), src=['https://www.crownroyal.com/en-ca/canadian-whisky/crown-royal-deluxe', 'https://www.crownroyal.com/en-ca/story']),
    w('크라운 로열 노던 하비스트 라이', 'Northern Harvest Rye', '매니토바 김리 · 라이', ('곡물', '호밀 90%(디퍼즈)'), ('도수', '연수 표기 없음, 45%'), ('맛', '버터스카치, 향신료 든 바닐라, 부드러운 후추(크라운 로열)'), ('이야기', '짐 머레이의 위스키 바이블 2016이 뽑은 올해의 위스키. 평론가 한 사람의 책'),
      src=['https://www.crownroyal.com/en-ca/canadian-whisky/crown-royal-rye', DF + '6855/crown-royal-northern-harvest-rye']),
    w('캐나디안 클럽 1858', 'Canadian Club 1858', '온타리오 워커빌에서 시작 · 블렌디드', ('곡물', '바탕은 옥수수, 여기에 호밀, 호밀 맥아, 맥아 보리'), ('통', '흰참나무 버번 통, 3년보다 길게'), ('맛', '향신료와 새콤함, 짙은 오크, 바닐라(캐나디안 클럽)'), ('이야기', '처음 이름은 클럽 위스키. 1880년대 미국의 원산지 표시 규정 뒤 지금 이름으로'),
      src=['https://www.canadianclub.com/process', 'https://canadianclub.com/products/1858-blended-canadian-whisky', 'https://www.canadianclub.com/our-story']),
    w('롯 넘버 40', 'Lot No. 40', '온타리오 윈저 · 라이', ('곡물', '<b>호밀 100%</b>'), ('만듦', '구리 단식 증류기'), ('통', '새 흰참나무'), ('도수', '연수 표기 없음, 43%'), ('맛', '호밀빵, 배, 꿀, 흰 후추, 호두(제조사)'), src=['https://www.pernod-ricard.com/en/brands/lot-no-40', 'https://shop.jpwisers.com/products/lot-no-40-100-pot-still-rye-whisky']),
    w('앨버타 프리미엄 캐스크 스트렝스', 'Alberta Premium Cask Strength', '앨버타 캘거리 · 라이', ('곡물', '대초원의 <b>호밀 100%</b>'), ('도수', '배치마다 63~67%쯤(2021년 발표)'), ('맛', '캐러멜, 바닐라, 옅은 초콜릿(발표 자료)'), src=['https://www.bevnet.com/spirits/2021/announcing-alberta-premium-cask-strength-ryes-return-to-u-s-shelves']),
    w('앨버타 프리미엄 다크 호스', 'Dark Horse', '앨버타 캘거리 · 라이', ('원액', '6년과 12년 호밀 위스키에 <b>버번 약 8%와 셰리 조금</b>(디스틸러)'), ('도수', '45%'), ('맛', '흑설탕, 가죽, 바닐라, 쌉쌀한 초콜릿(디스틸러)'), ('이야기', '9.09% 규칙을 그대로 보여 주는 병'), src=['https://distiller.com/spirits/alberta-premium-dark-horse']),
    w('포티 크릭 배럴 셀렉트', 'Forty Creek Barrel Select', '온타리오 그림즈비 · 블렌디드', ('곡물', '호밀, 보리, 옥수수를 따로'), ('통', '태운 정도가 다른 통에서 6~10년, 마지막 6개월은 셰리 통(디스틸러)'), ('도수', '연수 표기 없음, 40%'), ('맛', '계피, 오렌지 향신료, 생강, 캐러멜(디스틸러)'), src=['https://distiller.com/spirits/forty-creek-select-barrel', 'https://montecristomagazine.com/food-and-drink/forty-creek-whisky']),
]
WORLD = [
    w('펜더린 마데이라', 'Penderyn Madeira Finish', '웨일스 · 싱글 몰트', ('만듦', '정류탑을 얹은 <b>패러데이 증류기</b> 한 대로 한 번에 92%까지'), ('통', '버번 통 다음에 마데이라 통'), ('도수', '연수 표기 없음, 46%'), ('이야기', '2000년 첫 원액. 2021년 북웨일스에 두 번째 증류소'), src=[TWE + 'p/5251', 'https://www.whisky.com/whisky-database/distilleries/details/penderyn-brecon-beacons.html']),
    w('코츠월즈 시그니처', 'Cotswolds Signature', '잉글랜드 · 싱글 몰트', ('곡물', '동네 보리를 바닥에 펼쳐 싹 틔움'), ('통', '<b>STR 레드 와인 통</b>과 첫 버번 통'), ('도수', '연수 표기 없음, 46%'), ('맛', '붉은 산딸기류, 꿀, 당밀(코츠월즈)'), src=['https://www.cotswoldsdistillery.com/products/cotswolds-signature-single-malt-whisky']),
    w('아모릭 클래식', 'Armorik Classic', '프랑스 브르타뉴 · 싱글 몰트', ('만듦', '코냑의 고장 샤랑트에서 만든 단식 증류기 두 대'), ('통', '버번 통(판매점)'), ('도수', '연수 표기 없음, 46%'), ('이야기', '1998년, 프랑스와 브르타뉴의 첫 싱글 몰트(SMWS)'), src=['https://unfiltered.smws.com/unfiltered-10-2023/distillery-profile-warenghem', 'https://www.ocado.com/products/armorik-classic/550805011']),
    w('스타우닝 라이', 'Stauning Rye', '덴마크 · 라이', ('곡물', '바닥에서 싹 틔운 덴마크 <b>호밀</b>과 보리'), ('만듦', '불을 직접 때는 작은 구리 증류기로 두 번'), ('통', '새 미국 오크, 3~4년'), ('도수', '48%'), ('맛', '호밀빵, 익은 체리, 후추 같은 오크, 바닐라(스타우닝)'), src=['https://www.stauningwhisky.com/products/rye-whisky']),
    w('슬리르스 클래식', 'Slyrs Classic', '독일 바이에른 · 싱글 몰트', ('통', '새 미국 흰참나무'), ('도수', '43%'), ('맛', '살구, 오렌지 껍질, 마지팬, 호두, 계피(슬리르스)'), src=['https://slyrs.com/en/shop/SLYRS-Single-Malt-Whisky-Classic/100212/']),
    w('스타워드 노바', 'Starward Nova', '호주 멜버른 · 싱글 몰트', ('통', '시라즈, 카베르네, 피노 누아를 담았던 <b>호주 레드 와인 통</b>만'), ('도수', '연수 표기 없음, 41%'), ('맛', '초콜릿 라즈베리 푸딩, 바닐라, 캐러멜(스타워드)'), src=['https://starward.com.au/pages/nova', DF + '7363/starward-nova']),
    w('설리번스 코브 프렌치 오크', 'Sullivans Cove French Oak', '호주 태즈메이니아 · 싱글 캐스크', ('통', '300 L 프랑스 오크 와인 통'), ('도수', '47.5%'), ('맛', '구운 아몬드, 육두구, 졸인 가을 과일(심사평)'), ('이야기', '월드 위스키 어워드 2014 세계 최고의 싱글 몰트 부문'), src=['https://worldwhiskiesawards.com/winner-whisky/worlds-best-single-malt-whisky-world-whiskies-awards-2014', MOM + 'blog/post/tasmanian-whisky-everything-you-need-to-know-part-1-sullivans-cove']),
    w('더 촨', 'The Chuan Pure Malt', '중국 쓰촨 어메이산 · 몰트', ('통', '버번 통, 셰리 통, 창바이산의 <b>중국 참나무</b> 통'), ('도수', '40%(후기 블로그)'), ('맛', '백단향과 귤껍질의 긴 여운(페르노리카)'), ('이야기', '2023년 12월. 중국의 위스키 증류소는 50곳이 넘는다는 협회 집계'), src=['https://www.pernod-ricard.com/en/media/pernod-ricard-introduces-chuan-china-s-first-prestige-malt-whisky', 'https://moredramslessdrama.com/2026/02/16/the-chuan-goalong-chinese-whiskies/', 'https://vino-joy.com/2025/12/18/could-china-become-the-worlds-next-major-whisky-producer/']),
    w('베인스', 'Bain\'s Cape Mountain', '남아프리카공화국 · 싱글 그레인', ('곡물', '그 고장의 노란 <b>옥수수</b>'), ('통', '첫 버번 통에서 3년, 새로 옮긴 버번 통에서 18~30개월(위스키 워시)'), ('도수', '43%(미국)'), ('맛', '바닐라, 캐러멜, 꿀, 사과와 배(위스키 워시)'), ('이야기', '2009년'), src=['https://thewhiskeywash.com/whiskey-reviews/review-bains-single-grain-south-african-whisky-review-2026/', MOM + 'blog/post/qa-bains-cape-mountain-whiskys-andy-watts/']),
    w('밀크 앤드 허니 클래식', 'Milk & Honey Classic', '이스라엘 텔아비브 · 싱글 몰트', ('통', '버번 통, 새 오크, STR 레드 와인 통'), ('도수', '연수 표기 없음, 46%'), ('맛', '꿀, 레몬 껍질, 다크 초콜릿(위스키 익스체인지)'), ('이야기', '더운 곳의 숙성을 <b>짐 스완</b>과 함께 설계. 카발란의 자문이었던 그 사람'), src=[MOM + 'whiskies/milk-and-honey/milk-and-honey-classic-single-malt-whisky/', TWE + 'feature/milkandhoneyclassic']),
]
EXTRA = [
    ('위스키 애드버킷, 캐나다 위스키 입문: 바탕, 향, 9.09%', WA + 'instant-expert-canadian-whisky/'),
    ('캐나다 식품검사청, 식품 성분 기준 초안(40% 이상, 3년 이상)', 'https://inspection.canada.ca/en/about-cfia/transparency/consultations-and-engagement/canadian-food-compositional-standards'),
    ('위스키 매거진, 맥미라의 파산과 인수(2024)', 'https://whiskymag.com/articles/mackmyra-purchased-after-filing-for-bankruptcy/'),
    ('위스키 애드버킷, 뉴질랜드의 증류소', WA + 'new-zealand-whisky-distilleries'),
    ('Natural Earth: 지도 경계(퍼블릭 도메인)', 'https://www.naturalearthdata.com/'),
]


def build():
    o = [sec('01', 'map', '위스키의 지도는 아직 자라는 중', '섞는 솜씨의 <b>캐나다</b>, 그리고 와인 통과 호밀과 옥수수로 제 목소리를 내는 새 산지들.')]
    # (번호, 경도, 위도, dx, dy, 이름, 덧말)
    G = [(1, -3.5, 51.8, -10, 34, '웨일스', '펜더린', WD), (2, -1.6, 52.0, 18, 40, '잉글랜드', '코츠월즈', WD), (3, -3.45, 48.7, -34, 22, '프랑스', '아모릭', WD),
         (4, 8.4, 55.97, 8, -22, '덴마크', '스타우닝', WD), (5, 11.86, 47.74, 26, 12, '독일', '슬리르스', WD), (6, 34.77, 32.05, 22, 12, '이스라엘', '밀크 앤드 허니', WD), (7, 19.0, -33.64, -24, -10, '남아프리카공화국', '베인스', WD),
         (8, 103.48, 29.6, 22, -14, '중국', '더 촨', WD), (9, 144.94, -37.84, -22, -14, '호주 멜버른', '스타워드', WD), (10, 147.43, -42.84, 26, 6, '호주 태즈메이니아', '설리번스 코브', WD)]
    m = pinmap('globe', [p[:5] for p in G], C, '이 페이지에 나오는 산지의 세계 지도. 캐나다는 아래 별도 지도.', focus=('GBR', 'FRA', 'DNK', 'DEU', 'ISR', 'ZAF', 'CHN', 'AUS'), fbase=tint(C, .26))
    o.append(chart('이 페이지의 산지', mapbox(m) + numlist([(p[0], p[7], p[5], p[6]) for p in G]).replace('class="nl"', 'class="nl nl4"'), '캐나다 지도는 아래 캐나다 구역에') + '</section>')

    o.append(sec('02', 'canada', '캐나다: 따로 익혀 섞는 솜씨', '옥수수, 호밀, 보리를 <b>곡물마다 따로</b> 증류하고 숙성한 다음 섞는 방식. 호밀이 적어도 관습으로 "라이"라 부르는 나라.'))
    CP = [(1, -97.0, 50.63, 0, -4, pn('gimli'), '매니토바 김리 · 디아지오'), (2, -83.0, 42.32, -8, -12, pn('hiramwalker'), '온타리오 윈저 · 롯 넘버 40'), (3, -114.07, 51.05, 0, -4, pn('alberta'), '앨버타 캘거리 · 산토리'), (4, -79.56, 43.2, 12, -14, '포티 크릭', '온타리오 그림즈비')]
    cm = pinmap('canada', [p[:5] for p in CP], CA, '캐나다 증류소 지도. 1 김리, 2 하이럼 워커, 3 앨버타 디스틸러스, 4 포티 크릭.', focus=('CAN',), fills={'Alberta': tint(CA, .2), 'Manitoba': tint(CA, .2), 'Ontario': tint(CA, .2)},
                labels=[(-114.6, 55.5, '앨버타', 13, CA), (-97.6, 55.5, '매니토바', 13, CA), (-86.5, 50.6, '온타리오', 13, CA)])
    o.append(chart('증류소의 자리', mapbox(cm) + numlist([(p[0], CA, p[5], p[6]) for p in CP]).replace('class="nl"', 'class="nl nl4"'), '이름을 누르면 설명 창', '캐나디안 클럽의 뿌리는 온타리오 윈저 워커빌. 지금의 상표 주인은 산토리.'))
    o.append('<div class="g3">' + box('바탕 위스키', '연속식 증류기로 높은 도수까지 증류해 쓰던 통에서 익힌 가볍고 순한 원액.') + box('향 위스키', '더 낮은 도수로 증류해 곡물의 향을 남긴 원액. 호밀이 큰 몫.')
             + box('9.09% 규칙', '2년 이상 나무통에서 익힌 다른 술이나 와인을 <b>9.09%</b>까지 더할 수 있음(위스키 애드버킷). 위스키 열에 하나꼴. 도수는 40% 이상, 숙성은 3년 이상(연방 식품 기준 초안의 문안).') + '</div>')
    o.append(shelf(CANADA, CA) + '</section>')

    o.append(sec('03', 'world', '새로 떠오른 산지', '와인의 나라는 와인 통으로, 호밀의 나라는 호밀로, 옥수수의 나라는 옥수수로. 저마다 <b>가까이 있는 것</b>으로 만드는 위스키.'))
    o.append(shelf(WORLD, WD))
    o.append('<div class="g2">' + box('스웨덴 맥미라', '1999년에 시작한 스웨덴의 첫 위스키 증류소. 2024년 8월 파산, 10월 옛 주주가 인수. 그 뒤 새로 증류하기보다 갖고 있던 술을 병에 담는 데 집중한다는 2025년 소식.')
             + box('뉴질랜드', '1997년 더니든의 윌로뱅크가 문을 닫으며 끊겼다가 지금은 20곳이 넘는 싱글 몰트 증류소. 카드로나, 포케노, 톰슨, 스케이프그레이스(위스키 애드버킷).') + '</div></section>')
    return page('others', title='캐나다 · 그 외 위스키', h1='호밀과 와인 통<br><em>캐나다</em> 그리고 더',
                sub='크라운 로열과 롯 넘버 40의 <b>캐나다</b>, 웨일스에서 태즈메이니아까지 새 산지의 대표 병 <b>열일곱 가지</b>.',
                facts=[('17', '병', '이 페이지에서 소개하는 위스키'), ('9.09', '%', '캐나다에서 더할 수 있는 다른 술'), ('3', '년', '캐나다의 최소 숙성(연방 기준 초안)'), ('2023', '년', '중국 더 촨의 첫 병')],
                toc=[('map', '지도', C), ('canada', '캐나다', CA), ('world', '새 산지', WD)],
                body=''.join(o), sources=EXTRA + srcs_of(CANADA, WORLD),
                search='캐나다와 그 외 나라 위스키 페이지. 크라운 로열, 캐나디안 클럽, 롯 넘버 40, 앨버타 프리미엄, 포티 크릭, 펜더린, 코츠월즈, 아모릭, 스타우닝, 슬리르스, 스타워드, 설리번스 코브, 더 촨, 베인스, 밀크 앤드 허니.',
                css='.nl4{grid-template-columns:repeat(4,minmax(0,1fr));gap:10px 18px;margin-top:14px}@media(max-width:900px){.nl4{grid-template-columns:repeat(2,minmax(0,1fr))}}')
