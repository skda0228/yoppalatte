"""위스키 나라별: 인도."""
from whisky_lands import *

C = INFO['india']['c']
AM, PJ, RP, IDR = '#A8541C', '#2E6E7E', '#7A3B5E', '#5F6E3A'
AMR, PJW, TWE = 'https://amrutdistilleries.com/', 'https://www.pauljohnwhisky.com/', 'https://www.thewhiskyexchange.com/'
AWASH = 'https://thewhiskeywash.com/whiskey-articles/every-amrut-indian-whisky-explained-the-complete-guide-to-the-range/'

AMRUT = [
    w('암룻 싱글 몰트', 'Amrut Indian Single Malt', '벵갈루루 · 싱글 몰트', ('이야기', '글래스고에서 처음 선보인 그 술. 피트 없는 인도 보리를 버번 통에 익혀 벌집 꿀과 토피의 맛. 벵갈루루의 한 해는 스코틀랜드의 세 해쯤이라는 것이 만든 이의 어림'), ('도수', '연수 없음, 46%'),
      src=[AMR + 'amrut-indian-single-malt-whisky-46-duplicate/', AMR + 'amrut-single-malts-varients/', AWASH, 'https://thewhiskeywash.com/whiskey-articles/how-an-mba-student-took-indian-whisky-to-glasgow-and-beat-scotch-at-its-own-game/']),
    w('암룻 퓨전', 'Amrut Fusion', '벵갈루루 · 싱글 몰트', ('이야기', '연기 없는 인도 보리 75에 <b>스코틀랜드 피트 보리</b> 25. 따로 익혀 섞으니 단맛과 연기가 한 병에. 평론가 짐 머레이가 2010년판 책에서 세계 3위로 꼽음'), ('도수', '연수 없음, 50%'),
      src=[AMR + 'amrut-fusion-singlemalt-whisky-50-duplicate/', 'https://specialitybrands.com/range/amrut/amrut-fusion-single-malt-whisky/']),
    w('암룻 피티드', 'Amrut Peated', '벵갈루루 · 피트 싱글 몰트', ('이야기', '퓨전과 달리 스코틀랜드 피트 보리만 사용. 맥아에 밴 연기 성분이 24 ppm으로, 아일라의 보모어와 비슷한 정도'), ('도수', '연수 없음, 46%'), ('맛', '가죽, 당밀, 절제된 연기, 바닐라'),
      src=[AMR + 'amrut-single-malts-varients/']),
    w('암룻 스펙트럼 004', 'Amrut Spectrum 004', '벵갈루루 · 한정', ('통', '버번 통에서 익힌 뒤 <b>네 가지 널로 짠 통</b>으로 옮김. 미국 오크, 프랑스 오크, 스페인의 올로로소와 페드로 히메네스 통의 널. 네 통의 맛을 한 통에서 얻는 셈, 1,800병'), ('도수', '연수 없음, 50%'), ('맛', '건포도, 무화과, 오렌지, 코코아'),
      src=[AMR + 'amrut-spectrum-004-single-malt-whisky-50-duplicate-2/']),
    w('그리디 에인절스', 'Greedy Angels', '벵갈루루 · 숙성 연수 표기', ('이야기', '해마다 15%쯤을 앗아 가는 <b>욕심 많은 천사</b>에서 온 이름. 그 천사를 견디고 남은, 인도에서는 드문 긴 숙성'), ('도수', '8년 50%, 10년 55%, 12년 60%'),
      src=[AMR + '?p=12660']),
]
PAUL = [
    w('폴 존 니르바나', 'Paul John Nirvana', '고아 · 싱글 몰트', ('이야기', '입문용. 피트 없이, 도수도 40%로 낮춰 벌집 꿀과 캐러멜 푸딩처럼 순함'), ('도수', '연수 없음, 40%'),
      src=[PJW + 'nirvana.php']),
    w('폴 존 브릴리언스', 'Paul John Brilliance', '고아 · 싱글 몰트', ('이야기', '2012년에 나온 첫 병 가운데 하나. 피트 없이 보리와 버번 통의 맛만 담은 이 집의 바탕'), ('도수', '연수 없음, 46%'), ('맛', '흑설탕, 계피, 꿀, 코코아'),
      src=[PJW + 'brilliance.php', 'https://thewhiskeywash.com/whiskey-articles/paul-john-whisky-a-guide-to-one-of-indias-biggest-single-malts/']),
    w('폴 존 에디티드', 'Paul John Edited', '고아 · 싱글 몰트', ('이야기', '브릴리언스에 피트를 살짝 더한 셈. 꿀과 코코아, 에스프레소 뒤로 옅은 연기'), ('도수', '연수 없음, 46%'),
      src=[PJW + 'edited.php']),
    w('폴 존 볼드', 'Paul John Bold', '고아 · 피트 싱글 몰트', ('이야기', '인도 보리를 스코틀랜드 피트로 <b>모두</b> 말린 술. 연기가 맨 앞, 그 뒤로 꿀과 모카'), ('도수', '연수 없음, 46%'),
      src=[PJW + 'bold.php']),
    w('폴 존 클래식 셀렉트 캐스크', 'Classic Select Cask', '고아 · 캐스크 스트렝스', ('이야기', '피트 없는 술을 물 타지 않고 통에서 나온 도수 그대로. 맥아와 꿀, 감초의 맛이 진함'), ('도수', '연수 없음, 55.2%'),
      src=[PJW + 'classic.php']),
]
NORTH = [
    w('람푸르 셀렉트', 'Rampur Select', '우타르프라데시 · 싱글 몰트', ('이야기', '버번 통만 쓴 람푸르의 바탕. 크림과 바닐라, 살구와 사과의 산뜻한 맛'), ('통', '버번 통'), ('도수', '연수 없음, 43%'),
      src=[TWE + 'p/73117/rampur-select-2023-limited-release']),
    w('람푸르 더블 캐스크', 'Rampur Double Cask', '우타르프라데시 · 싱글 몰트', ('이야기', '버번 통 다음에 유럽 오크 셰리 통으로. 바닐라 위에 산딸기와 다크 초콜릿이 얹힘'), ('통', '버번 통, 셰리 통'), ('도수', '연수 없음, 45%'),
      src=['https://distiller.com/spirits/rampur-double-cask-single-malt']),
    w('람푸르 아사바', 'Rampur Asava', '우타르프라데시 · 싱글 몰트', ('이야기', '버번 통 다음에 <b>인도 카베르네 소비뇽</b> 와인을 담았던 통으로. 인도의 보리와 인도의 와인이 만나 자두와 블랙커런트의 맛'), ('통', '버번 통, 와인 통'), ('도수', '연수 없음, 45%'),
      src=['https://www.just-drinks.com/news/radico-khaitans-rampur-asava-indian-single-malt-product-launch', 'https://whiskyadvocate.com/rampur-asava']),
    w('인드리 트리니', 'Indri Trini', '하리아나 · 싱글 몰트', ('이야기', '버번 통, 프랑스 와인 통, 단 셰리 페드로 히메네스 통. <b>세 통</b>을 써서 이름도 셋을 뜻하는 트리니. 2024년에는 영국 테스코에도 놓임'), ('통', '버번 통, 와인 통, 셰리 통'), ('도수', '연수 없음, 46%'), ('맛', '홍차, 파인애플, 건포도, 헤이즐넛'),
      src=[TWE + 'p/67747/indri-trini-three-wood-indian-single-malt', 'https://www.thespiritsbusiness.com/2024/09/indri-whisky-gains-tesco-listing/']),
    w('인드리 디왈리 컬렉터스 에디션 2023', 'Indri Diwali Collector\'s Edition', '하리아나 · 피트, 한정', ('이야기', '「세계 최고의 위스키」라는 기사로 알려진 한정판. 2023년 한 대회(위스키스 오브 더 월드)의 최고상을 가리킨 말. 단 셰리 통에서 익혀 옅은 연기와 절인 과일의 맛'), ('통', 'PX 셰리 통'),
      src=['https://businesswire.com/news/home/20230920194295/en']),
]
EXTRA = [
    ('위스키 워시, 암룻이 글래스고에서 시작한 까닭과 퓨전', 'https://thewhiskeywash.com/whiskey-articles/how-an-mba-student-took-indian-whisky-to-glasgow-and-beat-scotch-at-its-own-game/'),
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
    o = [sec('01', 'molasses', '인도의 「위스키」와 당밀', '양으로는 세계에서 위스키를 가장 많이 마시는 나라. 그런데 많이 팔리는 술의 상당수는 곡물이 아니라 <b>당밀</b>, 곧 설탕을 만들고 남은 시럽으로 만든 주정에 위스키를 조금 섞은 것. 보리만으로 빚은 싱글 몰트는 2004년에야 나옴.')]
    o.append('<div class="g2">' + chart('많이 팔린 인도 위스키, 2025년', hbar([('로열 스태그', 32.6, None, '페르노리카'), ('맥다월스', 31.9, None, '디아지오'), ('오피서스 초이스', 20.7, None, '얼라이드'), ('임페리얼 블루', 20.3, None, '틸락나가르'), ('로열 챌린지', 10.6, None, '디아지오')], color=tint(C, .5), d=1, lw='9.5em'),
                                        '단위 백만 상자(9 L)', '임페리얼 블루는 이해에 페르노리카에서 틸락나가르로 넘어감. 원료는 상표마다 다름.')
             + chart('같은 이름, 다른 법', table(['', '위스키의 조건'], [['EU', '<b>곡물</b>로 빚고 나무통에서 3년 이상, 40% 이상'], ['인도 위스키', '맛이 없는 주정에 몰트나 그레인 위스키를 2%만 섞어도 됨. 숙성 기간은 정하지 않음'], ['인도 싱글 몰트', '맥아 보리만, 단식 증류기만, 한 증류소에서'], ['2026년 인증', '싱글 몰트에 오크통 3년 이상을 더한, 업계 협회의 자율 인증']], minw=340),
                     'EU 규정 2019/787, 인도 식품안전기준청(FSSAI)', '인도에서 팔리는 위스키의 90% 넘게가 미국이나 유럽의 기준에 못 미친다는 업계의 추정도 있음.') + box('인도와 스카치', '2025년 스카치를 가장 많이 사 간 나라도 인도. 한 해 2억 2천만 병.') + '</div></section>')
    o.append(sec('02', 'map', '남쪽의 두 곳, 북쪽의 두 곳', '남쪽에는 해발 900 m 고원의 <b>암룻</b>과 바닷가 고아의 <b>폴 존</b>, 북쪽에는 히말라야 쪽의 <b>람푸르와 인드리</b>. 네 곳 모두 알코올은 덜 나와도 맛이 풍부하다는 여섯줄보리로 빚음. 더위에 빨리 익어 대개 4~6년이면 병에.'))
    m = pinmap('india', pins, C, '인도 싱글 몰트 증류소 지도. 1 암룻, 2 폴 존, 3 람푸르, 4 인드리.', focus=('IND',),
               fills={'Karnataka': tint(AM, .28), 'Goa': tint(PJ, .5), 'Uttar Pradesh': tint(RP, .24), 'Haryana': tint(IDR, .34)},
               labels=[(76.3, 14.7, '카르나타카', 14, AM), (81.2, 26.7, '우타르프라데시', 14, RP), (73.6, 28.4, '하리아나', 14, IDR), (72.6, 13.6, '고아', 14, PJ)])
    side = numlist([(1, C, pn('amrut'), '벵갈루루 · 첫 싱글 몰트 2004'), (2, C, pn('pauljohn'), '고아 쿤콜림 · 2012'), (3, C, pn('rampur'), '우타르프라데시 · 2016'), (4, C, pn('indri'), '하리아나 · 2021')])
    side += ('<div class="wk-side">' + box('욕심 많은 천사', '통에서 해마다 날아가는 술이 폴 존은 8%, 암룻은 15%쯤이라는 것이 두 회사의 말. 스코틀랜드는 2% 남짓. 오래 둘수록 남는 술이 없으니 8년을 넘기는 병이 드묾.') + '</div>')
    o.append(chart('싱글 몰트 증류소 네 곳', mapbox(m, side, cls='mid'), '이름을 누르면 설명 창', '점은 읍내의 대략 위치. 국경은 Natural Earth 자료 그대로.'))
    o.append('</section>')
    o.append(sec('03', 'amrut', '암룻', '인도 싱글 몰트를 처음 알린 증류소. 2004년 첫 술을 인도가 아니라 가장 까다로운 시장, <b>스코틀랜드 글래스고</b>에서 선보임. 영국에서 경영학을 배우던 암룻 집안의 락싯 자그달레가 인도 음식점 85곳에서 작은 병을 맛보인 것이 시작. 이름을 가린 시음에서 스페이사이드 술로 아는 사람이 나올 만큼 인정받고, 그 이름으로 2010년 고국에 돌아옴. 보리와 통을 섞는 실험이 개성.'))
    o.append(shelf(AMRUT, AM) + '</section>')
    o.append(sec('04', 'pauljohn', '폴 존', '당밀로 큰 회사가 2006년 싱글 몰트로 눈을 돌린 증류소. 통은 거의 버번 통 하나로 두고 <b>피트의 양</b>만 바꾸니, 나란히 마시면 연기의 차이가 보임.'))
    o.append(shelf(PAUL, PJ) + '</section>')
    o.append(sec('05', 'north', '람푸르와 인드리', '버번 통으로 바탕을 잡고 와인 통과 셰리 통으로 마무리해, 통에서 개성을 찾는 북쪽의 두 이름.'))
    o.append(shelf(NORTH, RP) + '</section>')
    return page('india', title='인도 위스키', h1='여섯줄보리와 욕심 많은 천사<br><em>인도</em>',
                sub='세계에서 위스키를 가장 많이 마시는 시장에서 2004년에야 시작한 싱글 몰트. 암룻, 폴 존, 람푸르, 인드리의 <b>열다섯 병</b>과, 당밀로 만드는 인도 "위스키"의 속사정.',
                facts=[('2004', '년', '암룻이 글래스고에서 첫 싱글 몰트'), ('8~15', '%', '한 해에 통에서 날아가는 술'), ('4~6', '년', '보통의 숙성'), ('4', '곳', '이 페이지의 증류소')],
                toc=[('molasses', '당밀 위스키', INK3), ('map', '지도와 기후', C), ('amrut', '암룻', AM), ('pauljohn', '폴 존', PJ), ('north', '람푸르 · 인드리', RP)],
                body=''.join(o), sources=EXTRA + srcs_of(AMRUT, PAUL, NORTH),
                search='인도 위스키 나라별 페이지. 암룻(싱글 몰트, 퓨전, 피티드, 스펙트럼, 그리디 에인절스), 폴 존(니르바나, 브릴리언스, 에디티드, 볼드, 클래식), 람푸르(셀렉트, 더블 캐스크, 아사바), 인드리(트리니, 디왈리 컬렉터스 에디션), 여섯줄보리, 천사의 몫, 당밀로 만든 인도 위스키와 EU 규정, FSSAI 정의.')
