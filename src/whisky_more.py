"""위스키 페이지 덧붙임: 증류소 설명 창(팝업), 맥캘란 미들컷, 일본 위스키 특집, 카발란 솔리스트 특집.
그림은 모두 여기서 직접 그린 SVG(증류기, 통, 블렌딩 그림, 위치 지도). 라벨과 병 모양은 그리지 않음.
지도 윤곽은 whisky_geo.json, nihonshu_geo.json(Natural Earth, 퍼블릭 도메인)에서 줄여 씀."""
import json, os, re
from lib import tint, INK, INK2, INK3, SANS, MONO, T, badge, chart, box, table, numlist, mapbox

HERE = os.path.dirname(os.path.abspath(__file__))
with open(os.path.join(HERE, 'whisky_geo.json'), encoding='utf-8') as _f:
    WG = json.load(_f)
with open(os.path.join(HERE, 'nihonshu_geo.json'), encoding='utf-8') as _f:
    NG = json.load(_f)

COP, COP_S = '#B4622D', '#F6E3D3'
JPC, TWC = '#3E6FA0', '#B8243B'


def tx(x, y, s, size=12, weight=600, fill=INK, anchor='start', font=SANS):
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-family="{font}" font-size="{size}" font-weight="{weight}" fill="{fill}" '
            f'text-anchor="{anchor}">{s}</text>')


def PS(lon, lat):
    p = WG['scot']['proj']
    return (lon - p['lon0']) * p['c'] * p['k'], (p['lat1'] - lat) * p['k']


def PJ(lon, lat):
    p = NG['japan']['proj']
    return p['ox'] + (lon - p['lon0']) * p['c'] * p['k'], p['oy'] + (p['lat1'] - lat) * p['k']


def simplify(d, step=3.0):
    """작은 위치 지도용으로 점을 줄인 경로."""
    out = []
    for sub in re.findall(r'M[^M]+', d):
        pts = [tuple(map(float, p)) for p in re.findall(r'(-?[\d.]+),(-?[\d.]+)', sub)]
        if len(pts) < 3:
            continue
        keep = [pts[0]]
        for p in pts[1:]:
            if abs(p[0] - keep[-1][0]) + abs(p[1] - keep[-1][1]) >= step:
                keep.append(p)
        if len(keep) >= 3:
            out.append('M' + 'L'.join(f'{x:.0f},{y:.0f}' for x, y in keep) + 'Z')
    return ''.join(out)


SCOT_LOC = simplify(WG['scot']['land'], 4)
JP_LOC = simplify(''.join(v['d'] for k, v in NG['japan']['pref'].items() if k != 'JP-47'), 5)


def symbols():
    """위치 지도에 되풀이해 쓰는 윤곽. 페이지에 한 번만 둠."""
    w, h = WG['scot']['proj']['w'], WG['scot']['proj']['h']
    jw, jh = NG['japan']['proj']['w'], NG['japan']['proj']['h']
    return (f'<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs>'
            f'<symbol id="loc-scot" viewBox="0 0 {w} {h:.0f}"><path d="{SCOT_LOC}" fill="#ECE6D6" stroke="#B9B09A" stroke-width="2"/></symbol>'
            f'<symbol id="loc-jp" viewBox="0 0 {jw} {jh:.0f}"><path d="{JP_LOC}" fill="#E4EBF2" stroke="#A9B6C3" stroke-width="2"/></symbol>'
            f'</defs></svg>')


def locator(kind, lon, lat, color):
    if kind == 'scot':
        w, h = WG['scot']['proj']['w'], WG['scot']['proj']['h']
        x, y = PS(lon, lat)
        cap = '스코틀랜드'
    else:
        w, h = NG['japan']['proj']['w'], NG['japan']['proj']['h']
        x, y = PJ(lon, lat)
        cap = '일본'
    return (f'<svg class="pop-loc" viewBox="0 0 {w} {h:.0f}" role="img" aria-label="{cap} 지도 위의 위치">'
            f'<use href="#loc-{kind}" width="{w}" height="{h:.0f}"/>'
            f'<circle cx="{x:.0f}" cy="{y:.0f}" r="30" fill="{color}" fill-opacity=".18"/>'
            f'<circle cx="{x:.0f}" cy="{y:.0f}" r="13" fill="{color}" stroke="#fff" stroke-width="4"/></svg>')


# ── 증류기 그림 ──────────────────────────────────────────
def still_svg(neck='mid', shape='onion', lyne='flat', purifier=False, fire=False, worm=False, ball=False, lantern=False,
              label='', triple=False, small=False, big=False, column=False):
    W, H = 240, 160
    o = [f'<svg class="pop-still" viewBox="0 0 {W} {H}" role="img" aria-label="직접 그린 증류기 그림. {label}">']
    if triple:
        for i, x in enumerate((40, 112, 184)):
            o.append(f'<ellipse cx="{x}" cy="104" rx="24" ry="20" fill="{COP_S}" stroke="{COP}" stroke-width="2"/>')
            o.append(f'<path d="M{x - 7},86 L{x - 4},58 h8 L{x + 7},86 Z" fill="{COP_S}" stroke="{COP}" stroke-width="2"/>')
            o.append(tx(x, 142, ('워시', '중간', '스피릿')[i], 11, 800, INK, 'middle'))
            if i < 2:
                o.append(f'<path d="M{x + 4},60 q30,-10 40,24" fill="none" stroke="{COP}" stroke-width="2"/>')
        o.append(tx(W / 2, 22, '세 번 증류', 12, 800, COP, 'middle'))
        o.append('</svg>')
        return ''.join(o)
    if column:
        for x, hh in ((60, 110), (110, 110)):
            o.append(f'<rect x="{x - 14}" y="{140 - hh}" width="28" height="{hh}" rx="6" fill="#E6ECF1" stroke="#6B8296" stroke-width="2"/>')
            for yy in range(40, 135, 14):
                o.append(f'<line x1="{x - 14}" y1="{yy}" x2="{x + 14}" y2="{yy}" stroke="#9FB0BF" stroke-width="1"/>')
        o.append(f'<path d="M74,40 h22" stroke="#6B8296" stroke-width="2"/>')
        o.append(tx(160, 70, '연속식', 12, 800, '#4E6477', 'start'))
        o.append(tx(160, 86, '증류기', 12, 800, '#4E6477', 'start'))
        o.append('</svg>')
        return ''.join(o)
    cx, base = 72, 132
    rx, ry = (46, 32) if big else (28, 22) if small else (38, 28)
    cy = base - ry
    top = cy - ry + 4
    if shape == 'pear':
        o.append(f'<path d="M{cx - rx},{cy + 6} C{cx - rx},{base + 2} {cx + rx},{base + 2} {cx + rx},{cy + 6} '
                 f'C{cx + rx},{cy - 10} {cx + 12},{top - 4} {cx + 10},{top} H{cx - 10} C{cx - 12},{top - 4} {cx - rx},{cy - 10} {cx - rx},{cy + 6} Z" '
                 f'fill="{COP_S}" stroke="{COP}" stroke-width="2.2"/>')
    else:
        o.append(f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="{COP_S}" stroke="{COP}" stroke-width="2.2"/>')
    nh = {'short': 26, 'mid': 46, 'tall': 72}[neck]
    y0 = top
    if lantern:
        o.append(f'<path d="M{cx - 11},{y0} C{cx - 22},{y0 - 4} {cx - 22},{y0 - 20} {cx - 10},{y0 - 24} H{cx + 10} '
                 f'C{cx + 22},{y0 - 20} {cx + 22},{y0 - 4} {cx + 11},{y0} Z" fill="{COP_S}" stroke="{COP}" stroke-width="2"/>')
        y0 -= 24
        nh -= 14
    yt = y0 - nh
    o.append(f'<path d="M{cx - 10},{y0} L{cx - 5},{yt} h10 L{cx + 10},{y0} Z" fill="{COP_S}" stroke="{COP}" stroke-width="2"/>')
    if ball:
        o.append(f'<circle cx="{cx}" cy="{y0 - 8}" r="12" fill="{COP_S}" stroke="{COP}" stroke-width="2"/>')
    ex = 176
    if lyne == 'down':
        o.append(f'<path d="M{cx + 4},{yt + 2} L{ex},{yt + 26}" stroke="{COP}" stroke-width="3" fill="none" stroke-linecap="round"/>')
        ey = yt + 26
    elif lyne == 'up':
        o.append(f'<path d="M{cx + 4},{yt + 2} L{ex},{yt - 12}" stroke="{COP}" stroke-width="3" fill="none" stroke-linecap="round"/>')
        ey = yt - 12
    elif lyne == 'ubend':
        o.append(f'<path d="M{cx + 4},{yt + 2} H{cx + 36} q8,0 8,10 v12 q0,10 10,10 h6 q10,0 10,-10 v-12 q0,-10 8,-10 H{ex}" '
                 f'stroke="{COP}" stroke-width="3" fill="none" stroke-linecap="round"/>')
        o.append(f'<path d="M{cx + 59},{yt + 34} C{cx + 59},{yt + 60} {cx + 30},{yt + 70} {cx + 16},{top + 8}" stroke="{COP}" stroke-width="1.6" fill="none" stroke-dasharray="3 2"/>')
        o.append(tx(cx + 66, yt + 52, '되돌림관', 9.5, 700, INK2))
        ey = yt + 2
    else:
        o.append(f'<path d="M{cx + 4},{yt + 2} H{ex}" stroke="{COP}" stroke-width="3" fill="none" stroke-linecap="round"/>')
        ey = yt + 2
    if purifier:
        px = cx + 58
        py = yt + 2 + (ey - yt - 2) * (px - cx) / (ex - cx)
        o.append(f'<rect x="{px - 7}" y="{py - 12}" width="14" height="24" rx="4" fill="#fff" stroke="{COP}" stroke-width="2"/>')
        o.append(f'<path d="M{px},{py + 12} C{px},{py + 40} {cx + 30},{top + 20} {cx + 18},{top + 10}" stroke="{COP}" stroke-width="1.6" fill="none" stroke-dasharray="3 2"/>')
        o.append(tx(px + 10, py - 14, '정류기', 9.5, 700, INK2))
    if worm:
        o.append(f'<rect x="{ex}" y="{min(ey, 60) - 6}" width="52" height="{base - min(ey, 60) + 6}" rx="6" fill="#E3EEF3" stroke="#7E9AAA" stroke-width="1.6"/>')
        yy = min(ey, 60) + 6
        coil = f'M{ex + 6},{ey}'
        while yy < base - 10:
            coil += f' Q{ex + 46},{yy} {ex + 26},{yy + 8} Q{ex + 6},{yy + 16} {ex + 26},{yy + 16}'
            yy += 16
        o.append(f'<path d="{coil}" fill="none" stroke="{COP}" stroke-width="2"/>')
        o.append(tx(ex + 26, base + 16, '웜 텁', 10, 700, INK2, 'middle'))
    else:
        o.append(f'<rect x="{ex}" y="{ey - 4}" width="20" height="{base - ey + 4}" rx="8" fill="#EEF1F3" stroke="#8D9AA4" stroke-width="1.6"/>')
        o.append(tx(ex + 10, base + 16, '냉각기', 10, 700, INK2, 'middle'))
    if fire:
        for fx in (cx - 18, cx, cx + 18):
            o.append(f'<path d="M{fx - 6},{base + 14} q-2,-10 6,-16 q-1,8 6,10 q0,4 -6,6 z" fill="#F3B07A" stroke="#D9773A" stroke-width="1"/>')
        o.append(tx(cx, base + 26, '직화', 10, 800, '#B5561F', 'middle'))
    if label:
        o.append(tx(8, 16, label, 11, 800, COP))
    o.append('</svg>')
    return ''.join(o)


def blend_svg(srcs, out, col):
    """원액들이 한 병으로 모이는 그림. 병 모양은 그리지 않고 상자로."""
    W, H = 240, 166
    n = len(srcs)
    o = [f'<svg class="pop-still" viewBox="0 0 {W} {H}" role="img" aria-label="{", ".join(s for s, _ in srcs)}의 원액을 섞어 {out}">']
    for i, (s, kind) in enumerate(srcs):
        y = 22 + i * (110 / max(n - 1, 1)) if n > 1 else 80
        c = '#C9A24A' if kind == 'grain' else COP
        o.append(f'<rect x="6" y="{y - 14}" width="92" height="28" rx="8" fill="{tint(c, .2)}" stroke="{c}" stroke-width="1.6"/>')
        o.append(tx(52, y + 4.5, s, 11.5, 800, INK, 'middle'))
        o.append(tx(52, y + 26, '그레인' if kind == 'grain' else '몰트', 9.5, 700, INK3, 'middle'))
        o.append(f'<path d="M100,{y} C130,{y} 130,78 156,78" fill="none" stroke="{INK3}" stroke-width="1.6"/>')
    o.append(f'<rect x="156" y="56" width="78" height="44" rx="10" fill="{tint(col, .18)}" stroke="{col}" stroke-width="2.2"/>')
    o.append(tx(195, 83, out, 13, 800, INK, 'middle'))
    o.append('</svg>')
    return ''.join(o)


def cask_svg(inner, col, note=''):
    """통 하나. 안쪽 띠의 색은 그 전에 담겼던 술."""
    W, H = 240, 160
    o = [f'<svg class="pop-still" viewBox="0 0 {W} {H}" role="img" aria-label="직접 그린 통 그림. 그 전에 담긴 술: {inner}">',
         f'<path d="M60,28 C46,60 46,100 60,132 H180 C194,100 194,60 180,28 Z" fill="#EADBC8" stroke="#7A4E2A" stroke-width="2.2"/>',
         f'<path d="M66,34 C54,62 54,98 66,126 H174 C186,98 186,62 174,34 Z" fill="{tint(col, .45)}" stroke="none"/>']
    for x in (92, 120, 148):
        o.append(f'<line x1="{x}" y1="30" x2="{x}" y2="130" stroke="#B9987A" stroke-width="1"/>')
    for y in (48, 112):
        o.append(f'<path d="M52,{y} H188" stroke="#7A4E2A" stroke-width="3"/>')
    o.append(tx(120, 84, inner, 13, 800, INK, 'middle'))
    if note:
        o.append(tx(120, 152, note, 10, 700, INK2, 'middle'))
    o.append('</svg>')
    return ''.join(o)


# ── 설명 창 자료 ─────────────────────────────────────────
# (id, 이름, 원어, 산지 꼬리표, 색, 위치(kind, lon, lat) 또는 None, 그림, [(항목, 내용)], 출처 한 줄)
SC = dict(islay='#3F5A4C', highland='#B07A2A', speyside='#A3462B', lowland='#7FA35B', campbeltown='#3E6FA0')

POPS = [
    ('laphroaig', '라프로익', 'Laphroaig', '아일라', SC['islay'], ('scot', -6.152, 55.630),
     still_svg('mid', label='증류기 7대'),
     [('세운 해', '1815년, 존스턴 형제. 아일라 남쪽 해안, 바닷가에 걸터앉은 증류소'),
      ('주인', '산토리 글로벌 스피리츠'),
      ('증류', '증류기 7대. 스피릿 스틸 하나는 다른 것의 두 배 크기(위스키피디아). 초류를 45분 흘려보낸 뒤 첫 컷'),
      ('맥아', '자체 플로어 몰팅, 처음 쓰던 피트 가마를 지금도 사용. 맥아의 15~20%를 증류소에서 몰팅(출처마다 다름). 맥아 40~45 ppm')],
     '라프로익 공식 사이트, 산토리, 위스키피디아'),
    ('lagavulin', '라가불린', 'Lagavulin', '아일라', SC['islay'], ('scot', -6.126, 55.636),
     still_svg('mid', 'pear', label='배 모양 증류기 4대'),
     [('세운 해', '1816년, 존 존스턴. 라가불린 만, 두니벡 성 폐허 옆'),
      ('주인', '디아지오(1997년부터)'),
      ('증류', '배 모양 증류기 4대(디아지오). 발효 55시간 이상, 두 번째 증류가 아주 긴 편(위스키피디아)'),
      ('맥아', '35 ppm')],
     '디아지오 말츠닷컴, 위스키피디아'),
    ('ardbeg', '아드벡', 'Ardbeg', '아일라', SC['islay'], ('scot', -6.108, 55.641),
     still_svg('mid', lyne='down', purifier=True, label='스피릿 스틸에 정류기'),
     [('세운 해', '1815년, 아일라 남쪽 해안'),
      ('주인', '1997년 글렌모렌지 컴퍼니가 인수, 지금은 모엣 헤네시(LVMH)'),
      ('증류', '구리 증류기 4대. 스피릿 스틸의 라인 암에 정류기(퓨리파이어), 과일과 꽃 같은 단맛을 보탠다는 설명(모엣 헤네시 재팬)'),
      ('맥아', '아드벡 10년 55 ppm(LVMH). 출처에 따라 50~65 ppm')],
     'LVMH, 모엣 헤네시 재팬'),
    ('caolila', '쿨 일라', 'Caol Ila', '아일라', SC['islay'], ('scot', -6.109, 55.855),
     still_svg('mid', label='증류기 6대'),
     [('세운 해', '1846년, 헥터 헨더슨. 아일라 해협을 내려다보는 북동쪽 해안, 포트 애스케이그 옆'),
      ('주인', '디아지오(1997년부터)'),
      ('증류', '1970년대 초 증류기를 2대에서 6대로 늘리며 다시 지어 아일라에서 가장 큰 증류소. 증류기 모양은 옛것 그대로(디아지오)'),
      ('맥아', '35 ppm. 피트 없는 원액도 생산(위스키피디아)')],
     '디아지오 말츠닷컴, 위스키피디아'),
    ('bruichladdich', '브룩라디', 'Bruichladdich', '아일라', SC['islay'], ('scot', -6.362, 55.766),
     still_svg('mid', label='증류기 4대'),
     [('세운 해', '1881년, 하비 형제. 로크 인달 기슭'),
      ('주인', '레미 쿠앵트로(2012년부터)'),
      ('세 갈래', '브룩라디는 피트 없음, 포트 샬롯은 40 ppm, 옥토모어는 80 ppm 넘게'),
      ('보리', '아일라에서 기른 보리가 생산의 52%. 2004년 아일라 재배 보리 첫 시험'),
      ('증류', '증류기 4대, 빅토리아 시대 설비를 현대화하지 않은 증류소(위스키피디아)')],
     '브룩라디 공식 사이트, 레미 쿠앵트로, 위스키피디아'),
    ('talisker', '탈리스커', 'Talisker', '하일랜드(스카이 섬)', SC['highland'], ('scot', -6.356, 57.302),
     still_svg('tall', lyne='ubend', worm=True, label='U자 라인 암과 웜 텁'),
     [('세운 해', '1830년, 맥애스킬 형제. 스카이 섬 로크 하포트 기슭 카보스트, 스카이에서 가장 오래된 증류소'),
      ('주인', '디아지오(1997년부터)'),
      ('증류', '증류기 5대(키 큰 워시 스틸 2, 작은 스피릿 스틸 3), 웜 텁 냉각기. 워시 스틸 라인 암의 U자 굽이 가장 낮은 곳의 관이 무거운 증기를 솥으로 되돌림(위스키피디아)'),
      ('맥아', '10년이 22 ppm. 법으로는 하일랜드')],
     '디아지오 말츠닷컴, 위스키피디아'),
    ('glenmorangie', '글렌모렌지', 'Glenmorangie', '하일랜드', SC['highland'], ('scot', -4.035, 57.828),
     still_svg('tall', label='목 높이 5.14 m'),
     [('세운 해', '1843년, 윌리엄 매시선. 테인, 도녹 만 옆'),
      ('주인', '모엣 헤네시(LVMH)'),
      ('증류', '스코틀랜드에서 가장 키 큰 증류기, 목 높이 5.14 m(LVMH). 기린의 키와 같아 기린이 상징(글렌모렌지). 증류기 12대'),
      ('술', '긴 목에서 환류가 많아 깨끗하고 섬세한 술이라는 설명')],
     'LVMH, 글렌모렌지 공식 사이트, 위스키피디아'),
    ('macallan', '맥캘란', 'The Macallan', '스페이사이드', SC['speyside'], ('scot', -3.208, 57.485),
     still_svg('short', small=True, label='묘하게 작은 증류기'),
     [('세운 해', '1824년부터 이스터 엘키스에서 증류, 알렉산더 리드. 스페이 강이 영지를 지남'),
      ('주인', '에드링턴(1999년부터, 위스키피디아)'),
      ('증류', '증류기 36대(워시 12, 스피릿 24). 스피릿 스틸은 3,900 L의 "묘하게 작은 증류기"(맥캘란)'),
      ('미들컷', '통에 담는 것은 스피릿 스틸에서 나온 술의 <b>약 16%</b>. "업계에서 가장 적은 편"이라는 것이 맥캘란 측 설명(판매처 전재). 디퍼즈 가이드는 15%. "세계에서 가장 좁다"는 독립 출처로 확인 못함')],
     '맥캘란 공식 사이트, 마스터 오브 몰트, 디퍼즈 가이드, 위스키피디아'),
    ('glenlivet', '더 글렌리벳', 'The Glenlivet', '스페이사이드', SC['speyside'], ('scot', -3.336, 57.344),
     still_svg('mid', lantern=True, label='등불 모양 증류기'),
     [('세운 해', '1824년 조지 스미스가 글렌리벳 교구 첫 합법 면허. 지금 자리는 1859년부터(위스키피디아)'),
      ('주인', '시바스 브라더스(페르노리카, 2001년부터)'),
      ('증류', '등불 모양 구리 증류기. 2009년 6대를 더해 14대(워시 7, 스피릿 7)')],
     '더 글렌리벳 공식 사이트, 시바스 브라더스, 위스키피디아'),
    ('springbank', '스프링뱅크', 'Springbank', '캠벨타운', SC['campbeltown'], ('scot', -5.607, 55.425),
     still_svg('mid', fire=True, worm=True, label='직화 워시 스틸'),
     [('세운 해', '1828년, 아치볼드 미첼의 밀주 자리. 킨타이어 반도 남쪽 끝, 한때 30곳 넘던 캠벨타운 증류소 중 남은 3곳의 하나'),
      ('한 곳에서', '맥아 만들기부터 병입까지 100% 한 곳에서. 자체 플로어 몰팅'),
      ('증류', '구리 증류기 3대. 스프링뱅크 2.5회, 롱로우 2회, 헤이즐번 3회 증류. 워시 스틸은 직화(위스키피디아)'),
      ('주인', 'J&A 미첼. 2023년 소유를 세 신탁으로 옮김'),
      ('피트', '롱로우는 최대 50 ppm')],
     '스프링뱅크 공식 사이트, 위스키피디아'),
    ('auchentoshan', '오켄토션', 'Auchentoshan', '로랜드', SC['lowland'], ('scot', -4.439, 55.922),
     still_svg(triple=True, label='세 번 증류'),
     [('세운 해', '1823년. 글래스고 근교 클라이드뱅크, 어스킨 다리 가까이'),
      ('주인', '산토리 글로벌 스피리츠(위키백과)'),
      ('증류', '모든 원액을 <b>세 번 증류</b>(오켄토션). 증류기 3대(워시, 중간, 스피릿), 뉴메이크 약 81%, 피트 없는 맥아(위키백과)'),
      ('통', '버번, 셰리, 와인을 담았던 통')],
     '오켄토션 공식 사이트, 위키백과'),
    ('glenkinchie', '글렌킨치', 'Glenkinchie', '로랜드', SC['lowland'], ('scot', -2.891, 55.891),
     still_svg('mid', big=True, worm=True, label='업계에서 가장 큰 워시 스틸'),
     [('세운 해', '1825년, 농부 존·조지 레이트 형제. 처음 이름 밀턴, 1837년 면허와 함께 이름을 바꿈'),
      ('곳', '이스트 로디언 펜케이틀랜드, 에든버러에서 약 24 km'),
      ('주인', '디아지오'),
      ('증류', '구리 단식 증류기 2대. 그중 워시 스틸이 "업계에서 가장 큰 워시 스틸", 주철 웜 텁 하나로 식힘'),
      ('술', '은은한 꽃 향, 가벼운 몸통이라는 디아지오의 설명')],
     '디아지오 말츠닷컴, 위키백과'),
    ('balvenie', '발베니', 'The Balvenie', '스페이사이드', SC['speyside'], ('scot', -3.129, 57.459),
     still_svg('mid', 'onion', ball=True, label='증류기 11대'),
     [('세운 해', '1892년에 짓고 1893년 5월 1일 첫 증류. 더프타운, 글렌피딕 바로 옆'),
      ('주인', '윌리엄 그랜트 앤드 선즈'),
      ('손으로', '지금도 돌아가는 플로어 몰팅, 스코틀랜드에 몇 남지 않은 곳. 보리 일부를 직접 길러 몰팅. 통 장인과 구리 장인을 증류소에 둠'),
      ('증류', '증류기 11대(워시 5, 스피릿 6, 위키백과)')],
     '윌리엄 그랜트 앤드 선즈, 위키백과'),
    ('glenfiddich', '글렌피딕', 'Glenfiddich', '스페이사이드', SC['speyside'], ('scot', -3.129, 57.454),
     cask_svg('솔레라 통', '#C98A2E', '15년: 셰리 · 버번 · 새 오크 원액을 한 통에'),
     [('세운 해', '1886년 윌리엄 그랜트가 짓고 1887년 성탄절 첫 원액(위키백과). 더프타운'),
      ('주인', '윌리엄 그랜트 앤드 선즈, 창업자의 5대 후손이 운영. "마지막 가족 증류소 중 하나"(글렌피딕)'),
      ('솔레라', '15년은 셰리 통과 버번 통의 원액을 새 미국 오크로 마무리한 뒤 하나뿐인 솔레라 통에서 섞음. 5대 몰트 마스터 데이비드 스튜어트의 방식(글렌피딕 자료)'),
      ('증류', '증류기 43대(워시 16, 스피릿 27, 위키백과)')],
     '글렌피딕 공식 사이트와 교육 자료, 위키백과'),
    ('glengrant', '글렌 그란트', 'Glen Grant', '스페이사이드', SC['speyside'], ('scot', -3.211, 57.532),
     still_svg('tall', purifier=True, label='키 크고 가는 증류기와 정류기'),
     [('세운 해', '1840년, 존·제임스 그랜트 형제. 로시스 북쪽 끝'),
      ('주인', '캄파리(2006년, 언디스커버드 스코틀랜드. 위키백과에는 2005년 12월과 2006년이 함께)'),
      ('증류', '증류기 8대. 증기관에 구리 정류기(퓨리파이어), 제임스 그랜트 소령이 들여옴(언디스커버드 스코틀랜드)'),
      ('술', '키 크고 가는 증류기와 정류기가 가볍고 맑은 술을 만든다는 설명(위키백과)')],
     '언디스커버드 스코틀랜드, 위키백과'),
    ('glenfarclas', '글렌파클라스', 'Glenfarclas', '스페이사이드', SC['speyside'], ('scot', -3.315, 57.427),
     still_svg('mid', big=True, fire=True, label='가스 불 직화'),
     [('세운 해', '1836년 첫 면허. 벤 리네스 산비탈, 발린달록'),
      ('주인', '1865년 존 그랜트가 사들인 뒤 가족 소유, 지금 5대째(글렌파클라스)'),
      ('증류', '증류기 6대, 스페이사이드에서 가장 큰 증류기. 가스 불로 직접 가열(언디스커버드 스코틀랜드). 1980년 한 대를 간접 가열로 바꿨다가 3주 만에 되돌림(디퍼즈 가이드)'),
      ('통', '셰리 통 비중이 큰 편(디퍼즈 가이드)')],
     '글렌파클라스 공식 사이트, 언디스커버드 스코틀랜드, 디퍼즈 가이드'),
    # 일본
    ('yamazaki', '야마자키', 'Yamazaki', '산토리 · 싱글 몰트', JPC, ('jp', 135.675, 34.893),
     still_svg('mid', label='크기와 모양이 다른 증류기들'),
     [('세운 해', '1923년, 도리이 신지로. 일본 첫 몰트 위스키 증류소'),
      ('곳', '오사카부 시마모토정, 교토 남서쪽 덴노산 기슭'),
      ('만드는 법', '크기와 모양이 다른 단식 증류기들, 나무와 스테인리스 발효조. 미국 오크, 스페인 오크, 일본 미즈나라 통'),
      ('상', '야마자키 셰리 캐스크 2013이 「짐 머레이 위스키 바이블 2015」 올해의 위스키(97.5점, 일본 위스키 처음). 국제주류품평회(ISC) 최고 증류주상: 25년(2023), 12년(2024), 18년(2025)')],
     '산토리 공식 사이트와 2014년 11월 12일 발표'),
    ('hakushu', '하쿠슈', 'Hakushu', '산토리 · 싱글 몰트', JPC, ('jp', 138.302, 35.827),
     still_svg('mid', label='숲의 증류소'),
     [('세운 해', '1973년, 산토리의 두 번째 몰트 증류소'),
      ('곳', '야마나시현 호쿠토시, 남알프스 기슭 숲 속'),
      ('만드는 법', '나무 발효조만 사용. 증류소에 사는 젖산균이 풍미에 한몫. 부드러운 지하수')],
     '산토리 공식 사이트'),
    ('hibiki', '히비키', 'Hibiki', '산토리 · 블렌디드', JPC, None,
     blend_svg([('야마자키', 'malt'), ('하쿠슈', 'malt'), ('치타', 'grain')], '히비키', JPC),
     [('나온 해', '1989년, 산토리 창업 90주년'),
      ('섞는 원액', '야마자키와 하쿠슈의 몰트, 치타의 그레인'),
      ('상', '히비키 21년이 월드 위스키 어워드(WWA) 블렌디드 위스키 최고상 2010, 2011, 2013, 2016년. 이 부문 최다 4회')],
     '산토리 공식 사이트와 발표'),
    ('yoichi', '요이치', 'Yoichi', '닛카 · 싱글 몰트', JPC, ('jp', 140.792, 43.187),
     still_svg('mid', lyne='down', fire=True, label='석탄 직화, 아래로 향한 라인 암'),
     [('세운 해', '1934년, 다케츠루 마사타카. 닛카의 첫 증류소'),
      ('곳', '홋카이도 요이치, 샤코탄 반도 밑동'),
      ('만드는 법', '석탄 불 직화 증류, 솥 바닥이 1,000℃ 넘게. 곧은 목에 아래로 향한 라인 암. 다케츠루가 배운 스코틀랜드 롱몬 증류소와 같은 방식')],
     '닛카 공식 사이트'),
    ('miyagikyo', '미야기쿄', 'Miyagikyo', '닛카 · 싱글 몰트', JPC, ('jp', 140.651, 38.308),
     still_svg('mid', lyne='up', ball=True, label='불룩한 목, 위로 향한 라인 암'),
     [('세운 해', '1969년, 다케츠루 마사타카와 아들 다케시'),
      ('곳', '센다이 서쪽 골짜기. 일본 증류소 중에서도 아주 부드러운 니카와 강 물'),
      ('만드는 법', '약 130℃ 증기로 간접 가열. 불룩한 목과 위로 향한 라인 암. 1960년대에 들인 코페이 연속식 증류기로 그레인 위스키도 생산')],
     '닛카 공식 사이트'),
    ('taketsuru', '다케츠루 퓨어 몰트', 'Taketsuru Pure Malt', '닛카 · 블렌디드 몰트', JPC, None,
     blend_svg([('요이치', 'malt'), ('미야기쿄', 'malt')], '다케츠루', JPC),
     [('술', '요이치와 미야기쿄의 몰트를 섞은 블렌디드 몰트. "일본 위스키의 아버지" 다케츠루 마사타카의 이름'),
      ('상', 'WWA 블렌디드 몰트 최고상 10회: 21년(2007, 2009, 2010, 2011), 17년(2012, 2014, 2015, 2018), 25년(2019), 연수 표시 없는 퓨어 몰트(2023)')],
     '닛카 공식 사이트'),
    ('chichibu', '지치부 · 이치로즈 몰트', "Chichibu · Ichiro's Malt", '벤처 위스키', JPC, ('jp', 139.054, 36.047),
     still_svg('short', small=True, label='작은 증류소'),
     [('세운 해', '아쿠토 이치로가 2004년 벤처 위스키 설립, 2008년 지치부 증류소 가동'),
      ('곳', '사이타마현 지치부시'),
      ('술', '첫 이치로즈 몰트는 2005년, 집안의 옛 원액으로'),
      ('만드는 법', '미즈나라 발효조, 발효 90~100시간(보통은 48~72시간). 지역 보리가 맥아의 약 10~15%')],
     '일본 정부 홍보 잡지 「Highlighting Japan」 2021년 1월호'),
    ('mars', '마르스 신슈', 'Mars Shinshu', '혼보 주조', JPC, ('jp', 137.901, 35.748),
     still_svg('mid', label='해발 798 m'),
     [('세운 해', '1985년, 나가노현 중앙알프스 고마가타케 기슭 해발 798 m'),
      ('주인', '혼보 주조'),
      ('발자취', '1992년 증류를 멈췄다가 2011년 다시 시작. 위스키를 이끈 이와이 기이치로의 이름을 딴 증류기. 2016년 가고시마에 자매 증류소 쓰누키')],
     '혼보 주조 공식 사이트'),
    ('gotemba', '후지 고텐바', 'Fuji Gotemba', '기린', JPC, ('jp', 138.897, 35.337),
     still_svg(column=True, label='그레인 증류기'),
     [('세운 해', '1973년부터 가동(기린. 위키백과는 1972년)'),
      ('곳', '시즈오카현 고텐바 해발 620 m, 후지산 지하 100 m의 물'),
      ('만드는 법', '그레인 증류기 셋: 5탑식 연속식, 케틀(일본에 하나뿐이라는 기린 설명), 더블러. 주로 180 L 버번 배럴, 평균 13℃에 습도 80% 넘는 창고')],
     '기린 공식 사이트'),
    # 카발란 솔리스트
    ('k-vinho', '솔리스트 비뉴 바리크', 'Solist Vinho Barrique', '카발란', TWC, None,
     cask_svg('와인 통(STR)', '#9C2F45', '깎고, 굽고, 다시 태운 통'),
     [('통', '화이트와 레드 와인을 담았던 미국 오크 통을 굽고 다시 태운 것(타임, 베브넷). 깎고 굽고 다시 태우는 STR 통'),
      ('상', '2015년 WWA 세계 최고 싱글 몰트 위스키')],
     'WWA, 타임, 베브넷, 위스키 매거진'),
    ('k-bourbon', '솔리스트 엑스 버번', 'Solist ex-Bourbon', '카발란', TWC, None,
     cask_svg('버번 통', '#C9A24A', '미국 버번을 담았던 통'),
     [('통', '손으로 고른 미국 버번 통(베브넷)')],
     '베브넷'),
    ('k-port', '솔리스트 포트', 'Solist Port', '카발란', TWC, None,
     cask_svg('포트 통', '#6E2236', '포르투갈 포트 와인 통'),
     [('통', '포르투갈 포트 바리크(베브넷)')],
     '베브넷'),
    ('k-sherry', '솔리스트 셰리 일곱 가지', 'Solist Sherry', '카발란', TWC, None,
     cask_svg('셰리 통', '#8A4A1F', '피노부터 팔로 코르타도까지'),
     [('일곱 통', '피노, 올로로소, 아몬티야도, 만사니야, 페드로 히메네스, 모스카텔, 팔로 코르타도(2025년에 더해짐)'),
      ('셰리의 갈래', '피노와 만사니야는 효모막 아래에서 익힌 가벼운 셰리, 아몬티야도와 팔로 코르타도는 효모막에서 시작해 공기로 익힌 셰리, 올로로소는 처음부터 공기와 닿아 익힌 묵직한 셰리, 페드로 히메네스는 햇볕에 말린 포도의 아주 단 셰리(와인의 세계 스페인 페이지)'),
      ('상', '솔리스트 아몬티야도가 2016년 WWA 세계 최고 싱글 캐스크 싱글 몰트 위스키')],
     '카발란 2025년 보도자료, WWA'),
]
POPD = {p[0]: p for p in POPS}


def pn(pid, label=None):
    """누르면 설명 창이 뜨는 이름."""
    return f'<button type="button" class="pn" data-pop="{pid}">{label or POPD[pid][1]}</button>'


def pop_templates():
    o = []
    for pid, name, en, tag, col, loc, pic, facts, src in POPS:
        locs = locator(loc[0], loc[1], loc[2], col) if loc else ''
        dl = ''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a, b in facts)
        o.append(f'<template id="pop-{pid}"><div class="pop-h" style="--c:{col}"><p class="pop-k">{tag}</p><h3>{name}</h3><p class="pop-en">{en}</p></div>'
                 f'<div class="pop-pics{" one" if not loc else ""}">{pic}{locs}</div><dl class="pop-dl">{dl}</dl>'
                 f'<p class="pop-src">출처: {src}. 그림은 직접 그린 것으로 실제 설비와 다를 수 있음.</p></template>')
    return ''.join(o)


POP_DIALOG = ('<dialog id="wk-pop" class="pop-d" aria-label="설명"><div class="pop-in">'
              '<button type="button" class="pop-x" aria-label="닫기">×</button><div class="pop-body"></div></div></dialog>')

POP_JS = r'''<script>
(function(){var d=document.getElementById('wk-pop');if(!d)return;var b=d.querySelector('.pop-body');
function shut(){if(d.close)d.close();else d.removeAttribute('open')}
document.addEventListener('click',function(e){var t=e.target.closest('[data-pop]');
if(t){var s=document.getElementById('pop-'+t.getAttribute('data-pop'));if(!s)return;b.innerHTML=s.innerHTML;
if(d.showModal){if(!d.open)d.showModal()}else d.setAttribute('open','');d.scrollTop=0;return}
if(e.target.closest('.pop-x')||e.target===d)shut()});})();
</script>'''


# ── 맥캘란 미들컷 ────────────────────────────────────────
def sub(t):
    return f'<small class="tsub">{t}</small>'


def cut_compare_svg():
    W, H = 720, 190
    x0, x1 = 210, 700
    rows = [('맥캘란', '맥캘란 측 설명', 16, COP), ('맥캘란', '디퍼즈 가이드', 15, COP), ('다른 증류소, 많게는', '디퍼즈 가이드', 24, '#8C7A66')]
    o = [f'<svg class="wk-svg" viewBox="0 0 {W} {H}" role="img" aria-label="스피릿 스틸에서 나온 술 가운데 통에 담는 몫. 맥캘란 약 16%(맥캘란 측 설명), 15%(디퍼즈 가이드), 다른 증류소는 많게는 24%.">']
    for t in (0, 25, 50, 75, 100):
        x = x0 + (x1 - x0) * t / 100
        o.append(f'<line x1="{x:.0f}" y1="22" x2="{x:.0f}" y2="160" stroke="#EEEAE0"/>')
        o.append(tx(x, 176, f'{t}%', 10.5, 600, INK3, 'middle', MONO))
    for i, (a, s, v, c) in enumerate(rows):
        y = 34 + i * 44
        o.append(f'<rect x="{x0}" y="{y}" width="{x1 - x0}" height="26" rx="6" fill="#F4F1EA" stroke="#DDD6C6"/>')
        o.append(f'<rect x="{x0}" y="{y}" width="{(x1 - x0) * v / 100:.0f}" height="26" rx="6" fill="{tint(c, .45)}" stroke="{c}" stroke-width="1.8"/>')
        o.append(tx(x0 + (x1 - x0) * v / 100 + 8, y + 18, f'약 {v}%' if i == 0 else f'{v}%', 13, 800, INK))
        o.append(tx(x0 - 12, y + 12, a, 12.5, 800, INK, 'end'))
        o.append(tx(x0 - 12, y + 26, s, 10, 600, INK2, 'end'))
    o.append(tx(x1, 14, '회색 막대 = 스피릿 스틸 한 번에서 나온 술 전체', 10.5, 700, INK3, 'end'))
    o.append('</svg>')
    return ''.join(o)


def macallan_block():
    return chart('맥캘란의 미들컷: 통에 담는 몫', cut_compare_svg(), '한 번의 스피릿 증류에서 통으로 가는 하트(미들컷)의 비율',
                 '미들컷은 초류와 후류를 떼어 낸 가운데 부분. 디퍼즈 가이드 설명으로 초류는 약 74~75%에서 나오기 시작하고, 하트로 넘어가는 컷은 보통 71~72%, 후류로 넘어가는 컷은 65~62%인데 증류소마다 크게 다름. '
                 '위스키 매거진은 하트가 전체의 20%가 안 되는 곳도 있다고 설명. '
                 f'{pn("macallan")}은 스피릿 스틸에서 나온 술의 <b>약 16%</b>만 통에 담고 이를 "파이니스트 컷"이라 부름. 이 수치와 "업계에서 가장 적은 편"이라는 말은 판매처(마스터 오브 몰트, 더 위스키 숍)가 옮긴 맥캘란 측 설명. '
                 '지금의 맥캘란 공식 사이트에는 수치가 없고, "세계에서 가장 좁다"는 말을 뒷받침하는 독립 출처는 찾지 못함. 디퍼즈 가이드는 15%, 다른 곳은 많게는 24%까지 받는다고 적음.')


# ── 일본 위스키 특집 ─────────────────────────────────────
JP_DIST = [(1, 'yamazaki', 135.675, 34.893), (2, 'hakushu', 138.302, 35.827), (3, 'yoichi', 140.792, 43.187),
           (4, 'miyagikyo', 140.651, 38.308), (5, 'chichibu', 139.054, 36.047), (6, 'mars', 137.901, 35.748), (7, 'gotemba', 138.897, 35.337)]
JP_SUB = {'yamazaki': '1923 · 산토리 · 오사카', 'hakushu': '1973 · 산토리 · 야마나시', 'yoichi': '1934 · 닛카 · 홋카이도',
          'miyagikyo': '1969 · 닛카 · 미야기', 'chichibu': '2008 · 벤처 위스키 · 사이타마', 'mars': '1985 · 혼보 주조 · 나가노',
          'gotemba': '1973 · 기린 · 시즈오카'}


def jp_map():
    m = NG['japan']
    w, h = m['proj']['w'], 470
    o = [f'<svg class="gmap wk-map" viewBox="0 0 {w} {h}" role="img" aria-label="일본 위스키 증류소 지도. 번호는 이 특집에 나오는 증류소.">',
         f'<rect width="{w}" height="{h}" fill="#EDF3F5"/>']
    for iso, p in m['pref'].items():
        if iso == 'JP-47':
            continue
        o.append(f'<path d="{p["d"]}" fill="#F3F1EA" stroke="#C9C4B6" stroke-width=".6" stroke-linejoin="round"/>')
    off = {1: (-14, 10), 2: (-20, -16), 5: (14, -18), 6: (-24, 8), 7: (10, 16)}
    for n, pid, lon, lat in JP_DIST:
        x, y = PJ(lon, lat)
        dx, dy = off.get(n, (0, 0))
        if dx or dy:
            o.append(f'<line x1="{x:.1f}" y1="{y:.1f}" x2="{x + dx:.1f}" y2="{y + dy:.1f}" stroke="{INK}" stroke-width=".8"/>')
            o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="2.2" fill="{INK}"/>')
        o.append(badge(x + dx, y + dy, n, JPC, 9))
    o.append('</svg>')
    return ''.join(o)


def japan_section(sec):
    o = [sec('09', 'japan', '특집: 재패니즈 위스키',
             '1923년 야마자키에서 시작해 100년. 스코틀랜드에서 배운 두 사람, <b>도리이 신지로와 다케츠루 마사타카</b>의 두 회사(산토리, 닛카)가 큰 줄기. '
             '증류소와 술 이름을 누르면 조금 더 자세한 설명과 그림.')]
    side = numlist([(n, JPC, pn(pid), JP_SUB[pid]) for n, pid, lon, lat in JP_DIST])
    o.append(chart('이 특집에 나오는 증류소', mapbox(jp_map(), side), '직접 그린 지도. 오키나와는 뺌',
                   '좌표는 위키백과, 세운 해와 주인은 각 회사 공식 사이트. 후지 고텐바는 기린이 밝힌 1973년(위키백과는 1972년).'))
    o.append(chart('이름난 술', table(
        ['술 · 만드는 곳', '한 줄'],
        [[pn('yamazaki') + sub('산토리 야마자키'), '싱글 몰트. 미즈나라 통 원액도. 셰리 캐스크 2013이 「위스키 바이블 2015」 올해의 위스키'],
         [pn('hakushu') + sub('산토리 하쿠슈'), '싱글 몰트. 남알프스 숲의 증류소, 나무 발효조'],
         [pn('hibiki') + sub('산토리'), '블렌디드. 야마자키·하쿠슈 몰트와 치타 그레인. 21년이 WWA 블렌디드 최고상 4회'],
         [pn('yoichi') + sub('닛카 요이치'), '싱글 몰트. 석탄 직화 증류'],
         [pn('miyagikyo') + sub('닛카 미야기쿄'), '싱글 몰트. 증기 간접 가열, 불룩한 목'],
         [pn('taketsuru') + sub('닛카'), '블렌디드 몰트. 요이치와 미야기쿄. WWA 블렌디드 몰트 최고상 10회'],
         [pn('chichibu') + sub('벤처 위스키 지치부'), '싱글 몰트. 2008년 가동한 작은 증류소, 미즈나라 발효조'],
         [pn('mars', '마르스 고마가타케') + sub('혼보 주조 마르스 신슈'), '싱글 몰트. 해발 798 m'],
         [pn('gotemba') + sub('기린 후지 고텐바'), '그레인 증류기 셋. 후지산 지하수'],
         ], minw=340), '상은 회사 발표와 주최 측 기록으로 확인한 것만'))
    o.append(chart('「재패니즈 위스키」라고 쓰려면', table(
        ['', '기준'],
        [['원료', '맥아 곡물, 그 밖의 곡류, 일본에서 뜬 물만. 맥아는 반드시 사용'],
         ['만드는 곳', '당화, 발효, 증류를 일본의 증류소에서'],
         ['증류', '증류 때 알코올 95% 미만'],
         ['숙성', '700 L 이하 나무통에 담아 일본에서 3년 이상'],
         ['병입', '일본에서 병에 담고 40% 이상'],
         ['색', '플레인 캐러멜 색소 허용'],
         ['표기', '"재패니즈 위스키"를 붙여 쓰고 사이에 다른 말을 넣지 않음'],
         ['시기', '2021년 4월 1일 시행. 그 전부터 쓰던 라벨은 2024년 3월 31일까지 유예'],
         ], minw=340), '일본양주주조조합 기준, 2021년 2월 12일 제정. 조합의 영문 공식 문서',
        '조합에 든 회사에만 걸리는 자율 기준이고 모든 회사가 회원은 아니라는 것이 산토리의 설명. 법으로 정하려는 2026년 국세청 안은 08 나라별 규칙 참고.'))
    o.append('</section>')
    return ''.join(o)


# ── 카발란 솔리스트 특집 ─────────────────────────────────
def str_svg():
    W, H = 720, 190
    o = [f'<svg class="wk-svg" viewBox="0 0 {W} {H}" role="img" aria-label="STR 통 만들기 세 단계. 와인 통 안쪽을 깎고, 굽고, 다시 태움.">']
    steps = [('깎기', 'SHAVE', '와인이 밴 안쪽 면을 깎아 냄'), ('굽기', 'TOAST', '열로 구워 나무의 단맛과 향을 끌어냄'), ('다시 태우기', 'RE-CHAR', '불길로 안쪽을 숯이 되게')]
    for i, (a, en, d) in enumerate(steps):
        x = 30 + i * 230
        o.append(f'<rect x="{x}" y="34" width="200" height="70" rx="10" fill="#F2E8DE" stroke="#7A4E2A" stroke-width="1.6"/>')
        # 널 단면: 바깥 나무, 안쪽 층
        o.append(f'<rect x="{x + 20}" y="52" width="160" height="34" rx="3" fill="#E4CFAF" stroke="#9C7A55"/>')
        if i == 0:
            o.append(f'<rect x="{x + 20}" y="78" width="160" height="8" fill="#B88A9A" opacity=".5"/>')
            o.append(f'<path d="M{x + 30},90 l140,0" stroke="#7A4E2A" stroke-width="2" stroke-dasharray="5 4"/>')
        elif i == 1:
            o.append(f'<rect x="{x + 20}" y="74" width="160" height="12" fill="#D9A05B" opacity=".7"/>')
        else:
            o.append(f'<rect x="{x + 20}" y="74" width="160" height="12" fill="#D9A05B" opacity=".7"/>')
            o.append(f'<rect x="{x + 20}" y="80" width="160" height="6" fill="#4A3A30"/>')
        o.append(tx(x + 100, 26, f'{i + 1}. {a}', 14, 800, INK, 'middle'))
        o.append(tx(x + 100, 124, en, 10, 700, INK3, 'middle', MONO))
        o.append(tx(x + 100, 144, d, 11, 600, INK2, 'middle'))
        if i < 2:
            o.append(f'<path d="M{x + 204},69 h22" stroke="{INK3}" stroke-width="2"/><path d="M{x + 222},64 l6,5 -6,5" fill="none" stroke="{INK3}" stroke-width="2"/>')
    o.append(tx(W / 2, 176, '널 단면 그림. 아래쪽이 술과 닿는 안쪽 면', 10.5, 700, INK3, 'middle'))
    o.append('</svg>')
    return ''.join(o)


def kavalan_section(sec):
    o = [sec('10', 'kavalan', '특집: 대만 카발란 솔리스트',
             '대만 북동부 이란현 위안산의 <b>카발란</b>은 2005년 완공, 2006년 생산을 시작한 킹카 그룹의 증류소. 스스로를 "세계 첫 아열대 위스키 증류소"라 부름. '
             '그 가운데 <b>솔리스트</b>는 통 하나에서 꺼낸 원액을 물을 타지 않은 도수 그대로 담는 시리즈.')]
    o.append('<div class="g2">' + box('솔리스트라는 이름',
                                      '통 하나(싱글 캐스크), 통에서 꺼낸 도수 그대로(캐스크 스트렝스), 냉각 여과 없이, 색을 더하지 않음(카발란 2025년 보도자료). '
                                      '통마다 도수가 달라 병마다 다름. 판매처 목록에는 57~59% 남짓이 많고, 한 예로 비뉴 바리크 한 병이 57.1%.')
             + box('더운 곳에서 빨리', '아열대의 더위로 통 속 변화가 빠름. 스코틀랜드와의 차이는 06 기후와 시간 참고. '
                   '처음부터 스코틀랜드의 위스키 학자 <b>짐 스완</b> 박사가 생산을 지도(스피리츠 비즈니스). 솔리스트는 2009년 출시.') + '</div>')
    o.append(chart('솔리스트의 통', table(
        ['술 · 그 전에 담긴 술', '한 줄'],
        [[pn('k-vinho') + sub('레드·화이트 와인'), '와인 통을 깎고 굽고 다시 태운 STR 통. 2015년 WWA 세계 최고 싱글 몰트'],
         [pn('k-bourbon') + sub('버번'), '손으로 고른 미국 버번 통'],
         [pn('k-port') + sub('포트 와인'), '포르투갈 포트 바리크'],
         [pn('k-sherry') + sub('셰리 일곱 가지'), '피노, 올로로소, 아몬티야도, 만사니야, 페드로 히메네스, 모스카텔, 팔로 코르타도. 아몬티야도가 2016년 WWA 세계 최고 싱글 캐스크 싱글 몰트'],
         ], minw=340), '병 디자인과 라벨은 다루지 않음',
        '셰리 일곱 가지는 카발란 2025년 보도자료(팔로 코르타도가 그해 더해짐), 버번·포트·와인 통 설명은 베브넷의 2023년 기사, 상은 월드 위스키 어워드 기록. '
        '카발란 공식 사이트는 이 환경에서 열리지 않아 보도자료와 기록으로 확인.'))
    o.append(chart('STR 통: 깎고, 굽고, 다시 태우기', str_svg(), '직접 그린 그림',
                   'STR은 Shaved, Toasted, Re-charred의 머리글자. 와인을 담았던 통을 이렇게 손질해 위스키를 담는 방식으로, 고(故) 짐 스완 박사의 고안(위스키 매거진). '
                   '굽고 태우는 일의 뜻은 05 통 참고.'))
    o.append('</section>')
    return ''.join(o)


SOURCES = [
    ('The Macallan, The Six Pillars: 묘하게 작은 증류기', 'https://www.themacallan.com/en/the-six-pillars'),
    ('The Macallan, 200 years young: 1824년, 이스터 엘키스, 알렉산더 리드', 'https://www.themacallan.com/en/inside-the-macallan/our-estate/the-macallan-200-years-young'),
    ('Master of Malt, The Macallan Six Pillars: "As little as 16%… one of the smallest percentages in the industry"', 'https://www.masterofmalt.com/distilleries/the-macallan-whisky-distillery/six-pillars'),
    ('The Whisky Shop, The Macallan: 16%, "one of the smallest in the whisky industry"', 'https://www.whiskyshop.com/blog/the-macallan-from-school-books-to-the-record-books'),
    ("Difford's Guide, The Macallan: 15%, 다른 곳은 많게는 24%", 'https://www.diffordsguide.com/producers/536/the-macallan-distillery'),
    ("Difford's Guide, 증류: 초류·하트·후류의 컷 도수", 'https://www.diffordsguide.com/encyclopedia/1125/bws/single-malt-scotch-whisky-production-7-distillation'),
    ('Whisky Magazine, Foreshots and feints: 하트가 20% 미만인 곳도', 'https://www.whiskymag.com/articles/foreshots-and-feints/'),
    ('Laphroaig, Heritage와 Distillery: 1815년, 증류기 7대, 바닷가, 옛 피트 가마', 'https://www.laphroaig.com/distillery'),
    ('scotchwhisky.com Whiskypedia, Laphroaig: 플로어 몰팅 약 20%, 두 배 크기 스피릿 스틸', 'https://scotchwhisky.com/whiskypedia/1875/laphroaig/'),
    ('Diageo malts.com, Lagavulin: 1816년, 배 모양 증류기, 라가불린 만', 'https://www.malts.com/en-us/distilleries/lagavulin'),
    ('scotchwhisky.com Whiskypedia, Lagavulin: 증류기 4대, 발효 55시간 이상', 'https://scotchwhisky.com/whiskypedia/1874/lagavulin/'),
    ('LVMH, Ardbeg: 1815년, 구리 증류기 4대, 10년 55 PPM', 'https://www.lvmh.com/en/our-maisons/wines-spirits/ardbeg'),
    ('Moët Hennessy Japan, Ardbeg history: 스피릿 스틸의 정류기', 'https://www.moethennessyjapan.com/en/brands/ardbeg/history'),
    ('Diageo malts.com, Caol Ila history: 1846년, 1970년대 초 2대→6대', 'https://www.malts.com/en-us/distilleries/caol-ila/history-of-caol-ila'),
    ('scotchwhisky.com Whiskypedia, Caol Ila: 포트 애스케이그, 피트 없는 원액', 'https://scotchwhisky.com/whiskypedia/1829/caol-ila/'),
    ('Bruichladdich FAQ: 1881년, 레미 쿠앵트로, 세 갈래와 ppm, 아일라 보리 52%', 'https://www.bruichladdich.com/pages/faqs'),
    ('Rémy Cointreau, Bruichladdich: 2004년 아일라 보리 첫 시험', 'https://www.remy-cointreau.com/en/brands/bruichladdich-port-charlotte-octomore/'),
    ('scotchwhisky.com Whiskypedia, Bruichladdich: 증류기 4대, 빅토리아 시대 설비', 'https://scotchwhisky.com/whiskypedia/1827/bruichladdich/'),
    ('Diageo malts.com, Talisker: 1830년, 로크 하포트, 카보스트', 'https://www.malts.com/en-us/distilleries/talisker'),
    ('scotchwhisky.com Whiskypedia, Talisker: 증류기 5대, 웜 텁, U자 라인 암', 'https://scotchwhisky.com/whiskypedia/1896/talisker/'),
    ('LVMH, Glenmorangie: 1843년, 스코틀랜드에서 가장 키 큰 증류기 5.14 m', 'https://www.lvmh.com/en/our-maisons/wines-spirits/glenmorangie'),
    ('Glenmorangie, About us: 기린의 키', 'https://www.glenmorangie.com/about-us'),
    ('scotchwhisky.com Whiskypedia, The Macallan: 에드링턴, 증류기 36대, 3,900 L', 'https://scotchwhisky.com/whiskypedia/1879/macallan/'),
    ('The Glenlivet, Our story: 1824년 면허, 2009년 14대', 'https://www.theglenlivet.com/en-us/our-story/'),
    ('scotchwhisky.com Whiskypedia, The Glenlivet: 페르노리카, 1859년부터 지금 자리', 'https://scotchwhisky.com/whiskypedia/1861/the-glenlivet/'),
    ('Springbank, Process: 플로어 몰팅, 증류기 3대, 2.5회·2회·3회 증류', 'https://www.springbank.scot/about/process/'),
    ('Springbank, Story: 1828년, 2023년 세 신탁', 'https://www.springbank.scot/about/story/'),
    ('scotchwhisky.com Whiskypedia, Springbank: 직화 워시 스틸', 'https://scotchwhisky.com/whiskypedia/1892/springbank/'),
    ('Auchentoshan, Our process: 모든 원액을 세 번 증류, 버번·셰리·와인 통', 'https://www.auchentoshan.com/our-process'),
    ('Wikipedia, Auchentoshan distillery: 1823년, 증류기 3대, 약 81%', 'https://en.wikipedia.org/wiki/Auchentoshan_distillery'),
    ('Diageo malts.com, Glenkinchie: 1825년, 업계에서 가장 큰 워시 스틸, 웜 텁', 'https://www.malts.com/en-au/brands/glenkinchie'),
    ('William Grant & Sons, The Balvenie: 1893년 첫 증류, 플로어 몰팅, 통 장인과 구리 장인', 'https://www.williamgrant.com/gb/stories/the-balvenie-the-most-handcrafted-of-single-malts/'),
    ('Wikipedia, Balvenie: 증류기 11대', 'https://en.wikipedia.org/wiki/Balvenie'),
    ('Glenfiddich, 15 Year Old 교육 자료(PDF): 솔레라 통', 'https://glenfiddich.com/index.php/assets/Uploads/Shared/OnlineMentoring/pdfs/Online-MentoringDownload15.pdf'),
    ('Wikipedia, Glenfiddich: 1887년 첫 원액, 증류기 43대', 'https://en.wikipedia.org/wiki/Glenfiddich'),
    ('Undiscovered Scotland, Glen Grant: 1840년, 캄파리, 증류기 8대, 정류기', 'https://www.undiscoveredscotland.co.uk/rothes/glengrant/index.html'),
    ('Glenfarclas, Family: 1865년 존 그랜트, 5대째 가족 소유', 'https://glenfarclas.com/family/'),
    ('Undiscovered Scotland, Glenfarclas: 1836년 면허, 스페이사이드에서 가장 큰 증류기, 가스 직화', 'https://www.undiscoveredscotland.co.uk/ballindalloch/glenfarclas/index.html'),
    ("Difford's Guide, Glenfarclas: 1980년 간접 가열 시험, 셰리 통", 'https://www.diffordsguide.com/producers/257/glenfarclas-distillery-jandg-grant/production'),
    ('일본양주주조조합, Standards for Labeling Japanese Whisky(영문 공식 문서)', 'https://www.yoshu.or.jp/files/libs/552/202303291555304944.pdf'),
    ('House of Suntory, Japanese whisky definition: 조합 회원에게만 걸리는 기준', 'https://house.suntory.com/japanese-whisky-definition'),
    ('House of Suntory, Heritage: 1923년 야마자키, 1989년 히비키', 'https://house.suntory.com/heritage'),
    ('Suntory, Yamazaki distillery: 덴노산, 여러 모양의 증류기, 발효조', 'https://suntory.com/factory/yamazaki/introduction'),
    ('House of Suntory, Yamazaki: 미즈나라 통, ISC 최고 증류주상', 'https://house.suntory.com/yamazaki-whisky'),
    ('Suntory, 2014년 11월 12일 발표: 야마자키 셰리 캐스크 2013, 위스키 바이블 2015 올해의 위스키', 'https://suntory.com/note/d/20141112_01.html'),
    ('Suntory, Hakushu distillery: 1973년, 숲의 증류소, 나무 발효조', 'https://www.suntory.com/factory/hakushu/introduction'),
    ('House of Suntory, Hibiki: 1989년, 야마자키·하쿠슈·치타', 'https://house.suntory.com/hibiki-whisky'),
    ('Suntory 발표: 히비키 21년 WWA 블렌디드 최고상 네 번째', 'https://suntory.com/news/article/12608E.html'),
    ('Nikka, Yoichi: 1934년, 석탄 직화, 아래로 향한 라인 암', 'https://nikka.com/en/distilleries/yoichi/'),
    ('Nikka, Miyagikyo: 1969년, 증기 간접 가열, 코페이 증류기', 'https://nikka.com/en/distilleries/miyagikyo/'),
    ('Nikka, Taketsuru Pure Malt', 'https://nikka.com/en/brands/taketsuru/'),
    ('Nikka, Awards: 다케츠루 WWA 블렌디드 몰트 최고상 10회', 'https://nikka.com/en/story/awards/'),
    ('Highlighting Japan 2021년 1월호, 지치부 증류소', 'https://gov-online.go.jp/eng/publicity/book/hlj/html/202101/202101_12_en.html'),
    ('Hombo Shuzo, Mars Komagatake: 1985년, 해발 798 m, 1992년 중단과 2011년 재개', 'https://www.hombo.co.jp/en/visiting/komagatake/'),
    ('Kirin, Fuji Gotemba: 1973년, 해발 620 m, 그레인 증류기 셋', 'https://www.kirin.co.jp/experience/factory/en/gotemba/whiskeyjourney'),
    ('World Whiskies Awards 2015, World\'s Best Single Malt: Kavalan Solist Vinho Barrique', 'https://worldwhiskiesawards.com/winner-whisky/whisky/2015/worlds-best-single-malt-whisky-world-whiskies-awards-2015'),
    ('World Whiskies Awards 2016, World\'s Best Single Cask Single Malt: Kavalan Solist Amontillado', 'https://worldwhiskiesawards.com/winner-whisky/whisky/2016/worlds-best-single-cask-single-malt-whisky-world-whiskies-awards-2016'),
    ('Kavalan 보도자료(2025): 싱글 캐스크 스트렝스, 냉각 여과 없음, 셰리 일곱 가지', 'https://kyodonewsprwire.jp/release/202502184345'),
    ('The Spirits Business, Kavalan brand history: 2005년 완공, 2006년 생산, 짐 스완, 2009년 솔리스트', 'https://www.thespiritsbusiness.com/2020/05/kavalan-a-brand-history/'),
    ('BevNET(2023): 솔리스트 버번·비뉴 바리크·포트 통', 'https://www.bevnet.com/news/2023/kavalan-single-malt-whisky-reintroduces-the-single-cask-strength-series'),
    ('Whisky Magazine, Shaved, toasted, recharred: STR 통과 짐 스완', 'https://whiskymag.com/articles/shaved-toasted-recharred-the-cask-that-made-kavalan/'),
]

CSS = r'''
.pn{display:inline;appearance:none;background:none;border:0;padding:0;margin:0;font:inherit;color:inherit;font-weight:inherit;text-align:left;cursor:pointer;
  text-decoration:underline;text-decoration-style:dotted;text-decoration-color:var(--pc);text-underline-offset:3px;text-decoration-thickness:1.5px}
.tsub{display:block;font-size:.78rem;font-weight:400;color:var(--ink-3);margin-top:2px}
.pn:hover,.pn:focus-visible{color:var(--pc)}
.pop-d{border:1px solid var(--rule);border-radius:16px;padding:0;width:min(560px,calc(100% - 24px));max-height:calc(100% - 40px);background:#fff;color:var(--ink);
  box-shadow:0 18px 50px rgba(23,25,27,.18)}
.pop-d::backdrop{background:rgba(23,25,27,.32)}
.pop-d[open]:not([aria-modal]){position:fixed;inset:20px auto auto 50%;transform:translateX(-50%);z-index:50}
.pop-in{position:relative;padding:18px 18px 16px}
.pop-x{position:absolute;top:8px;right:8px;width:40px;height:40px;border-radius:50%;border:1px solid var(--rule);background:#fff;font-size:1.4rem;line-height:1;color:var(--ink-2);cursor:pointer}
.pop-h{border-left:5px solid var(--c);padding:2px 48px 2px 12px}
.pop-k{margin:0;font-family:var(--mono);font-size:.72rem;letter-spacing:.06em;color:var(--c)}
.pop-h h3{margin:2px 0 0;font-size:1.2rem}
.pop-en{margin:0;font-size:.82rem;color:var(--ink-3)}
.pop-pics{display:grid;grid-template-columns:minmax(0,1.6fr) minmax(0,1fr);gap:10px;margin:12px 0 6px;align-items:center}
.pop-pics.one{grid-template-columns:minmax(0,1fr)}
.pop-pics.one svg{max-width:340px}
.pop-pics svg{display:block;width:100%;height:auto;background:#FBFAF6;border:1px solid var(--rule);border-radius:10px}
.pop-loc{max-height:190px}
.pop-dl{margin:8px 0 0;display:grid;gap:7px}
.pop-dl div{display:grid;grid-template-columns:72px minmax(0,1fr);gap:10px;font-size:.88rem;line-height:1.5}
.pop-dl dt{font-weight:800;color:var(--ink-2)}
.pop-dl dd{margin:0}
.pop-src{margin:10px 0 0;font-size:.76rem;color:var(--ink-3);line-height:1.45}
@media (max-width:520px){.pop-pics{grid-template-columns:minmax(0,1fr) minmax(0,.7fr)}.pop-dl div{grid-template-columns:60px minmax(0,1fr)}}
'''
