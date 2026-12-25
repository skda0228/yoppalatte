"""gather.py가 쓰는 이름과 예외. (쪽, 묶음의 첫 창 이름)으로 찾음"""
# 짧아도 창을 따로 두는 묶음: 지도의 증류소와 산지처럼 그림과 병, 와인이 함께 있는 창
KEEP = {('beer/index.html', '바이엔슈테판'), ('beer/index.html', '호가든'), ('beer/index.html', '쾰쉬 (쾰른)'),
        ('whisky/scotland.html', '라프로익'), ('whisky/ireland.html', '미들턴'), ('whisky/usa.html', '짐 빔'), ('whisky/japan.html', '야마자키'),
        ('whisky/india.html', '암룻'), ('whisky/korea.html', '기원 위스키 증류소'), ('whisky/others.html', '크라운 로열'),
        ('jeontongju/index.html', '문배주'), ('gin/index.html', '베일리스'), ('gin/index.html', '샤르트뢰즈'),
        ('wine/italy.html', '피에몬테'), ('wine/spain.html', '리오하'), ('wine/usa.html', '샤토 몬텔레나 1973'), ('wine/usa.html', '스택스 립 와인 셀라 1973'), ('wine/usa.html', '릿지 몬테 벨로 1971')}
MERGE = set()                 # 길어도 모으는 묶음
# 모음 창의 이름. 없으면 바로 위의 제목
TITLE = {
    ('beer/genealogy.html', '1870 스프링 밸리 브루어리'): '일본 맥주의 갈림길 열여섯',
    ('beer/genealogy.html', '1933.08 조선맥주(주)'): '한국 맥주의 갈림길 열여덟',
    ('nihonshu/index.html', '정미'): '니혼슈를 빚는 여덟 걸음',
    ('nihonshu/index.html', '원료 찌기'): '본격소주를 빚는 순서',
    ('baijiu/index.html', '마오타이茅台'): '지도의 술 스무 가지',
    ('rum/index.html', '모히토'): '럼과 테킬라의 칵테일 아홉 잔',
    ('jeontongju/index.html', '누룩 띄우기'): '누룩에서 거르기까지 다섯 걸음',
    ('jeontongju/index.html', '고장 안에서만'): '막걸리의 60년: 묶였다가 풀린 길',
    ('jeontongju/index.html', '『태종실록』의 약주'): '약주라는 이름의 600년',
    ('jeontongju/index.html', '씨앗'): '약주와 니혼슈, 여덟 가지 견줌',
    ('jeontongju/index.html', '청명주'): '달력에 얹은 우리 술',
    ('jeontongju/index.html', '『음선정요』의 아랄길'): '소주의 600년',
    ('jeontongju/index.html', '조선의 금주령'): '집술이 사라졌다 돌아오기까지',
    ('jeontongju/index.html', '무형유산 보유자의 술'): '법이 말하는 전통주 세 갈래',
    ('vodka/index.html', '모스크바 뮬'): '보드카 칵테일 네 잔',
    ('brandy/index.html', '사이드카'): '브랜디 칵테일 네 잔',
    ('gin/index.html', '네그로니'): '진과 리큐르의 칵테일 여덟 잔',
    ('wine/index.html', '카베르네 소비뇽'): '먼저 익힐 열두 품종',
    ('wine/france.html', '아침 안개, 오후 햇볕'): '귀부 와인이 되는 여섯 걸음',
    ('wine/usa.html', '채점표 소동'): '1976년 파리, 그 뒤의 이야기',
}
# 나란한 작은 도표 단추를 한 단추로: 쪽 → [(단추 이름의 앞머리들, 새 이름, 작은 글)]
FIGS = {
    'whisky/index.html': [(('통에 담는 몫', '어느 도수에서', '흘려보내는', '하트를'), '컷을 숫자로', '담는 몫, 시작 도수, 초류와 하트의 시간')],
    'wine/index.html': [(('생산량', '소비량', '포도밭 면적', '수출액'), '나라별 순위 넷', '생산, 소비, 포도밭, 수출액'),
                        (('세계 소비량의', '주요 소비국의'), '소비의 6년', '세계 전체와 주요 나라'),
                        (('이웃 나라와', '수입액', '레드에서'), '한국의 와인, 숫자로', '이웃 나라, 수입액, 레드와 화이트')],
    'vodka/index.html': [(('미국 증류주 매출', '보드카를 가장 많이'), '보드카가 팔리는 곳', '미국 안의 자리와 나라별 순위'),
                         (('폴란드: 약', '러시아: 열고'), '폴란드와 러시아의 연표', '약에서 술로, 열고 닫은 전매')],
    'brandy/index.html': [(('북미는', '코냑 수출에서'), '코냑은 어디로 팔리나', '병 수와 금액')],
    'wine/france.html': [(('산지 권역별', '가장 넓게 심은 품'), '프랑스의 포도밭, 숫자로', '권역과 품종')],
    'wine/oceania.html': [(('수출량', '수출액'), '나라별 수출량과 수출액', '')],
    'wine/others.html': [(('많이 심은 품종', '청포도와'), '독일의 품종', '많이 심은 순서와 색')],
    'wine/usa.html': [(('가장 넓게 심은', '가장 많이 거두는'), '캘리포니아의 품종, 숫자로', '심은 넓이와 거둔 양')],
}

# 짧아도 창으로 남길 것
FOLD = {'wine/index.html': ('소비의 6년',)}

# 길어도 본문에 펼칠 것
OPEN = {'wine/index.html': ('여덟 나라 견주기',)}
