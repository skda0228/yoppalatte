"""위스키 나라별: 아일랜드(아이리시). 2026-12-22 스카치와 나란히 따로 읽도록 whisky_others.py에서 분리."""
from whisky_lands import *
from lib import hbar

C = IE = INFO['ireland']['c']
DF, MOM, TWE = 'https://www.diffordsguide.com/beer-wine-spirits/', 'https://www.masterofmalt.com/', 'https://www.thewhiskyexchange.com/'
WA = 'https://whiskyadvocate.com/'
POT = WA + 'irish-single-pot-still-whiskey-comeback-feature'

MIDLETON = [
    w('제임슨', 'Jameson Original', '미들턴 · 블렌디드',
      ('이야기', '세계에서 가장 많이 팔리는 아이리시. 본디 진한 팟 스틸 위스키였지만, 1968년 그레인을 섞은 블렌디드로 바뀌며 순해짐'), ('맛', '향신료와 구운 나무, 바닐라, 견과, 달콤한 셰리'), ('통', '길들인 오크통에서 최소 4년'),
      src=['https://www.jamesonwhiskey.com/en-us/our-whiskey/jameson-irish-whiskey/', POT]),
    w('레드브레스트 12년', 'Redbreast 12', '미들턴 · 싱글 팟 스틸',
      ('이야기', '1985년 끊겼다가 1991년 되살아난 옛 아일랜드의 맛. 생보리의 매운 향에 셰리 통의 말린 과일이 겹침. 이름은 울새의 붉은 가슴'), ('맛', '말린 과일, 구운 브라질너트, 붉은 사과, 생강빵'), ('통', '버번 통과 올로로소 셰리 통'), ('도수', '12년, 40%'),
      src=[DF + '400/redbreast-12-year-old', POT]),
    w('그린 스폿', 'Green Spot', '미첼 앤드 선, 미들턴 · 싱글 팟 스틸',
      ('이야기', '다른 싱글 팟 스틸이 사라진 1985년 뒤에도 홀로 이 갈래를 이은 술'), ('맛', '정향, 후추, 풋사과, 마른 오크'), ('통', '버번 통과 셰리 통, 7~10년'), ('도수', '연수 없음, 40%'),
      src=[TWE + 'feature/spotwhiskey', DF + '72/green-spot', 'https://pernod-ricard.com/en/brands/green-spot']),
    w('파워스 골드 라벨', 'Powers Gold Label', '미들턴 · 블렌디드',
      ('이야기', '1791년 더블린에서 시작한 제임슨의 맞수. 1967년 제임슨보다 한 해 먼저 블렌디드로 바뀜'), ('맛', '버터 쇼트브레드, 배, 밀크 초콜릿'), ('통', '미국 오크'),
      src=[MOM + 'whiskies/powers/powers-gold-label-whiskey/', TWE + 'p/23067/powers-gold-label-irish-whiskey', 'https://www.diffordsguide.com/en-au/beer-wine-spirits/2922/powers-gold-label-irish-whiskey']),
    w('미들턴 베리 레어', 'Midleton Very Rare', '미들턴 · 블렌디드, 해마다', ('이야기', '그해의 마스터 디스틸러가 원액을 골라 1984년부터 <b>해마다 한 번</b> 내는 블렌디드. 맛도 해마다 조금씩 다름'), ('맛', '오렌지 껍질, 살구, 바닐라, 버터스카치'), ('통', '버번 통'), ('도수', '40%'), src=[MOM + 'blog/post/midleton-very-rare-2026-vintage-arrives/']),
]
BUSH = [
    w('부시밀스 오리지널', 'Bushmills Original', '북아일랜드 · 블렌디드', ('이야기', '몰트에 가벼운 그레인을 섞은 가장 순한 기본 병'), ('맛', '부드럽게 따뜻한 느낌, 꿀'), ('도수', '연수 없음, 40%'), src=['https://bushmills.com/products/the-original', 'https://bushmills.com/pages/faq']),
    w('부시밀스 블랙 부시', 'Black Bush', '북아일랜드 · 블렌디드', ('이야기', '몰트의 몫을 크게 늘리고 셰리 통을 써, 오리지널보다 진하고 달콤함'), ('맛', '진한 셰리의 단 향, 비단 같은 질감, 견과'), ('통', '올로로소 셰리 통과 버번 통'), ('도수', '연수 없음, 40%'), src=['https://bushmills.com/whiskeys/black-bush/']),
    w('부시밀스 10년', 'Bushmills 10', '북아일랜드 · 싱글 몰트', ('이야기', '그레인을 섞지 않은 싱글 몰트. 세 번 증류해 스카치 몰트보다 가볍고 부드러움'), ('맛', '바닐라 꼬투리, 모카, 말린 살구'), ('통', '셰리 통과 버번 통'), ('도수', '10년, 40%'), src=['https://bushmills.com/products/10-year']),
]
NEW = [
    w('툴라모어 D.E.W.', 'Tullamore D.E.W.', '오펄리주 · 블렌디드',
      ('이야기', '아일랜드의 세 원액인 팟 스틸, 몰트, 그레인을 <b>모두</b> 섞어 균형을 맞춘 술'), ('맛', '과일과 향신료'), ('통', '되쓴 통, 버번 통, 셰리 통'),
      src=['https://www.tullamoredew.com/en-us/our-whiskey-range/tullamore-original', 'https://www.irishtimes.com/business/agribusiness-and-food/tullamore-dew-returns-home-after-more-than-60-years-1.1931954']),
    w('틸링 스몰 배치', 'Teeling Small Batch', '더블린 · 블렌디드', ('이야기', '다 익은 술을 <b>럼 통</b>으로 옮겨 단맛을 더하고, 보통보다 높은 46%로 담음'), ('맛', '크림, 말린 과일, 따뜻한 향신료'), ('통', '버번 통 다음에 중앙아메리카 럼 통'), ('도수', '연수 없음, 46%'), src=['http://www.teelingwhiskey.com/teeling-whiskeys/small-batch-whiskey/']),
    w('틸링 싱글 팟 스틸', 'Teeling Single Pot Still', '더블린 · 싱글 팟 스틸', ('이야기', '거의 50년 만에 더블린에서 증류한 위스키. 맥아와 생보리를 <b>반반</b> 섞은 팟 스틸'), ('맛', '계피, 자몽, 구운 아몬드, 복숭아'), ('통', '새 미국 오크, 버번 통, 셰리 통'), ('도수', '연수 없음, 46%'), src=['https://www.teelingwhiskey.com/teeling-whiskeys/single-pot-still-whiskey/']),
    w('코네마라', 'Connemara Peated', '쿨리, 라우스주 · 피트 싱글 몰트', ('이야기', '피트 없이 세 번 증류한다는 관습을 모두 깬 술. 맥아를 <b>피트로 말리고</b> 두 번만 증류해 스카치에 가까움'), ('맛', '꿀의 단맛, 맑은 연기, 풀'), ('도수', '연수 없음, 40%'), src=[DF + '2933/connemara-single-malt', 'https://www.whiskymag.com/articles/a-rite-of-passage/']),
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
    o.append(sec('01', 'map', '세 번 증류와 생보리의 섬', '19세기 말 세계 위스키 판매의 60~70%를 차지하던 나라. 1785년 맥아에 세금이 붙자 싹 틔우지 않은 생보리를 섞었고, 그 매콤하고 기름진 맛이 세금이 사라진 뒤에도 아일랜드만의 맛으로 남음.'))
    IP = [(1, -8.17, 51.91, 0, 0, pn('midleton'), '코크주 · 제임슨, 레드브레스트, 스폿, 파워스'), (2, -6.52, 55.20, 0, 0, pn('bushmills'), '북아일랜드 앤트림주'), (3, -7.49, 53.27, 0, 0, pn('tullamore'), '오펄리주'),
          (4, -6.28, 53.34, 16, 6, pn('teeling'), '더블린 · 2015'), (5, -6.22, 54.02, 16, -6, '쿨리', '라우스주 · 코네마라')]
    im = pinmap('ireland', [p[:5] for p in IP], IE, '아일랜드 증류소 지도. 1 미들턴, 2 부시밀스, 3 툴라모어, 4 틸링, 5 쿨리.', focus=('IRL',), labels=[(-7.1, 54.75, '북아일랜드', 11, INK3), (-8.6, 53.65, '아일랜드', 13, IE)])
    side = numlist([(p[0], IE, p[5], p[6]) for p in IP]) + ''
    side += '<div class="wk-side">' + box('싱글 팟 스틸', '맥아와 <b>생보리</b>를 각각 30% 이상 섞어, 한 증류소의 구리 솥(팟 스틸)에서 증류하는 아일랜드만의 갈래. 생보리가 매운 향과 크림 같은 질감을 보탬.') + '</div>'
    o.append(chart('증류소의 자리', mapbox(im, side, cls='mid'), '이름을 누르면 설명 창') + '</section>')

    o.append(sec('02', 'versus', '스카치와 무엇이 다른가', '같은 보리, 이웃한 두 나라. 아이리시의 얼굴 존 제임슨부터가 스코틀랜드에서 건너온 사람. 갈림길은 <b>증류 횟수와 생보리, 피트</b>의 셋.'))
    o.append('<div class="g2">' + box('증류', '아이리시는 대개 세 번, 스카치 몰트는 두 번. 한 번 더 끓일수록 가볍고 부드러움.')
             + box('곡물', '아이리시의 팟 스틸은 생보리를 섞고, 스카치의 싱글 몰트는 맥아만.')
             + box('피트', '아이리시는 대부분 쓰지 않고, 스카치는 아일라를 중심으로 연기를 입힘.')
             + box('같은 점', '700 L 이하의 통에서 3년 이상, 40% 이상으로 병입. <a href="index.html#rules">다른 나라의 규칙</a>') + '</div></section>')

    o.append(sec('03', 'history', '흥망과 부활', '연속식 증류기를 다듬은 사람은 밀주를 잡다 총검에 찔려 죽을 뻔한 세금 관리, 아일랜드인 이니어스 코피. 그런데 아일랜드는 그 가벼운 그레인을 물리침. 1878년 제임슨과 파워스를 비롯한 더블린의 네 집은 책까지 내어 그것은 위스키가 아니라고 호소. 받아들인 스코틀랜드가 순한 블렌디드로 세계에 퍼짐. 1920년 미국의 금주법과 1922년 독립으로 큰 시장까지 잃어 여든여덟 곳이 두 곳으로. 1988년 프랑스 페르노리카가 제임슨을 사들여 키우면서 되살아남.'))
    o.append(chart('증류소의 수', hbar([('19세기 중반', 88, None, '면허 증류소'), ('1980년 무렵', 2, None, '부시밀스와 미들턴'), ('2010년', 4), ('2026년', 50, None, '약')], color=tint(IE, .5), unit='곳', lw='8.5em'), '두 곳까지 줄었다가 다시', '2024년 1,615만 상자로 최고 기록. 2025년 수출은 5% 감소, 2026년 말에는 미들턴 다음으로 큰 그레이트 노던이 증류를 쉬어 감.') + '</section>')

    o.append(sec('04', 'midleton', '미들턴의 병들', '1966년 살아남으려고 제임슨과 파워스, 코크 디스틸러리스가 한 회사로 합침. 그래서 이름은 여럿이어도 원액은 <b>코크주 한 증류소</b>. 진한 팟 스틸은 새 손님에게 어렵다고 보아 두 간판을 가벼운 블렌디드로 바꿈.'))
    o.append(shelf(MIDLETON, IE))
    o.append(chart('스폿 가족', table(['', '숙성', '통', '도수'], [['블루 스폿', '7년', '버번, 셰리, 마데이라', '58.4%'], ['그린 스폿', '7~10년', '버번, 셰리', '40%'], ['옐로 스폿', '12년', '버번, 셰리, 말라가', '46%'], ['레드 스폿', '15년', '버번, 셰리, 마르살라', '46%'], ['골드 스폿', '13년과 16개월', '버번, 셰리, 발폴리첼라 와인 통', '46%, 한정']], minw=460), '통에 칠한 점의 색이 익힐 햇수') + '</section>')

    o.append(sec('05', 'bushmills', '부시밀스', '1972년 미들턴의 회사에 합류했지만 술은 다름. 생보리를 섞는 미들턴과 달리 <b>맥아만으로</b> 빚어 세 번 증류. 그대로 담으면 싱글 몰트, 그레인을 섞으면 블랙 부시.'))
    o.append(shelf(BUSH, IE) + '</section>')

    o.append(sec('06', 'new', '더블린, 오펄리, 라우스의 병들', '한 회사의 독점을 1980년대에 쿨리가 깬 뒤로 새 증류소들은 다른 길을 고름. <b>럼 통, 반반 섞은 생보리, 피트로 말린 맥아</b>까지.'))
    o.append(shelf(NEW, IE) + '</section>')
    base = [s for s in wk.SOURCES + wk.RULE_SOURCES if any(k in s[1] for k in ('legislation.gov.uk', 'scotch-whisky.org.uk')) or 'Irish Whiskey' in s[0]]
    return page('ireland', title='아이리시 위스키', h1='생보리와 세 번 증류의<br><em>아이리시</em>',
                sub='제임슨과 레드브레스트, 부시밀스와 코네마라. 대표 병 <b>열두 가지</b>와 싱글 팟 스틸, 스카치와 다른 점까지.',
                facts=[('12', '병', '이 페이지에서 소개하는 위스키'), ('3', '번', '아일랜드의 흔한 증류 횟수'), ('30', '%', '팟 스틸의 맥아와 생보리, 각각의 최소'), ('50', '곳쯤', '2026년 아일랜드의 증류소')],
                toc=[('map', '지도', C), ('versus', '스카치와 비교', C), ('history', '흥망', C), ('midleton', '미들턴', C), ('bushmills', '부시밀스', C), ('new', '그 밖의 병', C)],
                body=''.join(o), sources=EXTRA + base + srcs_of(MIDLETON, BUSH, NEW),
                search='아이리시 위스키 페이지. 스카치와 다른 점(세 번 증류, 생보리, 피트), 싱글 팟 스틸, 아일랜드 증류소 지도, 제임슨, 레드브레스트, 그린 스폿과 스폿 가족, 파워스, 미들턴 베리 레어, 부시밀스, 툴라모어 D.E.W., 틸링, 코네마라의 곡물과 통과 맛.')
