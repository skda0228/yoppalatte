#!/usr/bin/env python3
"""욧빠라테 사이트를 만든다.   python3 src/build.py

  index.html        욧빠라테 첫 화면 (landing.py)
  sk/index.html     SK생각: SK님의 연재 (sk_thoughts.py). 새 글은 그 파일의 POSTS 맨 위에
  sul/index.html    술이란 무엇인가 (sul.py). 첫 화면의 첫 카드에서 연결
  wine/*.html       와인의 세계 9쪽 (hub.py와 나라별 모듈. 호주·뉴질랜드는 oceania.py, 그 외는 others.py)
  whisky/index.html 위스키의 풍미 (whisky.py). 지도 좌표는 make_whisky_geo.py가 만든 whisky_geo.json
  whisky/{scotland,ireland,usa,japan,taiwan,india,korea,others}.html 나라별 위스키 (whisky_lands.py가 공용 틀, 내용은 whisky_scot.py 등)
  whisky/speyside.html 스페이사이드 상세: 지도와 증류소 55곳 (speyside.py). 지도 좌표는 make_speyside_geo.py가 만든 speyside_geo.json, 첫머리의 영국 지도는 make_uk_geo.py가 만든 uk_geo.json
  nihonshu/index.html 니혼슈와 본격소주 (nihonshu.py). 지도 좌표는 make_nihonshu_geo.py가 만든 nihonshu_geo.json
  baijiu/index.html 바이주 (baijiu.py). 지도 좌표는 make_baijiu_geo.py가 만든 baijiu_geo.json
  rum/index.html    열대의 술: 럼과 테킬라 (rum.py). 07번부터의 주제는 공용 틀 chap.py를 쓰고,
                    지도 좌표는 make_more_geo.py가 만든 more_geo.json

  beer/{index,genealogy,origin}.html 맥주저장창고 세 쪽 (beer.py). 2026-12-22에 맥주 사이트(skda0228/beer)에서 옮겨 옴

지도 좌표(geo.json)를 다시 만들려면 make_geo.py를 먼저 돌린다."""
import importlib, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import lib, skin, landing, beer as beer_pages, sul, whisky, nihonshu, baijiu, chap, rum, jeontongju, vodka, brandy, gin, speyside, evidence, sk_thoughts
ROOT = os.path.dirname(HERE)
BEER = 'https://skda0228.github.io/beer/'
PAGES = [('index.html', 'hub'), ('france.html', 'france'), ('italy.html', 'italy'), ('spain.html', 'spain'), ('usa.html', 'usa'),
         ('chile.html', 'chile'), ('argentina.html', 'argentina'), ('oceania.html', 'oceania'), ('others.html', 'others')]
CHAPTERS = [('rum', rum), ('jeontongju', jeontongju), ('vodka', vodka), ('brandy', brandy), ('gin', gin)]          # 07번부터. (폴더 이름, 모듈)

WHISKY_LANDS = [('scotland', 'whisky_scot'), ('ireland', 'whisky_ireland'), ('usa', 'whisky_usa'), ('japan', 'whisky_japan'), ('taiwan', 'whisky_taiwan'),
                ('india', 'whisky_india'), ('korea', 'whisky_korea'), ('others', 'whisky_others')]


def tab_title(html):
    """브라우저 탭 제목을 「쪽 이름 — 욧빠라테」 한 가지로."""
    def f(m):
        t = re.sub(r'\s*[—|]\s*(욧빠라테|와인의 세계|위스키의 풍미)$', '', m[1])
        return m[0] if t.startswith('욧빠라테') else f'<title>{t.replace(" — ", ": ")} — 욧빠라테</title>'
    return re.sub(r'<title>([^<]*)</title>', f, html, count=1)


def put(rel, html):
    if rel not in ('index.html', 'sk/index.html') and not rel.startswith('beer/') and rel != speyside.PATH:              # 디자인 층. 첫 화면(landing.py), SK생각(sk_thoughts.py), 맥주(beer.py), 스페이사이드(speyside.py)는 새 틀을 직접 사용
        html, log = skin.skin(rel, html)
        if log:
            print('   낯선 조각:', rel, sorted(set(log)))
    if rel == 'sul/index.html':                                          # 넷으로 나눈 「당과 효모가 오는 곳」이 폰에서 좁지 않게
        html = html.replace('</head>', '<style>@media(max-width:560px){.st3.c4 th,.st3.c4 td{padding-left:2px;padding-right:2px}}</style>\n</head>', 1)
    if rel == 'beer/index.html':                                         # 「이름에 담긴 사람의 일」에만 쓰는 모양
        html = html.replace('</head>', f'<style>{beer_pages.MEANING_CSS}</style>\n</head>', 1)
    if rel == 'whisky/index.html':                                       # 「라벨 읽기」에만 쓰는 모양
        html = whisky.labels.finish(html)
    if rel == 'whisky/usa.html':                                         # 「다 쓴 숯의 두 번째 불」에만 쓰는 모양
        html = importlib.import_module('whisky_charcoal').finish(html)
    html = tab_title(evidence.add(rel, html))
    if rel == 'nihonshu/index.html':                                     # 이 쪽에만 쓰는 모양
        html = html.replace('</head>', f'<style>{nihonshu.names.CSS}</style>\n</head>', 1)
    if rel == 'rum/index.html':
        html = html.replace('</head>', f'<style>{rum.WAY_CSS}</style>\n</head>', 1)
    with open(os.path.join(ROOT, rel), 'w', encoding='utf-8') as f:
        f.write(html)
    print(f'{rel:22s} {len(html.encode()) / 1024:7.1f} KB')


if __name__ == '__main__':
    beer = sys.argv[1] if len(sys.argv) > 1 else BEER
    for d in ['sk', 'beer', 'wine', 'sul', 'whisky', 'nihonshu', 'baijiu'] + [k for k, _m in CHAPTERS]:
        os.makedirs(os.path.join(ROOT, d), exist_ok=True)
    chap.NAV[1] = ('beer', '맥주저장창고', beer)
    keys = ['sul', 'beer', 'wine', 'whisky', 'nihonshu', 'baijiu'] + [k for k, _m in CHAPTERS]
    nav = lambda html, cur: chap.set_nav(html, keys, '../', cur)         # 모든 주제 페이지의 위쪽 바로가기를 같은 목록으로
    put('index.html', landing.build())
    put('sk/index.html', sk_thoughts.build(skin, landing.TOP))
    for k in ('index', 'genealogy', 'origin'):
        put(f'beer/{k}.html', getattr(beer_pages, k)())
    for f, t in beer_pages.tree_files().items():                         # 내려받기용 계보 그림
        open(os.path.join(ROOT, f), 'w', encoding='utf-8').write(t)
    put('sul/index.html', nav(lib.fit_svgs(sul.build(home='../index.html', beer_href=beer, wine_href='../wine/index.html', whisky_href='../whisky/index.html', nihonshu_href='../nihonshu/index.html', baijiu_href='../baijiu/index.html',
                                                    more=[(f'../{k}/index.html',) + m.NEXT for k, m in CHAPTERS])), 'sul'))
    put('whisky/index.html', nav(lib.fit_svgs(whisky.build(home='../index.html', sul_href='../sul/index.html', beer_href=beer, wine_href='../wine/index.html', nihonshu_href='../nihonshu/index.html', baijiu_href='../baijiu/index.html')), 'whisky'))
    for k, mod in WHISKY_LANDS:                                          # 나라별 위스키. 위쪽 바로가기는 나라 목록이라 nav를 거치지 않음
        put(f'whisky/{k}.html', lib.fit_svgs(importlib.import_module(mod).build()))
    put(speyside.PATH, speyside.build())                                 # 스코틀랜드에 딸린 쪽
    put('nihonshu/index.html', nav(lib.fit_svgs(nihonshu.build(home='../index.html', sul_href='../sul/index.html', beer_href=beer, wine_href='../wine/index.html', whisky_href='../whisky/index.html', baijiu_href='../baijiu/index.html')), 'nihonshu'))
    put('baijiu/index.html', nav(lib.fit_svgs(baijiu.build(home='../index.html', sul_href='../sul/index.html', beer_href=beer, wine_href='../wine/index.html', whisky_href='../whisky/index.html', nihonshu_href='../nihonshu/index.html')), 'baijiu'))
    for k, m in CHAPTERS:
        put(f'{k}/index.html', nav(lib.fit_svgs(m.build()), k))
    lib.HOME = '../index.html'            # 와인 쪽 왼쪽 위 상표가 욧빠라테로 돌아간다
    for fn, mod in PAGES:
        put('wine/' + fn, importlib.import_module(mod).build())
    skin.assets(ROOT)                                                    # skin.css, skin.js, img/*.svg
    open(os.path.join(ROOT, '.nojekyll'), 'w').close()
