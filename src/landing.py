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

MAIL = 'skda0228@naver.com'
NOTE = [        # 맨 윗줄 「일러두기」. 방문한 분께 드리는 인사라 이 글만 존댓말
    '저는 술을 사랑하는 사람입니다. 한때 온 세상 술을 다 맛보겠다고 마음먹었지만, 이제는 신체적 한계를 느껴 술을 통해 역사적 지식으로 넓혀 가는 도전으로 방향을 바꾸었습니다.',
    '이 사이트는 그런 개인적인 관심과 즐거움으로 만들었습니다. 술의 세계는 너무나 넓고 방대한데 제 배움은 아직 얕아, 전문가께서 보시기에 틀리거나 부족한 내용이 많을 수 있습니다. 너그러이 봐 주시고, 언제든 연락하여 가르쳐 주시면 감사한 마음으로 배우고 고치겠습니다.',
]


def build():
    o = []
    for i, (k, n, href, sc) in enumerate(skin.CHAPS):
        img = ((skin.photos.hero(sc, '') or f'<img class="scene" src="img/{sc}.svg" alt="" width="1200" height="420">') if k == 'sul' else skin.thumb(sc, ''))
        o.append(f'<a class="land{" first" if k == "sul" else ""}" href="{href}">{img}<em>{i + 1:02d}</em><strong>{n}</strong><span>{LINES[k]}</span></a>')
    body = f'<main class="wrap home"><div class="lands">{"".join(o)}</div></main>'
    ja = '<span class="ja"><b lang="ja">酔っ払って</b> <span lang="ja">よっぱらって</span>, 일본어로 ‘술에 취해서’. 酔っ払う(술에 취하다)의 연결형</span>'
    return skin.shell(title=TITLE, search=SEARCH, path='index.html', pc='#A4492E', sky=skin.scenes.S['home'][0], up='', crumb='주류학개론', h1=skin.YO,
                      sub=f'SK님과 함께하는 알콜여행~!{ja}', scene='<div class="strip" role="img" aria-label="병과 잔을 한 줄로 세운 그림"></div>',
                      body=body, note='<button type="button" class="note-b" data-pop="note" aria-haspopup="dialog">일러두기</button>',
                      pops=('<template id="pop-note"><div class="dlg-t"><h3>일러두기</h3></div>' + ''.join(f'<p class="kw">{x}</p>' for x in NOTE)
                            + f'<p><a class="mail" href="mailto:{MAIL}">{MAIL}</a></p></template>'),
                      foot='그림은 모두 직접 그린 그래픽. 어느 회사의 로고도 사용하지 않음.', cur='')
