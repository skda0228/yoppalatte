"""07~11 챕터 지도 좌표 만들기 (shapely 없이 직접 투영·자르기·단순화).
Natural Earth(퍼블릭 도메인) GeoJSON을 내려받아 more_geo.json을 만든다.
  python3 src/make_more_geo.py  /경로/ne_50m_admin_0_countries.geojson  /경로/ne_10m_admin_1_states_provinces.geojson
내려받기: https://github.com/nvkelso/natural-earth-vector (geojson 폴더)
투영은 등장방형(가운데 위도의 cos로 가로 보정). 결과 좌표는 픽셀, 소수 첫째 자리."""
import json, math, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))

# 이름: (서경 끝, 동경 끝, 남쪽, 북쪽, 가로 픽셀, 기준 위도, 주 단위로 그릴 나라)
MAPS = {
    'tropics': dict(lon=(-118, -33), lat=(-27, 31), w=1000, lat0=0, admin1=('MEX',)),
    'korea': dict(lon=(124.4, 130.1), lat=(33.0, 38.75), w=560, lat0=36, admin1=('KOR',)),
    'europe': dict(lon=(-11, 46), lat=(35, 70.5), w=900, lat0=53, admin1=()),
}


def proj_fn(m):
    lo0, lo1 = m['lon']
    la0, la1 = m['lat']
    c = math.cos(math.radians(m['lat0']))
    k = m['w'] / ((lo1 - lo0) * c)
    h = (la1 - la0) * k
    return (lambda lon, lat: ((lon - lo0) * c * k, (la1 - lat) * k)), round(h, 1), dict(lon0=lo0, lat1=la1, c=round(c, 6), k=round(k, 6))


def clip(ring, x0, y0, x1, y1):
    """Sutherland–Hodgman, 사각형으로 고리 자르기."""
    def cut(pts, inside, inter):
        out = []
        n = len(pts)
        for i in range(n):
            a, b = pts[i - 1], pts[i]
            ia, ib = inside(a), inside(b)
            if ib:
                if not ia:
                    out.append(inter(a, b))
                out.append(b)
            elif ia:
                out.append(inter(a, b))
        return out

    def ix(a, b, x):
        t = (x - a[0]) / (b[0] - a[0])
        return (x, a[1] + t * (b[1] - a[1]))

    def iy(a, b, y):
        t = (y - a[1]) / (b[1] - a[1])
        return (a[0] + t * (b[0] - a[0]), y)

    p = ring
    for inside, inter in ((lambda q: q[0] >= x0, lambda a, b: ix(a, b, x0)), (lambda q: q[0] <= x1, lambda a, b: ix(a, b, x1)),
                          (lambda q: q[1] >= y0, lambda a, b: iy(a, b, y0)), (lambda q: q[1] <= y1, lambda a, b: iy(a, b, y1))):
        if not p:
            break
        p = cut(p, inside, inter)
    return p


def dp(pts, tol):
    """Douglas–Peucker."""
    if len(pts) < 3:
        return pts
    keep = [False] * len(pts)
    keep[0] = keep[-1] = True
    st = [(0, len(pts) - 1)]
    while st:
        i, j = st.pop()
        ax, ay = pts[i]
        bx, by = pts[j]
        dx, dy = bx - ax, by - ay
        L = math.hypot(dx, dy) or 1e-9
        best, bi = -1, -1
        for k in range(i + 1, j):
            px, py = pts[k]
            d = abs(dy * px - dx * py + bx * ay - by * ax) / L
            if d > best:
                best, bi = d, k
        if best > tol:
            keep[bi] = True
            st += [(i, bi), (bi, j)]
    return [p for p, f in zip(pts, keep) if f]


def area(r):
    return abs(sum(r[i - 1][0] * r[i][1] - r[i][0] * r[i - 1][1] for i in range(len(r)))) / 2


def to_d(geom, P, W, H, tol=0.5, min_area=1.5):
    polys = geom['coordinates'] if geom['type'] == 'MultiPolygon' else [geom['coordinates']]
    out = []
    for poly in polys:
        for ring in poly:
            pts = [P(lon, lat) for lon, lat in ring]
            pts = clip(pts, -2, -2, W + 2, H + 2)
            if len(pts) < 3:
                continue
            fx, fy = pts[0]
            far = max(range(len(pts)), key=lambda i: (pts[i][0] - fx) ** 2 + (pts[i][1] - fy) ** 2)
            pts = dp(pts[:far + 1], tol)[:-1] + dp(pts[far:] + [pts[0]], tol)[:-1]
            if len(pts) < 3 or area(pts) < min_area:
                continue
            out.append('M' + 'L'.join(f'{x:.1f},{y:.1f}' for x, y in pts) + 'Z')
    return ''.join(out)


def main(adm0_path, adm1_path):
    with open(adm0_path, encoding='utf-8') as f:
        adm0 = json.load(f)['features']
    with open(adm1_path, encoding='utf-8') as f:
        adm1 = json.load(f)['features']
    res = {}
    for name, m in MAPS.items():
        P, H, pr = proj_fn(m)
        W = m['w']
        land = {}
        for ft in adm0:
            pp = ft['properties']
            iso = pp.get('ADM0_A3') or pp.get('ISO_A3')
            d = to_d(ft['geometry'], P, W, H)
            if d:
                land[iso] = d
        admin = {}
        for ft in adm1:
            pp = ft['properties']
            if pp.get('adm0_a3') in m['admin1']:
                d = to_d(ft['geometry'], P, W, H, tol=0.4, min_area=0.8)
                if d:
                    admin[pp['adm0_a3'] + ':' + (pp.get('name_en') or pp.get('name') or pp.get('gn_name') or '?')] = d
        res[name] = dict(w=W, h=H, proj=pr, land=land, admin=admin)
        print(name, W, H, len(land), 'countries', len(admin), 'admin')
    out = os.path.join(HERE, 'more_geo.json')
    with open(out, 'w', encoding='utf-8') as f:
        json.dump(res, f, ensure_ascii=False, separators=(',', ':'))
    print(out, os.path.getsize(out) // 1024, 'KB')


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
