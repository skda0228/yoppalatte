"""실사 사진. 목록은 photos.json 한 곳, 파일은 img/ph/. 목록에 없는 자리는 직접 그린 그림 그대로.
photos.json: {"band": {"whisky": 사진}, "card": {"whisky": 사진}, "rows": {"wine/france.html#bordeaux": [사진, …]}}
  band = 쪽 맨 위의 얇은 띠, card = 카드의 작은 사진, rows = 구역 머리글 아래의 사진 한 줄(2장이나 3장), cut = 잔만 오린 사진(크기를 맞춰 넣은 파일 그대로)
사진에는 also(합쳐 쓴 다른 사진들)와 edit(고친 곳)도 적을 수 있음.
사진 = {"file": "img/ph/이름.jpg", "alt": 한 줄 설명, "pos": "50% 60%", "title": 원제, "author": 저작자, "license": "CC BY-SA 4.0", "license_url": …, "source": 원본 쪽 주소}
make_photos.py가 원본을 크기에 맞게 잘라 파일을 만듦. 빠진 칸이 있으면 여기서 멈춤."""
import html
import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = json.load(open(os.path.join(HERE, 'photos.json'), encoding='utf-8'))
BAND, CARD, ROWS, CUT = DATA['band'], DATA['card'], DATA['rows'], DATA.get('cut', {})
SIZE = {'band': (2000, 260), 'card': (520, 390), 'wide': (1200, 433), 3: (720, 480), 2: (960, 500)}
ALL = [(k, p) for d in (BAND, CARD, CUT) for k, p in d.items()] + [(k, p) for k, r in ROWS.items() for p in r]
for _k, _p in ALL:
    _m = [n for n in ('file', 'alt', 'title', 'author', 'license', 'source') if not _p.get(n)] + (['license_url'] if _p['license'].startswith('CC') and not _p.get('license_url') else [])
    if _m:
        raise SystemExit(f'photos.json {_k}: 빠진 칸 {_m}')
e = lambda t: html.escape(t, quote=True)


def wide(p):
    return p['file'][:-4] + '-w.jpg'


def hero(name, up):
    p = BAND.get(name)
    style = f' style="object-position:{p["show"]}"' if p and p.get('show') else ''       # 창이 넓어 위아래가 잘릴 때 남길 곳
    return p and f'<img class="scene ph" src="{up}{p["file"]}" alt="{e(p["alt"])}" width="2000" height="260"{style}>'


def first(name, up):
    """대문의 넓은 첫 카드."""
    p = CARD.get(name)
    return p and f'<img class="scene" src="{up}{wide(p)}" alt="" width="1200" height="433">'


def thumb(name, up):
    p = CARD.get(name)
    return p and f'<img class="scene" src="{up}{p["file"]}" alt="" width="520" height="390" loading="lazy">'


def rows(path, body, up):
    """구역의 머리글 바로 아래에 사진 한 줄."""
    for k, r in ROWS.items():
        f, sec = k.split('#')
        if f != path:
            continue
        m = re.search(rf'<section class="sec" id="{sec}">\s*<h2>.*?</h2>(?:\s*<p\b[^>]*>.*?</p>)?', body, flags=re.S)
        if not m:
            raise SystemExit(f'photos.json {k}: 그런 구역이 없음')
        w, h = SIZE[len(r)]
        li = ''.join(f'<li><img src="{up}{p["file"]}" alt="" width="{w}" height="{h}" loading="lazy"><span>{e(p["alt"])}</span></li>' for p in r)
        body = body[:m.end()] + f'<ul class="phs n{len(r)}">{li}</ul>' + body[m.end():]
    return body


GLASS = [21, 22, 27, 31, 32, 36, 39, 47, 52, 56, 58, 59, 62, 64, 65]      # 대문 맨 위에 한 줄로 이어 붙인 유리잔 사진


def cut(name, up):
    """잔만 오린 사진."""
    p = CUT[name]
    return f'<img src="{up}{p["file"]}" alt="{e(p["alt"])}" width="{p["w"]}" height="{p["h"]}" loading="lazy">'


def glasses():
    a = ', '.join(f'<a href="https://commons.wikimedia.org/wiki/File:Glas{n}.jpg">Glas{n}</a>' for n in GLASS)
    return (f'<li>맨 위의 유리잔 열다섯 개: {a}, Jan Lehnen, <a href="https://creativecommons.org/licenses/by-sa/4.0">CC BY-SA 4.0</a>. 잔만 오려 바탕색을 맞추고 한 줄로 이어 붙임. 이어 붙인 사진도 같은 조건</li>'
            '<li>맨 위 왼쪽의 보르도 모양 와인잔: <a href="https://commons.wikimedia.org/wiki/File:Foto_De_Produto_(51567216).jpeg">Foto De Produto</a>, Jonatas Florencio, <a href="https://creativecommons.org/licenses/by/3.0">CC BY 3.0</a>. 앞의 잔만 오리고, 뒤의 잔과 겹친 쪽은 반대쪽을 뒤집어 채움</li>')


def credits(ps, more=(0, '')):
    """저작자 표기. 쪽 맨 아래에 작게, 누르면 펴짐."""
    seen, li = set(), []
    for p in ps:
        if p['source'] in seen:
            continue
        seen.add(p['source'])
        lic = f'<a href="{e(p["license_url"])}">{e(p["license"])}</a>' if p.get('license_url') else e(p['license'])
        also = ''.join(f', <a href="{e(a["source"])}">{e(a["title"])}</a>, {e(a["author"])}, ' + (f'<a href="{e(a["license_url"])}">{e(a["license"])}</a>' if a.get('license_url') else e(a['license'])) for a in p.get('also', ()))      # 여러 사진을 합친 사진
        edit = f'. {e(p["edit"])}' if p.get('edit') else ''                                                       # 고친 곳
        li.append(f'<li>{e(p["alt"])}: <a href="{e(p["source"])}">{e(p["title"])}</a>, {e(p["author"])}, {lic}{also}{edit}</li>')
    same = ' CC BY-SA 사진은 줄이고 자른 사진도 각 사진에 적힌 원본과 같은 조건으로 공유.' if any('BY-SA' in p['license'] for p in ps) else ''
    return f'<details class="note credits"><summary>사진 {len(li) + more[0]}장의 저작자와 이용 조건</summary><p>모두 위키미디어 공용의 사진. 크기를 줄이고 가장자리를 잘라 사용.{same}</p><ul>{more[1]}{"".join(li)}</ul></details>' if li or more[0] else ''


def used(page, up):
    """그 쪽에 실제로 들어간 사진."""
    return [p for _, p in ALL if f'src="{up}{p["file"]}"' in page or f'src="{up}{wide(p)}"' in page]
