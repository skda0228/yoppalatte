"""이름난 본격소주 열두 가지. nihonshu.py가 09 구역에서 사용. 지도 번호, 원료별로 접은 목록, 누르면 열리는 창.
값은 일본에서 파는 값(세금 포함). 양조장이 밝힌 값과 판매점 값을 구분. 2026-12-22 확인. 확인하지 못한 항목은 비워 둠."""
from nihonshu_meishu import OWN, SHOP, folds, pop

MAT = {'고구마': '#8A3B78', '보리': '#C9A227', '쌀': '#B8892E', '메밀': '#6B5B3A', '흑당': '#3A2A1E'}
GROUPS = [('고구마', ('고구마',)), ('보리', ('보리',)), ('쌀과 메밀', ('쌀', '메밀')), ('흑당', ('흑당',))]
COUNT = {2: '두 가지', 3: '세 가지', 4: '네 가지', 5: '다섯 가지', 6: '여섯 가지'}
# key, 이름, 원어, 원료, 곳, 경도, 위도, 번호 옮김, 어떤 술, 표의 값, 병, 값 성격, 양조장, 원료와 도수, 이름난 까닭, 맛, 값 자세히, 이름 풀이, 웃돈, 출처
P = [
    ('kirishima', '구로키리시마', '黒霧島', '고구마', '미야자키', 131.06, 31.72, (0, 0), '일본에서 소주를 가장 많이 파는 회사의 얼굴', '1,191엔', '900 mL', OWN,
     '기리시마슈조(霧島酒造), 미야코노조시. 1916년부터 소주 제조', '규슈산 고구마(고가네센간)와 일본산 쌀 코지, 흑국. 25%와 20%', '1998년 미야자키에서 발매, 이듬해 전국으로. 회사는 2025년까지 14년 연속 소주 매출 1위(교도통신).',
     '도톰한 단맛에 깔끔한 끝(양조장 설명).', '25% 900 mL 1,191엔, 1.8 L 2,223엔. 양조장의 세금 별도 값에 10%를 더한 값', '구로(黒)는 검정, 기리시마는 미야자키와 가고시마에 걸친 산줄기 이름.', '', '기리시마슈조, 교도통신, たのしいお酒.jp'),
    ('moriizo', '모리이조', '森伊蔵', '고구마', '가고시마', 130.70, 31.49, (10, 6), '전화 추첨으로만 사는 항아리 소주', '3,630엔', '1.8 L', OWN,
     '모리이조슈조(森伊蔵酒造), 다루미즈시. 1885년 창업', '가고시마에서 계약 재배한 고구마, 가고시마산 쌀 코지. 항아리에서 발효. 25%', '1988년 첫 발매. 1996년 프랑스 시라크 대통령이 좋아한다는 신문 기사 뒤로 구하기 어려워짐.',
     '풍성한 고구마 향, 결이 고운 감칠맛(가고시마현 주조조합).', '1.8 L 3,630엔. 달마다 전화로 신청하는 추첨 판매', '5대째가 아버지인 4대째의 이름을 붙인 것.', '되파는 값은 1만 8천 엔 이상(판매점 안내, 2026년 12월). 양조장은 되팔려는 신청을 거절.', '모리이조슈조, 가고시마현 주조조합, たのしいお酒.jp, 祝い酒.com'),
    ('murao', '무라오', '村尾', '고구마', '가고시마', 130.30, 31.81, (-12, -2), '항아리에서 두 번 담그는 작은 양조장의 술', '3,630엔', '1.8 L', SHOP,
     '무라오슈조(村尾酒造), 사쓰마센다이시. 1902년 창업', '고구마(고가네센간)와 쌀 코지, 흑국. 상압 증류. 25%', 'ANA 국제선 일등석에서 내던 소주(2008년 발표). 모리이조, 마오와 묶어 「3M」이라 불림.',
     '고소한 향, 은은한 단맛, 길고 부드러운 끝(ANA 소개).', '1.8 L 3,630엔. 달마다 엽서로 신청하는 추첨 판매', '', '되파는 값은 1만 엔 안팎(판매점, 2026년 12월).', '가고시마현 주조조합, 전일본공수, 다케오카 사케텐, 마루다이 쇼텐'),
    ('maou', '마오', '魔王', '고구마', '가고시마', 130.80, 31.24, (8, 12), '과일 같은 향의 가벼운 고구마소주', '1,780엔', '720 mL', SHOP,
     '시라타마조조(白玉醸造), 긴코초. 1904년 창업', '고구마(고가네센간)와 쌀 코지, 황국. 감압 증류. 25%', '얼음만 넣어 마시는 방법을 일찍 내세운 소주(가고시마현 주조조합). 「3M」의 하나.',
     '긴조를 떠올리게 하는 사과와 감귤 향, 매끄럽고 가벼운 맛.', '720 mL 1,780엔, 1.8 L 3,630엔. 정가로 파는 가게끼리도 값이 다름', '천사를 꾀어 악마가 가져온 귀한 술이라는 이야기(판매점 설명).', '되파는 값은 720 mL 4,000~6,000엔(2026년 2월 매입점 안내).', '가고시마현 주조조합, 마루다이 쇼텐, JOYLAB'),
    ('mitake', '미타케', '三岳', '고구마', '가고시마', 130.53, 30.35, (0, 0), '야쿠시마의 물로 빚는 섬의 소주', '1,420엔', '900 mL', SHOP,
     '미타케슈조(三岳酒造), 야쿠시마. 1958년 창업', '일본산 고구마와 쌀 코지, 백국. 상압 증류. 25%', '일본 환경성 「명수 백선」에 오른 야쿠시마의 물을 사용.',
     '깔끔하면서 깊은 감칠맛이 퍼지는 맛(양조장 설명).', '900 mL 1,420엔, 1.8 L 2,570엔', '야쿠시마의 세 봉우리에 참배하던 「미타케마이리」에서 온 이름.', '', '미타케슈조, 환경성, 마루고토 가고시마'),
    ('iichiko', '이이치코', 'いいちこ', '보리', '오이타', 131.35, 33.53, (10, -8), '「서민 동네의 나폴레옹」이라 불린 보리소주', '1,077엔', '900 mL', OWN,
     '산와슈루이(三和酒類), 우사시. 1958년 창업', '보리와 보리 코지, 백국. 상압과 감압 증류를 섞음. 25%', '1979년 발매. 별명 「시타마치의 나폴레옹」은 이름 공모에 온 엽서에서 나온 말. 30곳 넘는 나라에서 판매.',
     '부드럽고 질리지 않는 맛(양조장 설명).', '900 mL 1,077엔, 1.8 L 2,028엔', '오이타 북부 사투리로 「좋아요」.', '', '산와슈루이'),
    ('nikaido', '니카이도 · 깃초무', '二階堂 · 吉四六', '보리', '오이타', 131.53, 33.37, (12, 8), '보리 100% 소주의 시작', '1,118엔', '900 mL', SHOP,
     '니카이도슈조(二階堂酒造), 히지마치. 1866년 창업', '보리와 보리 코지만. 감압 증류(니카이도). 25%와 20%', '1973년 일본 첫 보리 100% 소주를 개발, 이듬해 발매. 보리소주 붐의 출발점(양조장 설명).',
     '보리의 단맛을 끌어낸 향긋하고 모나지 않은 맛. 깃초무는 오래 묵힌 니카이도.', '니카이도 25% 900 mL 1,118엔, 깃초무 항아리 720 mL 2,559엔. 오이타의 백화점 값', '깃초무는 오이타 옛이야기의 주인공.', '', '니카이도슈조, JETRO, 도키하 백화점'),
    ('hyakunen', '햐쿠넨노코도쿠', '百年の孤独', '보리', '미야자키', 131.50, 32.13, (0, 0), '참나무통에서 익힌 40% 보리소주', '3,850엔', '720 mL', SHOP,
     '구로키혼텐(黒木本店), 다카나베초. 1885년 창업', '보리와 보리 코지. 흰참나무통에서 3년에서 5년 익힌 술을 섞음. 40%', '창업 100년을 맞은 1985년 발매. 나무통에서 익힌 소주가 드물던 때.',
     '참나무와 코코넛, 구운 보리 향. 진하면서 매끄러운 맛(양조장 설명).', '720 mL 3,850엔', '마르케스의 소설 『백 년의 고독』에서 온 이름.', '인터넷 값은 6천 엔 안팎(2026년 12월).', '구로키혼텐, たのしいお酒.jp, 新潮QUE, 사케노야마모토'),
    ('hakutake', '하쿠타케', '白岳', '쌀', '구마모토', 130.76, 32.21, (0, 0), '구마 지방을 대표하는 쌀소주', '1,174엔', '900 mL', OWN,
     '다카하시슈조(高橋酒造), 히토요시시. 1900년 창업', '일본산 쌀과 쌀 코지만. 감압 증류. 20%, 25%, 35%', '1960년 발매. 1985년에 나온 「시로」는 쌀을 더 깎아 더 가볍게 만든 술.',
     '고운 쌀 향과 부드러운 맛(양조장 설명).', '25% 900 mL 1,174엔, 시로 720 mL 1,405엔', '근처의 산 시라가다케(白髪岳)에서 가져온 이름.', '', '다카하시슈조'),
    ('unkai', '운카이', '雲海', '메밀', '미야자키', 131.19, 32.68, (0, 0), '일본 첫 메밀소주', '1,229엔', '900 mL', OWN,
     '운카이슈조(雲海酒造). 1967년 미야자키 고카세에서 시작', '메밀에 보리와 쌀, 보리 코지, 쌀 코지, 메밀 코지. 25%, 20%, 12%', '1973년 10월 일본 첫 메밀소주로 발매.',
     '메밀꽃에서 얻은 효모의 과일 같은 달콤한 향, 산뜻한 끝(양조장 설명).', '25% 900 mL 1,229엔, 1.8 L 2,368엔', '다카치호의 언덕에서 내려다보는 구름바다.', '', '운카이슈조'),
    ('satoake', '사토노아케보노', '里の曙', '흑당', '아마미오시마', 129.58, 28.41, (0, 0), '가벼운 흑당소주의 길을 연 술', '1,430엔', '900 mL', OWN,
     '마치다슈조(町田酒造), 다쓰고초. 1991년 창업', '흑당과 쌀 코지, 백국. 감압 증류. 25%', '흑당소주에 감압 증류를 처음 들인 곳(가고시마현 주조조합). 3년 넘게 저장한 술.',
     '과일 같은 향, 흑당의 은은한 단맛, 산뜻한 끝(양조장 설명).', '900 mL 1,430엔', '', '', '마치다슈조, 가고시마현 주조조합'),
    ('asahi', '아사히', '朝日', '흑당', '기카이지마', 129.95, 28.32, (0, 0), '아마미 군도의 오래된 양조장', '1,727엔', '720 mL', OWN,
     '아사히슈조(朝日酒造), 기카이지마. 1916년 창업', '오키나와와 아마미의 흑당, 타이 쌀 코지, 백국. 상압 증류. 30%', '사탕수수를 직접 유기 재배하는 양조장(가고시마현 주조조합).',
     '넉넉한 감칠맛에 날렵하고 깔끔한 끝(양조장 설명).', '30% 720 mL 1,727엔. 세금을 포함했는지는 적혀 있지 않음', '아마미 군도의 가장 동쪽, 아침 해를 먼저 보는 섬이라는 뜻.', '', '아사히슈조, 가고시마현 주조조합'),
]
NO = {p[0]: i + 1 for i, p in enumerate(P)}


def btn(k, name):
    return f'<button type="button" class="pn" data-pop="sc-{k}" data-g="sc">{name}</button>'


def side():
    """지도 옆: 원료마다 번호와 이름."""
    return '<ul class="lk" style="grid-template-columns:1fr">' + ''.join(
        f'<li><i class="sw" style="background:{c}"></i><span><b>{m}</b><br>' + ', '.join(f'<span style="white-space:nowrap">{NO[p[0]]} {btn(p[0], p[1])}</span>' for p in P if p[3] == m) + '</span></li>'
        for m, c in MAT.items()) + '</ul>'


def table():
    g = []
    for t, ms in GROUPS:
        ps = [p for p in P if p[3] in ms]
        g.append((t, COUNT[len(ps)], [(btn(p[0], p[1]), p[2], f'{NO[p[0]]} · {p[4]}', p[8], p[9], p[10] + ('' if p[11] == OWN else ' · 판매점')) for p in ps]))
    return folds(g)


def pops():
    import art
    o = ''
    for i, (k, nm, ja, mat, pl, _x, _y, _o, _l, _v, _s, own, co, spec, why, taste, price, name, extra, src) in enumerate(P):
        pic = art.bottle_svg(shape=['bordeaux', 'burgundy'][i % 2], liquid='#DDA95A' if k == 'hyakunen' else '#EEF3F4', cap=MAT[mat], glass='#E4ECE6')
        o += pop('sc-' + k, f'{mat}소주 · {pl}', nm, ja, pic, [('양조장', co), ('원료', spec), ('이름난 점', why), ('맛', taste),
                 ('값', f'{price}.<br><small>{"양조장이 밝힌 값" if own == OWN else "양조장 값을 찾지 못해 판매점 값"}</small>'), ('이름 풀이', name), ('웃돈', extra)], src)
    return o


SOURCES = [
    ('黒霧島｜霧島酒造', 'https://www.kirishima.co.jp/products/imo/kuro-kirishima/'), ('黒霧島 ブランドサイト｜霧島酒造', 'https://www.kirishima.co.jp/brand/kuro-kirishima/'), ('会社の歴史｜霧島酒造', 'https://en.www.kirishima.co.jp/company/history/'),
    ('焼酎売上高（2025年）｜共同通信, OANDA', 'https://www.oanda.jp/lab-education/market_news/kn_2026090301001351/'), ('「霧島」｜たのしいお酒.jp', 'https://tanoshiiosake.jp/3992'),
    ('森伊蔵酒造 公式サイト', 'https://www.moriizo.com/'), ('森伊蔵酒造｜鹿児島県酒造組合', 'https://www.honkakushochu.or.jp/kuramoto/237/'), ('森伊蔵｜鹿児島県酒造組合', 'https://www.honkakushochu.or.jp/product/1625/'), ('森伊蔵｜たのしいお酒.jp', 'https://tanoshiiosake.jp/3858'), ('森伊蔵の定価｜祝い酒.com', 'https://iwaizake.com/guide/moriizo-teika/'),
    ('村尾酒造｜鹿児島県酒造組合', 'https://www.honkakushochu.or.jp/kuramoto/523/'), ('国際線ファーストクラスの焼酎（2008年）｜ANA', 'https://www.ana.co.jp/pr/08-0406/pdf/08-062-1.pdf'), ('「村尾」のご購入について｜武岡酒店', 'https://takeokasaketen.com/murao/'), ('村尾 1800ml｜マルダイ商店', 'https://www.big-circle.com/SHOP/30245.html'), ('3Mの一角・村尾｜nomooo', 'https://www.nomooo.jp/article/2018/05/04/415.html'), ('プレミアム焼酎価格まとめ', 'https://amademeshi.info/price_watch_shochu/'),
    ('白玉醸造｜鹿児島県酒造組合', 'https://www.honkakushochu.or.jp/kuramoto/593/'), ('魔王｜鹿児島県酒造組合', 'https://www.honkakushochu.or.jp/product/1872'), ('魔王 720ml｜マルダイ商店', 'https://www.big-circle.com/SHOP/30151.html'), ('魔王の価格｜JOYLAB', 'https://joylab.jp/cat-blog/maou-shochu-price/'),
    ('三岳酒造とは｜三岳酒造', 'https://mitake-shochu.com/about/'), ('商品紹介｜三岳酒造', 'https://mitake-shochu.com/products/'), ('名水百選 屋久島宮之浦岳流水｜環境省', 'https://water-pub.env.go.jp/water-pub/mizu-site/meisui/data/index.asp?info=97'), ('三岳の価格｜まるごと鹿児島', 'https://www.kagoshima-shochu.com/c/sake/kuramoto/m-line/mitake-shuzo'),
    ('いいちこ25度｜三和酒類', 'https://www.iichiko.co.jp/products/1-2.html'), ('「下町のナポレオン」の由来｜三和酒類', 'https://style.iichiko.co.jp/attraction/20210726/0056/'), ('「いいちこ」の意味｜三和酒類', 'https://style.iichiko.co.jp/attraction/20220107/0100/'), ('いいちこ25度の味わい｜三和酒類', 'https://style.iichiko.co.jp/attraction/20210430/0032/'),
    ('会社案内｜二階堂酒造', 'https://nikaido-shuzo.co.jp/company.html'), ('大分むぎ焼酎 二階堂｜二階堂酒造', 'https://nikaido-shuzo.co.jp/product/nikaido.html'), ('吉四六｜二階堂酒造', 'https://nikaido-shuzo.co.jp/product/kitchomu.html'), ('二階堂の価格｜トキハオンライン', 'https://www.tokiwa-portal.com/shop/g/g4955250009500/'), ('吉四六 壺の価格｜トキハオンライン', 'https://www.tokiwa-portal.com/shop/g/g925969/'),
    ('会社案内｜黒木本店', 'https://www.kurokihonten.co.jp/company/'), ('百年の孤独｜たのしいお酒.jp', 'https://tanoshiiosake.jp/10372'), ('「百年の孤独」命名秘話｜新潮QUE', 'https://que.dailyshincho.jp/node/1444/'), ('百年の孤独の価格｜酒のやまもと', 'https://www.sakenoyamamoto.jp/view/category/cat_sho04084'),
    ('会社案内｜高橋酒造', 'https://www.hakutake.co.jp/about/'), ('白岳｜高橋酒造', 'https://www.hakutake.co.jp/lineup/detail/hakutake.php'), ('白岳の価格｜HAKUTAKE ONLINE SHOP', 'https://hakutake-shop.jp/view/category/hakutake'), ('お酒の名前｜白岳しろ公式', 'https://note.com/hakutakeshiro/n/nab60629cadc7'),
    ('そば雲海｜雲海酒造', 'https://www.unkai.co.jp/product/items/archives/1'), ('沿革｜雲海酒造', 'https://www.unkai.co.jp/company/history'), ('そば雲海 ブランドサイト｜雲海酒造', 'https://unkai.jp/brand/soba/'),
    ('長期貯蔵 里の曙｜町田酒造', 'https://satoake.jp/lineup/satoake/'), ('長期貯蔵 里の曙｜鹿児島県酒造組合', 'https://www.honkakushochu.or.jp/product/1550'), ('里の曙の価格｜さとあけショップ', 'https://www.satoake.shop/view/item/000000000021'),
    ('会社概要｜朝日酒造（喜界島）', 'https://www.kokuto-asahi.co.jp/pages/company'), ('朝日30度 720ml｜朝日酒造', 'https://www.kokuto-asahi.co.jp/products/%E6%9C%9D%E6%97%A530%E5%BA%A6-720ml'), ('朝日酒造｜鹿児島県酒造組合', 'https://www.honkakushochu.or.jp/kuramoto/720/'),
]
