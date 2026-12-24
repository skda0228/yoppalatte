"""욧빠라테 첫 화면. 생김새는 skin.py의 틀과 skin.css의 .home."""
import skin

TITLE = '욧빠라테 — 술이란 무엇인가, 맥주저장창고, 와인의 세계, 위스키의 풍미, 니혼슈와 본격소주, 바이주?백주?빼갈?, 열대의 술, 한국 전통주, 보드카 전쟁, 브랜디와 코냑, 진과 리큐르'
SEARCH = ('욧빠라테(SK YOPPALATTE LAB)의 첫 화면. 첫 번째 주제 술이란 무엇인가, 그 아래 맥주저장창고, 와인의 세계, 위스키의 풍미, 니혼슈와 본격소주, 바이주?백주?빼갈?, 열대의 술, '
          '한국 전통주, 보드카 전쟁, 브랜디와 코냑, 진과 리큐르로 들어가는 카드 배치. 욧빠라테는 일본어 酔っ払って(술에 취해서)에서 온 이름. 술 지식 사이트의 대문, 시작 페이지.')
LINES = {       # 카드 한 줄
    'sul': '당을 효모가 알코올로. 곡식·과일·풀 세 줄기에 25가지 술을 단, 거꾸로 선 나무',
    'beer': '세 갈래 14개 스타일과 한일 계보도',
    'wine': '품종과 산지, 나라별 여덟 쪽',
    'whisky': '곡물에서 병까지, 나라별 여덟 쪽',
    'nihonshu': '같은 코지에서 갈라진 일본의 두 술',
    'baijiu': '열두 향형으로 나뉘는 중국의 증류주',
    'rum': '사탕수수의 럼, 용설란의 테킬라',
    'jeontongju': '누룩으로 빚는 막걸리, 약주, 소주',
    'vodka': '무엇으로 만들어야 보드카인가',
    'brandy': '과실의 증류주와 샤랑트의 이름',
    'gin': '노간주의 향과 단맛의 문턱',
}

# 맨 위의 술잔 두 가지. 자바스크립트가 꺼져 있으면 d2
TOP = ('<div class="drinks d2" role="img" aria-label="맥주부터 진까지, 열한 가지 술을 잔에 담아 한 줄로 놓은 이미지"><i></i><small>AI 이미지</small></div>'
       '<div class="drinks d1" role="img" aria-label="빈 유리잔 열네 개를 한 줄로 세운 사진"><i></i></div>')
# 그리기 전에 고름: 첫 방문은 2, 그 뒤로는 지난번과 반대. 뒤로 가기로 돌아오면 보던 것 그대로. 저장이 막혀 있으면 무작위
PICK = ("<script>(function(){var v;try{var k='yop-top',o=localStorage.getItem(k),n=performance.getEntriesByType('navigation')[0];"
        "v=o&&n&&n.type=='back_forward'?o:o=='2'?'1':'2';localStorage.setItem(k,v)}catch(e){v=Math.random()<.5?'1':'2'}"
        "if(v=='1')document.documentElement.classList.add('t1')})()</script>")


def build():
    o = []
    for i, (k, n, href, sc) in enumerate(skin.CHAPS):
        img = ((skin.photos.first(sc, '') or f'<img class="scene" src="img/{sc}.svg" alt="" width="1200" height="420">') if k == 'sul' else skin.thumb(sc, ''))
        o.append(f'<a class="land{" first" if k == "sul" else ""}" href="{href}">{img}<em>{i + 1:02d}</em><strong>{n}</strong><span>{LINES[k]}</span></a>')
    body = f'<main class="wrap home"><div class="lands">{"".join(o)}</div></main>'
    ja = '<span class="ja"><b lang="ja">酔っ払って</b> <span lang="ja">よっぱらって</span>, 일본어로 ‘술에 취해서’. 酔っ払う(술에 취하다)의 연결형</span>'
    page = skin.shell(title=TITLE, search=SEARCH, path='index.html', pc='#A4492E', sky='#F3EBDE', up='', crumb='', h1=skin.YO,
                      sub=f'SK님과 함께하는 알콜여행~!{ja}', scene=TOP,
                      body=body, foot='맨 위의 술잔은 들어갈 때마다 실제 사진과 AI 이미지가 번갈아 나옴. 그 밖에 그림은 모두 직접 그린 그래픽. 어느 회사의 로고도 사용하지 않음.', cur='')
    assert page.count('</head>') == 1
    return page.replace('</head>', PICK + '</head>')
