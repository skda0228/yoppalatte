"""위스키 나라별: 아일랜드(아이리시). 2026-12-22 스카치와 나란히 따로 읽도록 whisky_others.py에서 분리."""
from whisky_lands import *
from lib import hbar

C = IE = INFO['ireland']['c']
DF, MOM, TWE = 'https://www.diffordsguide.com/beer-wine-spirits/', 'https://www.masterofmalt.com/', 'https://www.thewhiskyexchange.com/'
WA = 'https://whiskyadvocate.com/'
POT = WA + 'irish-single-pot-still-whiskey-comeback-feature'

MIDLETON = [
    w('제임슨', 'Jameson Original', '미들턴 · 블렌디드', ('원액', '팟 스틸 위스키와 그레인 위스키'), ('통', '길들인 오크통에서 최소 4년'), ('만듦', '세 번 증류'), ('맛', '향신료와 구운 나무, 바닐라, 견과, 달콤한 셰리(제임슨)'), ('이야기', '팟 스틸 위스키였다가 1968년 블렌디드로 바뀜(위스키 애드버킷)'),
      src=['https://www.jamesonwhiskey.com/en-us/our-whiskey/jameson-irish-whiskey/', POT]),
    w('레드브레스트 12년', 'Redbreast 12', '미들턴 · 싱글 팟 스틸', ('곡물', '맥아 보리와 <b>생보리</b>'), ('통', '첫 버번 통과 올로로소 셰리 통'), ('도수', '12년, 40%'), ('맛', '말린 과일, 구운 브라질너트, 붉은 사과, 생강빵(디퍼즈)'), ('이야기', '울새의 붉은 가슴에서 온 이름. 새를 좋아한 회장이 붙였다는 이야기. 1985년 끊겼다가 1991년 부활'),
      src=[DF + '400/redbreast-12-year-old', POT]),
    w('그린 스폿', 'Green Spot', '미첼 앤드 선, 미들턴 · 싱글 팟 스틸', ('곡물', '맥아 보리와 생보리'), ('통', '버번 통과 셰리 통, 7~10년(위스키 익스체인지)'), ('도수', '연수 표기 없음, 40%'), ('맛', '정향, 후추, 풋사과, 마른 오크(디퍼즈)'), ('이야기', '더블린 와인 상인이 <b>통에 칠한 초록 점</b>. 1985년 뒤 한동안 홀로 남았던 싱글 팟 스틸'),
      src=[TWE + 'feature/spotwhiskey', DF + '72/green-spot', 'https://pernod-ricard.com/en/brands/green-spot']),
    w('파워스 골드 라벨', 'Powers Gold Label', '미들턴 · 블렌디드', ('원액', '팟 스틸과 그레인 위스키'), ('통', '미국 오크'), ('도수', '연수 표기 없음. 40%와 43.2%가 자료마다 다름'), ('맛', '버터 쇼트브레드, 배, 밀크 초콜릿(마스터 오브 몰트)'), ('이야기', '1791년 더블린 존스 레인에서 시작. 1967년 블렌디드로 바뀜'),
      src=[MOM + 'whiskies/powers/powers-gold-label-whiskey/', TWE + 'p/23067/powers-gold-label-irish-whiskey', 'https://www.diffordsguide.com/en-au/beer-wine-spirits/2922/powers-gold-label-irish-whiskey']),
    w('미들턴 베리 레어', 'Midleton Very Rare', '미들턴 · 블렌디드, 해마다', ('원액', '2026년판은 팟 스틸 세 가지와 그레인 두 가지'), ('통', '버번 통'), ('도수', '40%'), ('맛', '오렌지 껍질, 살구, 바닐라, 버터스카치(메이커)'), ('이야기', '1984년부터 <b>해마다 한 번</b>, 그해 마스터 디스틸러의 솜씨'), src=[MOM + 'blog/post/midleton-very-rare-2026-vintage-arrives/']),
]
BUSH = [
    w('부시밀스 오리지널', 'Bushmills Original', '북아일랜드 · 블렌디드', ('원액', '세 번 증류한 싱글 몰트와 가벼운 그레인'), ('도수', '연수 표기 없음, 40%'), ('맛', '부드럽게 따뜻한 느낌, 꿀(부시밀스)'), src=['https://bushmills.com/products/the-original', 'https://bushmills.com/pages/faq']),
    w('부시밀스 블랙 부시', 'Black Bush', '북아일랜드 · 블렌디드', ('원액', '몰트의 몫이 아주 큰 블렌드(부시밀스). 비율은 밝히지 않음'), ('통', '올로로소 셰리 통과 버번 통'), ('도수', '연수 표기 없음, 40%'), ('맛', '진한 셰리의 단 향, 비단 같은 질감, 견과(부시밀스)'), src=['https://bushmills.com/whiskeys/black-bush/']),
    w('부시밀스 10년', 'Bushmills 10', '북아일랜드 · 싱글 몰트', ('곡물', '맥아 보리 100%, 세 번 증류'), ('통', '셰리 통과 버번 통'), ('도수', '10년, 40%'), ('맛', '바닐라 꼬투리, 모카, 말린 살구(부시밀스)'), src=['https://bushmills.com/products/10-year']),
]
NEW = [
    w('툴라모어 D.E.W.', 'Tullamore D.E.W.', '오펄리주 · 블렌디드', ('원액', '팟 스틸, 몰트, 그레인 <b>세 가지 모두</b>'), ('통', '되쓴 통, 버번 통, 셰리 통'), ('맛', '과일과 향신료의 균형(툴라모어)'), ('이야기', '1954년 멈춘 읍내의 위스키를 윌리엄 그랜트가 2014년 새 증류소로 되살림'),
      src=['https://www.tullamoredew.com/en-us/our-whiskey-range/tullamore-original', 'https://www.irishtimes.com/business/agribusiness-and-food/tullamore-dew-returns-home-after-more-than-60-years-1.1931954']),
    w('틸링 스몰 배치', 'Teeling Small Batch', '더블린 · 블렌디드', ('통', '버번 통 다음에 중앙아메리카 <b>럼 통</b>'), ('도수', '연수 표기 없음, 46%, 냉각 여과 없음'), ('맛', '크림, 말린 과일, 따뜻한 향신료(틸링)'), src=['http://www.teelingwhiskey.com/teeling-whiskeys/small-batch-whiskey/']),
    w('틸링 싱글 팟 스틸', 'Teeling Single Pot Still', '더블린 · 싱글 팟 스틸', ('곡물', '맥아 보리와 생보리 <b>반반</b>'), ('통', '새 미국 오크, 버번 통, 셰리 통'), ('도수', '연수 표기 없음, 46%'), ('맛', '계피, 자몽, 구운 아몬드, 복숭아(틸링)'), ('이야기', '거의 50년 만에 더블린에서 증류한 위스키라는 설명'), src=['https://www.teelingwhiskey.com/teeling-whiskeys/single-pot-still-whiskey/']),
    w('코네마라', 'Connemara Peated', '쿨리, 라우스주 · 피트 싱글 몰트', ('곡물', '<b>피트로 말린</b> 맥아'), ('만듦', '아일랜드에서 드문 두 번 증류'), ('도수', '연수 표기 없음, 40%'), ('맛', '꿀의 단맛, 맑은 연기, 풀(디퍼즈)'), ('이야기', '1996년'), src=[DF + '2933/connemara-single-malt', 'https://www.whiskymag.com/articles/a-rite-of-passage/']),
]
EXTRA = [
    ('위스키 애드버킷, 아이리시 위스키의 역사', WA + 'irish-whiskey-rising/'),
    ('아이리시 타임스(2026.2.6), 흥망과 부활', 'https://www.irishtimes.com/business/economy/2026/02/06/strong-base-from-which-to-grow-the-rise-fall-and-revival-of-irish-whiskey/'),
    ('마스터 오브 몰트, 아이리시 르네상스', MOM + 'blog/post/the-story-of-the-irish-whiskey-renaissance'),
    ('위스키 애드버킷, 싱글 팟 스틸의 귀환과 맥아세', POT),
    ('아일랜드 주류협회(IBEC), 2024년 판매량', 'https://www.ibec.ie/drinksireland/news-insights-and-events/news/2025/12/08/irish-whiskey-global-trade-report'),
    ('애그리랜드, 2025년 수출 9억 3천만 유로', 'https://www.agriland.ie/farming-news/market-challenges-see-irish-whiskey-exports-drop-5-in-2025'),
    ('위스키 애드버킷(2026.11), 그레이트 노던 증류소 휴업', WA + 'whisky-news-roundup-november-23-2026'),
    ('아이리시 타임스(2026.3), 워터퍼드 매각', 'https://www.irishtimes.com/business/2026/03/23/receivers-agree-sale-of-waterford-whisky-to-tennessee-distilling-group-for-6m/'),
    ('Natural Earth: 지도 경계(퍼블릭 도메인)', 'https://www.naturalearthdata.com/'),
]


def build():
    import whisky as wk
    o = []
    o.append(sec('01', 'map', '세 번 증류와 생보리의 섬', '19세기 말 세계 위스키 판매의 60~70%를 차지하던 나라. 증류소 두 곳까지 줄었다가 다시 50곳쯤.'))
    IP = [(1, -8.17, 51.91, 0, 0, pn('midleton'), '코크주 · 제임슨, 레드브레스트, 스폿, 파워스'), (2, -6.52, 55.20, 0, 0, pn('bushmills'), '북아일랜드 앤트림주'), (3, -7.49, 53.27, 0, 0, pn('tullamore'), '오펄리주'),
          (4, -6.28, 53.34, 16, 6, pn('teeling'), '더블린 · 2015'), (5, -6.22, 54.02, 16, -6, '쿨리', '라우스주 · 코네마라')]
    im = pinmap('ireland', [p[:5] for p in IP], IE, '아일랜드 증류소 지도. 1 미들턴, 2 부시밀스, 3 툴라모어, 4 틸링, 5 쿨리.', focus=('IRL',), labels=[(-7.1, 54.75, '북아일랜드', 11, INK3), (-8.6, 53.65, '아일랜드', 13, IE)])
    side = numlist([(p[0], IE, p[5], p[6]) for p in IP]) + '<p class="note">농가마다 보리를 따로 증류하던 워터퍼드는 2024년 11월 문을 닫고 2026년 3월 미국 회사에 팔림. 다시 증류를 시작했는지는 확인하지 못함.</p>'
    side += '<div class="wk-side">' + box('싱글 팟 스틸', '맥아 보리와 <b>싹 틔우지 않은 생보리</b>를 한 솥에 섞어 단식 증류기로 증류하는 아일랜드만의 갈래. 규칙은 각각 30% 이상, 다른 곡물은 5%까지. 1785년 맥아세를 피하려 생보리를 더한 것이 세금이 사라진 뒤에도 남음(위스키 애드버킷). 생보리는 매운 향과 크림 같은 질감을 보탠다는 것이 아일랜드 정부 명세의 설명.') + '</div>'
    o.append(chart('증류소의 자리', mapbox(im, side, cls='mid'), '이름을 누르면 설명 창') + '</section>')

    o.append(sec('02', 'versus', '스카치와 무엇이 다른가', '이웃한 두 나라, 같은 보리. 갈림길은 <b>증류 횟수와 생보리</b>, 그리고 피트.'))
    o.append(chart('나란히 보기', table(['', '아이리시', '스카치'], [
        ['증류 횟수', '세 번이 전통. 더 가볍고 부드러운 술', '몰트는 대개 두 번(워시 스틸, 스피릿 스틸)'],
        ['곡물', '팟 스틸은 맥아 보리와 생보리를 30% 이상씩', '싱글 몰트는 맥아 보리만'],
        ['피트', '대부분 피트를 쓰지 않은 맥아. 코네마라는 예외', '아일라를 중심으로 피트 맥아의 전통'],
        ['통과 숙성', '나무통 700 L 이하, 아일랜드 섬에서 3년 이상', '오크통 700 L 이하, 스코틀랜드에서 3년 이상'],
        ['병입', '40% 이상. 물과 캐러멜만', '40% 이상. 물과 캐러멜(E150a)만'],
    ], minw=440), '아일랜드 정부의 위스키 명세(2014), Scotch Whisky Regulations 2009', '두 나라 모두 증류 도수의 상한은 94.8% 미만. 다른 나라까지의 비교는 <a href="index.html#rules">나라마다 다른 규칙</a>.') + '</section>')

    o.append(sec('03', 'midleton', '미들턴의 병들', '코크주 한 증류소에서 나오는 <b>제임슨, 레드브레스트, 스폿, 파워스</b>. 한때 싱글 팟 스틸을 홀로 이어 온 곳.'))
    o.append(shelf(MIDLETON, IE))
    o.append(chart('스폿 가족', table(['', '숙성', '통', '도수'], [['블루 스폿', '7년', '버번, 셰리, 마데이라', '58.4%(그 배치)'], ['그린 스폿', '7~10년', '버번, 셰리', '40%'], ['옐로 스폿', '12년', '버번, 셰리, 말라가', '46%'], ['레드 스폿', '15년', '버번, 셰리, 마르살라', '46%'], ['골드 스폿', '13년과 16개월', '버번, 셰리, 발폴리첼라 와인 통', '46%, 한정']], minw=460), '통에 칠한 점의 색이 익힐 햇수의 표시. 위스키 익스체인지') + '</section>')

    o.append(sec('04', 'bushmills', '부시밀스', '북아일랜드 앤트림주. 몰트는 <b>세 번 증류</b>, 블렌디드에는 가벼운 그레인을 더함.'))
    o.append(shelf(BUSH, IE) + '</section>')

    o.append(sec('05', 'new', '더블린, 오펄리, 라우스의 병들', '럼 통과 반반 섞은 생보리, 피트로 말린 맥아까지. <b>미들턴과 부시밀스 밖</b>의 네 병.'))
    o.append(shelf(NEW, IE) + '</section>')

    o.append(sec('06', 'history', '흥망과 부활', '여든여덟 곳에서 두 곳으로, 다시 쉰 곳쯤으로.'))
    o.append(chart('증류소의 수', hbar([('19세기 중반', 88, None, '면허 증류소'), ('1980년 무렵', 2, None, '부시밀스와 미들턴'), ('2010년', 4), ('2026년', 50, None, '약')], color=tint(IE, .5), unit='곳', lw='8.5em'), '위스키 애드버킷, 아이리시 타임스', '2024년 판매량은 1,615만 상자로 최고 기록. 2025년 수출은 9억 3천만 유로로 5% 감소, 쉬는 증류소도 늘어나는 중.') + '</section>')
    base = [s for s in wk.SOURCES + wk.RULE_SOURCES if any(k in s[1] for k in ('legislation.gov.uk', 'scotch-whisky.org.uk')) or 'Irish Whiskey' in s[0]]
    return page('ireland', title='아이리시 위스키', h1='생보리와 세 번 증류의<br><em>아이리시</em>',
                sub='제임슨과 레드브레스트, 부시밀스와 코네마라. 대표 병 <b>열두 가지</b>와 싱글 팟 스틸, 스카치와 다른 점까지.',
                facts=[('12', '병', '이 페이지에서 소개하는 위스키'), ('3', '번', '아일랜드의 흔한 증류 횟수'), ('30', '%', '팟 스틸의 맥아와 생보리, 각각의 최소'), ('50', '곳쯤', '2026년 아일랜드의 증류소')],
                toc=[('map', '지도', C), ('versus', '스카치와 비교', C), ('midleton', '미들턴', C), ('bushmills', '부시밀스', C), ('new', '그 밖의 병', C), ('history', '흥망', C)],
                body=''.join(o), sources=EXTRA + base + srcs_of(MIDLETON, BUSH, NEW),
                search='아이리시 위스키 페이지. 스카치와 다른 점(세 번 증류, 생보리, 피트), 싱글 팟 스틸, 아일랜드 증류소 지도, 제임슨, 레드브레스트, 그린 스폿과 스폿 가족, 파워스, 미들턴 베리 레어, 부시밀스, 툴라모어 D.E.W., 틸링, 코네마라의 곡물과 통과 맛.')
