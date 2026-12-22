"""위스키 나라별: 스코틀랜드. 산지 지도는 whisky.py의 scot_map(), SPEY는 speyside.py에서 사용. 상품 자료는 2026년 12월에 읽은 메이커와 전문지 페이지."""
from whisky_lands import *

C = INFO['scotland']['c']
SP, HI, IS, CB, LO, BL = '#A3462B', '#A8701A', '#3F5A4C', '#3E6FA0', '#5F8040', '#6B5B4A'
MOM = 'https://www.masterofmalt.com/'

SPEY = [
    w(f'{pn("macallan", "맥캘란")} 셰리 오크 12년', 'The Macallan Sherry Oak 12', '스페이사이드 · 싱글 몰트',
      ('통', '스페인 헤레스에서 셰리로 길들인 오크통. <b>유럽 오크</b>가 이끄는 맛'), ('도수', '12년, 40%(영국 판매처 기준)'),
      ('만듦', '색을 더하지 않음. 같은 줄에 18년, 25년, 30년'), ('컷', '약 16%만 통으로(맥캘란 측 설명)'),
      ('맛', '말린 과일, 생강, 오크 향신료(맥캘란)'),
      src=['https://themacallan.com/en-us/single-malt-scotch-whisky/sherry-oak-12-years-old', 'https://www.themacallan.com/en/whisky/single-malts/sherry-oak/sherry-oak-12-years-old', MOM + 'whiskies/the-macallan/the-macallan-12-year-old-sherry-oak-whisky/?srh=1']),
    w('맥캘란 더블 캐스크 12년', 'The Macallan Double Cask 12', '스페이사이드 · 싱글 몰트',
      ('통', '<b>유럽 오크와 미국 오크</b> 둘 다 셰리로 길들인 통. 버번 통은 없음'), ('도수', '12년, 43%(미국 기준)'),
      ('맛', '퍼지, 감귤, 부드러운 향신료(맥캘란)'), ('이야기', '셰리 오크와의 차이는 미국 오크의 단맛. 2016년 10월 미국에 나옴'),
      src=['https://www.themacallan.com/en/single-malt-scotch-whisky/double-cask-12-years-old', 'https://www.bevnet.com/spirits/2016/macallan-unveils-double-cask-12-years-old']),
    w('맥캘란 트리플 캐스크 12년', 'Triple Cask Matured 12', '스페이사이드 · 싱글 몰트',
      ('통', '셰리로 길들인 유럽 오크 + 셰리로 길들인 미국 오크 + 미국 버번 통의 세 가지'), ('도수', '12년, 40~43%'),
      ('이야기', '옛 이름은 <b>파인 오크</b>. 지금 맥캘란 미국 사이트의 목록에는 보이지 않지만 단종 공지는 찾지 못함. 면세점에는 셰리 오크통의 컬러 컬렉션(12~30년)'),
      src=['https://www.themacallan.com/en/triple-cask-matured-12-years-old', 'https://www.themacallan.com/en-us/single-malt-scotch-whisky/colour-collection']),
    w(f'{pn("glenfiddich", "글렌피딕")} 12년', 'Glenfiddich 12', '더프타운 · 싱글 몰트',
      ('통', '미국 버번 통과 스페인 셰리 통에서 12년 넘게, 큰 오크 통에서 한데 어울리게'), ('도수', '12년, 40%'),
      ('컷', '하트는 전체의 약 15%(디퍼즈 가이드)'), ('맛', '싱싱한 배, 크림, 은은한 오크(글렌피딕)'), ('이야기', '글렌피딕이 "집안의 대표작"이라 부르는 술'),
      src=['https://media.glenfiddich.com/ca/collection/core-range/12-year-old/', 'https://www.diffordsguide.com/producers/590/glenfiddich-distillery/history']),
    w('글렌피딕 15년 솔레라', 'Glenfiddich 15 Solera', '더프타운 · 싱글 몰트',
      ('통', '버번 통, 셰리 통, 새 미국 오크의 세 갈래를 한 통에'), ('도수', '15년, 40%'),
      ('만듦', '1998년부터 쓴 약 35,000 L의 <b>솔레라 통</b>. 늘 절반을 남기고 채워 한 번도 비운 적이 없음'), ('맛', '셰리 오크, 마지팬, 계피, 생강(글렌피딕)'),
      ('이야기', '몰트 마스터 데이비드 스튜어트가 스페인 셰리 양조장에서 얻은 생각'),
      src=['https://media.glenfiddich.com/in/collection/core-range/15-year-old/', MOM + 'blog/post/the-story-behind-glenfiddich-solera-on-its-25th-anniversary.aspx', 'https://www.thewhiskyexchange.com/p/2091/glenfiddich-15-year-old-solera']),
    w(f'{pn("balvenie", "발베니")} 12년 더블우드', 'The Balvenie DoubleWood 12', '더프타운 · 싱글 몰트',
      ('통', '미국 오크에서 12년, 유럽 오크 올로로소 셰리 통에서 <b>9개월 더</b>'), ('도수', '12년. 미국 43%, 영국과 일본 40%'),
      ('맛', '과일, 꿀, 바닐라 향신료(발베니)'), ('이야기', '1993년에 나온 이른 피니시 위스키(마스터 오브 몰트)'),
      src=['https://shop.us.thebalvenie.com/products/the-balvenie-doublewood-12', MOM + 'whiskies/balvenie/balvenie-doublewood-12-year-old-whisky/?sku=1767']),
    w('발베니 14년 캐리비안 캐스크', 'The Balvenie Caribbean Cask 14', '더프타운 · 싱글 몰트',
      ('통', '버번 통에서 14년, 그다음 <b>카리브해 럼</b>을 담았던 통에서 마무리'), ('도수', '14년, 43%(일본 기준)'),
      ('맛', '크림 같은 토피, 싱싱한 과일, 바닐라(일본 수입사 산토리)'),
      src=['https://www.suntory.co.jp/whisky/balvenie/product/']),
    w(f'{pn("glenlivet", "더 글렌리벳")} 12년', 'The Glenlivet 12', '스페이사이드 · 싱글 몰트',
      ('통', '유럽 오크와 미국 오크. "더블 오크"라 적은 병도 있음'), ('도수', '12년, 40%'), ('만듦', '광물질 많은 조지스 웰의 샘물'),
      ('맛', '파인애플 같은 열대 과일, 복숭아, 배, 바닐라(글렌리벳)'),
      src=['https://theglenlivet.com/en-us/the-collection/12-year-old', 'https://www.theglenlivet.com/en-gb/whisky/12-year-old-double-oak-engraved/']),
    w(f'{pn("glengrant", "글렌 그란트")} 12년 · 아보랄리스', 'Glen Grant 12 · Arboralis', '로시스 · 싱글 몰트',
      ('통', '버번 통과 셰리 통(주인 회사 캄파리의 자료)'), ('도수', '12년 43%, 연수 없는 아보랄리스 40%'),
      ('만듦', '키 크고 가는 증류기와 물로 식히는 정류기'), ('맛', '12년은 과일, 견과, 맥아, 바닐라. 아보랄리스는 꽃과 레몬(캄파리)'),
      src=['https://www.campariacademy.com/es-ar/capacitacion/glen-grant-scotch-whiskey', 'https://www.whisky.com/whisky-database/details/glen-grant-1937c752b9.html', 'https://www.danmurphys.com.au/product/DM_90171/the-glen-grant-arboralis-single-malt-scotch-whisky-700ml']),
    w(f'{pn("glenfarclas", "글렌파클라스")} 105', 'Glenfarclas 105', '발린달록 · 싱글 몰트',
      ('도수', '연수 없음, <b>60%</b>. 105는 영국식 프루프로 60%라는 뜻'), ('만듦', '직화 증류기로 두 번'),
      ('맛', '꿀, 프랄린, 센 향신료, 말린 과일(디퍼즈 가이드, 20년 숙성판)'), ('이야기', '1968년, 통 도수 그대로 병에 담아 판 첫 증류소(마스터 오브 몰트)'),
      src=[MOM + 'blog/post/its-glenfarclas-105-day.aspx', 'https://www.diffordsguide.com/beer-wine-spirits/2917/glenfarclas-glenfarclas-105', 'https://glenfarclas.com/production/']),
    w(f'{pn("aberlour", "아벨라워")} 아부나흐', "Aberlour A'bunadh", '아벨라워 · 싱글 몰트',
      ('통', '<b>처음 채우는 올로로소 셰리 통 100%</b>'), ('도수', '연수 없음. 통 도수 그대로라 배치마다 다름, 대략 59~61%'),
      ('만듦', '냉각 여과 없이 번호를 매긴 배치로'), ('맛', '검은 체리, 생강, 다크 초콜릿(메이커 자료)'),
      ('이야기', '창업자 플레밍이 알던 1880년대의 맛을 되살린 술, 1990년대 말부터'),
      src=['https://www.aberlour.com/en/therange/abunadh', 'https://www.thewhiskyexchange.com/b/40/aberlour-single-malt-scotch-whisky?pg=1', 'https://www.countryandtownhouse.com/food-and-drink/aberlour-abunadh-whisky/']),
]
HIGH = [
    w(f'{pn("glenmorangie", "글렌모렌지")} 오리지널 12년', 'Glenmorangie The Original 12', '테인 · 싱글 몰트',
      ('통', '버번 통'), ('도수', '12년, 40%'), ('컷', '약 74~75%에서 시작해 60%까지 천천히(스피리츠 비즈니스)'),
      ('맛', '감귤, 익은 복숭아, 바닐라, 끝에 아몬드와 코코넛(글렌모렌지)'), ('이야기', '<b>2024년 7월 발표로 10년에서 12년으로 바뀐 대표작</b>'),
      src=['https://www.glenmorangie.com/products/the-original-12-years-old/', 'https://www.thespiritsbusiness.com/2024/07/glenmorangie-reimagines-the-original/', 'https://www.thespiritsbusiness.com/2017/08/tour-glenmorangie-distillery-in-pictures-with-dr-bill-lumsden/4']),
    w(f'{pn("glendronach", "글렌드로낙")} 12년', 'The Glendronach Original 12', '하일랜드 · 싱글 몰트',
      ('통', '페드로 히메네스와 올로로소, <b>셰리 통만</b>'), ('도수', '12년, 43%. 색을 더하지 않음'),
      ('맛', '초콜릿 프랄린, 생강빵, 햇볕에 말린 건포도(글렌드로낙)'), ('이야기', '12·15·18년의 지금 구성은 2009년부터'),
      src=['https://www.glendronachdistillery.com/en-gb/our-whisky/original-aged-12-years', 'https://www.glendronachdistillery.com/our-story/', 'https://www.brown-forman.com/brand/glendronach-0']),
    w(f'{pn("dalmore", "달모어")} 12년', 'The Dalmore 12', '알네스 · 싱글 몰트',
      ('통', '미국 버번 통에서 시작해 일부를 마투살렘 올로로소 셰리 통으로. 한 판매점은 9년 뒤 절반을 3년 더라고 설명'), ('도수', '12년, 40%'),
      ('맛', '감귤, 초콜릿, 향신료, 볶은 커피(달모어)'),
      src=['https://www.thedalmore.com/en-us/our-collections/the-principal-collection/the-12/', 'https://uk.flaviar.com/products/dalmore-12-year-old-whisky-700', 'https://whiskymag.com/articles/aged-180-years/']),
    w(f'{pn("oban", "오반")} 14년', 'Oban 14', '오반 항구 · 싱글 몰트',
      ('도수', '14년, 43%'), ('만듦', '아주 작은 증류기와 바깥 지붕 사이의 나무 웜 텁'), ('맛', '오렌지 껍질, 정향, 달고도 박하 같은 산뜻함(디아지오)'),
      ('이야기', '읍내 한가운데의 작고 오래된 증류소'),
      src=['https://www.malts.com/en/products/oban-14-year-old-single-malt-scotch-whisky-70cl', 'https://www.malts.com/en/distilleries/oban', MOM + 'whiskies/oban-14-year-old-whisky/']),
    w(f'{pn("talisker", "탈리스커")} 10년', 'Talisker 10', '스카이 섬 · 싱글 몰트',
      ('곡물', '맥아 22 ppm'), ('통', '미국 오크에서 10년 넘게'), ('도수', '10년, 45.8%'), ('컷', '74% → 65%(디퍼즈 가이드)'),
      ('맛', '피트 연기, 바다 소금, 후추처럼 매운 긴 끝맛(디아지오)'),
      src=['https://www.malts.com/en-us/products/single-malt-whisky/talisker-10-year-old-single-malt-scotch-whisky-750ml', 'https://www.diffordsguide.com/producers/72/talisker-distillery']),
    w(f'{pn("highlandpark", "하일랜드 파크")} 12년', 'Highland Park 12', '오크니 · 싱글 몰트',
      ('곡물', '맥아 일부를 <b>헤더가 섞인 오크니 피트</b>로 말림'), ('통', '셰리로 길들인 유럽·미국 오크의 첫 통에 다시 채운 통을 섞음'), ('도수', '12년, 40%'),
      ('맛', '헤더 꿀, 탄 오렌지, 재스민, 과일 케이크(하일랜드 파크)'),
      src=['https://www.highlandparkwhisky.com/en/single-malt-whisky/12-year-old', 'https://www.diffordsguide.com/producers/217/highland-park-distillery', MOM + 'distilleries/highland-park-whisky-distillery/?srh=1']),
]
ISLAY = [
    w(f'{pn("laphroaig", "라프로익")} 10년', 'Laphroaig 10', '아일라 · 싱글 몰트',
      ('곡물', '맥아 40~45 ppm'), ('통', '버번 통 10년'), ('도수', '10년. 시장에 따라 40% 또는 43%'), ('컷', '초류를 45분 흘려보낸 뒤 첫 컷(라프로익)'),
      ('맛', '뜻밖의 단맛, 소금기, 겹겹의 피트, 달콤한 해초(라프로익)'),
      src=['https://www.laphroaig.com/en/10-year-old', 'https://distiller.com/spirits/laphroaig-10']),
    w(f'{pn("lagavulin", "라가불린")} 16년', 'Lagavulin 16', '아일라 · 싱글 몰트',
      ('곡물', '맥아 35 ppm'), ('도수', '<b>16년</b>, 43%. 대표 병치고 긴 숙성'), ('컷', '72% → 59%, 피트 많은 늦은 부분까지(방문기와 2006년 책)'),
      ('맛', '진한 피트 연기, 아이오딘, 해초, 깊은 단맛(디아지오)'),
      src=['https://www.malts.com/en-us/products/lagavulin-16-year-old-single-malt-scotch-whisky-750ml']),
    w(f'{pn("ardbeg", "아드벡")} 10년', 'Ardbeg Ten', '아일라 · 싱글 몰트',
      ('곡물', '맥아 50~65 ppm(출처마다 다름)'), ('통', '버번 통'), ('도수', '10년, 46%, 냉각 여과 없음'),
      ('맛', '연기 밴 과일, 레몬과 라임, 박하, 타르, 에스프레소(아드벡)'), ('이야기', '2000년에 나와 아드벡의 기둥이 된 술'),
      src=['https://www.ardbeg.com/en-int/products/ardbeg-ten-years-old', 'https://www.diffordsguide.com/en-au/beer-wine-spirits/1305/ardbeg-ten-10-year-old']),
    w(f'{pn("bowmore", "보모어")} 12년', 'Bowmore 12', '아일라 · 싱글 몰트',
      ('곡물', '맥아 25~30 ppm, 중간 피트(베리 브라더스)'), ('통', '버번 통과 올로로소 셰리 통에서 12년 뒤 한데 섞음'), ('도수', '12년, 40%'),
      ('맛', '레몬, 헤더 꿀, 부드러운 연기, 다크 초콜릿(보모어)'),
      src=['https://www.bbr.com/products-3927-bowmore-12-year-old-islay-single-malt-whisky-40-0%25', 'https://www.sainsburys.co.uk/gol-ui/product/bowmore-aged-12-years-single-malt-scotch-whisky-70cl', 'https://www.bowmore.com/en/our-history']),
    w(f'{pn("bruichladdich", "브룩라디")} 클래식 라디', 'The Classic Laddie', '아일라 · 싱글 몰트',
      ('곡물', '스코틀랜드 보리 100%, <b>피트 없음</b>'), ('통', '아일라에서만 미국 오크로 숙성. 배치마다 섞은 통을 코드로 공개'), ('도수', '연수 없음, 50%'),
      ('맛', '꽃, 우아함(브룩라디)'), ('이야기', '아일라가 모두 피트는 아니라는 본보기'),
      src=['https://www.bruichladdich.com/products/bruichladdich-the-classic-laddie', 'https://bruichladdich.com/blogs/philosophy/transparency']),
    w('옥토모어 17 시리즈', 'Octomore 17.1 ~ 17.4', '아일라 브룩라디 · 싱글 몰트',
      ('곡물', '맥아 81 · 81 · 132.1 · 108.2 ppm(17.1~17.4, 2026년)'), ('통', '.1은 버번 통, .2는 같은 술을 다른 통에, .3은 아일라 보리'), ('도수', '5~7년, 59.5~62.6%'),
      ('이야기', '어리고, 독하고, 피트는 세계 최고로 밀어붙이는 연작. 가장 높았던 것은 2017년 8.3의 309.1 ppm'),
      src=['https://whiskyadvocate.com/octomore-17-details', MOM + 'octomore-seventeen-launch']),
    w(f'{pn("caolila", "쿨 일라")} 12년', 'Caol Ila 12', '아일라 · 싱글 몰트',
      ('곡물', '맥아 35 ppm'), ('도수', '12년, 43%'), ('컷', '75% → 65%, 이르게 끊어 가벼운 연기(방문기와 2006년 책)'),
      ('맛', '단 시작, 가볍고 향긋한 연기, 긴 끝맛(디아지오)'), ('이야기', '조니 워커의 연기를 맡는 "아일라의 집"'),
      src=['https://www.malts.com/en-gb/products/caol-ila-12-year-old-single-malt-scotch-whisky-70cl', 'https://www.whisky.com/whisky-database/details/caol-ila.html']),
]
SOUTH = [
    w(f'{pn("springbank", "스프링뱅크")} 10년', 'Springbank 10', '캠벨타운 · 싱글 몰트',
      ('통', '버번 60%, 셰리 40%'), ('도수', '10년, 46%'), ('만듦', '가벼운 피트, <b>2.5회 증류</b>. 몰팅부터 병입까지 제 손으로'), ('컷', '76% → 60%(양조·증류 전문지, 2014)'),
      ('맛', '곡물, 오렌지 과육, 헤더 꿀, 바다 소금(스프링뱅크)'),
      src=['https://www.springbank.scot/?p=120491', 'https://www.springbank.scot/?p=43169']),
    w(f'{pn("auchentoshan", "오켄토션")} 쓰리 우드', 'Auchentoshan Three Wood', '로랜드 · 싱글 몰트',
      ('통', '버번 → 올로로소 셰리 → 페드로 히메네스 셰리의 <b>세 통</b>'), ('도수', '연수 없음, 43%'), ('만듦', '세 번 증류'), ('컷', '세 번째 증류에서 82.6% → 80%(디퍼즈 가이드)'),
      ('맛', '블랙커런트, 흑설탕, 오렌지, 자두, 건포도(오켄토션)'),
      src=['https://www.auchentoshan.com/core-range/three-wood', 'https://www.thewhiskyexchange.com/p/7957/auchentoshan-three-wood', 'https://www.diffordsguide.com/producers/18/auchentoshan-distillery']),
    w(f'{pn("glenkinchie", "글렌킨치")} 12년', 'Glenkinchie 12', '로랜드 · 싱글 몰트',
      ('도수', '12년, 43%'), ('맛', '맥아, 아몬드, 헤이즐넛, 마누카 꿀(마스터 오브 몰트)'), ('이야기', '조니 워커 블랙 라벨의 로랜드 모서리'),
      src=[MOM + 'whiskies/glenkinchie/glenkinchie-12-year-old-whisky/?sku=2113']),
]
BLENDS = [
    w('조니 워커 블랙 라벨 12년', 'Johnnie Walker Black Label', '디아지오 · 블렌디드',
      ('곡물', '몰트 + 그레인. 클라이넬리시, 카듀, 글렌킨치, 쿨 일라에 캐머런브리지 그레인(마스터 오브 몰트)'), ('도수', '12년, 40%'),
      ('맛', '단 과일, 향신료, 바닐라를 감싼 연기(조니 워커)'), ('이야기', '1909년 라벨 색을 이름으로(위스키피디아. 다른 자료는 1906년)'),
      src=['https://www.johnniewalker.com/en-kr/our-whisky/core-range/johnnie-walker-black-label', MOM + 'whiskies/johnnie-walker-black-label-12-year-old-whisky/?srh=1', 'https://scotchwhisky.com/whiskypedia/2424/johnnie-walker/']),
    w('조니 워커 블루 라벨', 'Johnnie Walker Blue Label', '디아지오 · 블렌디드',
      ('곡물', '벤리네스, 카듀, 클라이넬리시, 쿨 일라에 캐머런브리지와 <b>문 닫은 포트 던다스</b>의 그레인(위스키 워시)'), ('도수', '연수 없음, 43%(남아공 기준)'),
      ('만듦', '"통 만 개 가운데 하나"만 고른다는 설명'), ('맛', '바닐라, 꿀, 장미 꽃잎(조니 워커)'), ('이야기', '1992년 "올디스트"로 나와 1994년 지금 이름'),
      src=['https://johnniewalker.com/en-za/our-whisky/core-range/johnnie-walker-blue-label', 'https://thewhiskeywash.com/scotch-whiskey/the-ultimate-guide-to-johnnie-walker-blue-label/']),
    w('발렌타인 17년', "Ballantine's 17", '페르노리카 · 블렌디드',
      ('곡물', '옛 바탕 몰트는 "위대한 일곱": 아드벡, 풀트니, 스카파, 글렌카담, 발블레어, 밀튼더프, 글렌버기(산토리)'), ('도수', '17년, 40%'),
      ('맛', '꿀의 단맛, 크림 같은 바닐라(발렌타인)'), ('이야기', '1937년 조지 로버트슨이 시험 배합, 1938년 말 첫 수출'),
      src=['https://www.ballantines.com/en/range/ballantines-17-year-old/', 'https://www.suntory.co.jp/whisky/Ballantine/chp-06-e.html']),
    w('시바스 리갈 12년', 'Chivas Regal 12', '페르노리카 · 블렌디드',
      ('곡물', '스페이사이드의 <b>스트라스아일라</b>가 한가운데'), ('도수', '12년, 40%'), ('맛', '아삭한 과수원 과일, 들꽃 헤더, 꿀(시바스)'),
      ('이야기', '시바스 리갈이라는 이름은 1909년부터. 스트라스아일라는 1786년에 세운 증류소'),
      src=['https://www.chivas.com/en/collection/chivas-12/', 'https://www.chivas.com/en-us/faq/', 'https://www.diffordsguide.com/beer-wine-spirits/764/chivas-regal-12-year-old']),
    w('로얄 살루트 21년', 'Royal Salute 21', '페르노리카 · 블렌디드',
      ('도수', '21년, 40%'), ('맛', '배, 감귤, 오렌지 마멀레이드, 헤이즐넛(로얄 살루트)'), ('이야기', '<b>1953년 엘리자베스 2세 대관식</b>을 기려 만든 술. 이름은 21발의 예포에서'),
      src=['https://www.royalsalute.com/en/whisky/21-year-old-the-signature-blend/', 'https://www.royalsalute.com/en/history/', 'https://www.royalsalute.com/en-us/faqs/']),
]


def build():
    import whisky as wk
    from whisky import DISTS, DIST_POP, REG, scot_map
    o = []
    side = numlist([(n, INK, f'{pn(DIST_POP[n], name)} · {REG[r][1]}', d) for n, name, r, lon, lat, d in DISTS])
    key = ''.join(f'<span><i style="--c:{REG[k][0]}"></i>{REG[k][1]}</span>' for k in ('highland', 'lowland', 'speyside', 'islay', 'campbeltown'))
    key += f'<span><i class="dash" style="--c:{REG["speyside"][0]}"></i>스페이사이드: 하일랜드 지방정부에 속한 스페이 강 상류 지역(대략)</span>'
    o.append(sec('01', 'map', '다섯 산지와 증류소',
                 '스코틀랜드 법은 지명 다섯을 지킴. 아일라와 캠벨타운은 <b>보호 지역</b>, 하일랜드, 로랜드, 스페이사이드는 <b>보호 지방</b>. 그 이름을 라벨에 쓰려면 그곳에서 증류해야 함.'))
    o.append(chart('산지와 이 페이지에 나오는 증류소', mapbox(scot_map(), side, below=f'<div class="wk-key">{key}</div>'), '이름을 누르면 설명 창. 경계는 법 조문을 따라 그린 대략의 위치',
                   '하일랜드와 로랜드의 경계는 법이 적은 선: 클라이드만 남쪽 해안을 따라 그리녹, 카드로스 역, 캠시 펠스의 얼스 시트, 월리스 기념탑, 밀너손, 브리지 오브 언, 테이 강 남쪽 해안을 따라 북해까지. '
                   '스페이사이드는 모레이(Moray) 지방정부의 여덟 구역과 하일랜드 지방정부에 속한 스페이 강 상류 지역(배드녹·스트래스스페이).'))
    o.append('<div class="g2">' + box('섬은 법으로는 하일랜드',
                                      '흔히 말하는 "아일랜즈(섬)"는 법의 지명이 아님. 스카이 섬의 탈리스커, 오크니의 증류소들은 법으로는 하일랜드. 스카치 위스키 협회의 지도도 "다섯 산지".')
             + box('지명은 맛의 규칙이 아님',
                   '법이 정한 것은 <b>증류한 곳</b>뿐, 맛의 기준은 없음. 아일라에도 2 ppm 남짓의 거의 피트 없는 맥아를 쓰는 곳(분나하벤, 한 매체의 수치)이 있고, 하일랜드의 탈리스커는 22 ppm. '
                   '산지는 맛을 짐작하는 출발점일 뿐.') + '</div>')
    o.append('</section>')

    o.append(sec('02', 'speyside', '스페이사이드',
                 '스페이 강을 따라 증류소가 가장 촘촘한 산지. 스카치 위스키 협회의 지도에 실린 증류소 셋 가운데 하나가 이곳.'))
    o.append('<a class="door" href="speyside.html"><h3>스페이사이드 상세 지도</h3><p>아홉 지역의 확대 지도와 증류소 55곳. 맥캘란, 글렌피딕, 발베니, 글렌리벳을 비롯한 대표 병 스물일곱 가지도 이 쪽으로 모음.</p><b>지도 펼치기 →</b></a></section>')
    o.append(sec('03', 'highland', '하일랜드와 섬', '가장 넓은 산지. 북쪽 끝의 키 큰 증류기부터 항구의 작은 증류기, 스카이와 오크니의 연기까지 한 이름 아래.'))
    o.append(shelf(HIGH, HI) + '</section>')
    o.append(sec('04', 'islay', '아일라', '피트의 섬. 다만 브룩라디처럼 피트를 쓰지 않는 술도 있음. 같은 35 ppm이어도 라가불린과 쿨 일라가 다른 까닭은 <a href="index.html#cuts">미들컷</a> 참고.'))
    o.append(shelf(ISLAY, IS) + '</section>')
    o.append(sec('05', 'south', '캠벨타운과 로랜드', '한때 증류소가 서른 곳 넘던 캠벨타운에는 세 곳이 남고, 로랜드에는 세 번 증류의 전통이 남음.'))
    o.append(shelf(SOUTH, LO) + '</section>')
    o.append(sec('06', 'blends', '블렌디드 스카치', '몰트와 그레인을 섞은 술. 라벨의 숙성 연수는 병 속 <b>가장 어린 위스키</b> 기준. 어떤 증류소가 들어가는지는 회사가 다 밝히지 않아 전문지의 설명을 함께 적음.'))
    o.append(shelf(BLENDS, BL))
    o.append(cards([
        dict(no='SINGLE MALT', name='싱글 몰트', color=SP, soft=tint(SP, .1), line='한 증류소, 맥아 보리만', desc='물과 맥아 보리만으로 단식 증류기에서 증류. 이 페이지의 병 대부분.'),
        dict(no='SINGLE GRAIN', name='싱글 그레인', color=HI, soft=tint(HI, .1), line='한 증류소, 다른 곡물도', desc='대개 코페이 방식의 연속식 증류기. 블렌디드의 바탕.'),
        dict(no='BLENDED', name='블렌디드 셋', color=BL, soft=tint(BL, .1), line='몰트끼리, 그레인끼리, 둘을 함께', desc='블렌디드 몰트, 블렌디드 그레인, 블렌디드 스카치. 앞의 둘을 더해 법의 다섯 갈래.'),
    ], cols=3))
    o.append(box('스카치라는 이름의 조건', '곡물 자신의 효소로 당화, 94.8% 미만으로 증류, 700 L 이하의 오크통에 담아 <b>스코틀랜드에서 3년 이상</b>, 40% 이상으로 병입. 더할 수 있는 것은 물과 캐러멜 색소(E150a)뿐. '
                 '다른 나라와의 비교는 <a href="index.html#rules">나라마다 다른 규칙</a>.'))
    o.append('</section>')
    base = [s for s in wk.SOURCES if any(k in s[1] for k in ('legislation.gov.uk', 'scotch-whisky.org.uk', 'Technical_File', 'drinkhacker', 'most-heavily', 'what-does-ppm', 'laphroaig/process', 'naturalearth', 'how-to-make-whisky', 'longrow'))]
    dist = [s for s in wm.SOURCES if not any(k in s[1] for k in ('yoshu', 'suntory', 'nikka', 'gov-online', 'hombo', 'kirin', 'worldwhiskies', 'kyodo', 'spiritsbusiness', 'bevnet', 'shaved'))]
    return page('scotland', title='스카치 위스키', h1='산지와 통으로 읽는<br><em>스카치</em>',
                sub='증류소 158곳의 나라. 다섯 산지를 지도에서 짚고, 이름난 증류소의 대표 병 <b>스물한 가지</b>가 어떤 통에서 몇 년을 보내고 어떤 맛이 나는지를 한 장씩 정리.',
                facts=[('158', '곳', '운영 중인 증류소(2026.10)'), ('13.4', '억 병', '2025년 수출, 70 cl 기준'), ('3', '년', '최소 숙성'), ('5', '곳', '법이 지키는 산지')],
                toc=[('map', '산지 지도', C), ('speyside', '스페이사이드', SP), ('highland', '하일랜드와 섬', HI), ('islay', '아일라', IS), ('south', '캠벨타운 · 로랜드', LO), ('blends', '블렌디드', BL)],
                body=''.join(o), sources=base + srcs_of(HIGH, ISLAY, SOUTH, BLENDS) + dist,
                search='스카치 위스키 나라별 페이지. 스코틀랜드 다섯 산지 지도와 증류소 22곳, 대표 위스키 21병의 통, 숙성, 도수, 맛: 글렌모렌지, 글렌드로낙, 달모어, 오반, 탈리스커, 하일랜드 파크, 라프로익, 라가불린, 아드벡, 보모어, 브룩라디, 옥토모어, 쿨 일라, 스프링뱅크, 오켄토션, 조니 워커, 발렌타인, 시바스 리갈, 로얄 살루트.')
