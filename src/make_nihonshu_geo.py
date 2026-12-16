#!/usr/bin/env python3
"""니혼슈·본격소주 지도 좌표.  Natural Earth(퍼블릭 도메인) 10m admin_1 GeoJSON → nihonshu_geo.json

    python3 -I make_nihonshu_geo.py <natural-earth 폴더> nihonshu_geo.json

japan  : 일본 47개 도도부현(오키나와는 오른쪽 아래 작은 상자)
kyushu : 규슈·아마미·오키나와(본격소주 산지). 이즈 제도(도쿄 섬)는 오른쪽 작은 상자.
사쓰마(가고시마현에서 아마미 제외), 이키 섬, 아마미 제도, 이즈 제도는 섬 단위로 잘라 냄.
구마(히토요시·구마 분지)는 군·시 경계 자료가 없어 본문에서 점으로 표시."""
import json, math, os, sys
from shapely.geometry import shape, Point, box
from shapely.ops import unary_union

NE, OUT = sys.argv[1], sys.argv[2]
with open(os.path.join(NE, 'ne_10m_admin_1_states_provinces.geojson'), encoding='utf-8') as f:
    A1 = [x for x in json.load(f)['features'] if x['properties'].get('adm0_a3') == 'JPN']
PREF = {x['properties']['iso_3166_2']: shape(x['geometry']).buffer(0) for x in A1}
# Natural Earth는 아마미 제도(가고시마현)를 오키나와 쪽에 넣어 둠 → 북위 26.98도 위, 동경 128.3도 동쪽 섬은 가고시마로 옮김
_ok = list(PREF['JP-47'].geoms)
_am = [p for p in _ok if p.representative_point().y > 26.98 and p.representative_point().x > 128.3]
AMAMI = unary_union(_am)
PREF['JP-47'] = unary_union([p for p in _ok if p not in _am])
SATSUMA = PREF['JP-46']                        # 아마미를 뺀 가고시마현 = GI 사쓰마의 범위
PREF['JP-46'] = unary_union([PREF['JP-46'], AMAMI])


class Eq:
    def __init__(s, bbox, width, ox=0, oy=0, c=None):
        s.lon0, s.lat0, s.lon1, s.lat1 = bbox
        s.c = c or math.cos(math.radians((s.lat0 + s.lat1) / 2))
        s.k = width / ((s.lon1 - s.lon0) * s.c)
        s.w, s.h = width, round((s.lat1 - s.lat0) * s.k, 1)
        s.ox, s.oy = ox, oy

    def __call__(s, lon, lat):
        return (s.ox + (lon - s.lon0) * s.c * s.k, s.oy + (s.lat1 - lat) * s.k)

    def d(s):
        return dict(lon0=s.lon0, lat1=s.lat1, c=s.c, k=s.k, w=s.w, h=s.h, ox=s.ox, oy=s.oy)


def path(geom, P, tol, mn=.5):
    clip = box(P.lon0, P.lat0, P.lon1, P.lat1)
    g = geom.intersection(clip).simplify(tol, preserve_topology=True)
    polys = [g] if g.geom_type == 'Polygon' else [p for p in getattr(g, 'geoms', []) if p.geom_type == 'Polygon']
    out = []
    for p in polys:
        for ring in [p.exterior, *p.interiors]:
            pts = [P(x, y) for x, y in ring.coords]
            if len(pts) < 4:
                continue
            xs = [a for a, _ in pts]; ys = [b for _, b in pts]
            if max(xs) - min(xs) < mn and max(ys) - min(ys) < mn:
                continue
            out.append('M' + 'L'.join(f'{x:.1f},{y:.1f}' for x, y in pts) + 'Z')
    return ''.join(out)


def parts(g):
    return list(g.geoms) if g.geom_type == 'MultiPolygon' else [g]


def ctr(g, P):
    p = max(parts(g), key=lambda q: q.area).representative_point()
    return [round(v, 1) for v in P(p.x, p.y)]


# ── 일본 전체 ────────────────────────────────────────────
JM = Eq((128.6, 30.6, 146.0, 45.6), 560)
OK = Eq((126.6, 25.95, 130.1, 28.6), 0, c=JM.c)        # 오키나와·아마미 상자: 본 지도와 같은 축척
OK.k = JM.k; OK.w = round((OK.lon1 - OK.lon0) * OK.c * OK.k, 1); OK.h = round((OK.lat1 - OK.lat0) * OK.k, 1)
OK.ox, OK.oy = JM.w - OK.w - 14, JM.h - OK.h - 14
japan = dict(proj=JM.d(), inset=OK.d(), pref={})
for iso, g in PREF.items():
    if iso == 'JP-47':
        japan['pref'][iso] = dict(d=path(g, OK, .004, .3), c=ctr(g, OK))
    elif iso == 'JP-46':
        japan['pref'][iso] = dict(d=path(SATSUMA, JM, .01) + path(AMAMI, OK, .004, .3), c=ctr(SATSUMA, JM))
    else:
        japan['pref'][iso] = dict(d=path(g, JM, .01), c=ctr(g, JM))

# ── 규슈·아마미·오키나와 ─────────────────────────────────
KM = Eq((127.6, 26.05, 132.25, 34.05), 400)
IZ = Eq((139.05, 32.4, 140.0, 34.85), 0, c=KM.c)
IZ.k = KM.k * .55; IZ.w = round((IZ.lon1 - IZ.lon0) * IZ.c * IZ.k, 1); IZ.h = round((IZ.lat1 - IZ.lat0) * IZ.k, 1)
IZ.ox, IZ.oy = KM.w - IZ.w - 16, KM.h * .40
amami, satsuma = AMAMI, SATSUMA
naga = PREF['JP-42']
iki = [p for p in parts(naga) if p.contains(Point(129.71, 33.79))][0]
izu = unary_union([p for p in parts(PREF['JP-13']) if p.representative_point().y < 34.85])
ky = ['JP-40', 'JP-41', 'JP-42', 'JP-43', 'JP-44', 'JP-45', 'JP-46', 'JP-47']
kyushu = dict(proj=KM.d(), inset=IZ.d(), pref={}, ctx='')
for iso in ky:
    kyushu['pref'][iso] = dict(d=path(PREF[iso], KM, .004, .4), c=ctr(PREF[iso], KM))
kyushu['ctx'] = path(unary_union([PREF[i] for i in ('JP-35', 'JP-38', 'JP-39', 'JP-34')]), KM, .006)
kyushu['satsuma'] = dict(d=path(satsuma, KM, .004, .4), c=ctr(satsuma, KM))
kyushu['amami'] = dict(d=path(amami, KM, .003, .3), c=ctr(amami, KM))
kyushu['iki'] = dict(d=path(iki, KM, .002, .2), c=ctr(iki, KM))
kyushu['izu'] = dict(d=path(izu, IZ, .002, .15), c=ctr(izu, IZ))

json.dump(dict(japan=japan, kyushu=kyushu), open(OUT, 'w', encoding='utf-8'), ensure_ascii=False)
print(OUT, os.path.getsize(OUT) // 1024, 'KB', 'japan', JM.w, JM.h, 'kyushu', KM.w, KM.h, 'izu box', IZ.w, IZ.h)
