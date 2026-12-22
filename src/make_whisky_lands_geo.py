"""위스키 나라별 페이지 지도 좌표. Natural Earth(퍼블릭 도메인) GeoJSON → whisky_lands_geo.json
  python3 src/make_whisky_lands_geo.py <ne_10m_admin_0_countries.geojson> <ne_10m_admin_1_states_provinces.geojson> <ne_50m_admin_0_countries.geojson>
투영과 자르기, 단순화는 make_more_geo.py의 함수를 그대로 씀."""
import json, os, sys
from make_more_geo import proj_fn, to_d

HERE = os.path.dirname(os.path.abspath(__file__))
# 이름: 범위(경도, 위도), 가로 픽셀, 기준 위도, 자세한 나라 윤곽을 쓸지, 주 단위로 그릴 곳(나라, 이름들 또는 None=모두)
MAPS = {
    'kentucky': dict(lon=(-89.7, -81.5), lat=(34.6, 39.3), w=620, lat0=37, fine=True, adm=[('USA', ('Kentucky', 'Tennessee', 'Indiana', 'Ohio', 'Illinois', 'Missouri', 'Virginia', 'West Virginia', 'North Carolina', 'Georgia', 'Alabama', 'Mississippi', 'Arkansas', 'South Carolina'))]),
    'taiwan': dict(lon=(119.2, 122.6), lat=(21.7, 25.5), w=360, lat0=23.6, fine=True, adm=[('TWN', None)]),
    'india': dict(lon=(67.5, 97.8), lat=(6.5, 36.8), w=520, lat0=22, fine=False, adm=[('IND', ('Karnataka', 'Goa', 'Uttar Pradesh', 'Haryana'))]),
    'ireland': dict(lon=(-10.9, -5.2), lat=(51.2, 55.6), w=420, lat0=53.4, fine=True, adm=[]),
    'canada': dict(lon=(-128, -58), lat=(41, 62), w=700, lat0=50, fine=False, adm=[('CAN', ('Alberta', 'Manitoba', 'Ontario'))]),
    'globe': dict(lon=(-20, 180), lat=(-48, 66), w=1000, lat0=20, fine=False, adm=[]),
}


def main(a0, a1, a50):
    ld = lambda p: json.load(open(p, encoding='utf-8'))['features']
    fine, adm1, coarse = ld(a0), ld(a1), ld(a50)
    res = {}
    for name, m in MAPS.items():
        P, H, pr = proj_fn(m)
        W = m['w']
        land, admin = {}, {}
        for ft in (fine if m['fine'] else coarse):
            d = to_d(ft['geometry'], P, W, H, tol=.5, min_area=2 if name != 'globe' else 1.2)
            if d:
                land[ft['properties'].get('ADM0_A3')] = d
        for iso, names in m['adm']:
            for ft in adm1:
                pp = ft['properties']
                n = pp.get('name_en') or pp.get('name')
                if pp.get('adm0_a3') == iso and (names is None or n in names):
                    d = to_d(ft['geometry'], P, W, H, tol=.5, min_area=1)
                    if d:
                        admin[n] = d
        res[name] = dict(w=W, h=H, proj=pr, land=land, admin=admin)
        print(name, W, H, len(land), list(admin))
    out = os.path.join(HERE, 'whisky_lands_geo.json')
    json.dump(res, open(out, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    print(os.path.getsize(out) // 1024, 'KB')


if __name__ == '__main__':
    main(*sys.argv[1:4])
