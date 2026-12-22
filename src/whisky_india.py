"""위스키 나라별: 인도."""
from whisky_lands import *

C = INFO['india']['c']
AM, PJ, RP, IDR = '#A8541C', '#2E6E7E', '#7A3B5E', '#5F6E3A'
AMR, PJW, TWE = 'https://amrutdistilleries.com/', 'https://www.pauljohnwhisky.com/', 'https://www.thewhiskyexchange.com/'
AWASH = 'https://thewhiskeywash.com/whiskey-articles/every-amrut-indian-whisky-explained-the-complete-guide-to-the-range/'

AMRUT = [
    w('암룻 싱글 몰트', 'Amrut Indian Single Malt', '벵갈루루 · 싱글 몰트', ('곡물', '인도산 여섯줄보리, 피트 없음'), ('통', '주로 버번 통'), ('도수', '연수 없음, 46%. 캐스크 스트렝스는 61.8%'), ('맛', '감초 섞인 버번 향, 탄 벌집 꿀, 토피(암룻)'), ('이야기', '2004년 글래스고에서 처음 선보인 술'),
      src=[AMR + 'amrut-indian-single-malt-whisky-46-duplicate/', AMR + 'amrut-single-malts-varients/', AWASH]),
    w('암룻 퓨전', 'Amrut Fusion', '벵갈루루 · 싱글 몰트', ('곡물', '히말라야 보리에 <b>스코틀랜드 피트 보리</b>를 더함. 75 대 25라는 설명(위스키 워시)'), ('통', '두 보리를 따로 익힌 뒤 섞음'), ('도수', '연수 없음, 50%'), ('맛', '부드러운 연기, 초콜릿 퍼지, 마른 피트(암룻)'), ('이야기', '짐 머레이 위스키 바이블 2010의 세계 3위'),
      src=[AMR + 'amrut-fusion-singlemalt-whisky-50-duplicate/', 'https://specialitybrands.com/range/amrut/amrut-fusion-single-malt-whisky/']),
    w('암룻 피티드', 'Amrut Peated', '벵갈루루 · 피트 싱글 몰트', ('곡물', '스코틀랜드 피트 보리, 24 ppm(위스키 워시)'), ('도수', '연수 없음, 46%. 캐스크 스트렝스는 62.8%'), ('맛', '가죽, 당밀, 절제된 연기, 바닐라(위스키 워시)'), src=[AMR + 'amrut-single-malts-varients/']),
    w('암룻 스펙트럼 004', 'Amrut Spectrum 004', '벵갈루루 · 한정', ('통', '버번 통 다음에 <b>네 가지 널로 짠 통</b>: 미국 오크, 프랑스 오크, 올로로소, PX'), ('도수', '연수 없음, 50%'), ('맛', '건포도, 무화과, 오렌지, 코코아(암룻)'), ('이야기', '1,800병'), src=[AMR + 'amrut-spectrum-004-single-malt-whisky-50-duplicate-2/']),
    w('그리디 에인절스', 'Greedy Angels', '벵갈루루 · 숙성 연수 표기', ('도수', '8년 50%, 10년 55%, 12년 60%'), ('맛', '8년은 블러드 오렌지, 꿀, 향신료 코코아(암룻)'), ('이야기', '해마다 15%쯤을 앗아가는 <b>욕심 많은 천사</b>에서 온 이름. 2013년 회장의 예순 돌에 1,350병'), src=[AMR + '?p=12660']),
]
PAUL = [
    w('폴 존 니르바나', 'Paul John Nirvana', '고아 · 싱글 몰트', ('곡물', '여섯줄보리, 피트 없음'), ('통', '버번 통'), ('도수', '연수 없음, 40%'), ('맛', '벌집 꿀, 과일 케이크, 캐러멜 푸딩(폴 존)'), ('이야기', '입문용'), src=[PJW + 'nirvana.php']),
    w('폴 존 브릴리언스', 'Paul John Brilliance', '고아 · 싱글 몰트', ('곡물', '히말라야 기슭 여섯줄보리, 피트 없음'), ('통', '버번 통'), ('도수', '연수 없음, 46%, 냉각 여과 없음'), ('맛', '흑설탕, 계피, 꿀, 코코아(폴 존)'), ('이야기', '2012년 첫 두 병 가운데 하나'), src=[PJW + 'brilliance.php', 'https://thewhiskeywash.com/whiskey-articles/paul-john-whisky-a-guide-to-one-of-indias-biggest-single-malts/']),
    w('폴 존 에디티드', 'Paul John Edited', '고아 · 싱글 몰트', ('곡물', '여섯줄보리에 피트를 살짝'), ('통', '버번 통'), ('도수', '연수 없음, 46%'), ('맛', '꿀, 코코아, 에스프레소, 박하, 옅은 연기(폴 존)'), src=[PJW + 'edited.php']),
    w('폴 존 볼드', 'Paul John Bold', '고아 · 피트 싱글 몰트', ('곡물', '여섯줄보리를 스코틀랜드 피트로 <b>모두</b> 말림'), ('통', '버번 통'), ('도수', '연수 없음, 46%'), ('맛', '연기, 마누카 꿀, 향신료, 훈연 모카(폴 존)'), src=[PJW + 'bold.php']),
    w('폴 존 클래식 셀렉트 캐스크', 'Classic Select Cask', '고아 · 캐스크 스트렝스', ('곡물', '여섯줄보리, 피트 없음'), ('통', '버번 통'), ('도수', '연수 없음, 55.2%'), ('맛', '맥아, 꿀, 감초, 흑설탕(폴 존)'), src=[PJW + 'classic.php']),
]
NORTH = [
    w('람푸르 셀렉트', 'Rampur Select', '우타르프라데시 · 싱글 몰트', ('통', '버번 통'), ('도수', '연수 없음, 43%, 냉각 여과 없음'), ('맛', '크림, 바닐라, 살구, 사과(위스키 익스체인지)'), src=[TWE + 'p/73117/rampur-select-2023-limited-release']),
    w('람푸르 더블 캐스크', 'Rampur Double Cask', '우타르프라데시 · 싱글 몰트', ('통', '버번 통 다음에 유럽 오크 셰리 통'), ('도수', '연수 없음, 45%'), ('맛', '꿀 바른 산딸기류, 다크 초콜릿, 바닐라(디스틸러)'), src=['https://distiller.com/spirits/rampur-double-cask-single-malt']),
    w('람푸르 아사바', 'Rampur Asava', '우타르프라데시 · 싱글 몰트', ('통', '버번 통 다음에 <b>인도산 카베르네 소비뇽</b> 와인 통'), ('도수', '연수 없음, 45%'), ('맛', '자두, 블랙커런트, 파이프 담배, 체리(위스키 애드버킷)'), ('이야기', '2020년 10월 영국과 미국부터'), src=['https://www.just-drinks.com/news/radico-khaitans-rampur-asava-indian-single-malt-product-launch', 'https://whiskyadvocate.com/rampur-asava']),
    w('인드리 트리니', 'Indri Trini', '하리아나 · 싱글 몰트', ('곡물', '여섯줄보리'), ('통', '버번 통, 프랑스 와인 통, PX 셰리 통의 <b>세 통</b>'), ('도수', '연수 없음, 46%, 냉각 여과와 색소 없음'), ('맛', '홍차, 구운 파인애플, 건포도, 헤이즐넛(위스키 익스체인지)'), ('이야기', '2021년. 2024년 9월 영국 테스코 79곳에 놓임'),
      src=[TWE + 'p/67747/indri-trini-three-wood-indian-single-malt', 'https://www.thespiritsbusiness.com/2024/09/indri-whisky-gains-tesco-listing/']),
    w('인드리 디왈리 컬렉터스 에디션 2023', 'Indri Diwali Collector\'s Edition', '하리아나 · 피트, 한정', ('통', 'PX 셰리 통'), ('맛', '옅은 연기, 설탕에 절인 과일, 구운 견과, 쌉쌀한 초콜릿(인드리)'), ('이야기', '위스키스 오브 더 월드 어워드 2023의 베스트 인 쇼(인드리 보도자료). "세계 최고의 위스키"라는 기사 제목은 이 한 대회의 상을 가리키는 말'),
      src=['https://businesswire.com/news/home/20230920194295/en']),
]
EXTRA = [
    ('위스키 익스체인지, 인도 위스키의 역사와 증류소', TWE + 'inspiration/article/18264/indian-whisky-history-production-distilleries-the-whisky-exchange'),
    ('폴 존, 자주 묻는 질문(천사의 몫 8%, 새 술 68%)', 'https://pauljohnwhisky.com/faqs.php'), ('폴 존, 싱글 몰트', 'https://pauljohnwhisky.com/single-malt'),
    ('위스키 워시, 람푸르 증류소 방문', 'https://thewhiskeywash.com/whiskey-articles/i-had-no-idea-india-made-whisky-like-this-inside-rampur-distillery/'), ('스피리츠 비즈니스(2024.10), 람푸르', 'https://www.thespiritsbusiness.com/2024/10/rampur-debuts-barrel-blush-single-malt-in-uk/'),
    ('더프린트, 당밀과 인도 위스키', 'https://theprint.in/ground-reports/indias-sticky-problem-with-molasses-old-monk-thats-not-rum-whisky-thats-rum/3021911/'),
    ('위스키 매거진, 인도 위스키의 오해와 진실', 'https://whiskymag.com/articles/mythbusters-indian-whisky-paradoxes/'), ('스피리츠 비즈니스(2021), 많이 팔리는 인도 위스키', 'https://www.thespiritsbusiness.com/2021/06/the-worlds-best-selling-indian-whisky-brands-2/'),
    ('Regulation (EU) 2019/787 부속서 I, 2번 위스키', 'https://eur-lex.europa.eu/eli/reg/2019/787/oj'), ('인도 식품안전기준청(FSSAI), 주류 기준 모음(2025.12.1)', 'https://fssai.gov.in/upload/uploadfiles/files/Comp_Alcoholic_Beverages_01_12_2025.pdf'),
    ('스피리츠 비즈니스, 인도 몰트 위스키 협회 출범', 'https://www.thespiritsbusiness.com/?p=871117'), ('비네투르(2026.6.26), 인도 싱글 몰트 인증', 'https://www.vinetur.com/en/20260626103303/india-creates-its-first-formal-certification-for-single-malt-whisky.html'),
    ('위스키 애드버킷(2018), 인도 위스키: 한 달 최대 2%, 숙성 4~6년', 'https://www.whiskyadvocate.com/india-whisky-hotspot/'),
    ('스카치 위스키 협회, 2025년 수출: 인도 2억 2천만 병', 'https://scotch-whisky.org.uk/newsroom/2025-export-figures/'), ('Natural Earth: 지도 경계(퍼블릭 도메인)', 'https://www.naturalearthdata.com/'),
]


def build():
    from lib import hbar
    pins = [(1, 77.59, 12.97, 18, 10), (2, 73.99, 15.18, -20, 8), (3, 79.03, 28.80, 24, 10), (4, 77.06, 29.88, -20, -14)]
    o = [sec('01', 'map', '남쪽의 두 곳, 북쪽의 두 곳', '남쪽에는 해발 900 m쯤의 고원 벵갈루루에 선 <b>암룻</b>과 바닷가 고아의 <b>폴 존</b>, 북쪽의 <b>람푸르와 인드리</b>는 찌는 여름과 추운 겨울이 갈마드는 히말라야 쪽. 네 곳 모두 여섯줄보리를 씀.')]
    m = pinmap('india', pins, C, '인도 싱글 몰트 증류소 지도. 1 암룻, 2 폴 존, 3 람푸르, 4 인드리.', focus=('IND',),
               fills={'Karnataka': tint(AM, .28), 'Goa': tint(PJ, .5), 'Uttar Pradesh': tint(RP, .24), 'Haryana': tint(IDR, .34)},
               labels=[(76.3, 14.7, '카르나타카', 14, AM), (81.2, 26.7, '우타르프라데시', 14, RP), (73.6, 28.4, '하리아나', 14, IDR), (72.6, 13.6, '고아', 14, PJ)])
    side = numlist([(1, C, pn('amrut'), '벵갈루루 · 첫 싱글 몰트 2004'), (2, C, pn('pauljohn'), '고아 쿤콜림 · 2012'), (3, C, pn('rampur'), '우타르프라데시 · 2016'), (4, C, pn('indri'), '하리아나 · 2021')])
    side += ('<div class="wk-side">' + box('욕심 많은 천사', '더위로 해마다 날아가는 몫이 큼. 암룻은 10~15%, 폴 존은 8%(메이커) 또는 12~13%(위스키 익스체인지). 스코틀랜드는 2% 남짓. 그래서 보통 <b>4~6년</b>이면 병에 담고 길어야 8년 안팎(위스키 애드버킷).')
             + box('인도와 스카치', '2025년 스카치를 가장 많이 사 간 나라가 인도, 2억 2천만 병(스카치 위스키 협회). 양으로 보면 인도는 세계에서 위스키를 가장 많이 마시는 시장이라는 조사(IWSR 2023, 위스키 익스체인지 인용).') + '</div>')
    o.append(chart('싱글 몰트 증류소 네 곳', mapbox(m, side, cls='mid'), '이름을 누르면 설명 창', '점은 읍내의 대략 위치. 국경은 Natural Earth 자료 그대로.'))
    o.append('</section>')
    o.append(sec('02', 'amrut', '암룻', '인도 싱글 몰트를 세계에 처음 알린 증류소. 보리와 통을 섞고 나누는 실험이 이 집의 버릇.'))
    o.append(shelf(AMRUT, AM) + '</section>')
    o.append(sec('03', 'pauljohn', '폴 존', '바닷가 고아의 증류소. 거의 모두 버번 통을 쓰고 <b>피트의 양으로</b> 병을 나눔.'))
    o.append(shelf(PAUL, PJ) + '</section>')
    o.append(sec('04', 'north', '람푸르와 인드리', '북인도의 두 이름. 와인 통과 셰리 통 마무리로 새 얼굴을 만드는 중.'))
    o.append(shelf(NORTH, RP) + '</section>')
    o.append(sec('05', 'molasses', '인도의 "위스키"와 당밀', '인도에서 가장 많이 팔리는 위스키 상당수는 <b>곡물이 아니라 당밀</b>로 만든 주정에 몰트나 그레인 위스키를 조금 섞은 술. 싱글 몰트와는 전혀 다른 갈래.'))
    o.append('<div class="g2">' + chart('많이 팔린 인도 위스키, 2020년', hbar([('맥다월스 No.1', 25.7, None, '디아지오'), ('임페리얼 블루', 21.3, None, '페르노리카'), ('오피서스 초이스', 20.8, None, '얼라이드'), ('로열 스태그', 18.5, None, '페르노리카'), ('8PM', 10, None, '라디코 카이탄')], color=tint(C, .5), d=1, lw='9.5em'),
                                        '단위 백만 상자(9 L)', '스피리츠 비즈니스 2021년 집계, 주인은 그때 기준. 2023년 맥다월스 No.1은 3,140만 상자(위스키 매거진). 상표마다 원료가 달라 어느 것이 당밀 술이라고 짚지는 않음.')
             + chart('같은 이름, 다른 법', table(['', '위스키의 조건'], [['EU', '<b>곡물</b>로 빚고 나무통에서 3년 이상, 40% 이상. 당밀 술은 위스키라 못 부름'], ['인도 위스키', '중성 주정을 써도 됨. 블렌디드는 몰트나 그레인 위스키 2% 이상. 최소 숙성 규정 없음'], ['인도 싱글 몰트', '맥아 보리만, 단식 증류기만, 한 증류소에서'], ['2026년 인증', '인도 몰트 위스키 협회의 자율 인증. 여기에 오크통 3년 이상을 더함']], minw=340),
                     'EU 규정 2019/787, 인도 식품안전기준청(FSSAI)', '더프린트는 인도에서 위스키로 팔리는 술의 90% 넘게가 미국이나 유럽 기준을 채우지 못한다는 업계 추정을 전함.') + '</div></section>')
    return page('india', title='인도 위스키', h1='여섯줄보리와 욕심 많은 천사<br><em>인도</em>',
                sub='세계에서 위스키를 가장 많이 마시는 시장에서 2004년에야 시작한 싱글 몰트. 암룻, 폴 존, 람푸르, 인드리의 <b>열다섯 병</b>과, 당밀로 만드는 인도 "위스키"의 속사정.',
                facts=[('2004', '년', '암룻이 글래스고에서 첫 싱글 몰트'), ('8~15', '%', '한 해 천사의 몫(자료마다 다름)'), ('4~6', '년', '보통의 숙성'), ('4', '곳', '이 페이지의 증류소')],
                toc=[('map', '지도와 기후', C), ('amrut', '암룻', AM), ('pauljohn', '폴 존', PJ), ('north', '람푸르 · 인드리', RP), ('molasses', '당밀 위스키', INK3)],
                body=''.join(o), sources=EXTRA + srcs_of(AMRUT, PAUL, NORTH),
                search='인도 위스키 나라별 페이지. 암룻(싱글 몰트, 퓨전, 피티드, 스펙트럼, 그리디 에인절스), 폴 존(니르바나, 브릴리언스, 에디티드, 볼드, 클래식), 람푸르(셀렉트, 더블 캐스크, 아사바), 인드리(트리니, 디왈리 컬렉터스 에디션), 여섯줄보리, 천사의 몫, 당밀로 만든 인도 위스키와 EU 규정, FSSAI 정의.')
