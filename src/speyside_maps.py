"""스페이사이드 지도. 바탕(speyside_geo.json)을 한 번만 그려 두고(<g id="spg">) 지도마다 <use>로 잘라 씀.
증류소 점은 실제 좌표, 이름은 겹치지 않게 떼어 놓고 가는 선으로 이음. 이름 자리는 AREAS의 lab에서 손으로 지정.
쪽의 첫 그림 uk()는 영국 지도(uk_geo.json) 위의 자리와 돋보기."""
import json, math, os
from art import lt, dk
from speyside_places import D

HERE = os.path.dirname(os.path.abspath(__file__))
G = json.load(open(os.path.join(HERE, 'speyside_geo.json'), encoding='utf-8'))
UK = json.load(open(os.path.join(HERE, 'uk_geo.json'), encoding='utf-8'))
PL = {k: dict(ko=ko, en=en, area=a, lon=lo, lat=la, st=st) for k, ko, en, a, lo, la, st in D}
SEA, LAND, REG, LINE, WATER, TOWN = '#E6F0F4', '#F4F1EA', '#FBF5E6', '#D9C79C', '#8FBBD0', '#E6DCCB'
INK, INK2, INK3 = '#2B2623', '#5C5550', '#7B736C'

# (키, 이름, 색)
AREA = [('dufftown', '더프타운', '#B4552F'), ('aberlour', '크레이겔라키 · 아벨라워', '#A8801F'), ('knockando', '노칸두 · 캐런', '#6E8B3D'), ('rothes', '로시스', '#8A5AA0'), ('elgin', '엘긴', '#2F7A8C'),
        ('forres', '포레스', '#4C6FA8'), ('keith', '키스와 바닷가', '#B0486E'), ('livet', '리벳 골짜기 · 발린달록', '#3F8A62'), ('upper', '스페이 상류', '#7A6A4A')]
COL = {k: c for k, _n, c in AREA}
TOWNS = {'dufftown': ('더프타운 마을', -3.1285, 57.445), 'rothes': ('로시스', -3.2078, 57.527), 'craig': ('크레이겔라키', -3.1797, 57.492), 'aberlour': ('아벨라워', -3.2255, 57.4705), 'elgin': ('엘긴', -3.315, 57.6502),
         'forres': ('포레스', -3.6128, 57.6102), 'keith': ('키스', -2.9528, 57.5427), 'buckie': ('버키', -2.9649, 57.6763), 'tomintoul': ('토민톨 마을', -3.3771, 57.2501), 'grantown': ('그랜타운', -3.6082, 57.3308),
         'aviemore': ('애비모어', -3.829, 57.1917), 'kingussie': ('킹유시', -4.0512, 57.0802), 'lossie': ('로시머스', -3.2816, 57.7222), 'huntly': ('헌틀리', -2.7863, 57.4475), 'fochabers': ('포커버스', -3.0936, 57.613),
         'burghead': ('버그헤드', -3.4886, 57.701), 'archie': ('아치스타운', -3.2829, 57.4813), 'cromdale': ('크롬데일', -3.5418, 57.3367), 'carron': ('캐런', -3.3086, 57.4572)}


def P(lon, lat):
    return (lon - G['lon0']) * G['c'] * G['k'], (G['lat1'] - lat) * G['k']


def base():
    """모든 지도가 함께 쓰는 바탕 한 벌."""
    c = G['coast'][0]
    land = 'M' + 'L'.join(f'{x},{y}' for x, y in c) + 'L1700,100L1700,1400L-400,1400L-400,-60Z'
    st = lambda w: f'stroke-width="{w}" vector-effect="non-scaling-stroke"'
    sr = lambda w: f'style="stroke-width:calc({w}px*var(--rk,1))" vector-effect="non-scaling-stroke"'      # 강의 굵기. 작은 돋보기에서는 --rk로 가늘게
    riv = ''.join(f'<path d="{v["d"]}" {sr((1, 1.5, 2.1, 3.6)[v["w"]])}/>' for n, v in sorted(G['rivers'].items(), key=lambda q: q[1]['w']))
    return ('<svg width="0" height="0" style="position:absolute" aria-hidden="true" focusable="false"><defs>'
            f'<g id="spg"><path d="{land}" fill="{LAND}"/><path d="{G["region"]}" fill="{REG}" stroke="{LINE}" {st(1.4)} stroke-dasharray="5 3"/>'
            f'<path d="{land}" fill="none" stroke="#B9CBD2" {st(1)}/><path d="{"".join(G["towns"].values())}" fill="{TOWN}"/><path d="{G["lakes"]}" fill="{WATER}"/><g fill="{WATER}" stroke="{WATER}" style="stroke-width:calc(2.6px*var(--rk,1))" stroke-linejoin="round"><path id="spw" d="{G["wide"]}" vector-effect="non-scaling-stroke"/></g>'
            f'<g fill="none" stroke="{WATER}" stroke-linecap="round" stroke-linejoin="round">{riv}</g></g>'
            f'<g id="spl"><path d="{G["loc"]}" fill="{REG}" stroke="{LINE}" stroke-width="6"/><path d="{G["rivers"]["River Spey"]["d"]}" fill="none" stroke="{WATER}" stroke-width="13" stroke-linejoin="round"/><g fill="{WATER}" stroke="{WATER}" stroke-width="1.4" clip-path="url(#spc)"><use href="#spw"/></g></g><clipPath id="spc"><path d="{G["loc"]}"/></clipPath></defs></svg>')


class Map:
    def __init__(s, lon0, lon1, lat0, lat1, w=400, aria='', pad=0):
        (x0, y0), (x1, y1) = P(lon0, lat1), P(lon1, lat0)
        s.k = w / (x1 - x0)
        s.x0, s.y0, s.w, s.h = x0, y0, w, round((y1 - y0) * s.k)
        s.o = [f'<svg class="gmap spm" viewBox="0 0 {w} {s.h}" role="group" aria-label="{aria}"><rect width="{w}" height="{s.h}" fill="{SEA}"/>'
               f'<use href="#spg" transform="scale({s.k:.4f}) translate({-x0:.1f} {-y0:.1f})"/>']
        s.per_km = s.k * G['k'] / 111.32                       # 1 km의 길이

    def xy(s, lon, lat):
        x, y = P(lon, lat)
        return (x - s.x0) * s.k, (y - s.y0) * s.k

    def text(s, x, y, t, size=12, c=INK2, anchor='middle', w=400, rot=0, halo=True):
        r = f' transform="rotate({rot} {x:.0f} {y:.0f})"' if rot else ''
        h = ' class="h"' if halo else ''
        s.o.append(f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" font-weight="{w}" fill="{c}" text-anchor="{anchor}"{h}{r}>{t}</text>')

    def town(s, key, dx=8, dy=4, anchor='start', size=12.5):
        n, lo, la = TOWNS[key]
        x, y = s.xy(lo, la)
        s.o.append(f'<rect x="{x - 3:.1f}" y="{y - 3:.1f}" width="6" height="6" rx="1.5" fill="#A89A86"/>')
        s.text(x + dx, y + dy, n, size, INK3, anchor)

    def river(s, lon, lat, t, rot=0, size=12):
        x, y = s.xy(lon, lat)
        s.text(x, y, t, size, '#4F86A0', 'middle', 400, rot)

    def hill(s, lon, lat, t, size=11.5):
        x, y = s.xy(lon, lat)
        s.o.append(f'<path d="M{x - 11:.1f},{y + 6:.1f}L{x - 3:.1f},{y - 7:.1f}L{x + 2:.1f},{y:.1f}L{x + 5:.1f},{y - 4:.1f}L{x + 12:.1f},{y + 6:.1f}Z" fill="#CFC6A8"/>')
        s.text(x, y + 19, t, size, INK3)

    def scale(s, km, x=None, y=None):
        L = km * s.per_km
        x = s.w - L - 14 if x is None else x
        y = s.h - 14 if y is None else y
        s.o.append(f'<path d="M{x:.1f},{y - 4}v4h{L:.1f}v-4" fill="none" stroke="{INK3}" stroke-width="1.4"/>')
        s.text(x + L / 2, y - 6, f'{km} km', 11, INK3)

    def ghost(s, key):
        d = PL[key]
        x, y = s.xy(d['lon'], d['lat'])
        if -4 < x < s.w + 4 and -4 < y < s.h + 4:
            s.o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="3.4" fill="{lt(COL[d["area"]], .5)}"/>')

    def dot(s, x, y, c, st, r=6):
        if st == 'on':
            return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{c}" stroke="#fff" stroke-width="1.6"/>'
        if st == 'off':
            return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r - .6}" fill="#fff" stroke="{c}" stroke-width="2"/>'
        return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r - .6}" fill="#fff" stroke="{c}" stroke-width="2"/><path d="M{x:.1f},{y - r + .6:.1f}a{r - .6},{r - .6} 0 0 1 0,{2 * r - 1.2:.1f}z" fill="{c}"/>'

    def place(s, key, dx, dy, g, size=13.5):
        """dx, dy: 점에서 이름 상자의 가까운 끝까지. 이름 전체와 점이 누르는 자리."""
        d = PL[key]
        c = COL[d['area']]
        x, y = s.xy(d['lon'], d['lat'])
        n = d['ko']
        tw = sum(size * (.94 if ord(ch) > 0x2E80 else .34 if ch in ' ()' else .6) for ch in n) + 18
        hh = 26
        lx, ly = x + dx, y + dy
        bx = lx if dx > 0 else lx - tw if dx < 0 else lx - tw / 2
        by = ly - hh / 2
        ex = bx if dx > 0 else bx + tw if dx < 0 else bx + tw / 2
        ey = ly if dx else (by if dy > 0 else by + hh)
        hit = max(0, (34 - hh) / 2)
        s.box = getattr(s, 'box', [])
        s.box.append((key, bx, by, tw, hh, x, y))
        s.o.append(f'<g class="pt" role="button" tabindex="0" data-pop="{key}" data-g="{g}" data-at="{key}" aria-label="{n} 설명 열기">'
                   f'<rect x="{bx - 2:.1f}" y="{by - hit:.1f}" width="{tw + 4:.1f}" height="{hh + 2 * hit:.1f}" fill="transparent"/>'
                   f'<path d="M{x:.1f},{y:.1f}L{ex:.1f},{ey:.1f}" stroke="{c}" stroke-width="1.2"/>'
                   f'<rect class="lb" x="{bx:.1f}" y="{by:.1f}" width="{tw:.1f}" height="{hh}" rx="13" fill="#fff" stroke="{lt(c, .45)}" stroke-width="1.2"/>'
                   f'{s.dot(x, y, c, d["st"])}<text x="{bx + tw / 2:.1f}" y="{ly + 4.8:.1f}" font-size="{size}" font-weight="600" fill="{dk(c, .25)}" text-anchor="middle">{n}</text></g>')

    def svg(s):
        return ''.join(s.o) + '</svg>'


# 지역 지도: 범위, 이름 자리, 마을, 강, 산, 축척
A = {
    'dufftown': dict(box=(-3.262, -3.006, 57.352, 57.476), lab=dict(balvenie=(-52, -20), kininvie=(46, -20), glenfiddich=(-62, 6), glendullan=(54, 0), mortlach=(56, 14), dufftown=(-44, 18), alltabhainne=(22, 20), cabrach=(-24, -22)),
                     towns=[('dufftown', -9, 9, 'end')], rivers=[(-3.056, 57.424, '피딕 강', 38)], hills=[(-3.2352, 57.4085, '벤 리네스')], km=2),
    'aberlour': dict(box=(-3.300, -3.118, 57.432, 57.503), lab=dict(macallan=(-34, -16), craigellachie=(24, 22), aberlour=(-30, 14), glenallachie=(30, 6), benrinnes=(34, 18)), towns=[('craig', 8, -5, 'start'), ('aberlour', 10, 0, 'start')],
                     rivers=[(-3.2585, 57.4735, '스페이 강', -6)], hills=[], km=2),
    'knockando': dict(box=(-3.390, -3.236, 57.432, 57.492), lab=dict(cardhu=(24, -14), tamdhu=(-8, -44), knockando=(-26, 30), dalmunach=(20, -34), dailuaine=(18, 26)), towns=[('archie', -8, 4, 'end'), ('carron', -4, -10, 'end')], rivers=[(-3.322, 57.4465, '스페이 강', 20)], hills=[], km=1),
    'rothes': dict(box=(-3.262, -3.160, 57.509, 57.547), lab=dict(speyburn=(-38, -20), glengrant=(34, -12), glenrothes=(-38, 14), glenspey=(34, 24)), towns=[('rothes', 26, -2, 'start')], rivers=[(-3.176, 57.5335, '스페이 강', 78), (-3.243, 57.5325, '로시스 개울', 0)], hills=[], km=1),
    'elgin': dict(box=(-3.540, -3.165, 57.572, 57.712), lab=dict(roseisle=(26, 4), glenmoray=(-26, -10), miltonduff=(-26, 14), linkwood=(24, 8), benriach=(-20, -24), longmorn=(26, -12), glenelgin=(22, 20), mannochmore=(-30, -2), glenlossie=(-26, 27)),
                  towns=[('elgin', 0, -9, 'middle'), ('burghead', 8, 12, 'start')], rivers=[(-3.428, 57.594, '로시 강', -50)], hills=[], km=2, sc=(14,)),
    'forres': dict(box=(-3.712, -3.436, 57.505, 57.642), lab=dict(benromach=(-14, -28), dallasdhu=(24, 14), glenburgie=(-10, 28), dunphail=(26, 6)), towns=[('forres', 9, 3, 'start')], rivers=[(-3.668, 57.568, '핀드혼 강', 62)], hills=[], km=2),
    'keith': dict(box=(-3.200, -2.690, 57.490, 57.694), lab=dict(strathisla=(30, -20), glenkeith=(-24, -2), strathmill=(26, 26), aultmore=(10, -26), glentauchers=(8, 26), auchroisk=(0, -27), knockdhu=(-10, -30), inchgower=(26, 14)), towns=[('keith', 14, 5, 'start'), ('buckie', -9, 4, 'end'), ('fochabers', 9, 4, 'start')], rivers=[(-2.80, 57.512, '아일라 강', 8)], hills=[], km=4),
    'livet': dict(box=(-3.500, -3.180, 57.242, 57.442), lab=dict(glenfarclas=(24, 0), cragganmore=(-24, -10), ballindalloch=(26, 14), glenlivet=(24, -12), tamnavulin=(24, 6), tomintoul=(-24, 8), braeval=(20, 20)), towns=[('tomintoul', 9, 4, 'start')], rivers=[(-3.452, 57.4005, '스페이 강', -42), (-3.389, 57.352, '에이번 강', -78), (-3.287, 57.293, '리벳 강', 50)], hills=[(-3.2414, 57.4075, '벤 리네스')], km=4),
    'upper': dict(box=(-4.420, -3.250, 56.878, 57.455), lab=dict(tormore=(-24, -10), balmenach=(20, 22), cairn=(-24, -12), speyside=(26, 16), dalwhinnie=(24, 10)), towns=[('grantown', 6, -8, 'start'), ('aviemore', 9, 4, 'start'), ('kingussie', -9, -5, 'end')], rivers=[(-3.905, 57.148, '스페이 강', -40)], hills=[(-3.62, 57.02, '케언곰 산맥')], km=20),
}


def area_map(k):
    a = A[k]
    n = dict((x, y) for x, y, _c in AREA)[k]
    mem = [q for q in PL if PL[q]['area'] == k]
    m = Map(*a['box'], aria=f'{n} 확대 지도. 증류소 {", ".join(PL[q]["ko"] for q in mem)}. 이름을 누르면 설명')
    for q in PL:
        if PL[q]['area'] != k:
            m.ghost(q)
    for lo, la, t in a['hills']:
        m.hill(lo, la, t)
    for lo, la, t, r in a['rivers']:
        m.river(lo, la, t, r)
    for t in a['towns']:
        m.town(*t)
    m.scale(a['km'], *a.get('sc', ()))
    for q in mem:
        m.place(q, *a['lab'][q], g=k)
    return m


def overview():
    """핵심부 전체. 지역 이름이나 점을 누르면 그 지역의 확대 지도로."""
    m = Map(-3.80, -2.68, 57.200, 57.745, 400, aria='스페이사이드 전체 지도. 스페이 강을 따라 증류소가 모인 모습. 지역 이름을 누르면 확대 지도로 이동')
    for lo, la, t, r in [(-3.072, 57.600, '스페이 강', 70), (-3.40, 57.272, '에이번 강', -62), (-3.512, 57.585, '로시 강', -38), (-3.70, 57.52, '핀드혼 강', 60), (-2.80, 57.525, '아일라 강', 12)]:
        m.river(lo, la, t, r, 12)
    m.hill(-3.2414, 57.4033, '')
    for t in [('elgin', 8, -4, 'start', 12), ('forres', -8, 4, 'end', 12), ('keith', 9, 4, 'start', 12), ('buckie', 8, 3, 'start', 12), ('tomintoul', 8, 10, 'start', 12), ('grantown', -7, -5, 'end', 12), ('huntly', -7, 4, 'end', 12)]:
        m.town(*t)
    lab = {'dufftown': (-2.985, 57.412), 'aberlour': (-3.440, 57.507), 'knockando': (-3.57, 57.462), 'rothes': (-3.335, 57.556), 'elgin': (-3.150, 57.682), 'forres': (-3.685, 57.668), 'keith': (-2.875, 57.602), 'livet': (-3.035, 57.318), 'upper': (-3.665, 57.392)}
    anchor = {'dufftown': (-3.125, 57.447), 'aberlour': (-3.215, 57.475), 'knockando': (-3.35, 57.462), 'rothes': (-3.21, 57.53), 'elgin': (-3.286, 57.6354), 'forres': (-3.62, 57.6141), 'keith': (-2.956, 57.546), 'livet': (-3.3076, 57.3177), 'upper': (-3.532, 57.3254)}
    for k, n, c in AREA:
        mem = [q for q in PL if PL[q]['area'] == k]
        x, y = m.xy(*lab[k])
        ax, ay = m.xy(*anchor[k])
        short = {'aberlour': '크레이겔라키', 'livet': '리벳·발린달록', 'knockando': '노칸두·캐런', 'keith': '키스·바닷가'}.get(k, n)
        t = f'{short} {len(mem)}'
        tw = sum(13 * (.94 if ord(ch) > 0x2E80 else .34 if ch in ' ·' else .6) for ch in t) + 16
        dots = ''.join(m.dot(*m.xy(PL[q]['lon'], PL[q]['lat']), c, PL[q]['st'], 4.8) for q in mem if PL[q]['lon'] > -3.8)
        x = min(max(x, tw / 2 + 4), m.w - tw / 2 - 4)
        m.box = getattr(m, 'box', [])
        m.box.append((k, x - tw / 2, y - 12, tw, 24, ax, ay))
        m.o.append(f'<a href="#a-{k}" aria-label="{n} 확대 지도, 증류소 {len(mem)}곳"><path d="M{ax:.1f},{ay:.1f}L{x:.1f},{y:.1f}" stroke="{c}" stroke-width="1.1"/>{dots}'
                   f'<rect x="{x - tw / 2 - 2:.1f}" y="{y - 20:.1f}" width="{tw + 4:.1f}" height="40" fill="transparent"/><rect class="lb" x="{x - tw / 2:.1f}" y="{y - 12:.1f}" width="{tw:.1f}" height="24" rx="12" fill="{lt(c, .82)}" stroke="{lt(c, .4)}" stroke-width="1.1"/>'
                   f'<text x="{x:.1f}" y="{y + 4.4:.1f}" font-size="13" font-weight="600" fill="{dk(c, .3)}" text-anchor="middle">{t}</text></a>')
    x, y = 6, m.h - 34
    c = COL['upper']
    m.o.append(f'<a href="#a-upper" aria-label="스페이 상류 확대 지도"><rect x="{x}" y="{y - 6}" width="112" height="38" fill="transparent"/><rect class="lb" x="{x}" y="{y}" width="112" height="25" rx="12.5" fill="#fff" stroke="{lt(c, .4)}"/>'
               f'<path d="M{x + 21},{y + 7}L{x + 11},{y + 17}m0,-7v7h7" fill="none" stroke="{c}" stroke-width="1.8"/><text x="{x + 28}" y="{y + 17}" font-size="12.5" fill="{INK2}">상류에 두 곳 더</text></a>')
    m.scale(10)
    return m


def region():
    """법이 정한 스페이사이드 전체."""
    m = Map(-4.78, -2.50, 56.78, 57.77, 400, aria='법이 정한 스페이사이드의 범위. 모레이 지방정부의 여덟 구역과 하일랜드 지방정부에 속한 스페이 강 상류 지역')
    st = 'vector-effect="non-scaling-stroke"'
    m.o.append(f'<g transform="scale({m.k:.4f}) translate({-m.x0:.1f} {-m.y0:.1f})"><path d="{G["bs"]}" fill="#CFE0D2" fill-opacity=".75"/><path d="{G["region"]}" fill="#F1D9A6" fill-opacity=".5" stroke="#B98A3A" stroke-width="1.8" {st}/>'
               f'<path d="{G["bs"]}" fill="#CFE0D2" fill-opacity=".9" stroke="#fff" stroke-width="1.6" {st}/><path d="{G["rivers"]["River Spey"]["d"]}" fill="none" stroke="{WATER}" stroke-width="3" {st} stroke-linejoin="round"/></g>')
    for q in PL:
        x, y = m.xy(PL[q]['lon'], PL[q]['lat'])
        m.o.append(m.dot(x, y, COL[PL[q]['area']], PL[q]['st'], 3.6))
    m.text(*m.xy(-3.47, 57.535), '모레이', 14, '#7A5716', 'middle', 600)
    m.text(m.xy(-3.47, 57.535)[0], m.xy(-3.47, 57.535)[1] + 17, '여덟 구역', 12, '#7A5716')
    m.text(*m.xy(-3.98, 57.21), '스페이 강 상류', 14, '#3F6B4C', 'middle', 600)
    m.text(m.xy(-3.98, 57.21)[0], m.xy(-3.98, 57.21)[1] + 17, '하일랜드 지방정부 소속', 12, '#3F6B4C')
    for k, dx, dy, an in (('dalwhinnie', 9, 5, 'start'), ('knockdhu', 9, 5, 'start')):
        x, y = m.xy(PL[k]['lon'], PL[k]['lat'])
        m.text(x + dx, y + dy, PL[k]['ko'].split('(')[0], 12.5, INK, an, 600)
    m.scale(20)
    return m


def locator(key):
    d = PL[key]
    x, y = P(d['lon'], d['lat'])
    c = COL[d['area']]
    return (f'<svg class="pop-loc" viewBox="40 50 1115 1000" role="img" aria-label="스페이사이드 안에서 {d["ko"]}의 자리"><use href="#spl"/><circle cx="{x:.0f}" cy="{y:.0f}" r="62" fill="{c}" fill-opacity=".22"/>'
            f'<circle cx="{x:.0f}" cy="{y:.0f}" r="27" fill="{c}" stroke="#fff" stroke-width="8"/></svg>')


def uk(home='scotland.html', to='#map'):
    """쪽의 첫 그림: 영국 지도 위 스페이사이드의 자리와 돋보기. 스코틀랜드는 스코틀랜드 쪽으로, 돋보기는 전체 지도로."""
    w, h, pr = UK['w'], UK['h'], UK['proj']
    q = lambda lon, lat: ((lon - pr['lon0']) * pr['c'] * pr['k'], (pr['lat1'] - lat) * pr['k'])
    c, r, cx, cy = '#9A6418', 82, 311, 108                                    # 돋보기의 색, 반지름, 가운데
    fill = {'ireland': '#ECEEEA', 'man': '#ECEEEA', 'england': '#F6F2E8', 'wales': '#EFEADB', 'ni': '#F6F2E8', 'scotland': '#EBD7A8'}
    o = [f'<svg class="spm ukm" viewBox="0 0 {w} {h:.0f}" role="group" aria-label="영국 지도에서 본 스페이사이드의 자리. 스코틀랜드 북동쪽">']
    for k in ('ireland', 'man', 'england', 'wales', 'ni'):
        o.append(f'<path d="{UK["land"][k]}" fill="{fill[k]}" stroke="#C9C2B2" stroke-width=".7" stroke-linejoin="round"/>')
    tx = lambda x, y, t, s=13, cc=INK2, an='middle', wt=400: o.append(f'<text class="h" x="{x:.1f}" y="{y:.1f}" font-size="{s}" font-weight="{wt}" fill="{cc}" text-anchor="{an}">{t}</text>')
    # 스코틀랜드: 땅 전체가 누르는 자리
    o.append(f'<a href="{home}" class="uk-s" aria-label="스코틀랜드 페이지로"><path d="{UK["land"]["scotland"]}" fill="{fill["scotland"]}" stroke="#B98A3A" stroke-width=".9" stroke-linejoin="round"/>')
    sx, sy = q(-3.95, 55.42)
    o.append(f'<rect class="lb" x="{sx - 44:.1f}" y="{sy - 13:.1f}" width="88" height="26" rx="13" fill="#fff" stroke="#B98A3A" stroke-width="1.2"/><text x="{sx:.1f}" y="{sy + 4.8:.1f}" font-size="13.5" font-weight="600" fill="{dk(c, .3)}" text-anchor="middle">스코틀랜드</text></a>')
    for lon, lat, t in ((-1.45, 52.75, '잉글랜드'), (-3.75, 52.2, '웨일스'), (-6.75, 54.55, '북아일랜드'), (-8.0, 53.1, '아일랜드')):
        tx(*q(lon, lat), t, 13 if t == '잉글랜드' else 12, INK2 if t != '아일랜드' else INK3)
    for lon, lat, t, dx, dy, an in ((-3.188, 55.953, '에든버러', 8, 5, 'start'), (-.128, 51.507, '런던', 8, 4, 'start')):
        a, b = q(lon, lat)
        o.append(f'<rect x="{a - 3:.1f}" y="{b - 3:.1f}" width="6" height="6" rx="1.5" fill="#8A7B68"/>')
        tx(a + dx, b + dy, t, 12.5, INK2, an)
    # 돋보기: 스페이사이드 바탕을 둥글게 잘라 확대
    X0, Y0 = P(-4.66, 57.80)
    X1, Y1 = P(-2.42, 56.74)
    gx, gy, gk = (X0 + X1) / 2, (Y0 + Y1) / 2, 2 * r / 1310
    mx, my = q(-4.75 + gx / (G['c'] * G['k']), G['lat1'] - gy / G['k'])
    mr = r / gk / G['k'] * pr['k']                                             # 같은 범위를 영국 지도 위에 표시한 동그라미
    d = math.hypot(cx - mx, cy - my)
    a0 = math.atan2(cy - my, cx - mx)
    b0 = math.acos((mr - r) / d)
    for sg in (1, -1):
        t = a0 + sg * b0
        o.append(f'<path d="M{mx + mr * math.cos(t):.1f},{my + mr * math.sin(t):.1f}L{cx + r * math.cos(t):.1f},{cy + r * math.sin(t):.1f}" stroke="{c}" stroke-width="1" stroke-opacity=".6"/>')
    tr = f'translate({cx} {cy}) scale({gk:.5f}) translate({-gx:.1f} {-gy:.1f})'
    dots = ''.join(f'<circle cx="{cx + (a - gx) * gk:.1f}" cy="{cy + (b - gy) * gk:.1f}" r="2" fill="{c}"/>' for a, b in (P(v['lon'], v['lat']) for v in PL.values()))
    n, tw = '스페이사이드', 106
    o.append(f'<a href="{to}" class="uk-z" aria-label="스페이사이드 전체 지도로"><circle cx="{mx:.1f}" cy="{my:.1f}" r="{mr:.1f}" fill="#fff" fill-opacity=".45" stroke="{c}" stroke-width="1.4"/><path d="{G["loc"]}" transform="translate({mx:.1f} {my:.1f}) scale({mr * gk / r:.5f}) translate({-gx:.1f} {-gy:.1f})" fill="{c}"/>'
             f'<clipPath id="ukc"><circle cx="{cx}" cy="{cy}" r="{r}"/></clipPath><circle cx="{cx}" cy="{cy}" r="{r}" fill="#DCEAF0"/><g clip-path="url(#ukc)" style="--rk:.32"><use href="#spg" transform="{tr}"/>'
             f'<path d="{G["region"]}" transform="{tr}" fill="{c}" fill-opacity=".2" stroke="{c}" stroke-width="1.4" vector-effect="non-scaling-stroke"/>{dots}</g>'
             f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="#fff" stroke-width="5"/><circle class="lb" cx="{cx}" cy="{cy}" r="{r + 2.5}" fill="none" stroke="{c}" stroke-width="1.6"/>'
             f'<rect class="lb" x="{cx - tw / 2}" y="{cy + r - 12}" width="{tw}" height="28" rx="14" fill="#fff" stroke="{c}" stroke-width="1.4"/><text x="{cx}" y="{cy + r + 7}" font-size="14.5" font-weight="600" fill="{dk(c, .3)}" text-anchor="middle">{n}</text></a>')
    return ''.join(o) + '</svg>'
