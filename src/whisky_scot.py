"""위스키 나라별: 스코틀랜드. 산지 지도는 whisky.py의 scot_map(), SPEY는 speyside.py에서 사용. 상품 자료는 2026년 12월에 읽은 메이커와 전문지 페이지."""
from whisky_lands import *

C = INFO['scotland']['c']
SP, HI, IS, CB, LO, BL = '#A3462B', '#A8701A', '#3F5A4C', '#3E6FA0', '#5F8040', '#6B5B4A'
MOM = 'https://www.masterofmalt.com/'

SPEY = [
    w(f'{pn("macallan", "맥캘란")} 셰리 오크 12년', 'The Macallan Sherry Oak 12', '스페이사이드 · 싱글 몰트',
      ('이야기', '작은 증류기의 진한 술을 스페인에서 셰리로 길들인 통에만 담음. 색소를 넣지 않아 짙은 색도 통에서 온 것'), ('맛', '말린 과일, 생강, 오크 향신료'), ('통', '셰리로 길들인 오크통. <b>유럽 오크</b>가 이끎'), ('도수', '12년, 40%'),
      src=['https://themacallan.com/en-us/single-malt-scotch-whisky/sherry-oak-12-years-old', 'https://www.themacallan.com/en/whisky/single-malts/sherry-oak/sherry-oak-12-years-old', MOM + 'whiskies/the-macallan/the-macallan-12-year-old-sherry-oak-whisky/?srh=1']),
    w('맥캘란 더블 캐스크 12년', 'The Macallan Double Cask 12', '스페이사이드 · 싱글 몰트',
      ('이야기', '같은 셰리 통이라도 미국 오크를 섞어, 셰리 오크보다 바닐라와 신선한 과일의 단맛이 앞섬'), ('맛', '퍼지, 감귤, 부드러운 향신료'), ('통', '셰리로 길들인 <b>유럽 오크와 미국 오크</b>. 버번 통은 없음'), ('도수', '12년, 43%'),
      src=['https://www.themacallan.com/en/single-malt-scotch-whisky/double-cask-12-years-old', 'https://www.bevnet.com/spirits/2016/macallan-unveils-double-cask-12-years-old']),
    w('맥캘란 트리플 캐스크 12년', 'Triple Cask Matured 12', '스페이사이드 · 싱글 몰트',
      ('이야기', '셰리 통만 쓰던 맥캘란이 버번 통까지 더한 갈래. 옛 이름은 <b>파인 오크</b>'), ('통', '셰리로 길들인 유럽 오크와 미국 오크, 그리고 버번 통'), ('도수', '12년, 40~43%'),
      src=['https://www.themacallan.com/en/triple-cask-matured-12-years-old', 'https://www.themacallan.com/en-us/single-malt-scotch-whisky/colour-collection']),
    w(f'{pn("glenfiddich", "글렌피딕")} 12년', 'Glenfiddich 12', '더프타운 · 싱글 몰트',
      ('이야기', '1963년 싱글 몰트를 세계에 알린 집의 대표작. 증류를 일찍 끊어 배와 사과처럼 가벼움'), ('맛', '싱싱한 배, 크림, 은은한 오크'), ('통', '버번 통과 셰리 통'), ('도수', '12년, 40%'),
      src=['https://media.glenfiddich.com/ca/collection/core-range/12-year-old/', 'https://www.diffordsguide.com/producers/590/glenfiddich-distillery/history']),
    w('글렌피딕 15년 솔레라', 'Glenfiddich 15 Solera', '더프타운 · 싱글 몰트',
      ('이야기', '세 원액을 섞는 약 35,000 L의 큰 통을 늘 절반 남긴 채 다시 채움. 셰리 양조장에서 빌린 방식. 1998년부터 비운 적이 없어 맛이 이어짐'), ('맛', '마지팬, 계피, 생강'), ('통', '버번 통, 셰리 통, 새 미국 오크를 <b>솔레라 통</b> 하나에'), ('도수', '15년, 40%'),
      src=['https://media.glenfiddich.com/in/collection/core-range/15-year-old/', MOM + 'blog/post/the-story-behind-glenfiddich-solera-on-its-25th-anniversary.aspx', 'https://www.thewhiskyexchange.com/p/2091/glenfiddich-15-year-old-solera']),
    w(f'{pn("balvenie", "발베니")} 12년 더블우드', 'The Balvenie DoubleWood 12', '더프타운 · 싱글 몰트',
      ('이야기', '다 익은 술을 다른 통에서 마무리하는 「피니시」를 일찍 알린 병. 1993년에 나옴'), ('맛', '과일, 꿀, 바닐라, 향신료'), ('통', '미국 오크에서 12년, 셰리 통에서 <b>9개월 더</b>'), ('도수', '12년. 미국 43%, 영국과 일본 40%'),
      src=['https://shop.us.thebalvenie.com/products/the-balvenie-doublewood-12', MOM + 'whiskies/balvenie/balvenie-doublewood-12-year-old-whisky/?sku=1767']),
    w('발베니 14년 캐리비안 캐스크', 'The Balvenie Caribbean Cask 14', '더프타운 · 싱글 몰트',
      ('이야기', '같은 피니시를 셰리 대신 럼 통으로. 럼의 단맛이 배어 토피 같은 맛'), ('맛', '크림 같은 토피, 싱싱한 과일, 바닐라'), ('통', '버번 통에서 14년, <b>카리브해 럼</b>을 담았던 통에서 마무리'), ('도수', '14년, 43%'),
      src=['https://www.suntory.co.jp/whisky/balvenie/product/']),
    w(f'{pn("glenlivet", "더 글렌리벳")} 12년', 'The Glenlivet 12', '스페이사이드 · 싱글 몰트',
      ('이야기', '골짜기의 첫 면허를 받은 집의 기본 병. 파인애플 같다는 말은 1860년대 기록에도'), ('맛', '파인애플 같은 열대 과일, 복숭아, 배, 바닐라'), ('통', '유럽 오크와 미국 오크'), ('도수', '12년, 40%'),
      src=['https://theglenlivet.com/en-us/the-collection/12-year-old', 'https://www.theglenlivet.com/en-gb/whisky/12-year-old-double-oak-engraved/']),
    w(f'{pn("glengrant", "글렌 그란트")} 12년 · 아보랄리스', 'Glen Grant 12 · Arboralis', '로시스 · 싱글 몰트',
      ('이야기', '키 큰 증류기와 정류기가 무거운 증기를 되돌려, 스페이사이드에서도 가벼운 쪽'), ('맛', '12년은 과일과 견과, 아보랄리스는 꽃과 레몬'), ('통', '버번 통과 셰리 통'), ('도수', '12년 43%, 아보랄리스 40%'),
      src=['https://www.campariacademy.com/es-ar/capacitacion/glen-grant-scotch-whiskey', 'https://www.whisky.com/whisky-database/details/glen-grant-1937c752b9.html', 'https://www.danmurphys.com.au/product/DM_90171/the-glen-grant-arboralis-single-malt-scotch-whisky-700ml']),
    w(f'{pn("glenfarclas", "글렌파클라스")} 105', 'Glenfarclas 105', '발린달록 · 싱글 몰트',
      ('이야기', '1968년 물을 타지 않은 「통 도수」 그대로 담아 판 첫 위스키로 꼽힘. 105는 60%를 뜻하는 영국의 옛 표기 「프루프」. 술을 화약에 섞어 불을 붙여 보던 시험에서 온 말로 전함'), ('맛', '꿀, 프랄린, 센 향신료, 말린 과일'), ('도수', '연수 없음, <b>60%</b>'),
      src=[MOM + 'blog/post/its-glenfarclas-105-day.aspx', 'https://www.diffordsguide.com/beer-wine-spirits/2917/glenfarclas-glenfarclas-105', 'https://glenfarclas.com/production/']),
    w(f'{pn("aberlour", "아벨라워")} 아부나흐', "Aberlour A'bunadh", '아벨라워 · 싱글 몰트',
      ('이야기', '1880년대의 맛을 되살리려 물을 타지도 차게 걸러 내지도 않음. 그래서 배치마다 도수와 맛이 조금씩 다름'), ('맛', '검은 체리, 생강, 다크 초콜릿'), ('통', '<b>처음 채우는 올로로소 셰리 통 100%</b>'), ('도수', '연수 없음, 대략 59~61%'),
      src=['https://www.aberlour.com/en/therange/abunadh', 'https://www.thewhiskyexchange.com/b/40/aberlour-single-malt-scotch-whisky?pg=1', 'https://www.countryandtownhouse.com/food-and-drink/aberlour-abunadh-whisky/']),
]
HIGH = [
    w(f'{pn("glenmorangie", "글렌모렌지")} 오리지널 12년', 'Glenmorangie The Original 12', '테인 · 싱글 몰트',
      ('이야기', '스코틀랜드에서 가장 키 큰 증류기의 긴 목이 무거운 증기를 되돌려 섬세한 술. 그 위에 버번 통의 바닐라와 코코넛이 얹힘. 2024년 대표작을 10년에서 12년으로 올림'), ('맛', '감귤, 익은 복숭아, 바닐라, 끝에 아몬드와 코코넛'), ('통', '버번 통'), ('도수', '12년, 40%'),
      src=['https://www.glenmorangie.com/products/the-original-12-years-old/', 'https://www.thespiritsbusiness.com/2024/07/glenmorangie-reimagines-the-original/', 'https://www.thespiritsbusiness.com/2017/08/tour-glenmorangie-distillery-in-pictures-with-dr-bill-lumsden/4']),
    w(f'{pn("glendronach", "글렌드로낙")} 12년', 'The Glendronach Original 12', '하일랜드 · 싱글 몰트',
      ('이야기', '드라이한 올로로소와 아주 단 페드로 히메네스, 두 셰리의 통만 쓰는 하일랜드. 그래서 색소를 더하지 않아도 짙고 초콜릿과 건포도 맛'), ('맛', '초콜릿 프랄린, 생강빵, 건포도'), ('통', '올로로소와 페드로 히메네스, <b>셰리 통만</b>'), ('도수', '12년, 43%'),
      src=['https://www.glendronachdistillery.com/en-gb/our-whisky/original-aged-12-years', 'https://www.glendronachdistillery.com/our-story/', 'https://www.brown-forman.com/brand/glendronach-0']),
    w(f'{pn("dalmore", "달모어")} 12년', 'The Dalmore 12', '알네스 · 싱글 몰트',
      ('이야기', '버번 통에서 익힌 술의 일부를, 셰리 회사 곤살레스 비아스가 「마투살렘」을 담았던 통으로 옮김. 감귤 향 위에 초콜릿과 커피 맛이 겹침'), ('맛', '감귤, 초콜릿, 향신료, 볶은 커피'), ('통', '버번 통, 이어 일부를 올로로소 셰리 통'), ('도수', '12년, 40%'),
      src=['https://www.thedalmore.com/en-us/our-collections/the-principal-collection/the-12/', 'https://uk.flaviar.com/products/dalmore-12-year-old-whisky-700', 'https://whiskymag.com/articles/aged-180-years/']),
    w(f'{pn("oban", "오반")} 14년', 'Oban 14', '오반 항구 · 싱글 몰트',
      ('이야기', '항구 마을 한가운데의 작은 증류소. 스코틀랜드에서 가장 작은 축인 증류기로 끓이고, 지붕 사이에 놓인 나무 웜 텁(물통 속 구리관)에서 천천히 식힘'), ('맛', '오렌지 껍질, 정향, 달고도 박하 같은 산뜻함'), ('도수', '14년, 43%'),
      src=['https://www.malts.com/en/products/oban-14-year-old-single-malt-scotch-whisky-70cl', 'https://www.malts.com/en/distilleries/oban', MOM + 'whiskies/oban-14-year-old-whisky/']),
    w(f'{pn("talisker", "탈리스커")} 10년', 'Talisker 10', '스카이섬 · 싱글 몰트',
      ('이야기', '맥아 22 ppm, 라프로익의 절반쯤인 피트. 그래서 바다 소금과 후추 같은 매운맛이 연기와 나란히 섬'), ('맛', '피트 연기, 바다 소금, 후추처럼 매운 긴 끝맛'), ('통', '미국 오크'), ('도수', '10년, 45.8%'),
      src=['https://www.malts.com/en-us/products/single-malt-whisky/talisker-10-year-old-single-malt-scotch-whisky-750ml', 'https://www.diffordsguide.com/producers/72/talisker-distillery']),
    w(f'{pn("highlandpark", "하일랜드 파크")} 12년', 'Highland Park 12', '오크니 · 싱글 몰트',
      ('이야기', '들꽃 헤더가 섞인 오크니의 피트로 맥아 일부를 말림. 그 꽃 같은 연기에 셰리로 길들인 통의 과일이 겹쳐 달콤한 연기가 됨'), ('맛', '헤더 꿀, 탄 오렌지, 재스민, 과일 케이크'), ('통', '셰리로 길들인 유럽·미국 오크'), ('도수', '12년, 40%'),
      src=['https://www.highlandparkwhisky.com/en/single-malt-whisky/12-year-old', 'https://www.diffordsguide.com/producers/217/highland-park-distillery', MOM + 'distilleries/highland-park-whisky-distillery/?srh=1']),
]
ISLAY = [
    w(f'{pn("laphroaig", "라프로익")} 10년', 'Laphroaig 10', '아일라 · 싱글 몰트',
      ('이야기', '아일라에서도 약 냄새 같은 연기로 이름난 술. 그 냄새 덕에 금주법 시대의 미국에 약으로 들어갔다고 전함. 맥아가 40~45 ppm인 데다, 과일 향이 몰린 증류의 앞부분을 45분이나 흘려보낸 뒤에야 통에 담음'), ('맛', '겹겹의 피트, 소금기, 해초, 뜻밖의 단맛'), ('통', '버번 통 10년'), ('도수', '10년. 나라에 따라 40% 또는 43%'),
      src=['https://www.laphroaig.com/en/10-year-old', 'https://distiller.com/spirits/laphroaig-10']),
    w(f'{pn("lagavulin", "라가불린")} 16년', 'Lagavulin 16', '아일라 · 싱글 몰트',
      ('이야기', '맥아는 쿨 일라와 같은 35 ppm. 하지만 59%까지 늦게 끊어 끝에 넘어오는 무거운 연기까지 담고, 대표 병치고 긴 16년을 재워 깊고 둥글게 만듦'), ('맛', '진한 피트 연기, 아이오딘, 해초, 깊은 단맛'), ('도수', '<b>16년</b>, 43%'),
      src=['https://www.malts.com/en-us/products/lagavulin-16-year-old-single-malt-scotch-whisky-750ml']),
    w(f'{pn("ardbeg", "아드벡")} 10년', 'Ardbeg Ten', '아일라 · 싱글 몰트',
      ('이야기', '50~65 ppm의 센 맥아를 쓰면서도, 증류기에 단 정류기가 과일과 꽃 같은 단맛을 보탬. 센 연기와 레몬 같은 산뜻함이 함께 나는 까닭. 2000년에 나와 아드벡의 기둥이 됨'), ('맛', '연기 밴 과일, 레몬과 라임, 박하, 타르, 에스프레소'), ('통', '버번 통'), ('도수', '10년, 46%'),
      src=['https://www.ardbeg.com/en-int/products/ardbeg-ten-years-old', 'https://www.diffordsguide.com/en-au/beer-wine-spirits/1305/ardbeg-ten-10-year-old']),
    w(f'{pn("bowmore", "보모어")} 12년', 'Bowmore 12', '아일라 · 싱글 몰트',
      ('이야기', '피트가 25~30 ppm으로 아일라의 가운데. 버번 통과 셰리 통을 함께 써 부드러운 연기에 꿀과 초콜릿이 어울림'), ('맛', '레몬, 헤더 꿀, 부드러운 연기, 다크 초콜릿'), ('통', '버번 통과 올로로소 셰리 통'), ('도수', '12년, 40%'),
      src=['https://www.bbr.com/products-3927-bowmore-12-year-old-islay-single-malt-whisky-40-0%25', 'https://www.sainsburys.co.uk/gol-ui/product/bowmore-aged-12-years-single-malt-scotch-whisky-70cl', 'https://www.bowmore.com/en/our-history']),
    w(f'{pn("bruichladdich", "브룩라디")} 클래식 라디', 'The Classic Laddie', '아일라 · 싱글 몰트',
      ('이야기', '아일라라고 모두 연기 나는 술은 아니라는 본보기. <b>피트 없는</b> 스코틀랜드 보리만 쓰니 보리와 꽃의 향이 그대로. 배치마다 섞은 통을 코드로 공개'), ('맛', '꽃, 우아함'), ('통', '아일라에서만 익힌 미국 오크'), ('도수', '연수 없음, 50%'),
      src=['https://www.bruichladdich.com/products/bruichladdich-the-classic-laddie', 'https://bruichladdich.com/blogs/philosophy/transparency']),
    w('옥토모어 17 시리즈', 'Octomore 17.1 ~ 17.4', '아일라 브룩라디 · 싱글 몰트',
      ('이야기', '같은 브룩라디가 거꾸로 피트를 끝까지 밀어붙인 연작. 어린 술을 60% 안팎으로 담아 연기의 힘을 그대로 드러냄. 가장 높았던 것은 2017년 8.3의 약 309 ppm'), ('곡물', '2026년 네 가지의 맥아는 81~132.1 ppm'), ('통', '.1은 버번 통, .2는 같은 술을 다른 통에, .3은 아일라 보리'), ('도수', '5~7년, 59.5~62.6%'),
      src=['https://whiskyadvocate.com/octomore-17-details', MOM + 'octomore-seventeen-launch']),
    w(f'{pn("caolila", "쿨 일라")} 12년', 'Caol Ila 12', '아일라 · 싱글 몰트',
      ('이야기', '라가불린과 같은 35 ppm인데 연기는 훨씬 가벼움. 65%에서 일찍 끊어, 끝에 오는 무거운 연기를 덜 담기 때문. 조니 워커의 연기를 맡는 증류소'), ('맛', '단 시작, 가볍고 향긋한 연기, 긴 끝맛'), ('도수', '12년, 43%'),
      src=['https://www.malts.com/en-gb/products/caol-ila-12-year-old-single-malt-scotch-whisky-70cl', 'https://www.whisky.com/whisky-database/details/caol-ila.html']),
]
SOUTH = [
    w(f'{pn("springbank", "스프링뱅크")} 10년', 'Springbank 10', '캠벨타운 · 싱글 몰트',
      ('이야기', '보리 싹 틔우기부터 병입까지 모두 제 손으로 하는 드문 집. 옅은 피트와 <b>2.5회 증류</b>로, 두 번 증류한 술의 무게와 세 번 증류한 술의 산뜻함 사이에 섬'), ('맛', '곡물, 오렌지 과육, 헤더 꿀, 바다 소금'), ('통', '버번 60%, 셰리 40%'), ('도수', '10년, 46%'),
      src=['https://www.springbank.scot/?p=120491', 'https://www.springbank.scot/?p=43169']),
    w(f'{pn("auchentoshan", "오켄토션")} 쓰리 우드', 'Auchentoshan Three Wood', '로랜드 · 싱글 몰트',
      ('이야기', '세 번 증류해 가볍고 깨끗한 술이라 통의 맛이 잘 드러남. 통 셋을 차례로 거쳐 색과 단맛을 겹겹이 입힘'), ('맛', '블랙커런트, 흑설탕, 오렌지, 자두, 건포도'), ('통', '버번 → 올로로소 셰리 → 페드로 히메네스 셰리의 <b>세 통</b>'), ('도수', '연수 없음, 43%'),
      src=['https://www.auchentoshan.com/core-range/three-wood', 'https://www.thewhiskyexchange.com/p/7957/auchentoshan-three-wood', 'https://www.diffordsguide.com/producers/18/auchentoshan-distillery']),
    w(f'{pn("glenkinchie", "글렌킨치")} 12년', 'Glenkinchie 12', '로랜드 · 싱글 몰트',
      ('이야기', '연기 없이 꽃과 곡물 향이 나는 가벼운 로랜드. 조니 워커 블랙 라벨에서 로랜드의 몫을 맡음'), ('맛', '맥아, 아몬드, 헤이즐넛, 마누카 꿀'), ('도수', '12년, 43%'),
      src=[MOM + 'whiskies/glenkinchie/glenkinchie-12-year-old-whisky/?sku=2113']),
]
BLENDS = [
    w('조니 워커 블랙 라벨 12년', 'Johnnie Walker Black Label', '디아지오 · 블렌디드',
      ('이야기', '하일랜드의 클라이넬리시, 스페이사이드의 카듀, 로랜드의 글렌킨치, 아일라의 쿨 일라. 네 산지의 몰트를 가벼운 그레인으로 순하게 이음. 뒤에 남는 연기는 쿨 일라의 몫. 1860년 병을 네모나게 한 것은 상자에 더 담기고 덜 깨져서, 1877년 라벨을 기울인 것은 눈에 띄려고. 1909년에는 라벨의 색이 이름이 됨'), ('맛', '단 과일, 향신료, 바닐라를 감싼 연기'), ('곡물', '몰트 + 그레인'), ('도수', '12년, 40%'),
      src=['https://www.johnniewalker.com/en-kr/our-whisky/core-range/johnnie-walker-black-label', MOM + 'whiskies/johnnie-walker-black-label-12-year-old-whisky/?srh=1', 'https://scotchwhisky.com/whiskypedia/2424/johnnie-walker/']),
    w('조니 워커 블루 라벨', 'Johnnie Walker Blue Label', '디아지오 · 블렌디드',
      ('이야기', '문 닫은 포트 던다스 증류소의 그레인까지, 다시 만들 수 없는 오래된 원액을 섞는 술. 통 만 개 가운데 하나만 고른다는 설명. 1992년 「올디스트」로 나와 1994년 지금 이름'), ('맛', '바닐라, 꿀, 장미 꽃잎'), ('곡물', '몰트 + 그레인'), ('도수', '연수 없음, 43%'),
      src=['https://johnniewalker.com/en-za/our-whisky/core-range/johnnie-walker-blue-label', 'https://thewhiskeywash.com/scotch-whiskey/the-ultimate-guide-to-johnnie-walker-blue-label/']),
    w('발렌타인 17년', "Ballantine's 17", '페르노리카 · 블렌디드',
      ('이야기', '1937년 블렌더 조지 로버트슨이 아드벡, 스카파, 밀튼더프 등 스코틀랜드 곳곳의 일곱 몰트로 뼈대를 세운 술. 그 일곱의 별명이 「위대한 일곱」'), ('맛', '꿀의 단맛, 크림 같은 바닐라'), ('곡물', '몰트 + 그레인'), ('도수', '17년, 40%'),
      src=['https://www.ballantines.com/en/range/ballantines-17-year-old/', 'https://www.suntory.co.jp/whisky/Ballantine/chp-06-e.html']),
    w('시바스 리갈 12년', 'Chivas Regal 12', '페르노리카 · 블렌디드',
      ('이야기', '스페이사이드의 몰트가 중심이라 과일과 꿀 맛이 앞섬. 그 심장은 1786년에 세운 <b>스트라스아일라</b>. 이 이름의 술은 1909년부터'), ('맛', '아삭한 과수원 과일, 들꽃 헤더, 꿀'), ('곡물', '몰트 + 그레인'), ('도수', '12년, 40%'),
      src=['https://www.chivas.com/en/collection/chivas-12/', 'https://www.chivas.com/en-us/faq/', 'https://www.diffordsguide.com/beer-wine-spirits/764/chivas-regal-12-year-old']),
    w('로얄 살루트 21년', 'Royal Salute 21', '페르노리카 · 블렌디드',
      ('이야기', '<b>1953년 엘리자베스 2세의 대관식</b>을 기려 시바스가 만든 술. 이름은 왕실에 쏘는 21발의 예포에서 왔고, 그래서 가장 어린 원액도 21년'), ('맛', '배, 감귤, 오렌지 마멀레이드, 헤이즐넛'), ('도수', '21년, 40%'),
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
                   '하일랜드와 로랜드를 가르는 법의 선은 서쪽 클라이드만에서 동쪽 테이 강까지. 스페이사이드는 모레이 지방정부의 땅과 스페이 강 상류.'))
    o.append('<div class="g2">' + box('섬은 법으로는 하일랜드',
                                      '흔히 말하는 "아일랜즈(섬)"는 법의 지명이 아님. 스카이섬의 탈리스커, 오크니의 증류소들은 법으로는 하일랜드. 스카치 위스키 협회의 지도도 "다섯 산지".')
             + box('지명은 맛의 규칙이 아님',
                   '법이 정한 것은 <b>증류한 곳</b>뿐, 맛의 기준은 없음. 아일라에도 2 ppm 남짓의 거의 피트 없는 맥아를 쓰는 곳(분나하벤, 한 매체의 수치)이 있고, 하일랜드의 탈리스커는 22 ppm. '
                   '산지는 맛을 짐작하는 출발점일 뿐.') + '</div>')
    o.append('</section>')

    o.append(sec('02', 'speyside', '스페이사이드',
                 '스코틀랜드 증류소 셋 가운데 하나가 모인 산지. 1890년대, 블렌디드에 섞을 몰트를 찾던 회사들이 스페이 강을 따라 잇달아 증류소를 세운 결과.'))
    o.append('<a class="door" href="speyside.html"><h3>스페이사이드 상세 지도</h3><p>아홉 지역의 확대 지도와 증류소 55곳. 맥캘란, 글렌피딕, 발베니, 글렌리벳을 비롯한 대표 병 스물일곱 가지도 이 쪽으로 모음.</p><b>지도 펼치기 →</b></a></section>')
    o.append(sec('03', 'highland', '하일랜드와 섬', '가장 넓은 산지라 한 가지 맛으로 묶이지 않음. 키 큰 증류기의 글렌모렌지는 섬세하고, 셰리 통만 쓰는 글렌드로낙은 진하고, 섬의 탈리스커와 하일랜드 파크에서는 연기가 남. 글렌모렌지의 긴 목은 뜻밖에도 <b>진 증류기</b> 출신. 1843년 창업자가 런던의 진 공장에서 중고를 사 온 것이 집안의 맛이 됨.'))
    o.append(shelf(HIGH, HI) + '</section>')
    o.append(sec('04', 'islay', '아일라', '바람이 세어 나무가 드문 섬이라, 땔감으로 캐던 피트(이탄)로 맥아를 말림. 그 연기가 섬의 맛이 됨. 다만 브룩라디처럼 피트를 쓰지 않는 술도 있고, 같은 피트라도 <a href="index.html#cuts">어디서 끊느냐</a>에 따라 연기의 세기가 다름. 맛은 설비만으로 옮겨지지도 않음. 1908년 라가불린의 주인은 이웃 라프로익의 증류 책임자를 데려오고 증류기까지 본떠 증류소를 지었지만, 끝내 같은 맛은 나지 않음.'))
    o.append(shelf(ISLAY, IS) + '</section>')
    o.append(sec('05', 'south', '캠벨타운과 로랜드', '캠벨타운은 증류소가 서른 곳 넘던 위스키의 도시. 서둘러 만든 질 낮은 술로 이름을 잃은 데다, 1920년대 미국의 금주법으로 판로가 막히고 블렌딩 회사들도 더 섬세한 스페이사이드로 돌아서며 무너져, 지금은 세 곳. 로랜드에는 세 번 증류해 가볍게 만드는 방식이 남음.'))
    o.append(shelf(SOUTH, LO) + '</section>')
    o.append(sec('06', 'blends', '블렌디드 스카치', '여기까지의 싱글 몰트는 스카치의 한쪽. 향이 센 몰트에 가벼운 그레인을 섞는 일을 1860년 법이 허락하자 순하고 맛이 고른 블렌디드가 나오고, 포도밭의 벌레로 귀해진 코냑의 자리까지 채우며 세계로 퍼짐. 익는 술을 많이 쌓아 두는 장사라 지키는 일도 큰일. 발렌타인은 1959년부터 2011년까지 덤바턴의 창고를 <b>거위 떼</b>에게 맡김. 라벨의 연수는 병 속 <b>가장 어린 위스키</b> 기준.'))
    o.append(shelf(BLENDS, BL))
    o.append(cards([
        dict(no='SINGLE MALT', name='싱글 몰트', color=SP, soft=tint(SP, .1), line='한 증류소, 맥아 보리만', desc='솥 모양의 단식 증류기로 증류. 이 페이지의 병 대부분.'),
        dict(no='SINGLE GRAIN', name='싱글 그레인', color=HI, soft=tint(HI, .1), line='한 증류소, 다른 곡물도', desc='탑 모양의 연속식 증류기로 가볍게. 블렌디드의 바탕.'),
        dict(no='BLENDED', name='블렌디드 셋', color=BL, soft=tint(BL, .1), line='몰트끼리, 그레인끼리, 둘을 함께', desc='둘을 함께 섞은 것이 조니 워커 같은 블렌디드 스카치. 앞의 둘과 더해 법의 다섯 갈래.'),
    ], cols=3))
    o.append(box('스카치라는 이름의 조건', '곡물 자신의 효소로 당화, 94.8% 미만으로 증류, 700 L 이하의 오크통에 담아 <b>스코틀랜드에서 3년 이상</b>, 40% 이상으로 병입. 더할 수 있는 것은 물과 캐러멜 색소(E150a)뿐. '
                 '다른 나라와의 비교는 <a href="index.html#rules">나라마다 다른 규칙</a>.'))
    o.append('</section>')
    base = [s for s in wk.SOURCES if any(k in s[1] for k in ('smws.com', 'kilchoman', 'legislation.gov.uk', 'scotch-whisky.org.uk', 'Technical_File', 'drinkhacker', 'most-heavily', 'what-does-ppm', 'laphroaig/process', 'naturalearth', 'how-to-make-whisky', 'longrow'))]
    dist = [s for s in wm.SOURCES if not any(k in s[1] for k in ('yoshu', 'suntory', 'nikka', 'gov-online', 'hombo', 'kirin', 'worldwhiskies', 'kyodo', 'spiritsbusiness', 'bevnet', 'shaved'))]
    return page('scotland', title='스카치 위스키', h1='산지와 통으로 읽는<br><em>스카치</em>',
                sub='증류소 158곳의 나라. 다섯 산지를 지도에서 짚고, 이름난 증류소의 대표 병 <b>스물한 가지</b>가 어떤 통에서 몇 년을 보내고 어떤 맛이 나는지를 한 장씩 정리.',
                facts=[('158', '곳', '운영 중인 증류소(2026.10)'), ('13.4', '억 병', '2025년 수출, 70 cl 기준'), ('3', '년', '최소 숙성'), ('5', '곳', '법이 지키는 산지')],
                toc=[('map', '산지 지도', C), ('speyside', '스페이사이드', SP), ('highland', '하일랜드와 섬', HI), ('islay', '아일라', IS), ('south', '캠벨타운 · 로랜드', LO), ('blends', '블렌디드', BL)],
                body=''.join(o), sources=base + srcs_of(HIGH, ISLAY, SOUTH, BLENDS) + dist,
                search='스카치 위스키 나라별 페이지. 스코틀랜드 다섯 산지 지도와 증류소 22곳, 대표 위스키 21병의 통, 숙성, 도수, 맛: 글렌모렌지, 글렌드로낙, 달모어, 오반, 탈리스커, 하일랜드 파크, 라프로익, 라가불린, 아드벡, 보모어, 브룩라디, 옥토모어, 쿨 일라, 스프링뱅크, 오켄토션, 조니 워커, 발렌타인, 시바스 리갈, 로얄 살루트.')
