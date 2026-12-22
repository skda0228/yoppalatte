"""위스키 나라별: 일본. 옛 특집(whisky_more.py의 지도, 표시 기준 표)을 옮겨 오고 상품 카드를 더함."""
from whisky_lands import *

C = INFO['japan']['c']
SU, NI, VE, MA, KI, NW = '#35679A', '#8A3B2E', '#5B6B3A', '#7A5A2E', '#2E6E7E', '#6B5B8A'
HS = 'https://house.suntory.com/'
OK_, NO_ = '재패니즈 위스키 표시 기준에 <b>맞음</b>', '재패니즈 위스키 표시 기준에 <b>맞지 않음</b>'

SUN = [
    w(f'{pn("yamazaki", "야마자키")}', 'The Yamazaki', '산토리 · 싱글 몰트', ('통', '와인 통 원액 + 미즈나라 통 원액 + 그 밖의 통'), ('도수', '연수 없음, 43%'), ('맛', '딸기, 체리, 복숭아, 코코넛, 단 바닐라(산토리)'), ('기준', OK_ + '(산토리)'),
      src=['https://products.suntory.co.jp/d/4901777233812/', HS + 'yamazaki-whisky/yamazaki-distillers-reserve']),
    w('야마자키 12년', 'Yamazaki 12', '산토리 · 싱글 몰트', ('통', '미국 오크, 스페인 오크, 일본 미즈나라'), ('도수', '12년, 43%'), ('맛', '복숭아, 파인애플, 자몽, 정향, 미즈나라(산토리)'), ('이야기', '2024년 국제주류품평회(ISC) 최고 증류주상'),
      src=[HS + 'yamazaki-whisky/yamazaki-12-years-old', 'https://www.suntory.com/news/article/mt_items/14674E.pdf']),
    w('야마자키 18년', 'Yamazaki 18', '산토리 · 싱글 몰트', ('통', '18년 넘은 <b>스페인 오크</b> 원액이 한가운데'), ('도수', '18년, 43%'), ('맛', '건포도, 살구, 다크 초콜릿, 길고 매운 끝맛(산토리)'), ('기준', OK_ + '(산토리)'),
      src=['https://products.suntory.co.jp/d/4901777188907/', HS + 'yamazaki-whisky/yamazaki-18-years-old']),
    w(f'{pn("hakushu", "하쿠슈")} 12년', 'Hakushu 12', '산토리 · 싱글 몰트', ('도수', '12년, 43%'), ('맛', '바질, 솔잎, 풋사과, 박하, 옅은 연기(산토리)'), ('이야기', '1994년부터. 숲의 증류소다운 풀빛 향'), ('기준', OK_ + '(산토리)'),
      src=['https://products.suntory.co.jp/d/4901777360440/', HS + 'hakushu-whisky/hakushu-12-years-old']),
    w(f'{pn("hibiki", "히비키")} 재패니즈 하모니', 'Hibiki Japanese Harmony', '산토리 · 블렌디드', ('곡물', '몰트와 그레인의 블렌드'), ('도수', '연수 없음, 43%'), ('맛', '장미, 리치, 꿀, 오렌지 껍질, 화이트 초콜릿(산토리)'), ('기준', OK_ + '(산토리)'),
      src=[HS + 'hibiki-whisky/hibiki-japanese-harmony', 'https://products.suntory.co.jp/ingredient/ingredient01.html']),
    w('히비키 21년', 'Hibiki 21', '산토리 · 블렌디드', ('곡물', '야마자키와 하쿠슈의 몰트, 치타의 그레인'), ('통', '버번 통과 셰리 통에서 21년 넘게, 미즈나라로 마무리'), ('도수', '21년, 43%'), ('맛', '검은 산딸기, 바나나, 캐러멜, 백단향(산토리)'),
      ('이야기', '월드 위스키 어워드 블렌디드 최고상 <b>4회</b>(2010, 2011, 2013, 2016). 면이 24개인 병'), src=[HS + 'hibiki-whisky/hibiki-21-years-old', 'https://suntory.com/news/article/12608E.html']),
    w('치타', 'The Chita', '산토리 · 싱글 그레인', ('곡물', '주로 옥수수, 여러 탑의 연속식 증류'), ('통', '와인, 스페인 오크, 미국 화이트 오크'), ('도수', '연수 없음, 43%'), ('맛', '순하고 맑은 끝맛(산토리)'), ('이야기', '2015년 9월'),
      src=[HS + 'chita-whisky']),
    w('가쿠빈', 'Kakubin', '산토리 · 블렌디드', ('곡물', '야마자키와 하쿠슈의 버번 통 몰트가 중심, 치타 그레인'), ('도수', '연수 없음, 40%'), ('맛', '단 향, 두툼한 몸, 쌉쌀한 끝(산토리)'),
      ('이야기', '1937년 10월 8일 태어난 일본의 국민 위스키. <b>가쿠 하이볼</b>의 술'), src=['https://www.suntory.co.jp/whisky/kakubin/product/kaku.html', HS + 'kakubin-whisky', 'https://mobile.suntory.co.jp/whisky/kakubin/special/index.html']),
    w('도키', 'Toki', '산토리 · 블렌디드', ('곡물', '하쿠슈, 야마자키, 치타'), ('도수', '연수 없음, 43%'), ('맛', '바질, 풋사과, 꿀, 자몽, 백후추(산토리)'), ('이야기', '2016년 6월 미국에서 먼저 나온 수출용'),
      src=[HS + 'toki-whisky', 'https://suntoryglobalspirits.com/news/house-suntory-whisky-announces-introduction-suntory-whisky-toki']),
]
NIK = [
    w(f'{pn("yoichi", "요이치")}', 'Yoichi', '닛카 · 싱글 몰트', ('만듦', '<b>석탄 직화</b>, 1,000℃가 넘는 불'), ('도수', '연수 없음, 45%'), ('맛', '또렷한 피트, 오크의 단맛, 긴 연기(닛카)'), ('기준', OK_ + '(닛카)'),
      src=['https://www.asahibeer.co.jp/products/whisky_brandy/nikkamaltwhisky/yoichi/4B883.html', 'https://www.nikka.com/en/brands/yoichi_miyagikyo/']),
    w(f'{pn("miyagikyo", "미야기쿄")}', 'Miyagikyo', '닛카 · 싱글 몰트', ('만듦', '약 130℃ 증기로 은근히 데움. 요이치의 반대편'), ('도수', '연수 없음, 45%'), ('맛', '사과와 배, 바닐라, 말린 과일의 단맛(닛카)'), ('기준', OK_ + '(닛카)'),
      src=['https://www.asahibeer.co.jp/products/whisky_brandy/nikkamaltwhisky/miyagikyo/4B884.html']),
    w(f'{pn("taketsuru", "다케츠루")} 퓨어 몰트', 'Taketsuru Pure Malt', '닛카 · 블렌디드 몰트', ('곡물', '요이치와 미야기쿄의 몰트만'), ('통', '셰리 통의 두 곳 몰트와 다시 손본 통의 미야기쿄'), ('도수', '연수 없음, 43%'), ('맛', '사과, 살구, 바닐라, 짙은 피트, 다크 초콜릿(닛카)'),
      ('이야기', '월드 위스키 어워드 블렌디드 몰트 최고상 10회'), ('기준', OK_ + '(닛카)'), src=['https://www.nikka.com/en/brands/taketsuru/', 'https://www.asahibeer.co.jp/products/whisky_brandy/nikkamaltwhisky/taketsuru/', 'https://nikka.com/en/story/awards/']),
    w('닛카 프롬 더 배럴', 'Nikka From the Barrel', '닛카 · 블렌디드', ('곡물', '백 가지가 넘는 몰트와 그레인. 요이치, 미야기쿄, 코페이 그레인에 <b>수입 원액 일부</b>(스코틀랜드 벤 네비스)'), ('통', '섞은 뒤 다시 통에서 몇 달'), ('도수', '연수 없음, 51.4%'),
      ('맛', '오크, 바닐라, 초콜릿, 오렌지 껍질(닛카)'), ('기준', '수입 원액이 들어가 재패니즈 위스키 기준의 조건과는 어긋남'),
      src=['https://www.nikka.com/eng/brands/fromthebarrel/', 'https://www.asahibeer.co.jp/products/whisky_brandy/nikkablended/barrel/barrel.html', 'https://www.nikka.com/brands/fromthebarrel/articles_2/']),
    w('닛카 코페이 그레인', 'Nikka Coffey Grain', '닛카 · 그레인', ('곡물', '거의 옥수수'), ('만듦', '1963년에 들여온 코페이 연속식 증류기'), ('통', '되쓴 미국 오크'), ('도수', '연수 없음, 45%'), ('맛', '꿀처럼 달고 부드러움(닛카)'),
      ('기준', OK_ + '. 짝인 코페이 몰트는 맞지 않음(닛카)'), src=['https://www.nikka.com/en/brands/coffey-grain-malt/']),
    w('슈퍼 닛카 · 블랙 닛카', 'Super Nikka · Black Nikka', '닛카 · 블렌디드', ('도수', '슈퍼 43%, 블랙 닛카 클리어 37%'), ('이야기', '슈퍼 닛카는 1962년부터. 블랙 닛카 클리어에는 그레인 스피릿도 들어감'), ('기준', '슈퍼 닛카는 ' + NO_ + '(닛카)'),
      src=['https://www.nikka.com/en/brands/supernikka/', 'https://www.asahibeer.co.jp/products/whisky_brandy/nikkablended/blacknikka/blacknikka.html']),
]
SMALL = [
    w(f'{pn("chichibu", "이치로즈 몰트")} 더블 디스틸러리즈', "Ichiro's Malt Double Distilleries", '벤처 위스키 · 블렌디드 몰트', ('곡물', '문 닫은 하뉴와 지치부의 몰트라는 설명과, 지치부 두 증류소의 몰트라는 설명이 갈림'), ('도수', '연수 없음, 46.5%'), ('맛', '재스민, 복숭아, 꿀, 바닐라(위스키 익스체인지)'),
      ('이야기', '하뉴는 아쿠토 이치로의 할아버지 증류소. 마지막 통들을 손자가 구해 냄'), src=['https://www.whiskyshop.com/ichiros-malt-double-distilleries', 'https://www.thewhiskyexchange.com/p/50478/ichiros-malt-chichibu-double-distilleries']),
    w('이치로즈 몰트 미즈나라 우드 리저브', "Ichiro's Malt MWR", '벤처 위스키 · 블렌디드 몰트', ('통', '일본 참나무 <b>미즈나라</b>'), ('도수', '연수 없음, 46.5%'), ('맛', '꿀, 백후추, 자몽, 향 피운 듯한 내음(위스키 익스체인지)'),
      src=['https://www.thewhiskyexchange.com/p/46186/ichiros-malt-mwr-mizunara-wood-reserve', 'https://pro.whisky.fr/en/p/ichiro-s-malt-mizunara-wood-reserve-16306b']),
    w('이치로즈 몰트 앤드 그레인 화이트 라벨', "Ichiro's Malt & Grain", '벤처 위스키 · 월드 블렌디드', ('곡물', '스코틀랜드, 캐나다, 미국, 아일랜드의 원액에 제 몰트를 섞음'), ('도수', '46% 또는 46.5%'), ('맛', '살구, 토피, 레몬 껍질, 생강빵(미국 수입사)'),
      ('이야기', '"올 월드 위스키"라고 밝히고 파는 술. 재패니즈 위스키라 하지 않음'), src=['https://skurnik.com/sku/whisky-ichiros-malt-grain-chichibu-distillery', 'https://bibendum.com.au/pages/chichibu']),
    w(f'{pn("mars", "마르스")} 고마가타케', 'Mars Komagatake', '혼보 주조 · 싱글 몰트', ('통', '버번, 셰리, 포트, 와인 등'), ('도수', '연수 없음, 45%'), ('맛', '사과차, 살구, 익은 감(혼보 주조)'), ('기준', '혼보 주조가 재패니즈 위스키로 올린 술'),
      src=['https://www.hombo.co.jp/en/product/mars-singlemalt-komagatake/', 'https://www.hombo.co.jp/en/2024/topics/20240321-export/']),
    w('이와이 45 · 이와이 트래디션', 'Iwai', '혼보 주조 · 블렌디드', ('곡물', '이와이 45는 옥수수 70%쯤의 버번 꼴. 트래디션은 영국과 일본 원액'), ('도수', '45%, 40%'), ('맛', '이와이 45는 초콜릿 과자, 흑설탕, 배(미국 수입사)'), ('기준', NO_ + '(혼보 주조)'),
      src=['https://www.skurnik.com/sku/whisky-iwai-45-mars-shinshu/', 'https://www.hombo.co.jp/en/product/iwai-tradition/']),
    w(f'{pn("gotemba", "후지")} 싱글 그레인 · 싱글 블렌디드', 'Fuji', '기린 · 그레인과 블렌디드', ('곡물', '한 증류소의 무거운·중간·가벼운 그레인 셋. 싱글 블렌디드는 여기에 제 몰트까지'), ('도수', '46%, 43%. 2026년 12월에 12년 48%가 나옴'), ('맛', '산딸기, 오렌지 마멀레이드, 파운드케이크(기린)'),
      ('이야기', '한 증류소가 몰트와 그레인을 다 만드는 드문 곳이라 "싱글 블렌디드"가 됨'), src=['https://onlineshop.kirin.co.jp/whisky/fj/sgrn', 'https://onlineshop.kirin.co.jp/whisky/fj/sbrn/', 'https://www.kirinholdings.com/jp/newsroom/release/2022/0317_04.pdf', 'https://www.bevnet.com/pr/2026/12/02/fuji-whisky-unveils-its-first-12yearold-single-grain-japanese-whiskey']),
]
NEWW = [
    w('앗케시', 'Akkeshi', '홋카이도 앗케시 · 싱글 몰트', ('만듦', '2016년 10월부터. 피트 땅을 지나온 물로 빚음'), ('이야기', '스물네 절기 이름을 하나씩 붙이는 <b>이십사절기 시리즈</b>. 스물한 번째가 2025년 11월의 소한. 셰리, 미즈나라, 벚나무 통을 섞은 55%의 한 병이 2026년 도쿄 위스키 앤드 스피리츠 컴피티션 일본 최고상(앗케시 발표)'),
      src=['https://www.hokkaido-np.co.jp/article/1235153/', 'https://prtimes.jp/main/html/rd/p/000000018.000144662.html']),
    w('가노스케', 'Kanosuke', '가고시마 히오키 · 싱글 몰트', ('통', '집안의 쌀 소주를 담았던 통을 다시 태운 것이 바탕'), ('도수', '연수 없음, 48%'), ('맛', '꿀, 캐러멜, 바나나, 레몬차(마스터 오브 몰트)'), ('이야기', '1883년부터 소주를 빚은 고마사 양조. 증류 2017년 11월, 싱글 몰트 2023년 1월'),
      src=[f'https://www.masterofmalt.com/whiskies/kanosuke/kanosuke-single-malt-whisky/', 'https://whiskymag.com/articles/kanosuke-distillery-from-shochu-to-single-malt/']),
    w('시즈오카 프롤로그 K · W', 'Shizuoka Prologue', '시즈오카 · 싱글 몰트', ('만듦', 'K는 문 닫은 <b>가루이자와</b>에서 옮겨 온 증류기, W는 <b>장작불</b>로 데우는 증류기'), ('통', 'W는 버번 통'), ('도수', '55.5%'), ('맛', 'W는 꿀, 사과, 살구, 레몬 케이크(위스키 익스체인지)'),
      src=['https://whiskyadvocate.com/Shizuoka-Distillery-Japanese-Single-Malt', 'https://www.thewhiskyexchange.com/p/86817/shizuoka-single-malt-prologue-w']),
    w('사쿠라오 · 나가하마', 'Sakurao · Nagahama', '히로시마 · 시가', ('이야기', '사쿠라오는 한 증류소의 술을 바닷가 저장고(사쿠라오 54%)와 산속 폐터널(도고우치 52%)에 나누어 익힘. 나가하마는 맥주집에서 시작해 한 번에 맥아 400 kg을 쓰는 아주 작은 증류소(전문 블로그)'),
      src=['https://88bamboo.co/blogs/whiskydex/a-new-dawn-for-sakurao-distillery', 'https://nomunication.jp/2021/08/24/premium-nagahama-distillery-chasing-casks-uniqueness-one-cask-at-a-time']),
]


def build():
    from lib import timeline
    o = [sec('01', 'map', '백 년의 증류소들', '1923년 야마자키에서 시작. <b>도리이 신지로</b>의 산토리와 스코틀랜드에서 배워 온 <b>다케츠루 마사타카</b>의 닛카가 큰 줄기. 증류소와 술 이름을 누르면 조금 더 자세한 설명과 그림.')]
    side = numlist([(n, C, pn(pid), wm.JP_SUB[pid]) for n, pid, lon, lat in wm.JP_DIST] + [(8, NW, '앗케시', '2016 · 홋카이도'), (9, NW, '가노스케', '2017 · 가고시마'), (10, NW, '시즈오카', '2016 · 시즈오카')])
    o.append(chart('이 페이지에 나오는 증류소', mapbox(wm.jp_map([(8, 144.846, 43.044, 0, 0), (9, 130.33, 31.63, 0, 0), (10, 138.38, 35.05, -20, 10)], NW), side), '직접 그린 지도. 오키나와는 뺌',
                   '1~7의 좌표는 위키백과, 세운 해와 주인은 각 회사 공식 사이트. 후지 고텐바는 기린이 밝힌 1973년(위키백과는 1972년). 8~10은 읍내의 대략 위치.'))
    o.append('</section>')
    o.append(sec('02', 'suntory', '산토리', '야마자키와 하쿠슈의 몰트, 치타의 그레인. 세 곳의 원액이 히비키, 가쿠빈, 도키로 다시 만남.'))
    o.append(shelf(SUN, SU))
    o.append(box('하이볼이라는 문화', '1955년 무렵의 토리스 바와 산토리 바가 위스키를 퇴근길 술로 만들고, 2009년 무렵 <b>가쿠 하이볼</b>이 20~30대를 다시 불러옴(산토리 연표). 가쿠빈이 태어난 10월 8일은 가쿠 하이볼의 날.') + '</section>')
    o.append(sec('03', 'nikka', '닛카', '다케츠루가 세운 요이치의 석탄불과 미야기쿄의 은근한 증기. 같은 회사가 일부러 만든 <b>두 반대편</b>.'))
    o.append(shelf(NIK, NI) + '</section>')
    o.append(sec('04', 'small', '지치부, 마르스, 후지', '작지만 이름난 증류소와, 몰트와 그레인을 한 곳에서 만드는 기린.'))
    o.append(shelf(SMALL, VE) + '</section>')
    o.append(sec('05', 'newwave', '새 증류소들', '2016년 무렵부터 쏟아진 새 얼굴. 피트 땅의 앗케시, 소주 통의 가노스케, 장작불의 시즈오카.'))
    o.append(shelf(NEWW, NW, 2) + '</section>')
    o.append(sec('06', 'rule', '「재패니즈 위스키」라는 이름', '일본에서 병에 담았다고 다 일본 위스키는 아님. 2021년 업계 기준이 선을 긋고, 2026년 정부가 <b>법으로 지키는 이름</b>으로 만드는 중.'))
    o.append(wm.jp_rule_chart())
    o.append('<div class="g2">' + box('법으로 가는 길, 2026년 12월 현재', '일본양주주조조합이 2026년 9월 28일 신청, 국세청이 10월 30일 지정안을 공개, 의견 접수는 11월 30일에 끝남. 12월 10일 조합 회장이 이른 지정을 바란다고 말함. '
                                     '<b>아직 지정 전</b>. 언론은 빠르면 연내라고 보도. 안의 내용은 2021년 기준과 같은 뼈대.')
             + box('병을 읽는 법', '산토리와 닛카, 혼보 주조는 술마다 기준에 맞는지를 스스로 밝힘. 이 페이지는 <b>회사가 밝힌 것만</b> 카드의 「기준」에 적고, 아무 말이 없는 술(야마자키 12년, 치타, 가쿠빈, 도키 등)은 비워 둠.') + '</div>')
    o.append('</section>')
    ex = [('일본 국세청 지정안 정리(라벨뱅크, 2026.12.3)', 'https://www.label-bank.co.jp/blog/foodlabel/202612gi'), ('일본식량신문(2026.12.16): 의견 접수 종료와 조합 회장의 말', 'https://news.nissyoku.co.jp/news/oka20261211122834414'),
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
