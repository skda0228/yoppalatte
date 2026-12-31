"""위스키 나라별: 미국(버번, 테네시, 라이, 아메리칸 싱글 몰트). 자료는 2026년 12월에 읽은 메이커, 켄터키 증류협회, 전문지 페이지."""
from whisky_lands import *
import whisky_charcoal as charcoal          # 「다 쓴 숯의 두 번째 불」 구역

C = INFO['usa']['c']
TN, RYEC, DARK = '#7A5A2E', '#8E5A3C', '#5E3B2A'
BB = 'https://www.breakingbourbon.com/review/'
BT = 'https://www.buffalotracedistillery.com/our-brands/'
HH = 'https://heavenhilldistillery.com/'
TRADE, MAKER = '전문지가 전한 비율', '회사가 밝힌 비율'

BEAM = [
    w('짐 빔 화이트', 'Jim Beam White', '클러몬트 · 스트레이트 버번', ('이야기', '짐 빔에서 가장 많이 팔리는 병. 같은 곡물과 효모의 술을 더 오래, 더 세게 담으면 부커스'), ('도수', '4년, 40%'), ('맛', '옥수수, 가벼운 과일, 캐러멜, 바닐라'), mash=mash(77, 13, 0, 10), basis=TRADE,
      src=['https://breakingbourbon.com/review/jim-beam-white-label-bourbon', 'https://www.jimbeam.com/our-story/bourbon-process']),
    w('부커스', "Booker's", '클러몬트 · 배럴 프루프', ('이야기', '짐 빔의 손자 부커 노가 명절에 친구들과 나누던 술. 물도 타지 않고 거르지도 않은 그대로가 사랑받자 1988년 상품으로 냄'), ('도수', '6~8년, 배치마다 60.5~65.5%'), ('맛', '바닐라, 건포도, 오래된 나무, 가죽'), mash=mash(77, 13, 0, 10), basis=TRADE,
      src=[BB + 'bookers-bourbon', 'https://vinepair.com/articles/ntk-bookers-bourbon-guide/']),
    w('놉 크릭 9년', 'Knob Creek 9', '클러몬트 · 스몰 배치', ('이야기', '가장 깊게 태운 통에서 9년을 채운 술. 그래서 탄 오크와 캐러멜의 맛이 짙음'), ('도수', '9년, 50%'), ('맛', '캐러멜, 바닐라, 탄 오크, 은은한 과일'), mash=mash(75, 13, 0, 12), basis=TRADE,
      src=['https://www.knobcreek.com/whiskies/9-year-old-bourbon-whiskey', BB + 'knob-creek-small-batch-9-year-bourbon']),
    w('베이즐 헤이든', 'Basil Hayden', '클러몬트 · 하이 라이', ('이야기', '빔의 다른 술보다 호밀이 두 배. 대신 도수를 40%로 낮춰, 맵기보다 산뜻한 쪽'), ('도수', '연수 없음, 40%'), ('맛', '복숭아, 산딸기류, 가벼운 바닐라'), mash=mash(63, 27, 0, 10), basis=TRADE,
      src=['https://breakingbourbon.com/review/basil-hayden-bourbon']),
]
MM = [
    w('메이커스 마크', "Maker's Mark", '로레토 · 밀 버번', ('이야기', '젊은 사람도 즐길 부드러운 버번을 바란 빌 새뮤얼스. 술이 익기를 기다리는 대신 곡물마다 빵을 구워 맛보고, 맵고 쓴 호밀을 <b>겨울밀</b>로 바꿈. 1958년의 첫 병이 밀 버번의 본보기가 됨'), ('도수', '연수 없음, 45%'), mash=mash(70, 0, 16, 14), basis=MAKER,
      src=['https://www.makersmark.com/en-us/distillery/how-its-made', BB + 'makers-mark-bourbon', 'https://whiskyadvocate.com/low-barrel-entry-proof-flavor-impact-on-whiskey', 'https://www.diffordsguide.com/producers/126/makers-mark-distillery/history']),
    w('메이커스 마크 46', "Maker's Mark 46", '로레토 · 널 마무리', ('이야기', '다 익은 메이커스 마크의 통에 <b>그을린 프랑스 오크 널 10장</b>을 넣고 한 번 더 재운 술. 나무의 맛이 더해져 향신료와 캐러멜이 짙음. 46은 고른 널의 번호'), ('도수', '연수 없음, 47%'), mash=mash(70, 0, 16, 14), basis=MAKER,
      src=['https://www.makersmark.com/bourbons/makers-mark-46']),
]
WT = [
    w('와일드 터키 101', 'Wild Turkey 101', '로렌스버그 · 스트레이트 버번', ('이야기', '101은 도수의 두 배로 적는 미국식 표기(proof), 곧 <b>50.5%</b>. 통에 넣을 때부터 도수가 낮아 병에 담을 때 물을 덜 탐. 그래서 깊게 태운 통의 맛이 진하게 남음'), ('도수', '6~8년, 50.5%'), ('맛', '바닐라, 캐러멜, 계피, 오크, 오렌지 껍질'), mash=mash(75, 13, 0, 12), basis=TRADE,
      src=['https://www.wildturkeybourbon.com/en-us/products/wild-turkey-101/', BB + 'wild-turkey-101-bourbon-2021']),
    w('러셀스 리저브 10년', "Russell's Reserve 10", '로렌스버그 · 스몰 배치', ('이야기', '지미와 아들 에디 러셀이 고른 통. 101보다 도수를 낮춘 대신 10년을 채워, 캐러멜과 바닐라가 진함'), ('도수', '10년, 45%'),
      src=['https://www.wildturkeybourbon.com/en-au/products/russells-reserve-10-year-old-bourbon/']),
]
BUF = [
    w('버팔로 트레이스', 'Buffalo Trace', '프랭크퍼트 · 스트레이트 버번', ('이야기', '증류소의 이름을 단 기본 버번. 호밀이 적은 레시피 #1(10% 이하로 추정)이라 당밀과 토피의 단맛이 앞섬'), ('도수', '연수 없음, 45%'),
      src=[BT + 'buffalo-trace/buffalo-trace-bourbon/', 'https://vinepair.com/articles/buffalo-trace-mash-bill-guide/']),
    w('이글 레어 10년', 'Eagle Rare 10', '프랭크퍼트 · 스트레이트 버번', ('이야기', '버팔로 트레이스와 같은 레시피를 10년까지 익힌 술. 시간이 토피와 꿀 위에 가죽과 오크를 얹음'), ('도수', '10년, 45%'),
      src=[BT + 'eagle-rare/eagle-rare-10/']),
    w('블랑톤', "Blanton's", '프랭크퍼트 · 싱글 배럴', ('이야기', '1984년에 나온 현대의 첫 싱글 배럴 버번. 여러 통을 섞지 않고 <b>통 하나</b>만 담음. 바깥 기온이 바로 전해지는 금속 벽 저장고에서 익혀, 술이 나무를 더 자주 드나듦'), ('도수', '연수 없음, 46.5%'),
      src=[BT + 'blantons-single-barrel/', 'https://www.masterofmalt.com/blog/post/what-makes-blantons-such-a-cult-classic/']),
    w('W. L. 웰러', 'W.L. Weller', '프랭크퍼트 · 밀 버번', ('이야기', '밴 윙클과 같은 밀 레시피. 호밀이 없어 꿀과 버터스카치처럼 부드럽고, 12년이 되면 아몬드와 구운 바닐라가 더해짐'), ('도수', '스페셜 리저브와 12년 모두 45%'),
      src=[BT + 'w-l-weller/w-l-weller-special-reserve/', BT + 'w-l-weller/w-l-weller-12/']),
    w('패피 밴 윙클', 'Pappy Van Winkle', '프랭크퍼트 · 밀 버번', ('이야기', '밀 버번을 15년 넘게 익힌 술. 1996년 20년이 품평에서 <b>100점에 99점</b>을 받아 이름을 알림. 그런데 밴 윙클의 술은 한 해 7,000상자쯤뿐이라, 가장 구하기 어려운 버번이 됨'), ('도수', '53.5%(15년), 45.2%(20년), 47.8%(23년)'), ('맛', '15년은 캐러멜과 가죽, 20년은 감귤 껍질, 23년은 익은 사과와 담배'),
      src=[BT + 'van-winkle/', BT + 'van-winkle/pappy-van-winkle-15-year/', BT + 'van-winkle/pappy-van-winkle-20-year/', BT + 'van-winkle/pappy-van-winkle-23-year/', 'https://vinepair.com/articles/pappy-van-winkle-cult-bourbon-story/']),
    w('조지 T. 스태그 · 스태그', 'George T. Stagg · Stagg', '프랭크퍼트 · 배럴 프루프', ('이야기', '통에서 나온 도수 그대로(배럴 프루프). 물을 타지 않고 거르지도 않음. 조지 T. 스태그는 15년 넘게, 스태그는 8년쯤 익힌 동생'), ('도수', '조지 T. 스태그 65.45%(2026년판), 스태그는 배치마다 다름'), ('맛', '다크 초콜릿, 가죽, 시가. 스태그는 초콜릿과 체리'),
      src=[BT + 'george-t-stagg/george-t-stagg-bourbon/', BT + 'george-t-stagg/stagg-bourbon/']),
]
FR = [
    w('포 로제스 싱글 배럴', 'Four Roses Single Barrel', '로렌스버그 · 싱글 배럴', ('이야기', '열 가지 가운데 <b>OBSV 하나</b>만 담은 병. 호밀 35%의 배합 B에 여린 과일 향의 효모 V. 그래서 향신료와 배의 맛'), ('도수', '7~9년, 50%'), mash=mash(60, 35, 0, 5), basis=MAKER,
      src=['https://www.fourrosesbourbon.com/bourbon/single-barrel', 'https://www.fourrosesbourbon.com/blog/march-featured-recipe-obsv']),
    w('포 로제스 스몰 배치', 'Four Roses Small Batch', '로렌스버그 · 스몰 배치', ('이야기', '열 가지 가운데 넷(OBSK, OBSO, OESK, OESO)을 섞은 병. 효모 O의 진한 과일과 K의 향신료가 겹침'), ('도수', '6~7년, 45%'),
      src=['https://www.fourrosesbourbon.com/bourbon/small-batch']),
]
HHB = [
    w('에반 윌리엄스 블랙', 'Evan Williams', '바즈타운 · 스트레이트 버번', ('이야기', '켄터키 스트레이트 버번 판매 2위라는 헤븐 힐의 간판. 옥수수가 78%로 많은 전통형이라 흑설탕과 캐러멜의 단맛'), ('도수', '연수 없음, 43%'), mash=mash(78, 10, 0, 12), basis=TRADE,
      src=[HH + 'evan-williams-bourbon.php', HH + 'evan-williams-single-barrel-vintage.php', 'https://vinepair.com/articles/heaven-hill-mash-bill-guide/']),
    w('일라이저 크레이그 스몰 배치', 'Elijah Craig Small Batch', '바즈타운 · 스몰 배치', ('이야기', '에반 윌리엄스와 같은 곡물을 8~12년 익혀 섞은 술. 오래 재운 만큼 연기와 육두구 같은 통의 향이 짙음. 이름은 통을 처음 태웠다고 전해지는 목사에게서'), ('도수', '연수 없음, 47%'), mash=mash(78, 10, 0, 12), basis=TRADE,
      src=[HH + 'elijah-craig-small-batch.php']),
    w('라서니', 'Larceny', '바즈타운 · 밀 버번', ('이야기', '호밀 대신 밀 20%라 갓 구운 빵과 꿀 같은 맛. 이름의 뜻은 「절도」. 옛 밀 버번 올드 피츠제럴드의 저장고 도둑 이야기에서 옴'), ('도수', '연수 없음, 46%'), mash=mash(68, 0, 20, 12), basis=MAKER,
      src=[HH + 'larceny-bourbon.php', HH + 'larceny-barrel-proof.php']),
    w('리튼하우스 라이', 'Rittenhouse Rye', '바즈타운 · 라이, 보틀드 인 본드', ('이야기', '호밀 51%, 라이 위스키의 최소에 맞춘 배합. 보틀드 인 본드는 한 증류소의 한 철 술을 정부 감독 창고에서 4년 넘게 익혀 50%로 담는다는 법의 이름'), ('도수', '4년, 50%'), ('맛', '코코아, 감귤, 계피, 육두구'), mash=mash(35, 51, 0, 14), basis=MAKER,
      src=[HH + 'rittenhouse-rye.php', 'https://blog.heavenhilldistillery.com/detail.php?post_name=the-rye-whiskey-rundown']),
]
BF = [
    w(f'{pn("woodford", "우드포드 리저브")}', 'Woodford Reserve', '버세일스 · 스트레이트 버번', ('이야기', '탑으로 증류하는 것이 보통인 버번에서, 구리 단식 증류기로 <b>세 번</b> 증류한 술을 섞음'), ('도수', '연수 없음, 45.2%'), ('맛', '말린 과일, 박하, 오렌지, 코코아, 계피'), mash=mash(72, 18, 0, 10), basis=MAKER,
      src=['https://www.woodfordreserve.com/our-story/', 'https://www.woodfordreserve.com/whiskey/straight-bourbon-whiskey/', 'https://www.distillerytrail.com/blog/a-day-on-the-trail-woodford-reserve-distillery-will-have-you-seeing-double-with-expansion-to-6-gorgeous-copper-pot-stills/', 'https://thewhiskeywash.com/whiskey-articles/how-is-woodford-reserve-made-the-complete-guide/']),
    w('올드 포레스터', 'Old Forester', '루이빌 · 스트레이트 버번', ('이야기', '위스키를 통으로 사 간 술집이 딴것을 섞어 팔던 시절, 1870년에 <b>봉한 병으로만 판 첫 버번</b>. 손대지 못하게 하려는 병. 우드포드와 곡물 비율이 같은 형제'), ('도수', '43%'), ('맛', '바닐라, 오크, 옅은 캐러멜'), mash=mash(72, 18, 0, 10), basis=MAKER,
      src=['https://www.oldforester.com/old-forester-debuts-1924/', 'https://breakingbourbon.com/review/old-forester-classic-86-proof-bourbon', 'https://www.diffordsguide.com/beer-wine-spirits/762/old-forester', 'https://www.tastingtable.com/2292264/americas-oldest-bottled-bourbon-brand/']),
    w('믹터스 US*1', "Michter's US*1", '루이빌 · 스몰 배치', ('이야기', '상한이 62.5%인데 <b>51.5%로 아주 낮게</b> 통에 채움. 통은 더 들어도, 물이 나무의 당을 더 녹여 낸다는 생각에서'), ('도수', '연수 없음, 45.7%'), ('맛', '캐러멜, 바닐라, 핵과, 그윽한 연기'),
      src=['https://michters.com/kentucky-straight-bourbon/', BB + 'michters-us-1-bourbon', 'https://michters.com/us-1-barrel-strength-rye/']),
    w('불릿 버번', 'Bulleit Bourbon', '셸비빌 · 하이 라이', ('이야기', '호밀이 28%로 많아 후추 같은 매운맛이 앞섬. 1987년부터 남의 증류소에 맡겨 만들다가 2017년 제 증류소를 엶'), ('도수', '6년쯤, 45%'), ('맛', '바닐라, 캐러멜, 오렌지 껍질, 후추'), mash=mash(68, 28, 0, 4), basis=TRADE,
      src=['https://breakingbourbon.com/review/bulleit-bourbon', 'https://thewhiskeywash.com/whiskey-articles/the-ultimate-guide-to-bulleit-bourbon/']),
]
TENN = [
    w(f'{pn("jackdaniels", "잭 다니엘스")} 올드 No. 7', "Jack Daniel's Old No. 7", '린치버그 · 테네시 위스키', ('이야기', '잭 다니엘스의 간판. 단풍나무 숯을 천천히 지난 뒤에야 통에 들어가는, 버번이 아닌 테네시 위스키의 얼굴. 정작 증류소가 있는 고을은 술 가게를 막는 드라이 카운티라, 증류소 매장의 기념 병 말고는 살 수 없음'), ('도수', '보통 4~7년, 40%'), ('맛', '말린 과일, 오크, 바닐라'), mash=mash(80, 8, 0, 12), basis=MAKER,
      src=['https://www.jackdaniels.com/faqs', 'https://www.jackdaniels.com/en-us/whiskey/old-no-7', 'https://www.jackdaniels.com/articles/charcoal-mellowing', 'https://www.diffordsguide.com/producer/1098/jack-daniels/crafting']),
    w('젠틀맨 잭', 'Gentleman Jack', '린치버그 · 테네시 위스키', ('이야기', '숯을 <b>두 번</b> 지나는 잭. 통에 넣기 전에 한 번, 병에 담기 전에 또 한 번. 그래서 바닐라 커스터드와 꿀처럼 순함'), ('도수', '연수 없음, 40%'), mash=mash(80, 8, 0, 12), basis=MAKER,
      src=[BB + 'jack-daniels-gentleman-jack-tennessee-whiskey']),
    w('잭 다니엘스 싱글 배럴', 'Single Barrel Select', '린치버그 · 싱글 배럴', ('이야기', '저장고 위층에서 고른 통 하나만 담은 잭. 더운 자리라 나무의 맛이 더 배어, 오크와 캐러멜이 진함'), ('도수', '연수 없음, 47%'), mash=mash(80, 8, 0, 12), basis=MAKER,
      src=['https://www.jackdaniels.com/en-us/whiskey/single-barrel-collection']),
    w(f'{pn("dickel", "조지 디켈")} No. 8 · No. 12', 'George Dickel', '캐스케이드 홀로 · 테네시 위스키', ('이야기', '차게 식혀 숯에 거른 두 병. 번호는 햇수가 아니고, 큰 쪽이 더 오래 익혀 더 세게 담은 술'), ('도수', 'No. 8은 5~7년 40%, No. 12는 6~8년 45%'), mash=mash(84, 8, 0, 8), basis=TRADE,
      src=['https://alcademics.com/a-daylong-visit-to-the-george-dickel-distillery/', 'https://vinepair.com/articles/george-dickel-tennessee-whisky-guide/', 'https://whiskyadvocate.com/lincoln-county-process-tennessee-whiskey', 'https://en.wikipedia.org/wiki/George_Dickel']),
]
PINS = [(1, 'beam', -85.654, 37.929, -20, 2, '켄터키 클러몬트'), (2, 'makers', -85.387, 37.636, 16, 14, '켄터키 로레토'), (3, 'wildturkey', -84.88, 38.04, 22, 8, '켄터키 로렌스버그'),
        (4, 'fourroses', -84.92, 38.00, 4, 24, '켄터키 로렌스버그'), (5, 'buffalotrace', -84.867, 38.200, 12, -20, '켄터키 프랭크퍼트'), (6, 'heavenhill', -85.455, 37.818, -22, 18, '켄터키 바즈타운과 루이빌'),
        (7, 'woodford', -84.812, 38.113, 34, -8, '켄터키 버세일스 근처'), (8, 'jackdaniels', -86.358, 35.284, -16, 14, '테네시 린치버그'), (9, 'dickel', -86.213, 35.369, 16, -12, '테네시 털러호마 근처')]
EXTRA = [
    ('켄터키 증류협회(KDA): 세계 버번의 95%', 'https://kybourbon.com/industry/'),
    ('KDA, 2026 경제 효과 보고서: 숙성 중인 통 1,710만 개, 그 가운데 버번 1,610만 개', 'https://kybourbon.com/wp-content/uploads/2026/02/2026-Economic-Impact-FINAL.pdf'),
    ('KDA(2026.8): 2024년에 채운 통 300만 개 이상, 면허 증류소 138곳', 'https://kybourbon.com/wp-content/uploads/2026/08/Bourbon-Boom-One-Pager-08-2026-Update.pdf'),
    ('히스토리, 켄터키가 버번의 고장이 된 까닭: 옥수수, 석회암의 물, 여름과 겨울', 'https://www.history.com/articles/how-kentucky-became-the-worlds-bourbon-capital'),
    ('KDA 용어집: 더블러, 백셋, 160 proof와 125 proof', 'https://kybourbon.com/home/glossary/'),
    ('디스틸러리 트레일(2015), 버번 매시빌의 세 갈래', 'https://www.distillerytrail.com/blog/the-secrets-out-there-is-no-secret-there-are-only-3-bourbon-mash-bills/'),
    ('위스키 애드버킷, 밀 버번', 'https://whiskyadvocate.com/feel-the-wheat/'),
    ('위스키 애드버킷, 사워 매시와 스위트 매시', 'https://whiskyadvocate.com/sweet-mash-and-sour-mash-whiskey'),
    ('위스키 애드버킷, 더블러와 섬퍼', 'https://whiskyadvocate.com/Whiskey-Distillation-Doublers-and-Thumpers-Explained'),
    ('위스키 애드버킷, 입통 도수', 'https://whiskyadvocate.com/low-barrel-entry-proof-flavor-impact-on-whiskey'),
    ('위스키 애드버킷, 포 로제스 열 레시피의 글자 뜻', 'https://whiskyadvocate.com/Four-Roses-Offers-a-Taste-of-All-10-of-its-Component-Bourbons'),
    ('포 로제스, 레시피', 'https://www.fourrosesbourbon.com/our-recipes'), ('포 로제스, 만드는 법(66%, 약 70%, 60%)', 'https://www.fourrosesbourbon.com/our-process'),
    ('포 로제스, 매시빌 E와 B', 'https://www.fourrosesbourbon.com/blog/featured-recipe-oesv'),
    ('TTB, 아메리칸 싱글 몰트 위스키 기준(2025.1.19 시행)', 'https://www.ttb.gov/public-information/newsletters/ttb-establishes-american-single-malt-whisky-standard-identity'),
    ('eCFR 27 CFR 5.143: 미국 위스키 정의', 'https://www.ecfr.gov/current/title-27/chapter-I/subchapter-A/part-5/subpart-I/section-5.143'),
    ('27 CFR 5.88: 보틀드 인 본드', 'https://www.law.cornell.edu/cfr/text/27/5.88'),
    ('Tenn. Code Ann. § 57-2-106: 테네시 위스키', 'https://law.justia.com/codes/tennessee/2019/title-57/chapter-2/section-57-2-106/'),
    ('헤븐 힐, 통(차 3단계 40초, 62.5%)', 'https://heavenhilldistillery.com/barrel.php'), ('헤븐 힐 90주년, 첫 통과 1996년 화재', 'https://anniversary.heavenhilldistillery.com/'),
    ('위스키 워시, 와일드 터키 안내', 'https://thewhiskeywash.com/whiskey-articles/the-ultimate-guide-to-wild-turkey/'),
    ('버팔로 트레이스 앤티크 컬렉션 2026 자료', 'https://cms.buffalotracedistillery.com/wp-content/uploads/2026/11/FINAL_Buffalo-Trace-Antique-Collection-2026.pdf'),
    ('위키백과, 짐 빔', 'https://en.wikipedia.org/wiki/Jim_Beam'),
    ('Natural Earth: 지도 경계(퍼블릭 도메인)', 'https://www.naturalearthdata.com/'),
]


def entry_svg():
    from lib import hbar
    rows = [('믹터스', 51.5), ('메이커스 마크 · 우드포드', 55), ('포 로제스', 60), ('헤븐 힐 · 법의 상한', 62.5)]
    return hbar(rows, color=tint(C, .5), unit='%', maxv=62.5, d=1, lw='11em')


def build():
    o = [sec('01', 'map', '켄터키와 테네시', '세계 버번의 <b>95%</b>가 켄터키산. 옥수수가 잘 자라는 땅, 석회암이 걸러 낸 물, 통의 나무를 숨 쉬게 하는 더운 여름과 추운 겨울이 한곳에 모인 덕. 남쪽 이웃 테네시는 여기에 숯으로 거르는 한 단계를 더함.')]
    m = pinmap('kentucky', [(n, lo, la, dx, dy) for n, pid, lo, la, dx, dy, s in PINS], C, '켄터키와 테네시의 증류소 지도. 번호는 옆 목록의 증류소.',
               fills={'Kentucky': '#F3DDDF', 'Tennessee': '#EFE4D2', **{k: '#F4F1E9' for k in ('Ohio', 'Mississippi', 'Alabama', 'Georgia', 'South Carolina', 'North Carolina', 'Virginia', 'Missouri', 'Illinois', 'Arkansas', 'West Virginia', 'Indiana')}},
               labels=[(-86.9, 37.45, '켄터키', 17, C), (-87.4, 35.85, '테네시', 17, TN), (-86.2, 38.75, '인디애나', 11, INK3), (-82.6, 38.95, '오하이오', 11, INK3)])
    side = numlist([(n, C if n < 8 else TN, pn(pid), s) for n, pid, lo, la, dx, dy, s in PINS])
    o.append(chart('이 페이지에 나오는 증류소', mapbox(m, side), '이름을 누르면 설명 창', '점은 읍내의 대략 위치(좌표는 위키백과).'))
    o.append('</section>')

    o.append(sec('02', 'mash', '매시빌: 버번의 곡물 배합', '매시빌은 술에 넣는 곡물의 비율. 버번은 옥수수가 <b>51% 이상</b>이라 바탕이 비슷하니, 맛은 나머지에서 갈림. 호밀을 넣으면 맵고 힘차게, <b>밀을 넣으면 부드럽게</b>. 맥아 보리는 녹말을 당으로 바꾸려고 조금씩. 통은 법에 따라 반드시 새로 태운 오크통. 쓰던 통에 익히는 스카치보다 나무 향이 더 강하고 진해, 어느 버번에나 바닐라와 캐러멜 향.'))
    rows = [('조지 디켈', '테네시', mash(84, 8, 0, 8)), ('잭 다니엘스', '테네시', mash(80, 8, 0, 12)), ('헤븐 힐', '에반 윌리엄스, 일라이저 크레이그', mash(78, 10, 0, 12)), ('짐 빔', '화이트, 부커스', mash(77, 13, 0, 10)),
            ('와일드 터키', '101, 러셀스 리저브', mash(75, 13, 0, 12)), ('포 로제스 E', '열 레시피의 절반', mash(75, 20, 0, 5)), ('우드포드 · 올드 포레스터', '', mash(72, 18, 0, 10)), ('불릿', '', mash(68, 28, 0, 4)),
            ('빔 하이 라이', '베이즐 헤이든', mash(63, 27, 0, 10)), ('포 로제스 B', '열 레시피의 절반', mash(60, 35, 0, 5)), ('메이커스 마크', '밀', mash(70, 0, 16, 14)), ('라서니', '밀', mash(68, 0, 20, 12)), ('리튼하우스', '라이 위스키', mash(35, 51, 0, 14))]
    o.append(chart('곡물 비율 나란히 보기', grows(rows, lw='11em'), '단위 %. 위에서 아래로 옥수수 많은 버번, 호밀 많은 버번, 밀 버번, 라이',
                   '비율이 비밀인 버팔로 트레이스와 믹터스는 뺌. 누가 밝힌 비율인지는 병의 창에. 아래 세 갈래는 법이 아니라 전문가의 분류.'))
    o.append(cards([
        dict(no='TRADITIONAL', name='전통형', color=C, soft=tint(C, .08), line='옥수수 70~80%, 호밀은 열에 하나꼴', desc='짐 빔, 와일드 터키, 버팔로 트레이스, 헤븐 힐. 옥수수의 단맛이 앞섬.'),
        dict(no='HIGH RYE', name='하이 라이', color=RYEC, soft=tint(RYEC, .1), line='호밀 18% 이상', desc='베이즐 헤이든, 포 로제스, 불릿, 우드포드, 올드 포레스터. 향신료의 매운맛이 앞섬.'),
        dict(no='WHEATED', name='밀 버번', color=WHEAT, soft=tint(WHEAT, .16), line='호밀 자리에 밀', desc='메이커스 마크, 웰러, 밴 윙클, 라서니. 매운맛이 빠져 부드러움.'),
    ], cols=3))
    o.append('<div class="g2">' + box('사워 매시', '앞서 증류하고 남은 신 찌꺼기 물을 다음 발효에 섞는 방법. 그 신맛이 잡균을 막아 줌. 술맛이 시다는 뜻은 아님.')
             + box('「켄터키 스트레이트 버번」', '켄터키에서 만들어 <b>2년 이상</b> 익힌 버번. 색도 향도 더할 수 없으니, 맛은 모두 곡물과 통에서 나온 것.') + '</div>')
    o.append('</section>')

    o.append(sec('03', 'kentucky', '켄터키의 메이커와 병', '같은 법을 지키는 술이라 재료와 통은 서로 비슷. 집마다의 얼굴은 <b>곡물 비율과 효모, 통에 넣는 도수, 창고</b>에서 갈림.'))
    for nm, tx_, it, sid in (
            (pn('beam', '짐 빔'), '같은 효모와 비슷한 곡물에서 도수와 햇수를 바꿔 여러 얼굴을 만드는 집. 베이즐 헤이든만 호밀이 두 배.', BEAM, 'beam'),
            (pn('makers', '메이커스 마크'), '매운 호밀을 밀로 바꾼 부드러움 하나로 이름난 집.', MM, 'makers'),
            (pn('wildturkey', '와일드 터키'), '깊게 태운 통과 높은 도수. 러셀 부자가 지켜 온 진한 맛.', WT, 'wildturkey'),
            (pn('buffalotrace', '버팔로 트레이스'), '버번 레시피는 셋뿐인데 이글 레어와 블랑톤, 패피까지 이 한 곳에서. 비율은 비공개이고, 차이는 통과 햇수에서. 금주법 때도 약으로 쓰는 위스키의 허가를 받아 불을 끄지 않은 곳.', BUF, 'buffalotrace')):
        o.append(maker(nm, tx_, sid) + shelf(it, C))
    o.append(maker(pn('fourroses', '포 로제스'), '곡물 배합 둘에 효모 다섯을 곱해 <b>열 가지 버번</b>을 따로 만들고 따로 익힘. 하나만 담으면 싱글 배럴, 넷을 섞으면 스몰 배치. 1940년대 새 주인이 미국에서는 블렌디드로 바꾸고 버번은 유럽과 일본으로만 보내, 고향 사람은 반세기 가까이 제맛을 못 봄. 2002년 일본의 기린이 버번을 되돌리고, 2026년 미국의 갤로가 사들임.', 'fourroses') + shelf(FR, C, 2))
    o.append(chart('포 로제스의 열 가지 레시피 읽기', table(['글자', '뜻'], [
        ['첫째 O', '포 로제스라는 표시. 늘 O'], ['둘째, 배합', 'E는 호밀 20%, B는 호밀 35%'], ['셋째 S', '스트레이트 위스키. 늘 S'],
        ['넷째, 효모', 'V 여린 과일, K 향신료, O 진한 과일, Q 꽃, F 허브']], minw=340),
        'OBSV는 호밀이 많은 배합 B와 여린 과일 향의 효모 V', '글자 뜻은 위스키 애드버킷(2023), 비율은 포 로제스.'))
    o.append(maker(pn('heavenhill', '헤븐 힐'), '가족이 지키는 가장 큰 독립 버번 증류소. 전통형, 밀 버번, 라이를 모두 만듦.', 'heavenhill') + shelf(HHB, C, 2))
    o.append(maker('우드포드, 올드 포레스터, 믹터스, 불릿', '앞의 둘은 브라운포맨 회사의 형제로 곡물 비율이 같음. 믹터스는 낮게 채운 통, 불릿은 많은 호밀이 개성.', 'more') + shelf(BF, C, 2))
    o.append('</section>')

    o.append(sec('04', 'tennessee', '테네시: 숯을 지나는 위스키', '곡물도 통도 버번과 같은 조건. 다른 것은 <b>한 단계</b>뿐. 통에 넣기 전에 단풍나무 숯으로 걸러 거친 맛을 먼저 덜어 냄(링컨 카운티 공정). 이 숯이 버번과 테네시 위스키를 가르는 선. 소년 잭 대니얼에게 숯 거름을 가르친 스승은 노예 신분이던 <b>니어리스트 그린</b>. 전쟁이 끝나 자유인이 된 그가 잭 다니엘스의 첫 증류 책임자.'))
    o.append(shelf(TENN, TN, 2))
    o.append('<div class="g2">' + box('법이 정한 숯 거름', '테네시에서, 옥수수 51% 이상으로, 새로 태운 오크통에, 그 전에 단풍나무 숯으로. 이 넷이 뼈대이고, 증류 80%와 입통 62.5%의 상한은 버번과 같음. 숯 없이 만들어 온 프리처즈 증류소 한 곳만 예외.')
             + box('두 집의 차이', '잭 다니엘스는 약 3 m의 숯을 며칠에 걸쳐 한 방울씩, 조지 디켈은 술을 차게 식혀 큰 통의 숯에. 디켈은 하루치 술이 약 24시간 만에 지나감(앨커데믹스).') + '</div>')
    o.append('</section>')

    o.append(charcoal.section('05'))                                     # 다 쓴 숯 (whisky_charcoal.py)

    o.append(sec('06', 'made', '증류와 통: 도수를 낮게 지킴', '높은 탑에서 쉬지 않고 한 번, <b>작은 솥</b>에서 한 번 더. 도수를 높일수록 넘어오는 맛 성분이 줄어드는데, 법이 80%를 넘지 못하게 막음. 통에 넣을 때는 물을 타 62.5% 이하로. 버번에는 새 통만 쓰니 해마다 새 통이 쌓여, 켄터키에서 익어 가는 버번만 사람 한 명에 세 통 반꼴. 한 번 쓴 통은 바다를 건너 스카치의 통이 됨.'))
    o.append('<div class="g2">' + chart('통에 넣을 때의 도수', entry_svg(), '낮으면 달고 과일 같은 쪽, 높으면 맵고 떫은 쪽', '물이 나무의 당을 잘 녹여 내기 때문이라는 것이 만드는 사람들의 설명. 그런데도 높게 채우는 까닭은 통이 덜 들어서.')
             + chart('두 번째 솥', table(['', ''], [['더블러', '탑에서 나온 <b>액체</b>를 받아 다시 끓임. 짐 빔, 포 로제스'], ['섬퍼', '탑의 <b>증기</b>를 식히지 않고 그대로 통과시킴'], ['도수', '짐 빔은 62.5%에서 80% 가까이, 포 로제스는 66%에서 약 70%로']], minw=320), '탑의 술을 다듬는 두 가지 방법') + '</div>')
    o.append('</section>')

    o.append(sec('07', 'asm', '새 갈래: 아메리칸 싱글 몰트', '미국 법의 「몰트 위스키」는 버번처럼 새로 태운 통이 조건. 보리만으로 빚어 <b>쓰던 통</b>에 익히는 스코틀랜드 방식에는 맞는 이름이 없었음. 증류소들의 청원으로 2025년 1월 새 이름이 생김.'))
    o.append(chart('아메리칸 싱글 몰트의 조건', table(['', '기준'], [['곡물', '맥아 보리 100%'], ['만드는 곳', '미국 안의 한 증류소에서 증류, 숙성도 미국에서'], ['증류', '80% 이하'], ['통', '새 통도 쓰던 통도. 700 L 이하의 오크통'],
                                                               ['병입', '40% 이상'], ['색', '라벨에 적으면 캐러멜 색소 허용'], ['스트레이트', '2년 이상']], minw=340), '2025년 1월 19일 시행'))
    o.append('</section>')
    return page('usa', title='미국 위스키', h1='옥수수와 새 오크통의<br><em>버번</em>',
                sub='옥수수를 절반 넘게 넣고 새로 태운 오크통에서 익힌 술. 메이커마다 다른 <b>곡물 비율</b>을 막대로 견주고, 켄터키와 테네시의 대표 병 스물여덟 가지를 정리. 라이와 아메리칸 싱글 몰트도 함께.',
                facts=[('95', '%', '세계 버번 가운데 켄터키의 몫'), ('1,610', '만 통', '켄터키에서 익어 가는 버번'), ('51', '%', '버번의 최소 옥수수'), ('62.5', '%', '통에 넣을 때 도수의 상한')],
                toc=[('map', '지도', C), ('mash', '매시빌', CORN), ('kentucky', '켄터키의 병', C), ('tennessee', '테네시', TN), ('charcoal', '헌 숯', TN), ('made', '증류와 통', DARK), ('asm', '싱글 몰트', BARLEY)],
                body=''.join(o), sources=EXTRA + charcoal.SOURCES + srcs_of(BEAM, MM, WT, BUF, FR, HHB, BF, TENN),
                search='미국 위스키 나라별 페이지. 버번의 매시빌(옥수수, 호밀, 밀, 맥아 보리 비율) 비교, 켄터키와 테네시 증류소 지도, 짐 빔, 부커스, 놉 크릭, 베이즐 헤이든, 메이커스 마크, 와일드 터키 101, 버팔로 트레이스, 이글 레어, 블랑톤, 웰러, 패피 밴 윙클, 스태그, 포 로제스 열 레시피, 에반 윌리엄스, 일라이저 크레이그, 라서니, 리튼하우스 라이, 우드포드 리저브, 올드 포레스터, 믹터스, 불릿, 잭 다니엘스, 조지 디켈, 잭 다니엘스의 헌 숯과 바비큐, 아메리칸 싱글 몰트.')
