#!/usr/bin/env python3
"""지도 좌표를 만든다.  Natural Earth(퍼블릭 도메인) GeoJSON → geo.json (SVG path 문자열)

    python3 -I make_geo.py <natural-earth 폴더> geo.json

산지 모양은 행정 경계가 아니라 포도밭이 모여 있는 대략의 위치를 손으로 잡은 것이다.
정밀 경계가 아니므로 '어디쯤, 얼마나 넓게'를 보는 용도로만 쓴다.
"""
import json, math, os, sys
from shapely.geometry import shape, LineString, Point, box
from shapely.ops import unary_union, transform
from shapely import affinity

NE, OUT = sys.argv[1], sys.argv[2]


def load(n):
    with open(os.path.join(NE, n), encoding='utf-8') as f:
        return json.load(f)['features']


A0 = load('ne_10m_admin_0_countries.geojson')
A1 = load('ne_10m_admin_1_states_provinces.geojson')
RV = load('ne_10m_rivers_lake_centerlines.geojson')
A0_50 = load('ne_50m_admin_0_countries.geojson')


# ── 투영 ──────────────────────────────────────────────────
class Eq:
    """나라 지도용 등장방형 투영(가운데 위도 보정)."""
    def __init__(s, bbox, width):
        s.lon0, s.lat0, s.lon1, s.lat1 = bbox
        s.c = math.cos(math.radians((s.lat0 + s.lat1) / 2))
        s.k = width / ((s.lon1 - s.lon0) * s.c)
        s.w, s.h = width, (s.lat1 - s.lat0) * s.k
        s.pxkm = s.k / 111.2

    def __call__(s, lon, lat):
        return ((lon - s.lon0) * s.c * s.k, (s.lat1 - lat) * s.k)

    def params(s):
        return dict(t='eq', lon0=s.lon0, lat1=s.lat1, c=s.c, k=s.k, w=round(s.w, 1), h=round(s.h, 1), pxkm=s.pxkm)


class Albers:
    """미국 본토용 알베르스 정적 원추 투영."""
    def __init__(s, p1=29.5, p2=45.5, p0=37.5, l0=-96.0):
        r = math.radians
        s.n = (math.sin(r(p1)) + math.sin(r(p2))) / 2
        s.C = math.cos(r(p1)) ** 2 + 2 * s.n * math.sin(r(p1))
        s.r0 = math.sqrt(s.C - 2 * s.n * math.sin(r(p0))) / s.n
        s.l0 = l0
        s.k, s.ox, s.oy = 1.0, 0.0, 0.0

    def raw(s, lon, lat):
        rho = math.sqrt(s.C - 2 * s.n * math.sin(math.radians(lat))) / s.n
        th = s.n * math.radians(lon - s.l0)
        return rho * math.sin(th), -(s.r0 - rho * math.cos(th))

    def fit(s, geom, width, pad=6):
        g = transform(lambda x, y, z=None: tuple(zip(*[s.raw(a, b) for a, b in zip(x, y)])), geom)
        x0, y0, x1, y1 = g.bounds
        s.k = (width - 2 * pad) / (x1 - x0)
        s.ox, s.oy = pad - x0 * s.k, pad - y0 * s.k
        s.w, s.h = width, (y1 - y0) * s.k + 2 * pad
        s.pxkm = s.k / 6371.0

    def __call__(s, lon, lat):
        x, y = s.raw(lon, lat)
        return x * s.k + s.ox, y * s.k + s.oy

    def params(s):
        return dict(t='albers', n=s.n, C=s.C, r0=s.r0, l0=s.l0, k=s.k, ox=s.ox, oy=s.oy,
                    w=round(s.w, 1), h=round(s.h, 1), pxkm=s.pxkm)


class EqualEarth:
    A1, A2, A3, A4 = 1.340264, -0.081106, 0.000893, 0.003796
    M = math.sqrt(3) / 2

    def __init__(s, width, lat_top=78.0, lat_bot=-56.0):
        s.k = width / (2 * s.raw(180, 0)[0])
        s.w = width
        s.ytop = s.raw(0, lat_top)[1] * s.k
        s.h = s.raw(0, lat_bot)[1] * s.k - s.ytop
        s.pxkm = s.k / 6371.0

    def raw(s, lon, lat):
        th = math.asin(s.M * math.sin(math.radians(lat)))
        t2, t6 = th * th, th ** 6
        x = math.radians(lon) * math.cos(th) / (s.M * (s.A1 + 3 * s.A2 * t2 + t6 * (7 * s.A3 + 9 * s.A4 * t2)))
        y = th * (s.A1 + s.A2 * t2 + t6 * (s.A3 + s.A4 * t2))
        return x, -y

    def __call__(s, lon, lat):
        x, y = s.raw(lon, lat)
        return x * s.k + s.w / 2, y * s.k - s.ytop

    def params(s):
        return dict(t='ee', k=s.k, w=round(s.w, 1), h=round(s.h, 1), ytop=s.ytop)


def prj(P, g):
    return transform(lambda x, y, z=None: tuple(zip(*[P(a, b) for a, b in zip(x, y)])), g)


# ── path 문자열 ───────────────────────────────────────────
def _ring(coords):
    return 'M' + 'L'.join(f'{x:.1f},{y:.1f}' for x, y in coords) + 'Z'


def gpath(g, min_area=1.5):
    if g is None or g.is_empty:
        return ''
    if g.geom_type == 'Polygon':
        if g.area < min_area:
            return ''
        return _ring(g.exterior.coords) + ''.join(_ring(r.coords) for r in g.interiors if abs(_area(r)) > min_area)
    if hasattr(g, 'geoms'):
        return ''.join(gpath(p, min_area) for p in g.geoms)
    return ''


def _area(ring):
    c = list(ring.coords)
    return sum(c[i][0] * c[i + 1][1] - c[i + 1][0] * c[i][1] for i in range(len(c) - 1)) / 2


def lpath(g):
    if g is None or g.is_empty:
        return ''
    if g.geom_type == 'LineString':
        return 'M' + 'L'.join(f'{x:.1f},{y:.1f}' for x, y in g.coords)
    if hasattr(g, 'geoms'):
        return ''.join(lpath(p) for p in g.geoms)
    return ''


def cen(g):
    p = g.representative_point() if not g.is_empty else Point(0, 0)
    return [round(p.x, 1), round(p.y, 1)]


RIVER_ALIAS = {'Rhône': {'Rhône', 'Rhne'}, 'Saône': {'Saône', 'Sane'}, 'Rhein': {'Rhein', 'Rhin', 'Rhine'},
               'Tejo': {'Tejo', 'Tajo'}, 'Miño': {'Minho', 'Mio', 'Miño'}}


def rivers_in(names, bb):
    want = set()
    for n in names:
        want |= RIVER_ALIAS.get(n, {n})
    out = []
    for f in RV:
        if f['geometry'] is None or f['properties'].get('name') not in want:
            continue
        g = shape(f['geometry']).intersection(bb)
        if not g.is_empty:
            out.append(g)
    return unary_union(out) if out else None


def region_geom(P, pieces, land):
    """pieces: ('e',lon,lat,rx_km,ry_km[,rot]) 타원 · ('l',[(lon,lat)..],폭_km) 띠 · ('p',[(lon,lat)..]) 다각형"""
    gs = []
    for pc in pieces:
        if pc[0] == 'e':
            _, lon, lat, rx, ry = pc[:5]
            rot = pc[5] if len(pc) > 5 else 0
            x, y = P(lon, lat)
            g = affinity.rotate(affinity.scale(Point(x, y).buffer(1, 24), rx * P.pxkm, ry * P.pxkm), -rot)
        elif pc[0] == 'l':
            g = LineString([P(a, b) for a, b in pc[1]]).buffer(pc[2] * P.pxkm / 2, cap_style=1, join_style=1)
        elif pc[0] == 'p':
            r = 10 * P.pxkm
            from shapely.geometry import Polygon
            g = Polygon([P(a, b) for a, b in pc[1]]).buffer(r, join_style=1).buffer(-r * 0.5, join_style=1)
        gs.append(g)
    g = unary_union(gs)
    if land is not None:
        g = g.intersection(land)
    return g.simplify(0.25)


def build(bbox, width, focus, admin=None, rivers=(), regions=None, simp=0.35):
    P = Eq(bbox, width)
    bb = box(*bbox)
    foc, ctx = [], []
    for f in A0:
        g = shape(f['geometry'])
        if not g.intersects(bb):
            continue
        g = g.intersection(bb)
        (foc if f['properties']['ADMIN'] in focus else ctx).append(g)
    land = prj(P, unary_union(foc)).buffer(0)
    out = dict(proj=P.params(), focus=gpath(land.simplify(simp)), sil=gpath(land.simplify(P.w / 90), P.w * P.w / 2500),
               ctx=gpath(prj(P, unary_union(ctx)).simplify(simp)) if ctx else '')
    if admin:
        grp = {}
        for f in A1:
            p = f['properties']
            if p['admin'] != admin['country']:
                continue
            key = p.get(admin.get('key', 'name')) or p['name']
            grp.setdefault(key, []).append(shape(f['geometry']))
        out['admin'] = {}
        for key, gs in grp.items():
            g = unary_union(gs).intersection(bb)
            if g.is_empty:
                continue
            g = prj(P, g).buffer(0).simplify(simp)
            d = gpath(g)
            if d:
                out['admin'][key] = dict(d=d, c=cen(g))
    if rivers:
        r = rivers_in(rivers, bb)
        out['rivers'] = lpath(prj(P, r).simplify(simp)) if r is not None else ''
    if regions:
        out['regions'] = {}
        for rid, pieces in regions.items():
            g = region_geom(P, pieces, land.buffer(0.6))
            out['regions'][rid] = dict(d=gpath(g, 0.5), c=cen(g))
    return out


MAPS = {}

# ── 프랑스 ────────────────────────────────────────────────
MAPS['france'] = build((-5.4, 41.2, 9.9, 51.3), 720, ['France'],
    rivers=['Loire', 'Rhône', 'Garonne', 'Dordogne', 'Seine', 'Saône', 'Marne'],
    regions={
        'champagne': [('e', 3.95, 49.10, 30, 26), ('e', 4.50, 48.15, 26, 15)],
        'alsace': [('l', [(7.47, 48.68), (7.40, 48.35), (7.30, 48.10), (7.20, 47.90), (7.12, 47.78)], 20)],
        'chablis': [('e', 3.80, 47.82, 22, 17)],
        'bourgogne': [('l', [(5.02, 47.30), (4.84, 47.02), (4.72, 46.85), (4.74, 46.60), (4.80, 46.32)], 16)],
        'beaujolais': [('l', [(4.70, 46.22), (4.62, 45.93)], 20)],
        'jura': [('l', [(5.78, 46.95), (5.55, 46.55)], 13)],
        'savoie': [('e', 5.93, 45.68, 15, 34)],
        'loire': [('l', [(-1.75, 47.12), (-1.25, 47.20), (-0.55, 47.40), (-0.08, 47.26), (0.45, 47.25), (0.90, 47.40), (1.40, 47.50)], 34),
                  ('e', 2.75, 47.25, 24, 22)],
        'bordeaux': [('p', [(-1.08, 45.48), (-0.72, 45.33), (-0.55, 45.18), (-0.28, 45.13), (0.00, 45.00), (0.10, 44.85),
                            (0.00, 44.65), (-0.20, 44.50), (-0.45, 44.46), (-0.70, 44.60), (-0.74, 44.85), (-0.93, 45.10), (-1.12, 45.33)])],
        'cognac': [('e', -0.35, 45.72, 46, 28)],
        'sudouest': [('e', 0.50, 44.82, 20, 14), ('e', 1.20, 44.47, 18, 12), ('e', 1.90, 43.92, 16, 13), ('e', 0.25, 43.85, 34, 18),
                     ('e', -0.05, 43.55, 14, 11), ('e', -0.42, 43.25, 12, 9), ('e', 0.30, 44.38, 13, 9), ('e', -1.28, 43.18, 7, 6)],
        'languedoc': [('p', [(4.42, 43.95), (4.20, 43.62), (3.90, 43.50), (3.50, 43.27), (3.10, 43.10), (3.05, 42.92), (2.50, 42.87),
                             (2.12, 43.00), (2.20, 43.30), (2.80, 43.50), (3.20, 43.70), (3.70, 43.86), (4.10, 44.02)])],
        'roussillon': [('e', 2.70, 42.66, 32, 17)],
        'rhone_n': [('l', [(4.84, 45.50), (4.80, 45.25), (4.85, 44.95)], 12)],
        'rhone_s': [('e', 4.86, 44.15, 34, 30)],
        'provence': [('e', 6.02, 43.38, 58, 24)],
        'corse': [('e', 9.12, 42.15, 38, 92)],
    })

# ── 이탈리아 (20개 주) ────────────────────────────────────
MAPS['italy'] = build((6.4, 36.4, 18.8, 47.2), 660, ['Italy'], admin=dict(country='Italy', key='region'), rivers=['Po', 'Tevere', 'Adige'])

# ── 스페인 ────────────────────────────────────────────────
MAPS['spain'] = build((-9.7, 35.7, 4.6, 43.95), 760, ['Spain'], admin=dict(country='Spain', key='region'),
    rivers=['Ebro', 'Duero', 'Tajo', 'Guadiana', 'Guadalquivir', 'Miño'],
    regions={
        'riasbaixas': [('e', -8.68, 42.42, 22, 30)],
        'ribeirasacra': [('e', -7.35, 42.42, 26, 13)],
        'bierzo': [('e', -6.65, 42.60, 17, 12)],
        'toro': [('e', -5.42, 41.52, 16, 12)],
        'rueda': [('e', -4.92, 41.36, 20, 15)],
        'ribera': [('l', [(-4.35, 41.62), (-3.80, 41.66), (-3.25, 41.68)], 24)],
        'rioja': [('l', [(-3.02, 42.60), (-2.45, 42.46), (-1.95, 42.25)], 26)],
        'navarra': [('e', -1.72, 42.58, 18, 22)],
        'txakoli': [('e', -2.35, 43.25, 30, 8)],
        'aragon': [('e', -1.40, 41.50, 34, 20), ('e', 0.10, 42.05, 16, 12)],
        'priorat': [('e', 0.78, 41.20, 12, 10)],
        'penedes': [('e', 1.62, 41.40, 22, 16)],
        'costers': [('e', 0.92, 41.68, 14, 10), ('e', 3.00, 42.27, 11, 9)],
        'mancha': [('e', -3.15, 39.35, 105, 58)],
        'valdepenas': [('e', -3.38, 38.74, 19, 12)],
        'utiel': [('e', -1.22, 39.52, 20, 15)],
        'jumilla': [('e', -1.25, 38.50, 26, 17), ('e', -0.75, 38.48, 14, 12)],
        'extremadura': [('e', -6.35, 38.72, 48, 22)],
        'jerez': [('e', -6.13, 36.72, 20, 17)],
        'montilla': [('e', -4.62, 37.50, 18, 13), ('e', -4.40, 36.80, 14, 8)],
        'baleares': [('e', 2.85, 39.68, 10, 8)],
    })

# ── 미국 (주) ─────────────────────────────────────────────
def build_usa(width=760):
    P = Albers()
    states = {}
    for f in A1:
        p = f['properties']
        if p['admin'] == 'United States of America' and p['name'] not in ('Alaska', 'Hawaii'):
            states[p['name']] = shape(f['geometry'])
    P.fit(unary_union(list(states.values())), width)
    out = dict(proj=P.params(), admin={})
    out['sil'] = gpath(prj(P, unary_union(list(states.values()))).buffer(0).simplify(8), 200)
    for n, g in states.items():
        g = prj(P, g).buffer(0).simplify(0.4)
        out['admin'][n] = dict(d=gpath(g), c=cen(g))
    return out


MAPS['usa'] = build_usa()

MAPS['california'] = build((-124.9, 32.3, -113.9, 42.2), 520, ['United States of America'],
    admin=dict(country='United States of America', key='name'),
    regions={
        'mendocino': [('e', -123.30, 39.20, 20, 40)],
        'lake': [('e', -122.72, 39.00, 13, 15)],
        'sonoma': [('e', -122.88, 38.52, 24, 32)],
        'napa': [('l', [(-122.58, 38.62), (-122.42, 38.42), (-122.27, 38.22)], 16)],
        'sierra': [('l', [(-120.95, 38.78), (-120.70, 38.45), (-120.50, 38.08)], 24)],
        'lodi': [('e', -121.25, 38.13, 20, 18)],
        'valley': [('l', [(-121.00, 37.65), (-120.30, 37.05), (-119.75, 36.55), (-119.25, 35.70)], 52)],
        'bay': [('e', -121.85, 37.25, 22, 26)],
        'monterey': [('l', [(-121.62, 36.62), (-121.30, 36.35), (-121.00, 36.08)], 20)],
        'paso': [('e', -120.62, 35.58, 24, 20), ('e', -120.60, 35.20, 10, 9)],
        'santabarbara': [('e', -120.22, 34.76, 28, 19)],
        'south': [('e', -117.10, 33.50, 15, 13)],
    })
# 캘리포니아 지도에는 주 경계 중 캘리포니아와 이웃만 남긴다
_ca = MAPS['california']
_ca['admin'] = {k: v for k, v in _ca['admin'].items() if k in ('California', 'Nevada', 'Oregon', 'Arizona', 'Idaho', 'Utah')}

# ── 칠레 ──────────────────────────────────────────────────
MAPS['chile'] = build((-74.6, -41.6, -68.3, -26.4), 300, ['Chile'],
    regions={
        'copiapo': [('e', -70.30, -27.40, 32, 13)],
        'huasco': [('e', -70.75, -28.58, 32, 13)],
        'elqui': [('e', -70.85, -29.95, 44, 15)],
        'limari': [('e', -71.00, -30.65, 38, 17)],
        'choapa': [('e', -71.00, -31.75, 30, 15)],
        'aconcagua': [('e', -70.72, -32.80, 42, 14)],
        'casablanca': [('e', -71.40, -33.30, 15, 13)],
        'sanantonio': [('e', -71.50, -33.66, 13, 14)],
        'maipo': [('e', -70.68, -33.72, 34, 20)],
        'cachapoal': [('e', -70.80, -34.28, 36, 15)],
        'colchagua': [('e', -71.35, -34.65, 50, 17)],
        'curico': [('e', -71.20, -35.08, 44, 17)],
        'maule': [('e', -71.65, -35.72, 60, 38)],
        'itata': [('e', -72.40, -36.62, 46, 24)],
        'biobio': [('e', -72.40, -37.42, 40, 24)],
        'malleco': [('e', -72.40, -38.10, 30, 15)],
        'cautin': [('e', -72.60, -38.75, 28, 13)],
        'osorno': [('e', -73.00, -40.55, 28, 14)],
    })

# ── 아르헨티나 ────────────────────────────────────────────
MAPS['argentina'] = build((-73.6, -47.0, -61.5, -21.4), 330, ['Argentina'], admin=dict(country='Argentina', key='name'))

# ── 그 외 ─────────────────────────────────────────────────
MAPS['germany'] = build((5.7, 47.2, 15.2, 52.4), 460, ['Germany'], rivers=['Rhein', 'Mosel', 'Main', 'Elbe', 'Donau'],
    regions={
        'ahr': [('e', 7.05, 50.52, 9, 6)],
        'mittelrhein': [('l', [(7.15, 50.58), (7.60, 50.30), (7.75, 50.05)], 9)],
        'mosel': [('l', [(7.50, 50.33), (7.10, 50.05), (6.68, 49.76), (6.42, 49.55)], 13)],
        'nahe': [('e', 7.68, 49.80, 15, 11)],
        'rheingau': [('l', [(7.92, 50.01), (8.32, 50.03)], 10)],
        'rheinhessen': [('e', 8.15, 49.80, 20, 18)],
        'pfalz': [('l', [(8.15, 49.52), (8.02, 49.10)], 17)],
        'bergstrasse': [('e', 8.65, 49.70, 6, 10)],
        'franken': [('e', 9.95, 49.82, 42, 20)],
        'wuerttemberg': [('e', 9.22, 49.00, 26, 34)],
        'baden': [('l', [(8.72, 49.32), (8.42, 48.95), (8.02, 48.50), (7.75, 48.00), (7.65, 47.66)], 15), ('e', 9.20, 47.72, 14, 6)],
        'saale': [('e', 11.75, 51.20, 14, 10)],
        'sachsen': [('e', 13.55, 51.12, 14, 8)],
    })

MAPS['portugal'] = build((-9.8, 36.8, -6.0, 42.3), 230, ['Portugal'], rivers=['Duero', 'Tejo'],
    regions={
        'vinhoverde': [('e', -8.42, 41.72, 32, 42)],
        'douro': [('l', [(-7.95, 41.16), (-7.45, 41.18), (-6.95, 41.10)], 28)],
        'dao': [('e', -7.90, 40.55, 28, 24)],
        'bairrada': [('e', -8.50, 40.40, 13, 18)],
        'lisboa': [('e', -9.12, 39.15, 14, 36)],
        'tejo': [('e', -8.58, 39.30, 15, 30)],
        'alentejo': [('e', -7.80, 38.40, 62, 52)],
        'setubal': [('e', -8.85, 38.52, 16, 11)],
        'algarve': [('e', -8.20, 37.14, 55, 8)],
    })

MAPS['australia'] = build((112.5, -44.2, 154.5, -10.0), 420, ['Australia'], admin=dict(country='Australia', key='name'))
MAPS['newzealand'] = build((166.0, -47.6, 179.0, -34.0), 230, ['New Zealand'])
MAPS['southafrica'] = build((17.4, -35.05, 21.5, -31.3), 380, ['South Africa'],
    regions={
        'olifants': [('e', 18.62, -31.85, 13, 32)],
        'swartland': [('e', 18.72, -33.28, 30, 27)],
        'paarl': [('e', 18.98, -33.70, 12, 11)],
        'stellenbosch': [('e', 18.84, -33.95, 13, 11)],
        'franschhoek': [('e', 19.14, -33.90, 7, 6)],
        'constantia': [('e', 18.42, -34.03, 5, 8)],
        'elgin': [('e', 19.03, -34.18, 9, 7)],
        'walkerbay': [('e', 19.32, -34.40, 17, 8)],
        'breede': [('e', 19.75, -33.72, 40, 14)],
    })
MAPS['japan'] = build((128.8, 30.6, 146.2, 45.8), 330, ['Japan'], admin=dict(country='Japan', key='name'))
MAPS['china'] = build((73.0, 17.5, 135.5, 54.0), 420, ['China', 'Taiwan'], admin=dict(country='China', key='name'))


# ── 세계 ──────────────────────────────────────────────────
def build_world(width=1100):
    P = EqualEarth(width)
    clip = box(-180, -56, 180, 78)
    hi, rest = {}, []
    want = {'FRA', 'ITA', 'ESP', 'USA', 'CHL', 'ARG', 'DEU', 'PRT', 'AUS', 'NZL', 'ZAF', 'JPN', 'CHN', 'GEO', 'HUN',
            'AUT', 'GRC', 'ROU', 'RUS', 'BRA', 'GBR', 'KOR'}
    for f in A0_50:
        p = f['properties']
        if p['ADM0_A3'] == 'ATA':
            continue
        g = shape(f['geometry']).intersection(clip)
        if g.is_empty:
            continue
        g = prj(P, g).buffer(0).simplify(0.45)
        if p['ADM0_A3'] in want:
            hi[p['ADM0_A3']] = dict(d=gpath(g, 0.8), c=cen(g))
        else:
            rest.append(g)
    return dict(proj=P.params(), admin=hi, ctx=gpath(unary_union(rest), 0.8))


MAPS['world'] = build_world()

with open(OUT, 'w', encoding='utf-8') as f:
    json.dump(MAPS, f, ensure_ascii=False, separators=(',', ':'))
for k, v in MAPS.items():
    print(k, v['proj']['w'], v['proj']['h'], 'bytes', len(json.dumps(v)))
