"""세계 맥주 그룹 열 곳이 파는 맥주. 맥주의 세계 「누가 세계의 맥주를 만드나」에서 회사 이름을 누르면 뜨는 창.

2026-12-23에 회사 공시와 브랜드 쪽, 기사로 대조. 브랜드는 자주 사고팔리므로 고칠 때 주인과 나라를 다시 확인.
  world  여러 나라에서 파는 맥주. (이름, BRANDS의 키나 None)
  local  나라마다 파는 맥주. (나라, 이름들)
  other  이름은 보이지만 주인이나 파는 곳이 다른 맥주
  korea  한국에서 살 수 있는 것과 파는 회사
  src    (제목, 주소)"""

INFO = {
    'AB InBev': dict(
        mono='AB', home='벨기에 뢰번',
        world=[('버드와이저', 'budweiser'), ('코로나', 'corona'), ('스텔라 아르투아', 'stella'), ('미켈롭 울트라', None), ('호가든', 'hoegaarden'), ('레페', 'leffe'), ('벡스', None)],
        local=[('미국', '버드 라이트, 부시 라이트'), ('멕시코', '모델로 에스페시알, 파시피코, 빅토리아'), ('브라질', '브라마, 스콜, 안타르치카'), ('콜롬비아', '아길라'), ('아르헨티나', '킬메스'), ('남아공', '캐슬 라거, 캐슬 라이트, 카링 블랙 라벨'),
               ('벨기에', '주필러'), ('독일', '슈파텐, 프란치스카너, 뢰벤브로이, 디벨스'), ('중국', '하얼빈(哈尔滨), 세드린(雪津)'), ('한국', '카스, 한맥, 필굿(오비맥주)')],
        other=['<b>코로나</b>와 모델로의 미국 판권은 컨스텔레이션 브랜즈', '<b>호주</b>의 버드와이저, 스텔라, 코로나는 2020년 호주 사업을 팔 때 다른 회사에 영구 사용권을 줌'],
        korea='오비맥주: 카스, 한맥, 필굿, 버드와이저, 호가든, 스텔라, 코로나, 미켈롭 울트라, 하얼빈, 레페, 구스아일랜드. 일본 맥주 산토리도 유통',
        src=[('AB InBev 2025년 실적 발표', 'https://www.businesswire.com/news/home/20260211688662/en'), ('AB InBev 브랜드 목록(위키백과)', 'https://en.wikipedia.org/wiki/AB_InBev_brands'), ('오비맥주 기업·브랜드 FAQ', 'https://ob.co.kr/about/faq.php')]),
    'Heineken': dict(
        mono='H', home='네덜란드 암스테르담',
        world=[('하이네켄', 'heineken'), ('암스텔', None), ('타이거', None), ('데스페라도스', None), ('솔', None), ('비라 모레티', None), ('에델바이스', None)],
        local=[('스페인', '크루스캄포'), ('포르투갈', '사그레스'), ('폴란드', '지비에츠'), ('멕시코', '테카테, 도스 에키스, 인디오, 카르타 블랑카'), ('브라질', '아이젠반'), ('코스타리카', '임페리알(2026년 1월 인수 마침)'), ('베트남', '라루'), ('인도네시아', '빈탕'),
               ('인도', '킹피셔(2021년 대주주가 됨)'), ('나미비아', '빈트후크'), ('에티오피아', '하라르, 베델레')],
        other=['<b>중국의 하이네켄</b>은 CR 맥주가 상표를 빌려 판매. 하이네켄은 그 모회사 지분 40% 보유', '<b>파울라너</b>는 지분 30%'],
        korea='하이네켄코리아: 하이네켄, 타이거, 에델바이스, 설화(중국 CR 맥주, 2025년 4월 발표), 파울라너(2026년 1월부터)',
        src=[('하이네켄, 국제 브랜드', 'https://www.theheinekencompany.com/our-brands/international-brands'), ('하이네켄 2025년 실적 발표', 'https://www.theheinekencompany.com/sites/heineken-corp/files/2026-02/heinekenn.v.2025fypressrelease_final.pdf'),
             ('유로뉴스, 하이네켄과 CR 맥주의 제휴(2018)', 'https://www.euronews.com/2018/08/03/heineken-enters-deal-with-china-resources-enterprise-and-china-resources-beer'), ('Brewbound, 인도 유나이티드 브루어리스 대주주(2021)', 'https://www.brewbound.com/news/heineken-becomes-majority-shareholder-of-indias-united-breweries-limited'),
             ('아시아경제, 하이네켄코리아 설화맥주 유통(2025.4)', 'https://view.asiae.co.kr/en/article/2025041008461514052'), ('더팀스, 하이네켄코리아 파울라너 유통(2026.1)', 'https://www.theteams.kr/news/detail/5061')]),
    'CR Snow': dict(
        mono='雪', lt='중국 안의 이름들', ot='다른 회사의 상표', home='중국. 화룬맥주(华润啤酒)',
        world=[('쉐화(雪花)', 'snow')],
        local=[('쉐화 계열', '용촹톈야(勇闯天涯), 용촹톈야 superX, 쉐화 춘성(纯生), 마얼쓰뤼(马尔斯绿), 롄푸(脸谱), 리(醴)'), ('다른 이름', '라오쉐(老雪), 컨스쓰(垦十四)'), ('지역 맥주', '시후(西湖), 황산(黄山)')],
        other=['<b>하이네켄</b>과 <b>암스텔</b>(중국 이름 红爵)은 하이네켄의 상표를 빌려 중국에서 판매. 2025년 하이네켄 판매는 약 20% 증가'],
        korea='하이네켄코리아가 설화맥주를 독점 유통(2025년 4월 발표)',
        src=[('화룬맥주 2025년 실적 공시', 'https://www1.hkexnews.hk/listedco/listconews/sehk/2026/0323/2026032300265.pdf'), ('시나재경, 화룬맥주 2025년 브랜드 정리', 'https://t.cj.sina.com.cn/articles/view/3273883705/c323803900101pwrg')]),
    'Carlsberg': dict(
        mono='C', home='덴마크 코펜하겐',
        world=[('칼스버그', 'carlsberg'), ('투보그', None), ('1664 블랑', 'k1664'), ('그림버겐', None), ('브루클린', None)],
        local=[('덴마크', '야콥센'), ('스웨덴', '팔콘, 프립스'), ('노르웨이', '링네스'), ('핀란드', '코프, 카르후'), ('프랑스', '크로넨버그'), ('스위스', '펠트슐뢰스헨'), ('독일', '홀스텐, 아스트라'), ('폴란드', '오코침'), ('영국', '테틀리, 홉고블린'), ('포르투갈', '수페르 복'),
               ('그리스', '미토스'), ('중국', '우쑤(乌苏), 충칭(重庆)'), ('라오스', '비어라오'), ('베트남', '후다, 할리다'), ('캄보디아', '앙코르'), ('네팔', '고르카')],
        other=['1664 블랑, 그림버겐, 브루클린은 회사가 꼽은 나라에서만 판매. 나라마다 파는 회사가 다를 수 있음', '<b>영국의 산미겔</b> 판매권은 2025년 1월 1일에 끝남'],
        korea='칼스버그코리아: 칼스버그(2023년부터 직접 판매), 코너스 스타우트 포터(2026년 9월). 1664는 하이트진로',
        src=[('칼스버그 그룹 소개 자료: 나라별 브랜드', 'https://www.carlsberggroup.com/media/tiyoiqz0/carlsberg-ir-corporate-presentation.pdf'), ('칼스버그 브루어리스 2025년 연차보고서', 'https://www.carlsberggroup.com/media/54biax2j/carlsberg-breweries-group_2025-annual-report.pdf'),
             ('아주경제, 칼스버그 한국 법인과 골든블루 계약 종료(2023.3)', 'https://www.ajunews.com/view/20230328155320242'), ('브릿지경제, 칼스버그코리아 코너스 스타우트 포터(2026.9)', 'https://www.viva100.com/article/20260904500392')]),
    'Molson Coors': dict(
        mono='MC', home='미국과 캐나다',
        world=[('쿠어스', None), ('밀러', None), ('블루문', 'bluemoon'), ('마드리', None), ('스타로프라멘', None)],
        local=[('미국', '쿠어스 라이트, 쿠어스 뱅큇, 밀러 라이트, 밀러 하이라이프, 키스톤 라이트'), ('캐나다', '몰슨 캐네디언'), ('영국', '카링'), ('체코', '스타로프라멘, 오스트라바르'), ('크로아티아', '오주이스코'), ('세르비아', '옐렌'), ('루마니아', '베르겐비어'), ('헝가리', '보르쇼디')],
        other=['<b>페로니</b>는 아사히의 맥주. 몰슨 쿠어스는 미국 등에서 대신 판매', '<b>벡스, 코로나 엑스트라, 뢰벤브로이</b>도 AB 인베브의 상표를 빌려 일부 나라에서 판매'],
        korea='밀러 제뉴인 드래프트는 하이트진로(2026년 4월부터), 블루문은 무학(2025년 11월부터). 쿠어스의 지금 유통사는 확인하지 못함',
        src=[('몰슨 쿠어스, 브랜드 목록', 'https://www.molsoncoors.com/node/341'), ('몰슨 쿠어스 2025년 연차보고서(10-K)', 'https://fortune.com/company-assets/901/quartr/annual-report-10-k-d4fec-2026-02-18-09-12-17.pdf'),
             ('폴리뉴스, 하이트진로 밀러 유통(2026.4)', 'https://www.polinews.co.kr/news/articleView.html?idxno=727189'), ('뉴시스, 무학 블루문 수입(2025.10)', 'https://www.newsis.com/view/NISX20251031_0003385909')]),
    'Tsingtao': dict(
        mono='青', lt='중국 안의 이름들', home='중국 칭다오',
        world=[('칭다오', 'tsingtao')],
        local=[('칭다오', '징뎬(经典, 클래식), 춘성(纯生, 생맥주), 바이피(白啤, 밀맥주), 위안장(精品原浆), 아오구터(奥古特)'), ('라오산', '崂山. 2025년 판매 약 315만 kL로 칭다오 이름 449만 kL의 다음')],
        other=[],
        korea='비어케이가 수입. 칭다오만 확인',
        src=[('시나재경, 칭다오맥주 2025년 브랜드별 판매', 'https://cj.sina.com.cn/articles/view/1211831755/483b15cb00101eclq')]),
    'Asahi': dict(
        mono='As', home='일본 도쿄',
        world=[('아사히 수퍼드라이', 'asahi'), ('페로니 나스트로 아주로', None), ('필스너 우르켈', 'urquell'), ('코젤', None), ('그롤쉬', None)],
        local=[('일본', '아사히 생맥주'), ('체코', '감브리누스, 라데가스트'), ('폴란드', '티스키에, 레흐, 주브르'), ('헝가리', '드레허'), ('루마니아', '우르수스, 티미쇼레아나'), ('슬로바키아', '샤리시'), ('영국', '런던 프라이드'), ('호주', '빅토리아 비터, 칼튼 드라우트, 그레이트 노던')],
        other=['유럽 맥주는 2016~2017년 AB 인베브에서 사들인 것', '<b>터스커</b>를 만드는 동아프리카 맥주 회사는 디아지오에서 사기로 했지만 마무리가 2027년 상반기로 미뤄짐'],
        korea='롯데아사히주류: 수퍼드라이. 필스너 우르켈과 코젤은 에이이브랜드코리아가 2026년 12월 31일 판매 종료 예정',
        src=[('아사히 그룹, 브랜드', 'https://www.asahigroup-holdings.com/en/brands/'), ('아사히 인터내셔널, 나라별 브랜드', 'https://www.asahiinternational.com/brands'), ('포천, 아사히의 유럽 맥주 인수(2016)', 'https://fortune.com/2016/12/13/asahi-ab-inbev-beer-deal/')]),
    'Diageo': dict(
        mono='D', home='영국 런던. 위스키와 보드카가 주력',
        world=[('기네스', 'guinness'), ('기네스 0.0', None), ('킬케니', None)],
        local=[('아일랜드', '스미딕스, 하프, 록쇼어'), ('케냐', '터스커(지분 65%의 동아프리카 맥주 회사)')],
        other=['<b>케냐 회사</b>는 2025년 12월 아사히에 팔기로 했고, 법원 다툼으로 마무리가 2027년 상반기로 미뤄짐', '<b>나이지리아와 가나</b>의 기네스 회사는 이미 매각. 기네스 상표는 계속 디아지오의 것'],
        korea='디아지오코리아: 기네스',
        src=[('디아지오, 맥주 브랜드', 'https://www.diageo.com/en/our-brands/beer'), ('디아지오, 킬데어 새 양조장(2026)', 'https://www.diageo.com/en/news-and-media/press-releases/2026/diageo-opens-littleconnell-brewery-reinforcing-near-euro-1-billion-commitment-to-ireland'),
             ('디아지오, 동아프리카 회사 매각 계약(2025.12)', 'https://www.diageo.com/en/news-and-media/press-releases/2025/diageo-enters-into-agreement-to-sell-its-shareholding-in-eabl-to-asahi-group-holdings-ltd'), ('Just Drinks, 매각 마무리 연기(2026.12.22)', 'https://www.just-drinks.com/news/completion-of-diageo-asahi-kenya-deal-delayed/'),
             ('디아지오, 기네스 가나 매각(2025)', 'https://www.diageo.com/en/news-and-media/press-releases/2025/diageo-plc-sells-its-shareholding-in-guinness-ghana-breweries-plc-to-castel-group-for-81-million'), ('디아지오, 기네스 나이지리아 매각(2024)', 'https://www.diageo.com/en/news-and-media/press-releases/2024/diageo-completes-sale-of-its-shareholding-in-guinness-nigeria-plc-to-tolaram')]),
    'Kirin': dict(
        mono='Ki', home='일본 도쿄',
        world=[('기린 이치방시보리', None)],
        local=[('일본', '기린 라거, 클래식 라거, 하레카제(晴れ風), 굿 에일, 하트랜드, 스프링 밸리'), ('발포주류', '혼키린, 단레이, 노도고시'), ('호주', 'XXXX, 투이스, 한, 리틀 크리처스'), ('뉴질랜드', '스타인라거, 스파이츠, 맥스'), ('미국', '뉴 벨지움(팻 타이어)')],
        other=['<b>산미겔</b>은 필리핀 산미겔 맥주 회사의 것. 기린은 지분 약 48% 보유', '일본 술집용 생맥주로 <b>하이네켄과 기네스</b>도 판매'],
        korea='하이트진로: 이치방시보리. 캔은 2026년 10월부터 <a href="origin.html#kirin">전주공장에서 생산</a>',
        src=[('기린홀딩스 팩트북 2026', 'https://www.kirinholdings.com/en/investors/files/pdf/factbook_2026.pdf'), ('기린, 업소용 생맥주 목록', 'https://www.kirin.co.jp/alcohol/beer/taruzumenama/ryointen/linup_i.html'), ('라이언, 호주', 'https://lionco.com/who-we-are/what-we-do/lion-australia'), ('라이언, 뉴질랜드', 'https://lionco.com/who-we-are/what-we-do/lion-new-zealand'),
             ('포천, 뉴 벨지움 인수(2019)', 'https://fortune.com/2019/11/20/new-belgium-brewing-lion-kirin-sale-craft-beer/')]),
    'HiteJinro': dict(
        mono='HJ', lt='맥주의 갈래', ot='만들거나 들여오는 다른 회사 맥주', home='한국 서울',
        world=[('테라', 'terra'), ('켈리', None), ('하이트', None)],
        local=[('테라', '테라(2019), 테라 라이트(2024)'), ('올몰트', '켈리(2023)'), ('흑맥주', '스타우트(1991, 2024년 말 새 포장)'), ('발포주', '필라이트(2017), 필라이트 후레쉬, 필라이트 클리어'), ('단종', '맥스(2006~2023)')],
        other=['<b>기린 이치방 캔</b>은 기린의 허락을 받아 전주공장에서 생산', '<b>1664 블랑</b>(칼스버그)과 <b>밀러 제뉴인 드래프트</b>(몰슨 쿠어스, 2026년 4월부터)는 수입해 판매'],
        korea='',
        src=[('시대, 테라와 켈리(2026.9)', 'https://www.sidae.com/article/2026091014202267602'), ('뉴스투데이, 필라이트 29억 캔(2026.11)', 'https://news2day.co.kr/article/20261123500195'), ('디자인 컴퍼스, 스타우트 새 포장(2024.12)', 'https://designcompass.org/2024/12/30/2024-stout-renewal/'), ('쿠키뉴스, 맥스 단종(2023.6)', 'https://www.kukinews.com/article/view/kuk202306140020')]),
}
