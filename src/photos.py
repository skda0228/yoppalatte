"""실사 사진. 목록은 photos.json 한 곳, 파일은 img/ph/. 목록이 비어 있으면 모든 쪽이 지금 그림 그대로.
photos.json: {"scene": {"whisky": 사진}, "rows": {"wine/france.html#bordeaux": [사진, …]}}
사진 = {"file": "img/ph/이름.jpg", "alt": 무엇인지, "cap": 한 줄(rows만), "pos": "50% 60%", "title": 원제, "author": 저작자, "license": "CC BY-SA 4.0", "license_url": …, "source": 원본 쪽 주소}
make_photos.py가 원본을 크기에 맞게 잘라 파일을 만들고, 빠진 칸이 있으면 멈춤."""
import html
import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = json.load(open(os.path.join(HERE, 'photos.json'), encoding='utf-8'))
SCENE, ROWS = DATA['scene'], DATA['rows']
NEED = ('file', 'alt', 'title', 'author', 'license', 'source')
for _k, _p in list(SCENE.items()) + [(k, p) for k, r in ROWS.items() for p in r]:
    _m = [n for n in NEED if not _p.get(n)] + (['license_url'] if _p['license'].startswith('CC') and not _p.get('license_url') else [])
    if _m:
        raise SystemExit(f'photos.json {_k}: 빠진 칸 {_m}')
e = lambda t: html.escape(t, quote=True)


def style(p):
    return f' style="object-position:{p["pos"]}"' if p.get('pos') else ''


def small(p):
    return p['file'][:-4] + '-s.jpg'


def hero(name, up):
    p = SCENE.get(name)
    return p and f'<img class="scene ph" src="{up}{p["file"]}" alt="{e(p["alt"])}" width="1600" height="640"{style(p)}>'


def thumb(name, up):
    p = SCENE.get(name)
    return p and f'<img class="scene" src="{up}{small(p)}" alt="" width="640" height="480" loading="lazy"{style(p)}>'


def rows(path, body, up):
    """구역의 머리글 바로 아래에 사진 한 줄."""
    for k, r in ROWS.items():
        f, sec = k.split('#')
        if f != path:
            continue
        m = re.search(rf'<section class="sec" id="{sec}">\s*<h2>.*?</h2>(?:<p class="lead">.*?</p>)?', body, flags=re.S)
        if not m:
            raise SystemExit(f'photos.json {k}: 그런 구역이 없음')
        li = ''.join(f'<li><img src="{up}{p["file"]}" alt="{e(p["alt"])}" width="960" height="640" loading="lazy"{style(p)}><span>{p.get("cap") or p["alt"]}</span></li>' for p in r)
        body = body[:m.end()] + f'<ul class="phs n{len(r)}">{li}</ul>' + body[m.end():]
    return body


def credits(ps):
    """저작자 표기. 쪽 맨 아래에 작게, 누르면 펴짐."""
    seen, li = set(), []
    for p in ps:
        if p['file'] in seen:
            continue
        seen.add(p['file'])
        lic = f'<a href="{e(p["license_url"])}">{e(p["license"])}</a>' if p.get('license_url') else e(p['license'])
        li.append(f'<li>{e(p["alt"])}: <a href="{e(p["source"])}">{e(p["title"])}</a>, {e(p["author"])}, {lic}. 크기를 줄이고 자름</li>')
    return f'<details class="note"><summary>사진 {len(li)}장의 저작자와 이용 조건</summary><ul>{"".join(li)}</ul></details>' if li else ''


def used(page, up):
    """그 쪽에 실제로 들어간 사진."""
    return [p for p in list(SCENE.values()) + [p for r in ROWS.values() for p in r] if up + p['file'] in page or up + small(p) in page]
