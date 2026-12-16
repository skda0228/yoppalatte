#!/usr/bin/env python3
"""바이주 페이지 지도 좌표.  Natural Earth(퍼블릭 도메인) 10m GeoJSON → baijiu_geo.json

    python3 -I make_baijiu_geo.py <natural-earth 폴더> baijiu_geo.json

중국 성급 경계(admin_1), 주변 나라 땅(admin_0, 이름 없이 배경), 큰 강(장강·진사강·황하·민강·펀허·웨이허)."""
import json, math, os, sys
from shapely.geometry import shape, box
from shapely.ops import unary_union

NE, OUT = sys.argv[1], sys.argv[2]


def load(n):
    with open(os.path.join(NE, n), encoding='utf-8') as f:
        return json.load(f)['features']


A0 = load('ne_10m_admin_0_countries.geojson')
A1 = load('ne_10m_admin_1_states_provinces.geojson')
RV = load('ne_10m_rivers_lake_centerlines.geojson')


class Eq:
    def __init__(s, bbox, width):
        s.lon0, s.lat0, s.lon1, s.lat1 = bbox
        s.c = math.cos(math.radians((s.lat0 + s.lat1) / 2))
        s.k = width / ((s.lon1 - s.lon0) * s.c)
        s.w, s.h = width, round((s.lat1 - s.lat0) * s.k, 1)

    def __call__(s, lon, lat):
        return ((lon - s.lon0) * s.c * s.k, (s.lat1 - lat) * s.k)

    def d(s):
        return dict(lon0=s.lon0, lat1=s.lat1, c=s.c, k=s.k, w=s.w, h=s.h)


CN = Eq((96.0, 20.0, 124.5, 42.5), 900)
CLIP = box(CN.lon0 - 1, CN.lat0 - 1, CN.lon1 + 1, CN.lat1 + 1)


def poly_path(geom, tol):
    g = geom.intersection(CLIP).simplify(tol, preserve_topology=True)
    polys = [g] if g.geom_type == 'Polygon' else [p for p in getattr(g, 'geoms', []) if p.geom_type == 'Polygon']
    out = []
    for p in polys:
        for ring in [p.exterior, *p.interiors]:
            pts = [CN(x, y) for x, y in ring.coords]
            xs = [a for a, _ in pts]; ys = [b for _, b in pts]
            if len(pts) < 4 or (max(xs) - min(xs) < 1.2 and max(ys) - min(ys) < 1.2):
                continue
            out.append('M' + 'L'.join(f'{x:.1f},{y:.1f}' for x, y in pts) + 'Z')
    return ''.join(out)


def line_path(geom, tol):
    g = geom.intersection(CLIP).simplify(tol)
    lines = [g] if g.geom_type == 'LineString' else [l for l in getattr(g, 'geoms', []) if l.geom_type == 'LineString']
    return ''.join('M' + 'L'.join(f'{CN(x, y)[0]:.1f},{CN(x, y)[1]:.1f}' for x, y in l.coords) for l in lines if len(l.coords) > 1)


china = unary_union([shape(f['geometry']) for f in A0 if f['properties'].get('ADM0_A3') == 'CHN']).buffer(0)
others = unary_union([shape(f['geometry']) for f in A0 if f['properties'].get('ADM0_A3') != 'CHN']).buffer(0)
prov = {}
for f in A1:
    p = f['properties']
    if p.get('adm0_a3') == 'CHN':
        g = shape(f['geometry']).buffer(0)
        prov[p['name_en'] or p['name']] = dict(d=poly_path(g, .03), c=[round(v, 1) for v in CN(g.representative_point().x, g.representative_point().y)])
RIV = {'Yangtze': 'yangtze', 'Chang Jiang': 'yangtze', 'Jinsha': 'jinsha', 'Huang': 'huang', 'Min': 'min', 'Fen': 'fen', 'Wei': 'wei'}
rivers = {}
for f in RV:
    n = f['properties'].get('name')
    if n in RIV:
        g = shape(f['geometry'])
        c = g.centroid
        if not (CN.lon0 < c.x < CN.lon1 and CN.lat0 < c.y < CN.lat1):
            continue
        if n == 'Min' and not (102 < c.x < 105 and 28 < c.y < 32):   # 쓰촨의 민강만
            continue
        rivers.setdefault(RIV[n], []).append(line_path(g, .02))
rivers = {k: ''.join(v) for k, v in rivers.items()}
out = dict(proj=CN.d(), others=poly_path(others, .05), china=poly_path(china, .03), prov=prov, rivers=rivers)
json.dump(out, open(OUT, 'w', encoding='utf-8'), ensure_ascii=False)
print(OUT, os.path.getsize(OUT) // 1024, 'KB', len(prov), 'provinces', {k: len(v) for k, v in rivers.items()})
