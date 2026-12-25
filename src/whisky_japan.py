"""위스키 나라별: 일본. 옛 특집(whisky_more.py의 지도, 표시 기준 표)을 옮겨 오고 상품 카드를 더함."""
from whisky_lands import *

C = INFO['japan']['c']
SU, NI, VE, MA, KI, NW = '#35679A', '#8A3B2E', '#5B6B3A', '#7A5A2E', '#2E6E7E', '#6B5B8A'
HS = 'https://house.suntory.com/'

SUN = [
    w(f'{pn("yamazaki", "야마자키")}', 'The Yamazaki', '산토리 · 싱글 몰트', ('통', '연수를 적지 않은 야마자키. 와인을 담았던 통의 원액이 딸기와 체리를, 일본 참나무 <b>미즈나라</b> 통의 원액이 코코넛 같은 향을 보탬'), ('도수', '연수 없음, 43%'), ('기준', '재패니즈 위스키 기준에 맞음'),
      src=['https://products.suntory.co.jp/d/4901777233812/', HS + 'yamazaki-whisky/yamazaki-distillers-reserve']),
    w('야마자키 12년', 'Yamazaki 12', '산토리 · 싱글 몰트', ('이야기', '개성을 찾던 1984년에 나온 산토리의 싱글 몰트. 미국, 스페인, 일본의 세 참나무 통이 한 병에. 2024년 국제 주류 대회 ISC의 최고상'), ('도수', '12년, 43%'), ('맛', '복숭아, 파인애플, 자몽, 정향'),
      src=[HS + 'yamazaki-whisky/yamazaki-12-years-old', 'https://www.suntory.com/news/article/mt_items/14674E.pdf']),
    w('야마자키 18년', 'Yamazaki 18', '산토리 · 싱글 몰트', ('이야기', '18년 넘게 <b>스페인 오크</b>에서 익힌 원액이 중심. 진한 나무 덕에 건포도와 다크 초콜릿, 길고 매운 끝맛'), ('도수', '18년, 43%'), ('기준', '재패니즈 위스키 기준에 맞음'),
      src=['https://products.suntory.co.jp/d/4901777188907/', HS + 'yamazaki-whisky/yamazaki-18-years-old']),
    w(f'{pn("hakushu", "하쿠슈")} 12년', 'Hakushu 12', '산토리 · 싱글 몰트', ('이야기', '숲 속 증류소의 술. 부드러운 물과 나무 발효조, 여기에 옅은 연기. 그래서 바질과 솔잎, 풋사과처럼 푸른 향'), ('도수', '12년, 43%'), ('기준', '재패니즈 위스키 기준에 맞음'),
      src=['https://products.suntory.co.jp/d/4901777360440/', HS + 'hakushu-whisky/hakushu-12-years-old']),
    w(f'{pn("hibiki", "히비키")} 재패니즈 하모니', 'Hibiki Japanese Harmony', '산토리 · 블렌디드', ('이야기', '한 증류소의 개성 대신 어울림을 앞세운 블렌디드. 몰트와 그레인이 둥글게 섞여 장미와 꿀, 오렌지 껍질 같은 맛'), ('도수', '연수 없음, 43%'), ('기준', '재패니즈 위스키 기준에 맞음'),
      src=[HS + 'hibiki-whisky/hibiki-japanese-harmony', 'https://products.suntory.co.jp/ingredient/ingredient01.html']),
    w('히비키 21년', 'Hibiki 21', '산토리 · 블렌디드', ('통', '월드 위스키 어워드의 블렌디드 최고상을 <b>여섯 번</b>(2010, 2011, 2013, 2016, 2017, 2019) 받은 술. 버번 통과 셰리 통에서 21년 넘게 익히고 미즈나라 통에서 마무리해, 백단향 같은 향이 남음'), ('도수', '21년, 43%'),
      src=[HS + 'hibiki-whisky/hibiki-21-years-old', 'https://suntory.com/news/article/12608E.html']),
    w('치타', 'The Chita', '산토리 · 싱글 그레인', ('이야기', '블렌디드의 바탕이 되던 그레인을 따로 담은 술. 옥수수를 여러 탑에서 쉬지 않고 증류해 순하고 맑음'), ('통', '와인, 스페인 오크, 미국 오크'), ('도수', '연수 없음, 43%'),
      src=[HS + 'chita-whisky']),
    w('가쿠빈', 'Kakubin', '산토리 · 블렌디드', ('이야기', '1929년의 첫 국산 위스키는 외면받음. 8년을 더 익힌 원액으로 일본 사람의 입맛에 맞춰 1937년 다시 낸 달고 부드러운 술. 이름은 네모난 병에서. 지금은 <b>가쿠 하이볼</b>의 술'), ('도수', '연수 없음, 40%'), ('맛', '단 향, 두툼한 몸, 쌉쌀한 끝'),
      src=['https://www.suntory.co.jp/whisky/kakubin/product/kaku.html', HS + 'kakubin-whisky', 'https://mobile.suntory.co.jp/whisky/kakubin/special/index.html']),
    w('도키', 'Toki', '산토리 · 블렌디드', ('이야기', '2016년 미국에서 먼저 낸 수출용 블렌디드. 하쿠슈의 푸른 향이 앞서 바질과 풋사과, 자몽처럼 산뜻함'), ('도수', '연수 없음, 43%'),
      src=[HS + 'toki-whisky', 'https://suntoryglobalspirits.com/news/house-suntory-whisky-announces-introduction-suntory-whisky-toki']),
]
NIK = [
    w(f'{pn("yoichi", "요이치")}', 'Yoichi', '닛카 · 싱글 몰트', ('이야기', '스코틀랜드에서 배운 그대로 지금도 <b>석탄불</b>로 증류. 1,000℃가 넘는 센 불에 피트의 연기가 더해져 힘차고 긴 여운'), ('도수', '연수 없음, 45%'), ('기준', '재패니즈 위스키 기준에 맞음'),
      src=['https://www.asahibeer.co.jp/products/whisky_brandy/nikkamaltwhisky/yoichi/4B883.html', 'https://www.nikka.com/en/brands/yoichi_miyagikyo/']),
    w(f'{pn("miyagikyo", "미야기쿄")}', 'Miyagikyo', '닛카 · 싱글 몰트', ('이야기', '요이치의 반대편. 약 130℃의 증기로 은근히 데워, 사과와 배, 바닐라처럼 화사함'), ('도수', '연수 없음, 45%'), ('기준', '재패니즈 위스키 기준에 맞음'),
      src=['https://www.asahibeer.co.jp/products/whisky_brandy/nikkamaltwhisky/miyagikyo/4B884.html']),
    w(f'{pn("taketsuru", "다케츠루")} 퓨어 몰트', 'Taketsuru Pure Malt', '닛카 · 블렌디드 몰트', ('이야기', '닛카의 두 몰트만 섞은 블렌디드 몰트. 미야기쿄의 사과 뒤로 요이치의 피트가 따라옴. 월드 위스키 어워드의 이 부문 최고상만 열 번. 이름은 창업자에게서'), ('통', '셰리 통, 다시 손본 통'), ('도수', '연수 없음, 43%'), ('기준', '재패니즈 위스키 기준에 맞음'),
      src=['https://www.nikka.com/en/brands/taketsuru/', 'https://www.asahibeer.co.jp/products/whisky_brandy/nikkamaltwhisky/taketsuru/', 'https://nikka.com/en/story/awards/']),
    w('닛카 프롬 더 배럴', 'Nikka From the Barrel', '닛카 · 블렌디드', ('이야기', '백 가지가 넘는 원액을 섞은 뒤 <b>다시 통에서 몇 달</b> 재워 맛을 어우르고, 물을 조금만 타 51.4%로 담은 진한 술'), ('도수', '연수 없음, 51.4%'), ('맛', '오크, 바닐라, 초콜릿, 오렌지 껍질'), ('기준', '스코틀랜드 벤 네비스의 원액이 일부 들어가 재패니즈 위스키 기준에 맞지 않음'),
      src=['https://www.nikka.com/eng/brands/fromthebarrel/', 'https://www.asahibeer.co.jp/products/whisky_brandy/nikkablended/barrel/barrel.html', 'https://www.nikka.com/brands/fromthebarrel/articles_2/']),
    w('닛카 코페이 그레인', 'Nikka Coffey Grain', '닛카 · 그레인', ('이야기', '다케츠루가 스코틀랜드에서 배운 옛 연속식 증류기 <b>코페이</b>를 1963년에 들여와 만드는 그레인. 거의 옥수수라 꿀처럼 달고 부드러움'), ('통', '되쓴 미국 오크'), ('도수', '연수 없음, 45%'), ('기준', '재패니즈 위스키 기준에 맞음. 짝인 코페이 몰트는 맞지 않음'),
      src=['https://www.nikka.com/en/brands/coffey-grain-malt/']),
    w('슈퍼 닛카 · 블랙 닛카', 'Super Nikka · Black Nikka', '닛카 · 블렌디드', ('이야기', '슈퍼는 1962년부터 이어 온 닛카의 블렌디드. 블랙 클리어는 그레인 스피릿까지 섞어 도수를 낮춤'), ('도수', '슈퍼 43%, 블랙 클리어 37%'), ('기준', '슈퍼 닛카는 재패니즈 위스키 기준에 맞지 않음'),
      src=['https://www.nikka.com/en/brands/supernikka/', 'https://www.asahibeer.co.jp/products/whisky_brandy/nikkablended/blacknikka/blacknikka.html']),
]
SMALL = [
    w(f'{pn("chichibu", "이치로즈 몰트")} 더블 디스틸러리즈', "Ichiro's Malt Double Distilleries", '벤처 위스키 · 블렌디드 몰트', ('이야기', '「더블」은 두 증류소. 문 닫은 할아버지의 하뉴와 손자가 새로 지은 지치부의 몰트를 섞은 데서 옴. 하뉴의 마지막 통들을 구해 낸 이가 손자 아쿠토 이치로'), ('도수', '연수 없음, 46.5%'), ('맛', '재스민, 복숭아, 꿀, 바닐라'),
      src=['https://www.whiskyshop.com/ichiros-malt-double-distilleries', 'https://www.thewhiskyexchange.com/p/50478/ichiros-malt-chichibu-double-distilleries']),
    w('이치로즈 몰트 미즈나라 우드 리저브', "Ichiro's Malt MWR", '벤처 위스키 · 블렌디드 몰트', ('이야기', '일본 참나무 <b>미즈나라</b> 통을 앞세운 술. 다루기 어렵고 술이 잘 새지만, 향 피운 듯한 내음을 주는 나무'), ('도수', '연수 없음, 46.5%'), ('맛', '꿀, 백후추, 자몽'),
      src=['https://www.thewhiskyexchange.com/p/46186/ichiros-malt-mwr-mizunara-wood-reserve', 'https://pro.whisky.fr/en/p/ichiro-s-malt-mizunara-wood-reserve-16306b']),
    w('이치로즈 몰트 앤드 그레인 화이트 라벨', "Ichiro's Malt & Grain", '벤처 위스키 · 월드 블렌디드', ('이야기', '스코틀랜드, 캐나다, 미국, 아일랜드의 원액에 지치부의 몰트를 섞은 술. 그래서 재패니즈라 하지 않고 「올 월드 위스키」라 밝힘'), ('도수', '46%대'), ('맛', '살구, 토피, 레몬 껍질, 생강빵'),
      src=['https://skurnik.com/sku/whisky-ichiros-malt-grain-chichibu-distillery', 'https://bibendum.com.au/pages/chichibu']),
    w(f'{pn("mars", "마르스")} 고마가타케', 'Mars Komagatake', '혼보 주조 · 싱글 몰트', ('통', '19년을 쉬었다가 2011년에 다시 끓인 마르스의 싱글 몰트. 버번, 셰리, 포트, 와인 통에 나누어 익힘'), ('도수', '연수 없음, 45%'), ('맛', '사과차, 살구, 익은 감'), ('기준', '회사가 재패니즈 위스키로 꼽은 술'),
      src=['https://www.hombo.co.jp/en/product/mars-singlemalt-komagatake/', 'https://www.hombo.co.jp/en/2024/topics/20240321-export/']),
    w('이와이 45 · 이와이 트래디션', 'Iwai', '혼보 주조 · 블렌디드', ('이야기', '일본 위스키를 이끈 이와이 기이치로의 이름. 이와이 45는 옥수수가 70%쯤인 버번 꼴, 트래디션은 영국과 일본 원액을 섞은 술'), ('도수', '45%, 40%'), ('맛', '초콜릿 과자, 흑설탕, 배(이와이 45)'), ('기준', '재패니즈 위스키 기준에 맞지 않음'),
      src=['https://www.skurnik.com/sku/whisky-iwai-45-mars-shinshu/', 'https://www.hombo.co.jp/en/product/iwai-tradition/']),
    w(f'{pn("gotemba", "후지")} 싱글 그레인 · 싱글 블렌디드', 'Fuji', '기린 · 그레인과 블렌디드', ('이야기', '무거운 것, 중간, 가벼운 것. 세 가지 그레인을 한 증류소에서 만들어 섞으니 그레인만으로도 맛이 겹겹. 여기에 제 몰트까지 섞은 것이 「싱글 블렌디드」'), ('도수', '싱글 그레인 46%, 싱글 블렌디드 43%'), ('맛', '산딸기, 오렌지 마멀레이드, 파운드케이크'),
      src=['https://onlineshop.kirin.co.jp/whisky/fj/sgrn', 'https://onlineshop.kirin.co.jp/whisky/fj/sbrn/', 'https://www.kirinholdings.com/jp/newsroom/release/2022/0317_04.pdf', 'https://www.bevnet.com/pr/2026/12/02/fuji-whisky-unveils-its-first-12yearold-single-grain-japanese-whiskey']),
]
NEWW = [
    w('앗케시', 'Akkeshi', '홋카이도 앗케시 · 싱글 몰트', ('이야기', '피트 땅을 지나온 물로 2016년부터 빚는 싱글 몰트. 스물네 절기의 이름을 하나씩 붙여 내는 <b>이십사절기 시리즈</b>로 이름남. 셰리, 미즈나라, 벚나무 통을 섞은 한 병이 2026년 도쿄 대회에서 일본 최고상'),
      src=['https://www.hokkaido-np.co.jp/article/1235153/', 'https://prtimes.jp/main/html/rd/p/000000018.000144662.html']),
    w('가노스케', 'Kanosuke', '가고시마 히오키 · 싱글 몰트', ('이야기', '1883년부터 소주를 빚은 집안. 소주로는 나라 밖의 문을 열기 어려워 2017년 위스키를 시작. 집안의 <b>쌀 소주를 담았던 통</b>을 다시 태워 쓴 것이 개성'), ('도수', '연수 없음, 48%'), ('맛', '꿀, 캐러멜, 바나나, 레몬차'),
      src=[f'https://www.masterofmalt.com/whiskies/kanosuke/kanosuke-single-malt-whisky/', 'https://whiskymag.com/articles/kanosuke-distillery-from-shochu-to-single-malt/']),
    w('시즈오카 프롤로그 K · W', 'Shizuoka Prologue', '시즈오카 · 싱글 몰트', ('이야기', '증류기가 다른 한 쌍. K는 문 닫은 이름난 증류소 <b>가루이자와</b>에서 옮겨 온 증류기, W는 <b>장작불</b>로 데우는 증류기'), ('통', 'W는 버번 통'), ('도수', '55.5%'), ('맛', 'W는 꿀, 사과, 살구, 레몬 케이크'),
      src=['https://whiskyadvocate.com/Shizuoka-Distillery-Japanese-Single-Malt', 'https://www.thewhiskyexchange.com/p/86817/shizuoka-single-malt-prologue-w']),
    w('사쿠라오 · 나가하마', 'Sakurao · Nagahama', '히로시마 · 시가', ('사쿠라오', '같은 술을 바닷가 저장고(사쿠라오 54%)와 산속 폐터널(도고우치 52%)에 나누어 익혀, 자리에 따라 달라지는 맛을 두 병으로 보임'), ('나가하마', '맥주집에서 시작해 한 번에 맥아 400 kg만 쓰는 아주 작은 증류소'),
      src=['https://88bamboo.co/blogs/whiskydex/a-new-dawn-for-sakurao-distillery', 'https://nomunication.jp/2021/08/24/premium-nagahama-distillery-chasing-casks-uniqueness-one-cask-at-a-time']),
]


def build():
    from lib import timeline
    o = [sec('01', 'map', '백 년의 증류소들', '1923년 <b>도리이 신지로</b>가 교토 가까운 야마자키에 일본 첫 몰트 증류소를 짓기 시작. 그 일을 맡은 사람이 스코틀랜드에서 배워 온 <b>다케츠루 마사타카</b>. 날마다 보리는 들어가는데 나오는 것은 연기뿐이라, 마을에는 저 건물에 보리 먹는 괴물 「우스케」가 산다는 소문이 돌았다고 전함. 첫 병은 1929년. 10년 계약이 끝난 1934년, 스코틀랜드를 닮은 홋카이도 요이치에 제 증류소를 엶. 앞이 오늘의 산토리, 뒤가 닛카.')]
    side = numlist([(n, C, pn(pid), wm.JP_SUB[pid]) for n, pid, lon, lat in wm.JP_DIST] + [(8, NW, '앗케시', '2016 · 홋카이도'), (9, NW, '가노스케', '2017 · 가고시마'), (10, NW, '시즈오카', '2016 · 시즈오카')])
    o.append(chart('이 페이지에 나오는 증류소', mapbox(wm.jp_map([(8, 144.846, 43.044, 0, 0), (9, 130.33, 31.63, 0, 0), (10, 138.38, 35.05, -20, 10)], NW), side), '시작한 해, 회사, 지역',
                   '해와 회사는 각 회사의 발표, 자리는 대략의 위치.'))
    o.append('</section>')
    o.append(sec('02', 'suntory', '산토리', '보리 맥아로 빚는 몰트는 야마자키와 하쿠슈에서, 옥수수로 빚는 순한 그레인은 치타에서. 한 회사가 여러 맛의 원액을 스스로 만들어 두고 섞은 술이 히비키와 가쿠빈, 도키.'))
    o.append(shelf(SUN, SU))
    o.append(box('하이볼이라는 문화', '1955년 무렵 토리스 바와 산토리 바가 위스키를 퇴근길의 술로 만듦. 뒤에 약 25년을 내리막이던 위스키를 되살린 것이 2009년의 <b>가쿠 하이볼</b>. 소다수를 탄 가벼운 한 잔이 20~30대를 불러옴.') + '</section>')
    o.append(sec('03', 'nikka', '닛카', '북쪽 요이치는 석탄불로 힘차게, 센다이의 미야기쿄는 증기로 은근하게. 성격이 <b>대비되는 두 몰트</b>를 섞어 더 깊고 세련된 위스키를 빚는 것이 창업자의 꿈. 다만 1934년에 세운 회사의 이름은 대일본과즙. 위스키가 익는 동안 사과 주스를 팔아 버틴 까닭이고, 일본과즙(닛폰 가주)을 줄인 말이 <b>닛카</b>.'))
    o.append(shelf(NIK, NI) + '</section>')
    o.append(sec('04', 'small', '지치부, 마르스, 후지', '두 큰 회사 바깥의 세 이름. 문 닫은 집안 증류소의 통을 구해 새로 시작한 지치부, 19년을 쉬었다 다시 끓인 마르스, 몰트와 그레인을 한곳에서 만드는 기린의 후지.'))
    o.append(shelf(SMALL, VE) + '</section>')
    o.append(sec('05', 'newwave', '새 증류소들', '2008년 무렵부터 세계의 상을 받자 찾는 사람이 몰려, 2015년쯤에는 오래 익은 원액이 바닥남. 그 빈자리에 새 증류소가 잇따라 2023년에는 100곳을 넘김. 10년 전의 두 배. 저마다의 땅과 통, 불로 개성을 냄.'))
    o.append(shelf(NEWW, NW, 2) + '</section>')
    o.append(sec('06', 'rule', '「재패니즈 위스키」라는 이름', '일본에서 병에 담았다고 다 일본 위스키는 아님. 일본 주세법은 다른 나라의 원액이나 주정을 섞은 술도 위스키로 보기 때문. 그래서 2021년 업계가 스스로 선을 긋고, 2026년에는 정부가 <b>법으로 지키는 이름</b>으로 만드는 중.'))
    o.append(wm.jp_rule_chart())
    o.append('<div class="g2">' + box('법으로 가는 길, 2026년 12월 현재', '조합이 9월에 신청하고 정부가 10월 30일 안을 공개, 11월 30일 의견 접수를 마침. 뼈대는 2021년 기준과 같고, <b>아직 지정 전</b>.')
             + box('병을 읽는 법', '이름난 병이라고 다 기준에 맞는 것은 아님. 맞는지 여부는 회사가 술마다 밝히고, 위의 병 창 「기준」 칸이 그 말을 옮긴 것.') + '</div>')
    o.append('</section>')
    ex = [('네이션(로이터 전재, 2023.11): 2008년 무렵의 수상, 2015년의 원액 부족, 증류소 100곳', 'https://www.nationthailand.com/lifestyle/40033081'), ('닛카, 창업자: 롱몬에서의 공부, 야마자키 10년 계약, 요이치', 'https://www.nikka.com/en/story/founder/'),
          ('일본 국세청 지정안 정리(라벨뱅크, 2026.12.3)', 'https://www.label-bank.co.jp/blog/foodlabel/202612gi'), ('일본식량신문(2026.12.16): 의견 접수 종료와 조합 회장의 말', 'https://news.nissyoku.co.jp/news/oka20261211122834414'),
          ('요미우리(아시아 뉴스 네트워크 전재, 2026.12.1): 지리적 표시 지정 전망', 'https://asianews.network/japanese-whisky-expected-to-receive-geographical-indication-recognition-with-production-standards-clarified/'),
          ('산토리 위스키 연표: 토리스 바, 가쿠 하이볼, 1984년 야마자키', 'https://www.suntory.co.jp/whisky/history/index.html')]
    old = [s for s in wm.SOURCES if any(k in s[1] for k in ('yoshu', 'suntory', 'nikka', 'gov-online', 'hombo', 'kirin'))]
    import whisky as wk
    old += [s for s in wk.SOURCES if any(k in s[1] for k in ('gourmet.watch', 'e-gov', 'vinetur', 'mizunara', 'naturalearth'))]
    return page('japan', title='재패니즈 위스키', h1='석탄불에서 미즈나라까지<br><em>재패니즈</em>',
                sub='1923년 야마자키에서 시작해 백 년. 산토리와 닛카의 큰 줄기, 지치부와 마르스, 2016년 뒤의 새 증류소까지 <b>스물다섯 가지 술</b>과 "재패니즈 위스키"라는 이름의 조건.',
                facts=[('1923', '년', '첫 몰트 증류소 야마자키'), ('3', '년', '업계 기준의 최소 숙성'), ('700', 'L', '통의 상한'), ('2026', '년', '정부의 지리적 표시 지정안')],
                toc=[('map', '지도', C), ('suntory', '산토리', SU), ('nikka', '닛카', NI), ('small', '지치부 · 마르스 · 후지', VE), ('newwave', '새 증류소', NW), ('rule', '이름의 조건', MA)],
                body=''.join(o), sources=ex + srcs_of(SUN, NIK, SMALL, NEWW) + old,
                search='재패니즈 위스키 나라별 페이지. 일본 증류소 지도, 야마자키, 하쿠슈, 히비키, 치타, 가쿠빈, 도키, 요이치, 미야기쿄, 다케츠루, 닛카 프롬 더 배럴, 코페이 그레인, 이치로즈 몰트, 마르스 고마가타케, 이와이, 후지, 앗케시, 가노스케, 시즈오카, 사쿠라오, 나가하마. 통, 도수, 맛과 재패니즈 위스키 표시 기준 충족 여부, 2026년 지리적 표시 지정안, 하이볼.')
