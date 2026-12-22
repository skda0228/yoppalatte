"""위스키 나라별: 미국(버번, 테네시, 라이, 아메리칸 싱글 몰트). 자료는 2026년 12월에 읽은 메이커, 켄터키 증류협회, 전문지 페이지."""
from whisky_lands import *

C = INFO['usa']['c']
TN, RYEC, DARK = '#7A5A2E', '#8E5A3C', '#5E3B2A'
BB = 'https://www.breakingbourbon.com/review/'
BT = 'https://www.buffalotracedistillery.com/our-brands/'
HH = 'https://heavenhilldistillery.com/'
TRADE, MAKER = '비율은 전문지(브레이킹 버번) 보도, 메이커는 비공개', '비율은 메이커 발표'

BEAM = [
    w('짐 빔 화이트', 'Jim Beam White', '클러몬트 · 스트레이트 버번', ('통', '새 오크, 4단계 차'), ('도수', '4년, 40%'), ('맛', '옥수수, 가벼운 과일, 캐러멜, 바닐라(브레이킹 버번)'),
      ('이야기', '짐 빔의 간판이자 가장 많이 팔리는 병'), mash=mash(77, 13, 0, 10), basis=TRADE,
      src=['https://breakingbourbon.com/review/jim-beam-white-label-bourbon', 'https://www.jimbeam.com/our-story/bourbon-process']),
    w('부커스', "Booker's", '클러몬트 · 배럴 프루프', ('도수', '6~8년, 배치마다 60.5~65.5%'), ('만듦', '통에서 나온 그대로. 물도 타지 않고 거르지도 않음'), ('맛', '바닐라, 건포도, 오래된 나무, 가죽(브레이킹 버번)'),
      ('이야기', '1988년, 통에서 바로 병에 담은 첫 대량 생산 버번'), mash=mash(77, 13, 0, 10), basis=TRADE, src=[BB + 'bookers-bourbon']),
    w('놉 크릭 9년', 'Knob Creek 9', '클러몬트 · 스몰 배치', ('통', '가장 깊은 차의 통에서 9년'), ('도수', '9년, 50%'), ('맛', '캐러멜, 바닐라, 탄 오크, 은은한 과일(놉 크릭)'),
      ('이야기', '1992년. 9년 표기는 2016년에 빠졌다가 2020년 복귀'), mash=mash(75, 13, 0, 12), basis='같은 매체의 다른 글에는 77·13·10. 메이커는 비공개',
      src=['https://www.knobcreek.com/whiskies/9-year-old-bourbon-whiskey', BB + 'knob-creek-small-batch-9-year-bourbon']),
    w('베이즐 헤이든', 'Basil Hayden', '클러몬트 · 하이 라이', ('도수', '연수 없음, 40%'), ('만듦', '빔의 다른 스몰 배치보다 호밀이 두 배쯤'), ('맛', '복숭아, 산딸기류, 가벼운 바닐라(브레이킹 버번)'),
      mash=mash(63, 27, 0, 10), basis=TRADE, src=['https://breakingbourbon.com/review/basil-hayden-bourbon']),
]
MM = [
    w('메이커스 마크', "Maker's Mark", '로레토 · 밀 버번', ('통', '새 오크, 3단계 차. 55%로 낮게 채움'), ('도수', '연수 없음, 45%'), ('만듦', '호밀 대신 <b>부드러운 겨울밀</b>. 목에 손으로 입힌 밀랍'),
      ('맛', '쓰거나 날카롭지 않다는 것이 메이커의 말'), ('이야기', '1958년 첫 병. 밀 버번의 본보기'), mash=mash(70, 0, 16, 14), basis=MAKER,
      src=['https://www.makersmark.com/en-us/distillery/how-its-made', BB + 'makers-mark-bourbon', 'https://whiskyadvocate.com/low-barrel-entry-proof-flavor-impact-on-whiskey']),
    w('메이커스 마크 46', "Maker's Mark 46", '로레토 · 널 마무리', ('통', '다 익은 메이커스 마크 통에 <b>그을린 프랑스 오크 널 10장</b>을 넣어 석회암 저장고에서 마무리'), ('도수', '연수 없음, 47%'),
      ('맛', '바닐라, 제과 향신료, 캐러멜(메이커스 마크)'), ('이야기', '46은 고른 널의 레시피 번호. 1958년 뒤 첫 새 술'), mash=mash(70, 0, 16, 14), basis=MAKER,
      src=['https://www.makersmark.com/bourbons/makers-mark-46']),
]
WT = [
    w('와일드 터키 101', 'Wild Turkey 101', '로렌스버그 · 스트레이트 버번', ('통', '새 오크, 가장 깊은 4단계 차'), ('도수', '6~8년, <b>50.5%</b>(101 proof)'), ('만듦', '낮은 도수로 증류해 물을 적게 탐'),
      ('맛', '바닐라, 캐러멜, 계피, 오크, 오렌지 껍질(와일드 터키)'), ('이야기', '마스터 디스틸러 지미 러셀이 60년 넘게 지킨 레시피'), mash=mash(75, 13, 0, 12), basis=TRADE,
      src=['https://www.wildturkeybourbon.com/en-us/products/wild-turkey-101/', BB + 'wild-turkey-101-bourbon-2021']),
    w('러셀스 리저브 10년', "Russell's Reserve 10", '로렌스버그 · 스몰 배치', ('통', '4단계 차'), ('도수', '10년, 45%'), ('맛', '진한 캐러멜과 바닐라(와일드 터키)'), ('이야기', '지미와 아들 에디 러셀이 고른 통'),
      src=['https://www.wildturkeybourbon.com/en-au/products/russells-reserve-10-year-old-bourbon/']),
]
BUF = [
    w('버팔로 트레이스', 'Buffalo Trace', '프랭크퍼트 · 스트레이트 버번', ('곡물', '매시빌 #1. 비율 비공개, 호밀 10% 이하라는 추정(바인페어)'), ('도수', '연수 없음, 45%'), ('맛', '바닐라, 박하, 당밀, 토피(버팔로 트레이스)'),
      src=[BT + 'buffalo-trace/buffalo-trace-bourbon/', 'https://vinepair.com/articles/buffalo-trace-mash-bill-guide/']),
    w('이글 레어 10년', 'Eagle Rare 10', '프랭크퍼트 · 스트레이트 버번', ('곡물', '매시빌 #1, 버팔로 트레이스와 같은 레시피를 더 오래'), ('도수', '10년, 45%'), ('맛', '토피, 오렌지 껍질, 꿀, 가죽, 오크(버팔로 트레이스)'),
      src=[BT + 'eagle-rare/eagle-rare-10/']),
    w('블랑톤', "Blanton's", '프랭크퍼트 · 싱글 배럴', ('곡물', '매시빌 #2로 알려짐. 비율 비공개'), ('통', '금속으로 덮은 단 하나의 저장고에서 숙성'), ('도수', '연수 없음, 46.5%'),
      ('이야기', '1984년 엘머 T. 리가 낸 <b>현대의 첫 싱글 배럴 버번</b>이라는 설명. 기수 마개 여덟 가지'), src=[BT + 'blantons-single-barrel/']),
    w('W. L. 웰러', 'W.L. Weller', '프랭크퍼트 · 밀 버번', ('곡물', '밀 넣은 매시빌. 비율 비공개'), ('도수', '스페셜 리저브 45%, 12년 45%'), ('맛', '꿀, 버터스카치. 12년은 아몬드와 구운 바닐라(버팔로 트레이스)'),
      ('이야기', '밴 윙클과 같은 "밀 매시"로 분류된 술'), src=[BT + 'w-l-weller/w-l-weller-special-reserve/', BT + 'w-l-weller/w-l-weller-12/']),
    w('패피 밴 윙클', 'Pappy Van Winkle', '프랭크퍼트 · 밀 버번', ('곡물', '밀 넣은 매시빌. 비율 비공개'), ('도수', '<b>패피는 15년 53.5%, 20년 45.2%, 23년 47.8%</b>뿐. 10년과 12년은 올드 립, 스페셜 리저브'),
      ('맛', '15년은 캐러멜 옥수수와 가죽, 20년은 감귤 껍질, 23년은 익은 사과와 담배(버팔로 트레이스)'), ('이야기', '2002년부터 버팔로 트레이스와 합작'),
      src=[BT + 'van-winkle/', BT + 'van-winkle/pappy-van-winkle-15-year/', BT + 'van-winkle/pappy-van-winkle-20-year/', BT + 'van-winkle/pappy-van-winkle-23-year/']),
    w('조지 T. 스태그 · 스태그', 'George T. Stagg · Stagg', '프랭크퍼트 · 배럴 프루프', ('도수', '스태그 옹은 15년 넘게, 2026년판 65.45%. 스태그는 8년쯤, 배치마다 다름(지금 67.2%)'), ('만듦', '물을 타지 않고 거르지 않음'),
      ('맛', '다크 초콜릿, 가죽, 시가. 스태그는 초콜릿과 체리(버팔로 트레이스)'), src=[BT + 'george-t-stagg/george-t-stagg-bourbon/', BT + 'george-t-stagg/stagg-bourbon/']),
]
FR = [
    w('포 로제스 싱글 배럴', 'Four Roses Single Barrel', '로렌스버그 · 싱글 배럴', ('곡물', '열 레시피 가운데 <b>OBSV 하나</b>'), ('도수', '7~9년, 50%'), ('맛', '마른 향신료, 배, 코코아, 바닐라, 메이플(포 로제스)'),
      mash=mash(60, 35, 0, 5), basis=MAKER, src=['https://www.fourrosesbourbon.com/bourbon/single-barrel', 'https://www.fourrosesbourbon.com/blog/march-featured-recipe-obsv']),
    w('포 로제스 스몰 배치', 'Four Roses Small Batch', '로렌스버그 · 스몰 배치', ('곡물', 'OBSK, OBSO, OESK, OESO의 네 레시피를 섞음'), ('도수', '6~7년, 45%'), ('맛', '익은 붉은 과일, 단 오크, 캐러멜(포 로제스)'),
      src=['https://www.fourrosesbourbon.com/bourbon/small-batch']),
]
HHB = [
    w('에반 윌리엄스 블랙', 'Evan Williams', '바즈타운 · 스트레이트 버번', ('도수', '연수 없음, 43%'), ('맛', '바닐라, 박하, 오크, 흑설탕, 캐러멜(헤븐 힐)'), ('이야기', '켄터키 스트레이트 버번 판매 2위라는 설명. 통에 넣은 해를 적는 싱글 배럴판은 43.3%'),
      mash=mash(78, 10, 0, 12), basis='비율은 전문지(바인페어)', src=[HH + 'evan-williams-bourbon.php', HH + 'evan-williams-single-barrel-vintage.php', 'https://vinepair.com/articles/heaven-hill-mash-bill-guide/']),
    w('일라이저 크레이그 스몰 배치', 'Elijah Craig Small Batch', '바즈타운 · 스몰 배치', ('도수', '8~12년을 섞음(연수 표기 없음), 47%'), ('맛', '바닐라, 단 과일, 박하, 연기, 육두구(헤븐 힐)'), ('이야기', '통을 처음 태웠다는 목사의 이름. 전설에 가까운 이야기'),
      mash=mash(78, 10, 0, 12), basis='비율은 전문지(바인페어)', src=[HH + 'elijah-craig-small-batch.php']),
    w('라서니', 'Larceny', '바즈타운 · 밀 버번', ('도수', '연수 없음, 46%'), ('맛', '갓 구운 빵, 토피, 버터스카치, 꿀(헤븐 힐)'), ('이야기', '올드 피츠제럴드의 저장고 도둑 이야기에서 온 이름'),
      mash=mash(68, 0, 20, 12), basis=MAKER, src=[HH + 'larceny-bourbon.php', HH + 'larceny-barrel-proof.php']),
    w('리튼하우스 라이', 'Rittenhouse Rye', '바즈타운 · 라이, 보틀드 인 본드', ('도수', '4년, 50%'), ('맛', '코코아, 감귤, 계피, 육두구(헤븐 힐)'), ('이야기', '1934년에 태어난 이름, 1993년 헤븐 힐로'),
      mash=mash(35, 51, 0, 14), basis=MAKER, src=[HH + 'rittenhouse-rye.php', 'https://blog.heavenhilldistillery.com/detail.php?post_name=the-rye-whiskey-rundown']),
]
BF = [
    w(f'{pn("woodford", "우드포드 리저브")}', 'Woodford Reserve', '버세일스 · 스트레이트 버번', ('통', '제 회사 통 공장의 새 오크, 55%로 채움'), ('도수', '연수 없음, 45.2%'), ('만듦', '구리 단식 증류기로 <b>세 번</b> 증류한 술과 연속식 증류기의 술을 섞음'),
      ('맛', '말린 과일, 박하, 오렌지, 코코아, 계피(우드포드)'), mash=mash(72, 18, 0, 10), basis=MAKER,
      src=['https://www.woodfordreserve.com/our-story/', 'https://www.woodfordreserve.com/whiskey/straight-bourbon-whiskey/', 'https://www.distillerytrail.com/blog/a-day-on-the-trail-woodford-reserve-distillery-will-have-you-seeing-double-with-expansion-to-6-gorgeous-copper-pot-stills/', 'https://thewhiskeywash.com/whiskey-articles/how-is-woodford-reserve-made-the-complete-guide/']),
    w('올드 포레스터', 'Old Forester', '루이빌 · 스트레이트 버번', ('도수', '86 프루프판 43%'), ('만듦', '우드포드와 같은 곡물 비율'), ('맛', '바닐라, 오크, 옅은 캐러멜(브레이킹 버번)'), ('이야기', '1870년 조지 가빈 브라운이 세운 회사. <b>봉한 병으로만 판 첫 버번</b>'),
      mash=mash(72, 18, 0, 10), basis=MAKER, src=['https://www.oldforester.com/old-forester-debuts-1924/', 'https://breakingbourbon.com/review/old-forester-classic-86-proof-bourbon', 'https://www.diffordsguide.com/beer-wine-spirits/762/old-forester']),
    w('믹터스 US*1', "Michter's US*1", '루이빌 · 스몰 배치', ('곡물', '비공개'), ('통', '<b>51.5%로 아주 낮게</b> 채움(위스키 애드버킷)'), ('도수', '연수 없음, 45.7%'), ('맛', '캐러멜, 바닐라, 핵과, 그윽한 연기(믹터스)'),
      src=['https://michters.com/kentucky-straight-bourbon/', BB + 'michters-us-1-bourbon', 'https://michters.com/us-1-barrel-strength-rye/']),
    w('불릿 버번', 'Bulleit Bourbon', '셸비빌 · 하이 라이', ('도수', '6년쯤, 45%(미국)'), ('맛', '바닐라, 캐러멜, 오렌지 껍질, 후추(브레이킹 버번)'), ('이야기', '1987년 톰 불릿이 시작, 지금은 디아지오. 예전에는 포 로제스 등에서 만들다 2017년 제 증류소를 엶'),
      mash=mash(68, 28, 0, 4), basis=TRADE, src=['https://breakingbourbon.com/review/bulleit-bourbon', 'https://thewhiskeywash.com/whiskey-articles/the-ultimate-guide-to-bulleit-bourbon/']),
]
TENN = [
    w(f'{pn("jackdaniels", "잭 다니엘스")} 올드 No. 7', "Jack Daniel's Old No. 7", '린치버그 · 테네시 위스키', ('만듦', '새 술을 사탕단풍나무 숯 <b>약 3 m에 3~5일</b> 동안 통과시킨 뒤 통으로'), ('도수', '보통 4~7년, 40%'), ('맛', '말린 과일, 오크, 바닐라(잭 다니엘스)'),
      ('이야기', '숯 거름 때문에 버번이 아니라 테네시 위스키라는 것이 잭 다니엘스의 설명'), mash=mash(80, 8, 0, 12), basis=MAKER,
      src=['https://www.jackdaniels.com/faqs', 'https://www.jackdaniels.com/en-us/whiskey/old-no-7', 'https://www.jackdaniels.com/articles/charcoal-mellowing', 'https://www.diffordsguide.com/producer/1098/jack-daniels/crafting']),
    w('젠틀맨 잭', 'Gentleman Jack', '린치버그 · 테네시 위스키', ('만듦', '숯에 <b>두 번</b>. 통에 넣기 전과 병에 담기 전'), ('도수', '연수 없음, 40%'), ('맛', '캐러멜, 바닐라 커스터드, 꿀(브레이킹 버번)'),
      mash=mash(80, 8, 0, 12), basis=MAKER, src=[BB + 'jack-daniels-gentleman-jack-tennessee-whiskey']),
    w('잭 다니엘스 싱글 배럴', 'Single Barrel Select', '린치버그 · 싱글 배럴', ('통', '더운 저장고 위층에서 고른 통'), ('도수', '연수 없음, 47%(미국)'), ('맛', '더 진한 오크, 캐러멜, 향신료(잭 다니엘스)'),
      mash=mash(80, 8, 0, 12), basis=MAKER, src=['https://www.jackdaniels.com/en-us/whiskey/single-barrel-collection']),
    w(f'{pn("dickel", "조지 디켈")} No. 8 · No. 12', 'George Dickel', '캐스케이드 홀로 · 테네시 위스키', ('만듦', '새 술을 <b>약 4℃로 식힌 뒤</b> 숯에 거름'), ('도수', 'No. 8은 5~7년 40%, No. 12는 6~8년 45%. 번호는 숙성 연수가 아님'),
      mash=mash(84, 8, 0, 8), basis='비율은 전문 블로그(앨커데믹스)의 방문기', src=['https://alcademics.com/a-daylong-visit-to-the-george-dickel-distillery/', 'https://vinepair.com/articles/george-dickel-tennessee-whisky-guide/', 'https://whiskyadvocate.com/lincoln-county-process-tennessee-whiskey', 'https://en.wikipedia.org/wiki/George_Dickel']),
]
PINS = [(1, 'beam', -85.654, 37.929, -20, 2, '켄터키 클러몬트'), (2, 'makers', -85.387, 37.636, 16, 14, '켄터키 로레토'), (3, 'wildturkey', -84.88, 38.04, 22, 8, '켄터키 로렌스버그'),
        (4, 'fourroses', -84.92, 38.00, 4, 24, '켄터키 로렌스버그'), (5, 'buffalotrace', -84.867, 38.200, 12, -20, '켄터키 프랭크퍼트'), (6, 'heavenhill', -85.455, 37.818, -22, 18, '켄터키 바즈타운, 증류는 루이빌'),
        (7, 'woodford', -84.812, 38.113, 34, -8, '켄터키 버세일스 근처'), (8, 'jackdaniels', -86.358, 35.284, -16, 14, '테네시 린치버그'), (9, 'dickel', -86.213, 35.369, 16, -12, '테네시 털러호마 근처')]
EXTRA = [
    ('켄터키 증류협회(KDA): 세계 버번의 95%', 'https://kybourbon.com/industry/'),
    ('KDA, 2026 경제 효과 보고서: 숙성 중인 통 1,710만 개, 그 가운데 버번 1,610만 개', 'https://kybourbon.com/wp-content/uploads/2026/02/2026-Economic-Impact-FINAL.pdf'),
    ('KDA(2026.8): 2024년에 채운 통 300만 개 이상, 면허 증류소 138곳', 'https://kybourbon.com/wp-content/uploads/2026/08/Bourbon-Boom-One-Pager-08-2026-Update.pdf'),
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
    rows = [('믹터스', 51.5, None, '103 proof'), ('메이커스 마크 · 우드포드', 55, None, '110 proof'), ('포 로제스', 60, None, '120 proof'), ('헤븐 힐 · 법의 상한', 62.5, None, '125 proof')]
    return hbar(rows, color=tint(C, .5), unit='%', maxv=62.5, d=1, lw='11em')


def build():
    o = [sec('01', 'map', '켄터키와 테네시', '세계 버번의 <b>95%</b>가 켄터키산(켄터키 증류협회). 주 안에서 익어 가는 통은 1,710만 개, 그 가운데 버번이 1,610만 개. 남쪽 테네시는 숯으로 한 번 거르는 위스키의 땅.')]
    m = pinmap('kentucky', [(n, lo, la, dx, dy) for n, pid, lo, la, dx, dy, s in PINS], C, '켄터키와 테네시의 증류소 지도. 번호는 옆 목록의 증류소.',
               fills={'Kentucky': '#F3DDDF', 'Tennessee': '#EFE4D2', **{k: '#F4F1E9' for k in ('Ohio', 'Mississippi', 'Alabama', 'Georgia', 'South Carolina', 'North Carolina', 'Virginia', 'Missouri', 'Illinois', 'Arkansas', 'West Virginia', 'Indiana')}},
               labels=[(-86.9, 37.45, '켄터키', 17, C), (-87.4, 35.85, '테네시', 17, TN), (-86.2, 38.75, '인디애나', 11, INK3), (-82.6, 38.95, '오하이오', 11, INK3)])
    side = numlist([(n, C if n < 8 else TN, pn(pid), s) for n, pid, lo, la, dx, dy, s in PINS])
    o.append(chart('이 페이지에 나오는 증류소', mapbox(m, side), '이름을 누르면 설명 창', '점은 읍내의 대략 위치(좌표는 위키백과).'))
    o.append('</section>')

    o.append(sec('02', 'mash', '매시빌: 버번의 뼈대', '버번은 옥수수가 51%를 넘으면 됨. 나머지를 호밀로 채우느냐 밀로 채우느냐가 맛의 갈림길. "호밀은 맵고 힘차고, <b>밀은 부드럽고 가벼운 맛</b>"이라는 것이 헤븐 힐 데니 포터의 말(위스키 애드버킷).'))
    rows = [('조지 디켈', '테네시', mash(84, 8, 0, 8)), ('잭 다니엘스', '테네시', mash(80, 8, 0, 12)), ('헤븐 힐', '에반 윌리엄스, 일라이저 크레이그', mash(78, 10, 0, 12)), ('짐 빔', '화이트, 부커스', mash(77, 13, 0, 10)),
            ('와일드 터키', '101, 러셀스 리저브', mash(75, 13, 0, 12)), ('포 로제스 E', '열 레시피의 절반', mash(75, 20, 0, 5)), ('우드포드 · 올드 포레스터', '', mash(72, 18, 0, 10)), ('불릿', '', mash(68, 28, 0, 4)),
            ('빔 하이 라이', '베이즐 헤이든', mash(63, 27, 0, 10)), ('포 로제스 B', '열 레시피의 절반', mash(60, 35, 0, 5)), ('메이커스 마크', '밀', mash(70, 0, 16, 14)), ('라서니', '밀', mash(68, 0, 20, 12)), ('리튼하우스', '라이 위스키', mash(35, 51, 0, 14))]
    o.append(chart('곡물 비율 나란히 보기', grows(rows, lw='11em'), '단위 %. 위에서 아래로 옥수수 많은 버번, 호밀 많은 버번, 밀 버번, 라이',
                   '메이커가 밝힌 것: 잭 다니엘스, 포 로제스, 우드포드·올드 포레스터, 메이커스 마크, 라서니, 리튼하우스. 나머지는 전문지 보도. 버팔로 트레이스와 믹터스는 비율을 밝히지 않아 그리지 않음.'))
    o.append(cards([
        dict(no='TRADITIONAL', name='전통형', color=C, soft=tint(C, .08), line='옥수수 70~80%, 나머지 호밀과 보리', desc='짐 빔, 와일드 터키, 버팔로 트레이스, 헤븐 힐. "전통형"은 한 전문가(버니 러버스)의 이름붙임이고 법의 갈래는 아님.'),
        dict(no='HIGH RYE', name='하이 라이', color=RYEC, soft=tint(RYEC, .1), line='호밀 18% 이상', desc='베이즐 헤이든, 포 로제스, 불릿, 우드포드, 올드 포레스터. 향신료 쪽.'),
        dict(no='WHEATED', name='밀 버번', color=WHEAT, soft=tint(WHEAT, .16), line='호밀 자리에 밀', desc='메이커스 마크, 웰러, 밴 윙클, 라서니. 부드러운 쪽.'),
    ], cols=3))
    o.append('<div class="g2">' + box('사워 매시', '앞서 증류하고 남은 찌꺼기 물(백셋)을 다음 발효에 섞는 일. 잡균이 자라지 못하게 지키는 방법(위스키 애드버킷). 맛이 시다는 뜻이 아님.')
             + box('"켄터키 스트레이트 버번"', '켄터키에서, 옥수수 51% 이상, 80% 이하로 증류, <b>새로 태운 오크통</b>에 62.5% 이하로 채워 2년 이상. 색도 향도 더할 수 없음.') + '</div>')
    o.append('</section>')

    o.append(sec('03', 'kentucky', '켄터키의 메이커와 병', '곡물 막대가 있는 병은 비율이 알려진 것. 막대 아래에 누가 밝힌 비율인지 표시.'))
    for nm, tx_, it, sid in (
            (pn('beam', '짐 빔'), '세계에서 가장 이름난 버번 집안. 같은 효모와 같은 증류소에서 도수와 시간만 바꿔 여러 얼굴을 만듦.', BEAM, 'beam'),
            (pn('makers', '메이커스 마크'), '밀 버번 한 가지로 밀고 가는 집. 통을 손으로 옮기며 익힘.', MM, 'makers'),
            (pn('wildturkey', '와일드 터키'), '깊게 태운 통과 높은 도수. 러셀 부자의 증류소.', WT, 'wildturkey'),
            (pn('buffalotrace', '버팔로 트레이스'), '레시피 셋으로 가장 많은 수집가를 줄 세우는 증류소. 비율은 끝까지 비공개.', BUF, 'buffalotrace')):
        o.append(maker(nm, tx_, sid) + shelf(it, C))
    o.append(maker(pn('fourroses', '포 로제스'), '매시빌 둘에 효모 다섯을 곱해 <b>열 가지 버번</b>을 따로 만들고 따로 익혀 섞는 집.', 'fourroses') + shelf(FR, C, 2))
    o.append(chart('포 로제스의 열 가지 레시피 읽기', table(['글자', '뜻'], [
        ['첫째 O', '포 로제스에서 만들었다는 표시. 늘 O'], ['둘째 E · B', '매시빌. E는 옥수수 75·호밀 20·보리 5, B는 옥수수 60·호밀 35·보리 5'], ['셋째 S', '스트레이트 위스키라는 표시. 늘 S'],
        ['넷째 V · K · O · Q · F', '효모. V 여린 과일, K 가벼운 향신료, O 진한 과일, Q 꽃, F 허브'], ['열 가지', 'OESV OESK OESO OESQ OESF · OBSV OBSK OBSO OBSQ OBSF']], minw=340),
        '예: OBSV = 호밀 많은 B 매시빌 + 여린 과일의 V 효모', '글자 뜻은 위스키 애드버킷(2023), 비율은 포 로제스.'))
    o.append(maker(pn('heavenhill', '헤븐 힐'), '가족이 지키는 가장 큰 독립 버번 증류소. 버번, 밀 버번, 라이를 두루.', 'heavenhill') + shelf(HHB, C, 2))
    o.append(maker('우드포드, 올드 포레스터, 믹터스, 불릿', '브라운포맨의 두 버번과, 켄터키의 다른 두 이름.', 'more') + shelf(BF, C, 2))
    o.append('</section>')

    o.append(sec('04', 'tennessee', '테네시: 숯을 지나는 위스키', '버번의 조건에 <b>한 단계를 더한</b> 술. 통에 넣기 전에 단풍나무 숯으로 거름(링컨 카운티 공정).'))
    o.append(shelf(TENN, TN, 2))
    o.append('<div class="g2">' + box('법이 정한 숯 거름', '테네시 주법: 테네시에서, 옥수수 51% 이상, 새로 그을린 오크통, 통에 넣기 전 단풍나무 숯 거름. 다만 특정 조건의 카운티 증류소는 숯 단계를 빼도 된다는 예외가 있음.')
             + box('두 집의 차이', '잭 다니엘스는 약 3 m의 숯을 며칠에 걸쳐 한 방울씩, 조지 디켈은 술을 차게 식혀 큰 통의 숯에. 디켈은 하루치 술이 약 24시간 만에 지나감(앨커데믹스).') + '</div>')
    o.append('</section>')

    o.append(sec('05', 'made', '버번을 만드는 숫자', '스카치의 두 번 증류와 달리 대부분 <b>연속식 증류탑 + 작은 두 번째 솥</b>(더블러 또는 섬퍼). 스카치의 초류·본류·후류 컷처럼 견줄 만한 숫자를 내놓은 버번 증류소는 찾지 못함. 대신 도수와 통이 개성을 만듦.'))
    o.append('<div class="g2">' + chart('통에 넣을 때의 도수', entry_svg(), '낮을수록 물이 많고 나무 성분이 달리 녹음', '믹터스, 메이커스 마크는 위스키 애드버킷(2026), 우드포드는 디스틸러리 트레일, 포 로제스와 헤븐 힐은 메이커. 와일드 터키는 비공개.')
             + chart('두 번째 솥', table(['', '받는 것'], [['더블러', '증류탑에서 나온 <b>액체</b>를 받아 한 번 더. 짐 빔, 포 로제스'], ['섬퍼', '증류탑의 <b>증기</b>를 바로 받아 통과'], ['법의 상한', '160 proof(80%)'], ['읽은 값', '짐 빔 약 62.5% → 80% 미만, 포 로제스 66% → 약 70%, 잭 다니엘스 약 70%, 우드포드 단식 증류기 78%']], minw=320), '위스키 애드버킷, 켄터키 증류협회') + '</div>')
    o.append('</section>')

    o.append(sec('06', 'asm', '새 갈래: 아메리칸 싱글 몰트', '2025년 1월 19일부터 미국 정부가 따로 정의한 갈래. 버번과 달리 <b>쓰던 통도 허용</b>.'))
    o.append(chart('아메리칸 싱글 몰트의 조건', table(['', '기준'], [['곡물', '맥아 보리 100%'], ['만드는 곳', '한 증류소에서 증류. 당화, 증류, 숙성 모두 미국 안에서'], ['증류', '80% 이하'], ['통', '오크통 700 L 이하. 새 통, 쓰던 통 모두 가능'],
                                                               ['병입', '40% 이상'], ['색', '캐러멜 색소는 라벨에 적으면 허용'], ['스트레이트', '2년 이상']], minw=340), '미국 주류담배세금무역국(TTB)'))
    o.append('</section>')
    return page('usa', title='미국 위스키', h1='옥수수와 새 오크통의<br><em>버번</em>',
                sub='옥수수를 절반 넘게 넣고 새로 태운 오크통에서 익힌 술. 메이커마다 다른 <b>곡물 비율</b>을 막대로 견주고, 켄터키와 테네시의 대표 병 스물여덟 가지를 정리. 라이와 아메리칸 싱글 몰트도 함께.',
                facts=[('95', '%', '세계 버번 가운데 켄터키의 몫'), ('1,610', '만 통', '켄터키에서 익어 가는 버번'), ('51', '%', '버번의 최소 옥수수'), ('62.5', '%', '통에 넣는 도수의 상한')],
                toc=[('map', '지도', C), ('mash', '매시빌', CORN), ('kentucky', '켄터키의 병', C), ('tennessee', '테네시', TN), ('made', '만드는 숫자', DARK), ('asm', '싱글 몰트', BARLEY)],
                body=''.join(o), sources=EXTRA + srcs_of(BEAM, MM, WT, BUF, FR, HHB, BF, TENN),
                search='미국 위스키 나라별 페이지. 버번의 매시빌(옥수수, 호밀, 밀, 맥아 보리 비율) 비교, 켄터키와 테네시 증류소 지도, 짐 빔, 부커스, 놉 크릭, 베이즐 헤이든, 메이커스 마크, 와일드 터키 101, 버팔로 트레이스, 이글 레어, 블랑톤, 웰러, 패피 밴 윙클, 스태그, 포 로제스 열 레시피, 에반 윌리엄스, 일라이저 크레이그, 라서니, 리튼하우스 라이, 우드포드 리저브, 올드 포레스터, 믹터스, 불릿, 잭 다니엘스, 조지 디켈, 아메리칸 싱글 몰트.')
