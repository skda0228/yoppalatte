"""SK생각: 술에 대한 SK님의 생각을 이어 싣는 자리.

새 글 넣기: 아래 POSTS의 맨 위에 dict 하나를 더하고 python3 src/build.py
  date   '2026-12-29' 꼴. 그 글의 주소(sk/index.html#d2026-12-29)도 여기서 정해지므로 게시한 뒤에는 바꾸지 않음.
         같은 날 두 편이면 뒤에 -2를 붙임('2026-12-29-2')
  title  제목 한 줄
  text   문단 목록. 한 문단이 문자열 하나
  see    (없어도 됨) 함께 볼 곳. (이름, 사이트 맨 위에서 본 주소)
대문에는 제목 위의 한 줄에 「SK생각」 단추(BUTTON)만 걸림. 누르면 sk/index.html: 맨 위의 글은 펴져 있고 지난 글은 제목 한 줄씩.
문체: 이 연재만 일기 형태. 혼잣말하듯 「~다」로 맺고, 없던 일이나 감정은 지어내지 않음. 사이트의 다른 글은 짧은 명사형."""
import re

POSTS = [
    dict(date='2026-12-29', title='우리 술은 아직 입맛을 찾는 중',
         text=['그간 위스키에서는 셰리 캐스크가 꽤 많은 인기를 얻어 왔다. 그런데 들여다보면 마지막에만 셰리 통을 거친 셰리 피니시가 많다. 그래도 셰리라는 이름 하나에 사람들이 끌리고, 그 술이 다르게 보인다. 이름의 힘이다.',
               '생각해 보면 셰리 통이야 예전부터 썼어도, 피니시는 그리 오래된 일이 아니다. 발베니가 1980년대에 처음 시험해 보고, 90년대에 본격적으로 상업화한 걸로 안다. 전통처럼 보이던 맛이 실은 새로 만들어 낸 맛인 셈이다.',
               '니혼슈도 그랬다. 달고 걸쭉했던 청주가 니가타현을 중심으로 「탄레이 카라쿠치」(<span lang="ja">淡麗辛口</span>)라는 기치 아래, 목 넘김이 가볍고 드라이한 요즘 입맛으로 바뀌어 왔다.',
               '그러다 보면 우리 술을 생각하게 된다. 근대에 명맥이 끊겼고, 이제 많이 복원해 오는 중이다. 그런데 한국 사람 입맛에 딱 맞는 방법을 아직 확실히 찾지는 못한 것 같아 아쉽다.'],
         see=[('위스키의 통', 'whisky/index.html#cask'), ('니혼슈의 단맛과 드라이한 맛', 'nihonshu/index.html#taste'), ('우리 집술의 역사', 'jeontongju/index.html#history')]),
]

# 대문의 단추. 5초마다 부드러운 빛이 한 번 지나가고 별이 살짝 커짐. 글자는 늘 빛보다 위. 줄 높이에 보태지 않아 아래 자리는 그대로
BUTTON = ('<a class="skb" href="sk/index.html"><span><svg viewBox="0 0 20 20" aria-hidden="true"><path d="M10,0C10.9,6.4 13.6,9.1 20,10C13.6,10.9 10.9,13.6 10,20C9.1,13.6 6.4,10.9 0,10C6.4,9.1 9.1,6.4 10,0z" fill="#D9962E"/></svg><b>SK생각</b></span></a>')
BUTTON_CSS = ('.crumb a.skb{padding:8px 0;margin:-12px 0 -12px 8px;vertical-align:middle;line-height:28px;text-decoration:none}'
              '.skb span{position:relative;display:inline-flex;align-items:center;gap:6px;height:30px;padding:0 13px 0 11px;border:1px solid #E3B79F;border-radius:99px;background:#FFF9F1;overflow:hidden;white-space:nowrap}'
              '.skb b{position:relative;font-size:var(--t1);color:#A4492E}.skb svg{position:relative;width:12px;height:12px;animation:sk-star 5s ease-in-out infinite}.skb:hover span{background:#fff;border-color:#C2452D}'
              '.skb span::before{content:"";position:absolute;inset:0 auto 0 0;width:60%;background:linear-gradient(100deg,rgba(255,214,150,0),rgba(255,214,150,.7) 50%,rgba(255,214,150,0));transform:translateX(-110%);animation:sk-shine 5s ease-in-out infinite}'
              '@keyframes sk-shine{0%,55%{transform:translateX(-110%)}85%,100%{transform:translateX(280%)}}@keyframes sk-star{0%,60%,100%{transform:none}76%{transform:scale(1.4)}}'
              '@media(prefers-reduced-motion:reduce){.skb svg,.skb span::before{animation:none}}')
CSS = ('.sk-p{max-width:680px;margin:34px auto 0}.sk-p h2{margin-top:2px;font:var(--tw) var(--t5)/1.4 var(--title);text-wrap:balance}.sk-p time{font-size:var(--t1);color:var(--ink3)}'
       '.sk-t{margin-top:16px}.sk-t p{line-height:1.8;text-wrap:wrap}.sk-t p+p{margin-top:14px}'
       '.sk-see{margin-top:22px}.sk-p details{border-top:1px solid var(--line)}.sk-p summary{padding:16px 0;font-weight:600}.sk-p summary time{display:block;font-weight:400}.sk-p details .sk-t{margin:0 0 24px}.sk-old{margin-top:40px}')


def day(p):
    return p['date'][:10].replace('-', '.')


def stamp(p):
    return f'<time datetime="{p["date"][:10]}">{day(p)}</time>'


def paras(ps):
    """닫는 괄호와 뒤따르는 조사 사이에서 줄이 갈리지 않게 붙임."""
    return '<div class="sk-t">' + ''.join('<p>' + re.sub(r'([」』)])(?=[가-힣])', '\\1\u2060', x) + '</p>' for x in ps) + '</div>'


def build(skin, scene):
    def see(p):
        return '<div class="chips sk-see">' + ''.join(f'<a href="../{h}">{n}</a>' for n, h in p['see']) + '</div>' if p.get('see') else ''
    p, old = POSTS[0], POSTS[1:]
    body = f'<article id="d{p["date"]}">{stamp(p)}<h2>{p["title"]}</h2>{paras(p["text"])}{see(p)}</article>'
    if old:                                                                    # 지난 글은 제목만 한 줄씩. 누르거나 제 주소로 오면 펴짐
        body += '<div class="sk-old">' + ''.join(f'<details id="d{x["date"]}"><summary>{stamp(x)}{x["title"]}</summary>{paras(x["text"])}{see(x)}</details>' for x in old) + '</div>'
    return skin.shell(title='SK생각 — 욧빠라테', search='SK생각. 술에 대한 SK님의 생각을 이어 싣는 연재. ' + ', '.join(x['title'] for x in POSTS), path='sk/index.html', pc='#A4492E', sky='#F3EBDE', up='../',
                      crumb=f'<a href="../index.html">{skin.YO}</a>', h1='SK생각', sub='술에 대한 생각을 이어 적는 자리', scene=scene, extra_css=CSS,
                      body=f'<main class="wrap"><div class="sk-p">{body}</div></main>', foot='그림은 모두 직접 그린 그래픽. 어느 회사의 로고도 사용하지 않음.', cur='').replace(skin.STAMP, day(p), 1)      # 바닥글의 날짜는 가장 새 글의 날짜
