"""욧빠라테 첫 화면. 생김새는 skin.py의 틀과 skin.css의 .home. 제목 위의 「SK생각」 단추는 sk_thoughts.py."""
import skin, sk_thoughts

TITLE = '욧빠라테 — 술이란 무엇인가, 맥주저장창고, 와인의 세계, 위스키의 풍미, 니혼슈와 본격소주, 바이주?백주?빼갈?, 열대의 술, 한국 전통주, 보드카 전쟁, 브랜디와 코냑, 진과 리큐르'
SEARCH = ('욧빠라테(SK YOPPALATTE LAB)의 첫 화면. 첫 번째 주제 술이란 무엇인가, 그 아래 맥주저장창고, 와인의 세계, 위스키의 풍미, 니혼슈와 본격소주, 바이주?백주?빼갈?, 열대의 술, '
          '한국 전통주, 보드카 전쟁, 브랜디와 코냑, 진과 리큐르로 들어가는 카드 배치. 욧빠라테는 일본어 酔っ払って(술에 취해서)에서 온 이름. 술 지식 사이트의 대문, 시작 페이지.')
LINES = {       # 카드 한 줄
    'sul': '당을 효모가 알코올로. 곡식·과일·풀 세 줄기에 25가지 술을 단, 거꾸로 선 나무',
    'beer': '세 갈래 14개 스타일과 한일 계보도',
    'wine': '품종과 산지, 나라별 여덟 쪽',
    'whisky': '곡물에서 병까지, 나라별 여덟 쪽',
    'nihonshu': '코지로 빚는 일본의 두 술 <span lang="ja">日本酒・本格焼酎</span>',
    'baijiu': '열두 향형으로 나뉘는 중국의 증류주',
    'rum': '사탕수수의 럼, 용설란의 테킬라',
    'jeontongju': '누룩으로 빚는 막걸리, 약주, 소주',
    'vodka': '무엇으로 만들어야 보드카인가',
    'brandy': '과실의 증류주와 샤랑트의 이름',
    'gin': '노간주의 향과 단맛의 문턱',
}

# 맨 위의 유리잔 한 줄. 저작자 표기는 photos.glasses()
TOP = '<div class="drinks" role="img" aria-label="보르도잔, 샴페인잔, 브랜디잔 등 빈 유리잔 열여섯 개를 한 줄로 세운 사진"><i></i></div>'


# 큰 제목 위의 한 줄: 영상 링크. 그 옆이 SK생각 단추
YT = ('<a class="yt" href="https://youtube.com/shorts/kBuohmuHwgQ" target="_blank" rel="noopener"><svg viewBox="0 0 20 14" aria-hidden="true"><rect width="20" height="14" rx="4" fill="#D98873"/><path d="M8,4l5,3l-5,3z" fill="#fff"/></svg>'
      '유튜브 「술의 세계」 쇼츠 보기</a>')
YT_CSS = ('.hero .crumb{margin-bottom:0}.crumb .yt{padding:0 6px;white-space:nowrap;font-size:var(--t1);line-height:1.6;color:var(--ink2)}'
          '.yt svg{display:inline-block;width:18px;height:13px;margin-right:6px;vertical-align:-2px}')


def build():
    o = []
    for i, (k, n, href, sc) in enumerate(skin.CHAPS):
        img = ((skin.photos.first(sc, '') or f'<img class="scene" src="img/{sc}.svg" alt="" width="1200" height="420">') if k == 'sul' else skin.thumb(sc, ''))
        o.append(f'<a class="land{" first" if k == "sul" else ""}" href="{href}">{img}<em>{i + 1:02d}</em><strong>{n}</strong><span>{LINES[k]}</span></a>')
    body = f'<main class="wrap home"><div class="lands">{"".join(o)}</div></main>'
    ja = '<span class="ja"><b lang="ja">酔っ払って</b> <span lang="ja">よっぱらって</span>, 일본어로 ‘술에 취해서’. 酔っ払う(술에 취하다)의 연결형</span>'
    return skin.shell(title=TITLE, search=SEARCH, path='index.html', pc='#A4492E', sky='#F3EBDE', up='', crumb=YT + sk_thoughts.BUTTON, h1=skin.YO,
                      sub=f'SK님과 함께하는 알콜여행~!{ja}', scene=TOP, extra_css=YT_CSS + sk_thoughts.BUTTON_CSS,
                      body=body, foot='그림은 모두 직접 그린 그래픽. 어느 회사의 로고도 사용하지 않음.', cur='')
