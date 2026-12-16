#!/usr/bin/env python3
"""위스키의 풍미 지도 좌표.  Natural Earth(퍼블릭 도메인) 10m GeoJSON → whisky_geo.json

    python3 -I make_whisky_geo.py <natural-earth 폴더> whisky_geo.json

스코틀랜드 산지는 Scotch Whisky Regulations 2009 제10조의 글을 따라 손으로 잡은 대략의 경계.
하일랜드·로랜드 선은 법이 적은 지점(그리녹, 카드로스, 얼스 시트, 월리스 기념탑, 밀너손, 브리지 오브 언, 테이 강)을 이은 것.
배드녹·스트래스스페이 선거구와 사우스 킨타이어 선거구는 선거구 경계 자료가 없어 대략의 모양."""
import json, math, os, sys
from shapely.geometry import shape, Polygon, LineString, Point, box
from shapely.ops import unary_union

NE, OUT = sys.argv[1], sys.argv[2]


def load(n):
    with open(os.path.join(NE, n), encoding='utf-8') as f:
        return json.load(f)['features']


A0 = load('ne_10m_admin_0_countries.geojson')
A1 = load('ne_10m_admin_1_states_provinces.geojson')


class Eq:
    def __init__(s, bbox, width):
        s.lon0, s.lat0, s.lon1, s.lat1 = bbox
        s.c = math.cos(math.radians((s.lat0 + s.lat1) / 2))
        s.k = width / ((s.lon1 - s.lon0) * s.c)
        s.w, s.h = width, round((s.lat1 - s.lat0) * s.k, 1)

    def __call__(s, lon, lat):
        return ((lon - s.lon0) * s.c * s.k, (s.lat1 - lat) * s.k)

    def d(s):
        return dict(t='eq', lon0=s.lon0, lat1=s.lat1, c=s.c, k=s.k, w=s.w, h=s.h)


def path(geom, P, tol):
    clip = box(P.lon0 - 1, P.lat1 - P.h / P.k - 1, P.lon0 + P.w / (P.k * P.c) + 1, P.lat1 + 1)
    g = geom.intersection(clip).simplify(tol, preserve_topology=True)
    out = []
    polys = [g] if g.geom_type == 'Polygon' else [p for p in getattr(g, 'geoms', []) if p.geom_type == 'Polygon']
    for p in polys:
        for ring in [p.exterior, *p.interiors]:
            pts = [P(x, y) for x, y in ring.coords]
            if len(pts) < 4:
                continue
            xs = [a for a, _ in pts]; ys = [b for _, b in pts]
            if max(xs) - min(xs) < .6 and max(ys) - min(ys) < .6:
                continue
            out.append('M' + 'L'.join(f'{x:.1f},{y:.1f}' for x, y in pts) + 'Z')
    return ''.join(out)


def country(iso):
    return unary_union([shape(f['geometry']) for f in A0 if f['properties'].get('ADM0_A3') == iso])


# ── 스코틀랜드 ────────────────────────────────────────────
SC = Eq((-7.75, 54.55, -0.65, 59.45), 520)
scot_f = [f for f in A1 if f['properties'].get('geonunit') == 'Scotland']
scot = unary_union([shape(f['geometry']) for f in scot_f]).buffer(0)
byname = {f['properties']['name']: shape(f['geometry']) for f in scot_f}
moray = byname.get('Moray')
argyll = byname.get('Argyll and Bute')
LINE = [(-5.3, 54.95), (-5.05, 55.2), (-4.9, 55.45), (-4.92, 55.75), (-4.80, 55.93), (-4.76, 55.95), (-4.65, 55.96),
        (-4.36, 56.02), (-3.92, 56.14), (-3.42, 56.23), (-3.40, 56.35), (-3.30, 56.37), (-3.05, 56.40), (-2.75, 56.45), (-2.4, 56.47)]
north = Polygon(LINE + [(-1.0, 56.47), (-1.0, 61), (-9, 61), (-9, 54.95)])
islay = [p for p in argyll.geoms if p.contains(Point(-6.2, 55.77))][0] if argyll.geom_type == 'MultiPolygon' else None
kint = [p for p in argyll.geoms if p.contains(Point(-5.55, 55.6))][0]
campbel = kint.intersection(box(-6.0, 55.25, -5.3, 55.52))
bs = Polygon([(-4.45, 56.93), (-4.35, 57.12), (-4.05, 57.28), (-3.72, 57.42), (-3.45, 57.36), (-3.47, 57.15), (-3.62, 56.98), (-4.0, 56.86)]).intersection(byname['Highland'])
spey = unary_union([moray, bs])
high = scot.intersection(north).difference(spey).difference(islay).difference(campbel)
low = scot.difference(north)
ctx = unary_union([country('GBR').difference(scot.buffer(0.01)), country('IRL'), country('IMN')])
ln = 'M' + 'L'.join(f'{SC(x, y)[0]:.1f},{SC(x, y)[1]:.1f}' for x, y in LINE[3:-1])
scot_out = dict(proj=SC.d(), ctx=path(ctx, SC, .006), land=path(scot, SC, .004), line=ln,
                regions={k: dict(d=path(g, SC, .004), c=[round(v, 1) for v in SC(g.representative_point().x, g.representative_point().y)])
                         for k, g in [('highland', high), ('lowland', low), ('speyside', moray), ('bs', bs), ('islay', islay), ('campbeltown', campbel)]})

# ── 세계(위스키 나라) ─────────────────────────────────────
WD = Eq((-128, 4, 148, 66), 1000)
land = unary_union([shape(f['geometry']) for f in A0]).buffer(0)
ISO = ['GBR', 'IRL', 'USA', 'CAN', 'JPN', 'TWN', 'IND', 'KOR']
world_out = dict(proj=WD.d(), land=path(land, WD, .12),
                 admin={i: path(country(i), WD, .08) for i in ISO},
                 scot=path(scot, WD, .05))

json.dump(dict(scot=scot_out, world=world_out), open(OUT, 'w', encoding='utf-8'), ensure_ascii=False)
print(OUT, os.path.getsize(OUT) // 1024, 'KB', {k: len(v['d']) for k, v in scot_out['regions'].items()})
