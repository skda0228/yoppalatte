#!/usr/bin/env python3
"""영국 안의 스페이사이드 지도 좌표 → uk_geo.json
  python3 src/make_uk_geo.py <ne_10m_admin_0_map_units.geojson>
Natural Earth(퍼블릭 도메인, https://github.com/nvkelso/natural-earth-vector 의 geojson 폴더). 투영과 단순화는 make_more_geo.py의 함수를 그대로 씀."""
import json, os, sys
from make_more_geo import proj_fn, to_d

HERE = os.path.dirname(os.path.abspath(__file__))
M = dict(lon=(-10.85, 6.85), lat=(49.8, 61.0), w=400, lat0=55.5)
UNITS = {'SCT': 'scotland', 'ENG': 'england', 'WLS': 'wales', 'NIR': 'ni', 'IRL': 'ireland', 'IMN': 'man'}


def main(fn):
    P, H, pr = proj_fn(M)
    land = {}
    for ft in json.load(open(fn, encoding='utf-8'))['features']:
        k = UNITS.get(ft['properties'].get('GU_A3'))
        if k:
            land[k] = to_d(ft['geometry'], P, M['w'], H, tol=.22, min_area=.8)
    assert len(land) == len(UNITS), land.keys()
    out = os.path.join(HERE, 'uk_geo.json')
    json.dump(dict(w=M['w'], h=H, proj=pr, land=land), open(out, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    print(os.path.getsize(out) // 1024, 'KB', M['w'], H, {k: len(v) for k, v in land.items()})


if __name__ == '__main__':
    main(sys.argv[1])
