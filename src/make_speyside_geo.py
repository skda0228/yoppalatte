#!/usr/bin/env python3
"""스페이사이드 지도 좌표 → speyside_geo.json

    python3 src/make_speyside_geo.py <자료 폴더>

자료(모두 Open Government Licence v3.0. Contains OS data © Crown copyright and database right):
  rivers-*.json, boundaries-*.json, lakes-*.json, built-up-*.json   OS Open Rivers, OS Open Zoomstack, OS Open Built Up Areas, ONS 경계.
        github.com/danbri/londat 의 cwplans/docklands/data/uk/layers/<층>/8/<x>-<y>.json 을 <층>-<x>-<y>.json 으로 받아 둔 것(x 249~252, y 207~210)
  wards.json   스코틀랜드 의회 선거구(2017년 개편 전). github.com/martinjc/UK-GeoJSON 의 json/electoral/sco/wards.json
법이 정한 스페이사이드 = 머리 의회 여덟 선거구 + 하일랜드 의회 배드녹·스트래스스페이 선거구(Scotch Whisky Regulations 2009 제10조)."""
import glob, json, math, os, sys
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
LON0, LAT1, K = -4.75, 57.80, 1000
C = math.cos(math.radians(57.45))
X0, X1, Y0, Y1 = -4.75, -2.40, 56.72, 57.80                          # 담는 범위
WARDS = ('Buckie', 'Elgin City North', 'Elgin City South', 'Fochabers Lhanbryde', 'Forres', 'Heldon and Laich', 'Keith and Cullen', 'Speyside Glenlivet', 'Badenoch and Strathspey')
RIV = {'River Spey': 3, 'River Avon': 2, 'River Livet': 1, 'River Fiddich': 1, 'River Lossie': 2, 'River Findhorn': 2, 'River Isla': 1, 'River Deveron': 2, 'River Dulnain': 1, 'River Nethy': 1,
       'River Feshie': 1, 'River Truim': 1, 'Burn of Rothes': 0, 'Black Burn': 0, 'Conglass Water': 0, 'Crombie Water': 0, 'Dorback Burn': 0, 'River Tromie': 0, 'Burn of Tynet': 0, 'Burn of Tervie': 0, 'Muckle Burn': 0}

TOWNS = {'Forres', 'Kinloss', 'Boat of Garten', 'Drochaid Chàrr', 'Nethy Bridge', 'Kingussie', 'Aviemore', 'Grantown-on-Spey', 'Newtonmore', 'Fochabers', 'Mosstodloch', 'Keith', 'Charlestown of Aberlour',
         'Craigellachie', 'Dufftown', 'Elgin', 'Rothes', 'Lhanbryde', 'Burghead', 'Hopeman', 'Lossiemouth', 'Buckie', 'Cullen', 'Huntly', 'Nairn', 'Portknockie', 'Findochty', 'Portgordon', 'Tomintoul'}


def P(lon, lat):
    return (lon - LON0) * C * K, (LAT1 - lat) * K


def load(folder, layer):
    for f in sorted(glob.glob(os.path.join(folder, layer + '-*.json'))):
        d = json.load(open(f, encoding='utf-8'))
        q = d['q']

        def line(a):
            x = y = 0
            r = []
            for i in range(0, len(a), 2):
                x, y = x + a[i], y + a[i + 1]
                r.append((x / q, y / q))
            return r

        def rec(g):
            return line(g) if g and isinstance(g[0], (int, float)) else [rec(k) for k in g]
        for ft in d['features']:
            yield ft['properties'], ft['geometry']['type'], rec(ft['geometry']['d'])


def inbox(c):
    return any(X0 < x < X1 and Y0 < y < Y1 for x, y in c)


def simp(pts, tol):
    """Douglas-Peucker."""
    if len(pts) < 3:
        return pts
    (ax, ay), (bx, by) = pts[0], pts[-1]
    L = math.hypot(bx - ax, by - ay)
    best, k = 0, 0
    for i in range(1, len(pts) - 1):
        x, y = pts[i]
        d = abs((bx - ax) * (ay - y) - (ax - x) * (by - ay)) / L if L else math.hypot(x - ax, y - ay)
        if d > best:
            best, k = d, i
    return simp(pts[:k + 1], tol)[:-1] + simp(pts[k:], tol) if best > tol else [pts[0], pts[-1]]


def d(pts, close=False, tol=.25):
    q = [P(*p) for p in pts]
    if close:                                             # 닫힌 선은 둘로 나누어 단순화
        m = len(q) // 2
        q = simp(q[:m + 1], tol)[:-1] + simp(q[m:], tol)
    else:
        q = simp(q, tol)
    return 'M' + 'L'.join(f'{x:.1f},{y:.1f}' for x, y in q) + ('Z' if close else '')


def join(lines):
    """끝이 만나는 선을 이음."""
    key = lambda p: (round(p[0], 3), round(p[1], 3))
    lines = [list(l) for l in lines]
    done = False
    while not done:
        done = True
        for i in range(len(lines)):
            for j in range(len(lines)):
                if i != j and key(lines[i][-1]) == key(lines[j][0]):
                    lines[i] += lines[j][1:]
                    lines.pop(j)
                    done = False
                    break
                if i != j and key(lines[i][-1]) == key(lines[j][-1]):
                    lines[i] += lines[j][::-1][1:]
                    lines.pop(j)
                    done = False
                    break
                if i != j and key(lines[i][0]) == key(lines[j][0]):
                    lines[i] = lines[j][::-1] + lines[i][1:]
                    lines.pop(j)
                    done = False
                    break
            if not done:
                break
    return lines


def main(folder):
    rivers = {}
    for p, _t, c in load(folder, 'rivers'):
        if p['name'] in RIV and inbox(c):
            rivers.setdefault(p['name'], []).append(c)
    riv = {}
    for n, ls in rivers.items():
        riv[n] = dict(w=RIV[n], d=''.join(d(l) for l in join(ls)))
    coast = [c for p, _t, c in load(folder, 'boundaries') if p.get('kind') == 'coast' and inbox(c) and max(y for _x, y in c) > 57.45]
    coast = join(coast)
    coast.sort(key=len, reverse=True)
    def size(c):
        q = [P(*p) for p in c]
        return max(max(x for x, _y in q) - min(x for x, _y in q), max(y for _x, y in q) - min(y for _x, y in q))
    # 강의 넓은 물줄기도 호수 자료에 면으로 들어 있음. 강 자료의 선이 끊긴 곳을 이 면이 메우므로 따로 담아 잘게 그림
    on = {(round(x / 6), round(y / 6)) for ls in rivers.values() for l in ls for x, y in (P(*q) for q in l)}
    wet = lambda c: sum(any((round(x / 6) + i, round(y / 6) + j) in on for i in (-1, 0, 1) for j in (-1, 0, 1)) for x, y in (P(*q) for q in c)) / len(c)
    lakes = ''.join(d(r[0], True, .7) for _p, t, r in load(folder, 'lakes') if t == 'Polygon' and inbox(r[0]) and size(r[0]) > 14 and wet(r[0]) < .2)
    wide = ''.join(d(r[0], True, .15) for _p, t, r in load(folder, 'lakes') if t == 'Polygon' and inbox(r[0]) and size(r[0]) > 2 and wet(r[0]) >= .2)
    towns = {}
    for p, t, r in load(folder, 'built-up'):
        for poly in ([r] if t == 'Polygon' else r):
            if p.get('name') in TOWNS and inbox(poly[0]):
                towns[p.get('name', '')] = towns.get(p.get('name', ''), '') + d(poly[0], True, .4)
    wd, cnt, pts = [], Counter(), {}
    for f in json.load(open(os.path.join(folder, 'wards.json')))['features']:
        if f['properties']['WD13NM'] not in WARDS:
            continue
        g = f['geometry']
        for poly in ([g['coordinates']] if g['type'] == 'Polygon' else g['coordinates']):
            ring = [tuple(p[:2]) for p in poly[0]]
            wd.append((f['properties']['WD13NM'], ring))
            for a, b in zip(ring, ring[1:]):
                cnt[frozenset((a, b))] += 1
    bs = max((r for n, r in wd if n == 'Badenoch and Strathspey'), key=len)
    edge = [list(e) for e, n in cnt.items() if n == 1 and len(e) == 2]     # 한 번만 나온 변 = 바깥 경계
    nxt = {}
    for a, b in edge:
        nxt.setdefault(a, []).append(b)
        nxt.setdefault(b, []).append(a)
    rings, seen = [], set()
    for s in nxt:
        if s in seen:
            continue
        r, cur, prev = [s], s, None
        seen.add(s)
        while True:
            n = [x for x in nxt[cur] if x != prev and x not in seen]
            if not n:
                break
            prev, cur = cur, n[0]
            seen.add(cur)
            r.append(cur)
        if len(r) > 30:
            rings.append(r + [s])
    out = dict(lon0=LON0, lat1=LAT1, c=C, k=K, w=round((X1 - X0) * C * K, 1), h=round((Y1 - Y0) * K, 1),
               coast=[[(round(x, 1), round(y, 1)) for x, y in simp([P(*p) for p in l], .3)] for l in coast if len(l) > 20],
               rivers=riv, lakes=lakes, wide=wide, towns=towns, region=''.join(d(r, True, .4) for r in rings), bs=d(bs, True, .8), loc=''.join(d(r, True, 3) for r in rings))
    fn = os.path.join(HERE, 'speyside_geo.json')
    json.dump(out, open(fn, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    print(os.path.getsize(fn) // 1024, 'KB', '강', len(riv), '해안', [(len(l), l[0], l[-1]) for l in out['coast']][:4], '경계 고리', len(rings), [len(r) for r in rings], '마을', [t for t in towns][:60])


if __name__ == '__main__':
    main(sys.argv[1])
