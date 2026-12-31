"""맥주저장창고 세 쪽: 맥주의 세계(index), 한일 맥주 계보도(genealogy), 수입맥주 원산지(origin).

2026-12-22에 맥주 사이트(skda0228/beer)의 내용을 옮겨 와 새 디자인으로 다시 짬.
  beer_data.py          갈래, 스타일, 브랜드, 회사 순위
  beer_origin_data.py   원산지의 사실과 출처
  beer_tree_{jp,kr}.svg 계보 그림 원본. 색 이름은 아래 C
  make_beer_png.py      계보 그림 한 장(PNG)을 다시 만듦"""
import html, math, os, re
import art, skin
from art import dk, lt
from beer_groups import INFO as BG
from beer_data import FAMILIES, STYLES, BRANDS, GROUPS, SOURCES, SRM_HEX
import beer_origin_data as OD

HERE = os.path.dirname(os.path.abspath(__file__))
PC = '#8F5F0E'
FAM = {f['id']: f for f in FAMILIES}
fmt = lambda v: '%g' % v
srm = lambda v: SRM_HEX[max(1, min(40, int(round(v))))]
mid = lambda s: math.sqrt(s['srm'][0] * s['srm'][1])

# ── 잔: (높이, 반폭). viewBox 0 0 40 64 ───────────────────
GLASS = {
    'flute': dict(p=[(5, 10.5), (54, 5)], base='foot', top=5), 'pint': dict(p=[(6, 12.5), (58, 9)], top=6),
    'nonic': dict(p=[(6, 11.5), (11, 12.6), (16, 11.7), (58, 9)], top=6), 'tumbler': dict(p=[(20, 11.5), (58, 10.5)], top=20),
    'stange': dict(p=[(8, 7), (58, 7)], top=8), 'weizen': dict(p=[(4, 10), (10, 11), (18, 10), (30, 7.4), (44, 6.6), (52, 7.2), (58, 8)], top=4),
    'tulip': dict(p=[(10, 9.2), (14, 10.6), (22, 12.2), (30, 11.6), (37, 8.6), (42, 4.5)], base='stem', stem=42, top=10),
    'chalice': dict(p=[(12, 13.5), (20, 13), (27, 11), (33, 7), (36, 3.5)], base='stem', stem=36, top=12), 'mug': dict(p=[(10, 11.5), (58, 11.5)], handle=True, top=10),
}
LINE = '#8B8178'


def _hw(p, y):
    for (y1, w1), (y2, w2) in zip(p, p[1:]):
        if y1 <= y <= y2:
            return w1 + (w2 - w1) * (y - y1) / (y2 - y1)
    return p[0][1] if y < p[0][0] else p[-1][1]


def _band(p, ya, yb, inset=0):
    ys = [ya] + [y for y, _ in p if ya < y < yb] + [yb]
    return ' '.join('%.1f,%.1f' % q for q in [(20 - _hw(p, y) + inset, y) for y in ys] + [(20 + _hw(p, y) - inset, y) for y in reversed(ys)])


def glass(kind, color):
    g = GLASS[kind]
    p, top = g['p'], g['top']
    bot = p[-1][0]
    fb = top + max(5, (bot - top) * .17)
    hx = 20 - _hw(p, fb + 4) + 3.6
    o = (f'<svg class="glass" viewBox="0 0 40 64" aria-hidden="true"><polygon points="{_band(p, fb, bot, .8)}" fill="{color}"/><polygon points="{_band(p, top + .8, fb, .8)}" fill="#FFF6DE"/>'
         f'<polygon points="{_band(p, top, bot)}" fill="none" stroke="{LINE}" stroke-width="1.3" stroke-linejoin="round"/>'
         f'<path d="M{hx:.1f},{fb + 4:.1f}V{min(bot - 4, fb + 18):.1f}" stroke="#fff" stroke-opacity=".6" stroke-width="1.8" stroke-linecap="round"/>')
    if g.get('base') == 'foot':
        o += f'<path d="M14 {bot}h12l2 5h-16z" fill="{LINE}"/>'
    if g.get('base') == 'stem':
        o += f'<path d="M20 {g["stem"]}V58M12 60h16" stroke="{LINE}" stroke-width="2" stroke-linecap="round" fill="none"/>'
    if g.get('handle'):
        o += f'<path d="M31.5 19h3a5 5 0 0 1 5 5v14a5 5 0 0 1 -5 5h-3" fill="none" stroke="{LINE}" stroke-width="2.2"/>'
    return o + '</svg>'


def cap(mono, c):
    """왕관 마개. 글자는 로고가 아닌 자체 표기."""
    pts = ' '.join('%.1f,%.1f' % (28 + r * math.cos(a), 28 + r * math.sin(a)) for i in range(42) for a, r in [(math.pi * i / 21 - math.pi / 2, 27 if i % 2 == 0 else 24.2)])
    cjk = any(ord(ch) > 0x2E80 for ch in mono)
    fs = 21 if cjk else {1: 21, 2: 17, 3: 14, 4: 11.5}[len(mono)]
    return (f'<svg class="cap" viewBox="0 0 56 56" aria-hidden="true"><polygon points="{pts}" fill="{lt(c, .62)}" stroke="{lt(c, .62)}" stroke-width="2" stroke-linejoin="round"/>'
            f'<circle cx="28" cy="28" r="20.5" fill="{lt(c, .88)}"/><text x="28" y="28" dy=".36em" text-anchor="middle" font-weight="600" font-size="{fs}" fill="{dk(c, .18)}">{mono}</text></svg>')


def hop():
    leaf = lambda x, y: f'<path d="M{x},{y}q-9,3 -9,12q8,1 9,-4q1,5 9,4q0,-9 -9,-12z"/>'
    return ('<svg class="pic" viewBox="0 0 80 80" aria-hidden="true"><path d="M40,16Q41,8 48,5" fill="none" stroke="#7F9A5A" stroke-width="3" stroke-linecap="round"/><path d="M38,16Q20,6 10,18Q22,28 38,18Z" fill="#8FAE68"/>'
            '<path d="M40,14Q60,22 60,44Q58,66 40,74Q22,66 20,44Q20,22 40,14Z" fill="#B9CC83"/>'
            f'<g fill="#A3BA6A">{leaf(40, 18)}{leaf(31, 30)}{leaf(49, 30)}{leaf(40, 42)}</g><g fill="#93AC5C">{leaf(29, 44)}{leaf(51, 44)}{leaf(34, 56)}{leaf(46, 56)}</g></svg>')


def cancan(c):
    """원산지 쪽의 캔."""
    c = art.soften(c)
    return ('<svg class="pic can" viewBox="0 0 80 80" aria-hidden="true"><path d="M26,10L22,17V68L26,75H54L58,68V17L54,10Z" fill="#D9E1E5"/><path d="M44,10H54L58,17V68L54,75H44Z" fill="#B9C6CD" opacity=".65"/><ellipse cx="40" cy="10" rx="14" ry="2.800" fill="#EEF2F4"/>'
            f'<rect x="22" y="25" width="36" height="34" fill="{c}"/><path d="M44,25H58V59H44Z" fill="{dk(c, .3)}" opacity=".22"/><rect x="29" y="34" width="22" height="16" rx="4" fill="#fff" opacity=".85"/></svg>')


def tanks():
    one = lambda x: f'<path d="M{x},24q11,-14 22,0v30l-9,14h-4l-9,-14z" fill="#DDB27C"/><path d="M{x + 13},16q5,2 9,8v30l-9,14z" fill="#C08F58" opacity=".7"/><path d="M{x + 3},60v14M{x + 19},60v14" stroke="#A97F52" stroke-width="2.4" stroke-linecap="round"/><circle cx="{x + 9}" cy="42" r="3.4" fill="#F7E7CF"/>'
    return one(14) + one(44)


# ── 공통 ────────────────────────────────────────────────
def new(path):
    p = skin.Page(path, '<html></html>')
    p.pc = PC
    return p


def sec(id, h2, body, lead=''):
    return f'<section class="sec" id="{id}"><h2>{h2}</h2>{f"<p class=lead>{lead}</p>" if lead else ""}{body}</section>'


def folds(*f):
    return '<div class="folds">' + ''.join(f) + '</div>'


def fig(title, sub, body, note=''):
    return f'<figure class="fig"><figcaption><b>{title}</b>{f"<span>{sub}</span>" if sub else ""}</figcaption>{body}{note}</figure>'


def facts(rows):
    return '<ul class="facts">' + ''.join(f'<li><small>{a}</small><b>{b}</b><p>{c}</p></li>' for a, b, c in rows) + '</ul>'


def grains(c, line, sprout):
    """보리 낟알 셋. sprout면 싹과 뿌리가 난 모습."""
    g = lambda x, y, r: (f'<g transform="translate({x},{y}) rotate({r})">' + ('<path d="M0,-15q-2,-13 7,-21" fill="none" stroke="#8FAA6B" stroke-width="3.4" stroke-linecap="round"/>'
                         '<path d="M-3,14q-5,6 -4,12M1,15q0,7 3,12M4,13q5,4 9,9" fill="none" stroke="#D8C69A" stroke-width="1.8" stroke-linecap="round"/>' if sprout else '')
                         + f'<ellipse rx="8.5" ry="16" fill="{c}"/><path d="M0,-14v28" stroke="{line}" stroke-width="1.6"/></g>')
    return f'<svg class="pic" viewBox="0 0 96 80" aria-hidden="true">{g(24, 46, -14)}{g(48, 42, 6)}{g(71, 47, 18)}</svg>'


MALT = [('싹 틔우기', grains('#D9B25A', '#B98E38', True), '아밀라아제가 생김', '녹말을 당으로 쪼개는 효소'),
        ('말리기', art.picto('가마', '#B4622D'), '싹을 멈춤', '더 자라면 싹이 녹말을 먹어 술의 몫이 줄어듦'),
        ('볶기', grains('#8A5A3A', '#5E3A24', False), '색과 구수한 향', '일부만 더 뜨겁게. 아밀라아제는 사라짐'),
        ('당화', art.picto('술덧', '#8A5A44'), '녹말이 당으로', '더운물에서 아밀라아제가 다시 일함'),
        ('발효', art.picto('발효', '#C08A1E'), '당이 술로', '효모가 당을 알코올로 바꿈')]


def stages(rows):
    """한 줄로 가는 순서. 폰에서는 그림과 이름만 한 줄에, 글은 바로 아래 목록에."""
    li = ''.join(f'<li><div>{p}<span class="tx"><b><i class="lg">{a}</i><i class="sh">{a}</i></b><span>{t}</span><small>{d}</small></span></div></li>' for a, p, t, d in rows)
    return f'<ol class="stages tap" style="--n:{len(rows)};--m:{len(rows)}">{li}</ol><ol class="st-l">' + ''.join(f'<li><b>{a}</b> {t}. {d}</li>' for a, _p, t, d in rows) + '</ol>'


# 이름이 곧 만드는 법: 이름 → 뜻 → 사람이 한 일. 그림은 잔만 오린 사진(photos.json의 cut)
MEANING = [('lager', '라거', '저장하다', '차가운 굴에 오래 두어 익힘'), ('dunkel', '둔켈', '어둡다', '짙은 맥아를 씀'),
         ('weizen', '바이젠', '밀', '보리에 밀을 섞음'), ('stout', '스타우트', '세다', '진하게 빚던 센 맥주')]
MEANING_CSS = ('.bnm{list-style:none;margin:20px 0 0;padding:0;display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:12px}.bnm li{padding:18px 12px 16px;border-radius:14px;background:var(--tint);text-align:center}'
            '.bnm img{display:block;width:auto;height:112px;max-width:100%;margin:0 auto 12px;object-fit:contain}.bnm b{display:block;font:var(--tw) var(--t3)/1.4 var(--title)}.bnm em{display:block;font-style:normal;font-size:var(--t2);line-height:1.5;color:var(--pc)}'
            '.bnm small{display:block;margin-top:2px;font-size:var(--t1);line-height:1.5;color:var(--ink3)}@media(max-width:560px){.bnm{gap:6px}.bnm li{padding:12px 4px 12px}.bnm img{height:78px;margin-bottom:8px}}@media(max-width:350px){.bnm li{padding:12px 2px}.bnm b{font-size:var(--t2)}}')


def meaning():
    import photos
    return '<ul class="bnm">' + ''.join(f'<li>{photos.cut(k, "../")}<b>{n}</b><em>{m}</em><small>{d}</small></li>' for k, n, m, d in MEANING) + '</ul>'


def birth():
    """라거가 태어난 길: 금지 → 저장 → 어두운 라거 → 밝은 라거."""
    pic = lambda s: s.replace('class="glass"', 'class="pic"')
    cave = '<svg class="pic" viewBox="0 0 80 80" aria-hidden="true"><path d="M4,72V46Q4,12 40,12T76,46V72Z" fill="#B9A98F"/><path d="M14,72V48Q14,22 40,22T66,48V72Z" fill="#6E6152"/>' + art.casks(29, 70, 10, (2, 1), '#C08A4E') + '</svg>'
    return stages([('여름 금지', art.picto('온도', '#C2653A'), '1553년 바이에른', '4월 23일부터 9월 29일까지 양조 금지'),
                   ('굴에 저장', cave, '추울 때 빚음', '서늘한 굴에서 여름을 나며 천천히 익음'),
                   ('둔켈', pic(glass('flute', srm(22))), '어두운 첫 라거', '불에 바로 말린 맥아가 짙은 색을 냄'),
                   ('필스너', pic(glass('flute', srm(3.6))), '1842년 플젠의 황금빛', '옅게 말린 맥아와 넉넉한 홉')])


ALE_WHY = [
    ('IPA에 홉을 더 넣은 까닭', '영국에서 인도로 가는 맥주는 덥고 먼 바닷길을 견뎌야 했음. 홉은 맥주가 상하는 것을 늦추니, 독하고 홉 많은 페일 에일이 그 길에 알맞은 술. 항해를 위해 새로 발명한 것은 아니고, 오래 묵히려고 홉을 많이 넣던 「10월 맥주」에서 이어짐. 오늘날의 IPA는 보존보다 자몽과 솔 같은 향을 즐기려고 홉을 듬뿍.'),
    ('호가든의 밀이 당이 되는 길', '바이젠의 밀은 싹을 틔운 맥아, 호가든 같은 위트비어의 밀은 싹을 틔우지 않은 날밀. 날밀은 녹말을 쪼갤 아밀라아제가 모자라, 함께 넣은 보리맥아의 아밀라아제가 밀의 녹말까지 당으로 바꿈. 위트비어에 보리맥아가 꼭 들어가는 까닭.'),
]


def says(rows):
    """누르지 않고 읽는 짧은 이야기."""
    return '<ul class="kls">' + ''.join(f'<li><div class="kl say"><b>{a}</b><span>{t}</span></div></li>' for a, t in rows) + '</ul>'


def srcs(p, rows, intro=''):
    li = ''.join(f'<li><a href="{u}">{t}</a></li>' for t, u in rows)
    return sec('sources', '출처', folds(p.fold(f'근거 자료 {len(rows)}건', '제목을 누르면 원문', intro + f'<ol class="src">{li}</ol>')))


def sharebar(rows):
    o = ''
    for name, items, small in rows:
        bar = ''.join(f'<i style="width:{v}%;background:{art.soften(c)}">{n if v >= 14 else ""}</i>' for n, v, c in items)
        leg = ''.join(f'<span><b style="background:{art.soften(c)}"></b>{n} {v}%</span>' for n, v, c in items)
        o += f'<div class="sh-row"><b>{name}{f"<small>{small}</small>" if small else ""}</b><div><div class="share">{bar}</div><div class="share-l">{leg}</div></div></div>'
    return o


# ── 1. 맥주의 세계 ───────────────────────────────────────
REP = {     # 지도에 찍을 대표 위치(색, 쓴맛, 이름을 놓을 쪽). 이름이 겹치지 않게 손으로 정함
    'pils': (3.6, 36, 'r'), 'helles': (4.2, 19, 'r'), 'palelager': (2.5, 16, 't'), 'amber': (12, 24, 'r'), 'dark': (24, 27, 'r'), 'bock': (14, 20, 'b'), 'weiss': (4.2, 11, 'r'),
    'wit': (2.8, 9, 'b'), 'ipa': (9, 52, 'r'), 'stout': (34, 36, 'l'), 'abbey': (7, 24, 'b'), 'saison': (8.3, 33, 'r'), 'hybrid': (5.2, 32, 't'), 'lambic': (4.5, 4, 'r')}


def style_map(W=960, H=520, narrow=False):
    L, R, T, B = 44, 14, 34, 74
    X = lambda v: L + math.log(v / 2) / math.log(20) * (W - L - R)
    Y = lambda v: T + (1 - v / 75) * (H - T - B)
    g = 'smn' if narrow else 'smw'
    o = [f'<svg class="smap" viewBox="0 0 {W} {H}" style="width:100%;max-width:{W}px" role="img" aria-label="맥주 스타일 지도. 가로축은 색(SRM), 오른쪽으로 갈수록 어두움. 세로축은 쓴맛(IBU). 점은 각 스타일의 대표 위치, 가는 선은 BJCP 2021 범위.">'
         f'<defs><linearGradient id="{g}">' + ''.join(f'<stop offset="{i / 12:.3f}" stop-color="{srm(2 * 20 ** (i / 12))}"/>' for i in range(13)) + '</linearGradient></defs>']
    for v in (0, 15, 30, 45, 60, 75):
        o.append(f'<path d="M{L},{Y(v):.1f}H{W - R}" stroke="#ECE7DF"/><text x="{L - 9}" y="{Y(v):.1f}" dy=".35em" text-anchor="end" font-size="13" fill="#7B736C">{v}</text>')
    for v in (2, 3, 4, 6, 10, 15, 20, 30, 40):
        o.append(f'<path d="M{X(v):.1f},{T}V{H - B}" stroke="#F3EFE8"/><text x="{X(v):.1f}" y="{H - B + 38}" text-anchor="middle" font-size="13" fill="#7B736C">{v}</text>')
    o.append(f'<rect x="{L}" y="{H - B + 8}" width="{W - L - R}" height="13" rx="6.5" fill="url(#{g})"/>'
             f'<text x="{L}" y="{H - 10}" font-size="14" fill="#5C5550">밝은 금빛</text><text x="{(L + W - R) / 2:.0f}" y="{H - 10}" text-anchor="middle" font-size="14" fill="#5C5550">색 SRM</text>'
             f'<text x="{W - R}" y="{H - 10}" text-anchor="end" font-size="14" fill="#5C5550">검은색</text><text x="{L - 26}" y="16" font-size="14" fill="#5C5550">쓴맛 IBU</text>')
    for s in STYLES:
        c, (x, y, _), a, b = lt(FAM[s['fam']]['color'], .66), REP[s['id']], s['srm'], s['ibu']
        o.append(f'<path d="M{X(max(2, a[0])):.1f},{Y(y):.1f}H{X(min(40, a[1])):.1f}M{X(x):.1f},{Y(b[0]):.1f}V{Y(min(75, b[1])):.1f}" stroke="{c}" stroke-width="2.5" stroke-linecap="round" stroke-opacity=".6"/>')
    for s in STYLES:
        c, (x, y, side) = FAM[s['fam']]['color'], REP[s['id']]
        cx, cy = X(x), Y(y)
        dx, dy, an = {'r': (14, 0, 'start'), 'l': (-14, 0, 'end'), 't': (0, -20, 'middle'), 'b': (0, 24, 'middle')}[side]
        o.append(f'<a href="#{s["id"]}"><circle cx="{cx:.1f}" cy="{cy:.1f}" r="9" fill="{srm(mid(s))}" stroke="{lt(c, .15)}" stroke-width="3"/>'
                 f'<text x="{cx + dx:.1f}" y="{cy + dy:.1f}" dy=".35em" text-anchor="{an}" font-size="16" font-weight="600" fill="{c}" class="pl">{s.get("short", s["name"])}</text></a>')
    return ''.join(o) + '</svg>'


def meters(s):
    c = art.soften(FAM[s['fam']]['color'])
    lo, hi = s['srm']
    grad = ','.join(f'{srm(lo * (hi / lo) ** (i / 6))} {100 * i / 6:.0f}%' for i in range(7))
    bar = lambda a, b, mx: f'<i style="left:{100 * a / mx:.1f}%;width:{max(2.5, 100 * (b - a) / mx):.1f}%;background:{c}"></i>'
    row = lambda n, sm, v, inner: f'<li><p><b>{n}</b><small>{sm}</small><span>{v}</span></p><div>{inner}</div></li>'
    return ('<div class="sp"><ol>' + row('색', '', f'{fmt(lo)}~{fmt(hi)}', f'<i style="left:0;width:100%;background:linear-gradient(90deg,{grad})"></i>')
            + row('도수', '', f'{fmt(s["abv"][0])}~{fmt(s["abv"][1])}%', bar(*s['abv'], 12)) + row('쓴맛', 'IBU', f'{fmt(s["ibu"][0])}~{fmt(s["ibu"][1])}', bar(*s['ibu'], 70)) + '</ol></div>')


def style(p, s):
    f = FAM[s['fam']]
    g = glass(s['glass'], srm(mid(s)))
    body = (f'<div class="dlg-h">{skin.COPY}<div><p class="pl">{f["name"]}{", 하이브리드" if s.get("hybrid") else ""}</p><h3>{s["name"]}</h3><p class="en">{s["en"]}</p><p class="ln">{s["taste"]}</p></div></div>'
            f'{meters(s)}<p>{s["origin"]}</p>' + (f'<p><b>{s["box"][0]}</b><br>{s["box"][1]}</p>' if s.get('box') else '') + (f'<a class="go" href="{s["link"][0]}">{s["link"][1].replace(" →", "")}</a>' if s.get('link') else ''))
    pid = p.pop(body, 'st-' + s['id'])
    caps = ''
    for k in s['brands']:
        b = BRANDS[k]
        link = f'<a class="go" href="{b["link"][0]}">{b["link"][1]} 보기</a>' if b.get('link') else ''
        bid = p.pop(f'<div class="dlg-h">{skin.COPY}<div><h3>{b["ko"]}</h3><p class="en" lang="und">{b["orig"]}</p><p class="ln">{s["name"]}</p></div></div><p>{b["fact"]}</p>'
                    f'<dl class="kv"><div><dt>시작</dt><dd>{b["year"]}</dd></div><div><dt>고향</dt><dd>{b["place"]}</dd></div><div><dt>소속</dt><dd>{b["owner"]}</dd></div><div><dt>대표 제품</dt><dd>{", ".join(b["products"])}</dd></div></dl>{link}', k)
        caps += f'<li><button type="button" data-pop="{bid}" data-at="{bid}" data-g="br-{s["id"]}">{cap(b["mono"], b["c"])}<b>{b["ko"]}</b></button></li>'
    n = len(s['brands'])
    return (f'<div class="bst{" all" if n > 8 else ""}" id="{s["id"]}" style="--pc:{f["color"]}"><button type="button" class="card" data-pop="{pid}" data-g="st-{s["fam"]}">{g}<div><h3>{s["name"]}</h3><p>{s["taste"]}</p></div></button>'
            f'<ul class="caps{" rail" if n > 4 else ""}" aria-label="{s["name"]} 브랜드">{caps}</ul></div>')


def company(p, g):
    """회사 이름을 누르면 뜨는 창. 파는 맥주를 세계, 나라마다, 이름이 헷갈리는 맥주, 한국으로 나눔."""
    x = BG[g['name']]
    kv = lambda rows: '<dl class="kv">' + ''.join(f'<div><dt>{a}</dt><dd>{t}</dd></div>' for a, t in rows) + '</dl>'
    ch = ''.join(f'<button type="button" data-pop="{k}">{n}</button>' if k else f'<span>{n}</span>' for n, k in x['world'])
    assert all(k in BRANDS for _, k in x['world'] if k)
    o = (f'<div class="dlg-h">{skin.COPY}<div><h3>{g["ko"]}</h3><p class="en">{g["name"]}</p><p class="ln">{x["home"]}. 2024년 생산량 {g["rank"]}위</p></div></div>'
         f'<p class="grp-h">{"여러 나라에서 파는 맥주" if g["name"] not in ("CR Snow", "HiteJinro") else "대표 맥주"}</p><div class="chips">{ch}</div>'
         f'<p class="grp-h">{x.get("lt", "나라마다 파는 맥주")}</p>' + kv(x['local']))
    if x['other']:
        o += f'<p class="grp-h">{x.get("ot", "이름만 보고 헷갈리기 쉬운 것")}</p><ul class="wl">' + ''.join(f'<li>{t}</li>' for t in x['other']) + '</ul>'
    if x['korea']:
        o += f'<p class="grp-h">한국에서</p><p>{x["korea"]}</p>'
    return p.pop(o + '<p class="src-n">2026년 12월 23일 기준, 대표 이름만</p>', 'co-' + g['name'])


def index():
    p = new('beer/index.html')
    nb = sum(len(s['brands']) for s in STYLES)
    # 갈래
    ing = [(art.picto('몰트', PC), '맥아', '싹을 틔워 말린 보리와 밀. 아밀라아제가 녹말을 당으로 쪼갬. 볶을수록 색이 짙음.'), (hop(), '홉', '맥아의 단맛을 쓴맛과 꽃 향으로 잡아 주고, 맥주를 오래 가게 함.'),
           (art.picto('효모', '#D9A441'), '효모', '당을 먹고 알코올과 탄산을 냄. 종류에 따라 갈래가 나뉨.'), (art.picto('샘', '#7FA9C4'), '물', '맥주의 90% 이상. 광물이 적은 플젠은 부드러운 필스너, 많은 버턴은 쌉쌀한 페일 에일.')]
    b = '<div class="cards k4">' + ''.join(f'<div class="card">{a}<div><h3>{n}</h3><p>{t}</p></div></div>' for a, n, t in ing) + '</div>'
    b += fig('보리 한 알이 술이 되기까지', '싹이 만든 아밀라아제를 살려 두고, 싹만 멈추는 일', stages(MALT))
    kind = {'lager': ('flute', 3), 'ale': ('nonic', 12), 'wild': ('tumbler', 5)}
    cs = ''
    for f in FAMILIES:
        chips = ''.join(f'<a href="#{s["id"]}">{s["name"]}</a>' for s in STYLES if s['fam'] == f['id'])
        pid = p.pop(f'<div class="dlg-h">{skin.COPY}<div><h3>{f["name"]}</h3><p class="en">{f["en"].title()}</p><p class="ln">{f["line"]}</p></div></div><dl class="kv"><div><dt>발효</dt><dd>{f["ferment"]}</dd></div><div><dt>온도</dt><dd>{f["temp"]}</dd></div></dl>'
                    f'<p>{f["desc"]}</p><p class="src-n">{f["note"]}</p><div class="chips">{chips}</div>', f['id'])
        cs += f'<button type="button" class="card" data-pop="{pid}" style="--pc:{f["color"]}">{glass(kind[f["id"]][0], srm(kind[f["id"]][1]))}<div><h3>{f["name"]}</h3><p>{f["ferment"]}, {f["temp"]}</p></div></button>'
    b += f'<h3 class="sub">세 갈래</h3><div class="cards k3">{cs}</div>'
    b += fig('이름에 담긴 사람의 일', '무엇을 넣고 어떻게 빚었는지가 이름이 된 맥주. 색글씨는 말뜻', meaning())
    body = sec('families', '큰 갈래: 효모가 결정', b, '맥주의 재료는 네 가지. 그 가운데 맛의 방향을 정하는 것은 효모.')
    # 지도
    its = sorted(STYLES, key=mid)
    strip = '<div class="gl14">' + ''.join(f'<a href="#{s["id"]}">{glass(s["glass"], srm(mid(s)))}<span>{s.get("short", s["name"]).replace("·", "·<wbr>")}</span></a>' for s in its) + '</div>'
    leg = '<p class="key">' + ''.join(f'<span style="--c:{lt(f["color"], .15)}"><i></i>{f["name"]}</span>' for f in FAMILIES) + '<span>점 안의 색은 대표 맥주 색, 가는 선은 그 스타일의 범위</span></p>'
    body += sec('map', '스타일 지도: 색과 쓴맛', f'<div class="fig"><p class="cs-cap"><span>밝은 금빛부터 검은색까지 열네 가지</span></p>{strip}</div>'
                + fig('색과 쓴맛의 자리', '오른쪽일수록 어둡고 위일수록 쓴맛 강함. 이름을 누르면 그 스타일로', f'<div class="tree-w">{style_map()}</div><div class="tree-t"><div class="gscroll wide" style="--mw:620px">{style_map(700, 560, True)}</div></div>{leg}'))
    # 읽는 법
    body += sec('guide', '숫자 읽는 법', '<ul class="terms" style="margin-top:20px"><li><b>SRM, 색</b>맥주의 색. 2~4는 밝은 금빛, 10 안팎은 호박색, 30을 넘으면 검은색.</li><li><b>IBU, 쓴맛</b>홉에서 나온 쓴맛 성분의 양. 흔한 라거는 10~20, IPA는 40~70. 단맛이 많으면 같은 숫자도 덜 씀.</li>'
                '<li><b>ABV, 도수</b>알코올의 비율. 대부분 4~6%, 수도원 에일과 도펠복은 7~12%까지.</li></ul>'
                + p.notes('색, 쓴맛, 도수는 미국 맥주 심사 단체 BJCP의 2021년 기준. 브랜드는 2026년 12월 기준이고, 「시작」은 회사가 내세우는 해.', '수치와 연도의 기준'))
    # 스타일과 브랜드
    for f in FAMILIES:
        ss = [s for s in STYLES if s['fam'] == f['id']]
        n = sum(len(s['brands']) for s in ss)
        body += sec('fam-' + f['id'], f'{f["name"]}: {f["line"].rstrip(".")}', (fig('라거가 태어난 길', '여름에 빚지 못하자 겨울에 빚어 저장', birth()) if f['id'] == 'lager' else '') + '<div class="bsts">' + ''.join(style(p, s) for s in ss) + '</div>' + (says(ALE_WHY) if f['id'] == 'ale' else ''), f'{len(ss)}개 스타일, {n}개 브랜드. 잔을 누르면 스타일 설명, 병뚜껑을 누르면 브랜드 이야기.')
    # 회사
    mx = GROUPS[0]['hl']
    li = ''.join(f'<li><button type="button" class="hb-b" data-pop="{company(p, g)}" data-g="grp">{cap(BG[g["name"]]["mono"], g["c"])}<span class="hb-l"><u>{g["ko"]}</u><small>{g["rank"]}위</small></span><span class="hb-t"><i style="width:{100 * g["hl"] / mx:.1f}%;background:{art.soften(g["c"])}"></i></span><span class="hb-v">{fmt(g["hl"])}</span></button></li>' for g in GROUPS)
    body += sec('groups', '누가 세계의 맥주를 만드나', fig('세계 맥주 그룹의 생산량', '2024년, 단위 백만 헥토리터(1헥토리터는 100 L)', f'<ul class="hb hbs">{li}</ul>', '<p class="memo">1억 헥토리터는 500ml 캔 약 200억 개. 8~12위와 15~33위는 생략. 회사 이름을 누르면 그 회사가 파는 맥주.</p>'),
                '이름이 다른 맥주도 주인은 같은 때가 많음. 버드와이저, 스텔라, 호가든이 모두 1위 AB 인베브의 맥주이고, 한국의 카스도 2014년부터 이 회사의 것. 한국 회사로는 하이트진로가 34위.')
    # 한국과 일본
    jp = [('아사히', 36, '#D6323C'), ('기린', 34, '#1E8449'), ('산토리', 16, '#7B4FA8'), ('삿포로', 11, '#2274C4'), ('오리온', 1, '#E8862B'), ('기타', 2, '#8A9098')]
    kr = [('OB(카스)', 60, '#C0332F'), ('하이트진로(테라)', 30, '#0F7A6E'), ('롯데(클라우드)', 5, '#5B4B9E'), ('크래프트 등', 5, '#8A9098')]
    ln = [('genealogy.html#jp', cap('日', '#B8102D'), '일본 맥주 계보', '1906년에 합쳐졌다가 1949년에 쪼개진 회사들, 그리고 홀로 남은 기린.'),
          ('genealogy.html#kr', cap('韓', '#1F57A8'), '한국 맥주 계보', '1933년에 맞수로 태어난 하이트진로와 OB맥주, 그 사이에서 흩어진 진로.'),
          ('origin.html', cancan('#E3A93C'), '수입맥주 원산지', '매대의 수입맥주가 실제로 어느 나라 공장에서 만들어지는지.')]
    body += sec('kj', '한국과 일본의 맥주', '<div class="cards k3">' + ''.join(f'<a class="card" href="{h}">{a}<div><h3>{n}</h3><p>{t}</p></div></a>' for h, a, n, t in ln) + '</div>'
                + fig('두 나라의 점유율', '2025년 어림값', sharebar([('일본', jp, ''), ('한국', kr, '')]), '<p class="memo">일본의 발포주와 「제3의 맥주」는 맥주보다 세금이 싼 틈을 노려 맥주를 닮게 만든 술. 2026년 10월 세금이 350 ml 한 캔 54.25엔으로 모두 같아지며 그 틈이 사라짐.</p>'),
                '1970년대 초만 해도 한국 술의 79%는 탁주와 약주, 맥주는 5.7%. 1992년에는 맥주가 55.5%로 뒤집혀, 그 큰 시장을 두 회사가 다툼. 두 나라의 대표 맥주는 대부분 <a href="#palelager">페일 라거</a>라 맛은 비슷해도 회사의 내력은 저마다 다름. 갈라지고 합쳐진 이야기는 계보도에.')
    body += srcs(p, SOURCES + [r for g in GROUPS for r in BG[g['name']]['src']])
    fc = [('1516<small>년</small>', '바이에른 순수령. 맥주에는 보리와 홉과 물만. 효모는 아직 몰랐던 때'), ('1842<small>년</small>', '체코 플젠의 필스너. 황금빛 라거의 시작'), ('1883<small>년</small>', '칼스버그 연구소가 효모를 골라 길러, 늘 같은 맛이 가능해짐'), ('8<small>곳</small>', '진짜 트라피스트 맥주를 빚는 수도원')]
    toc = [('#families', '큰 갈래'), ('#map', '스타일 지도'), ('#guide', '숫자 읽는 법'), ('#fam-lager', '라거'), ('#fam-ale', '에일'), ('#fam-wild', '자연발효'), ('#groups', '맥주 회사'), ('#kj', '한국·일본'), ('#sources', '출처')]
    return skin.page(p, title='맥주의 세계 — 스타일로 읽는 세계의 맥주와 브랜드 | 욧빠라테', search=f'라거·에일·자연발효의 큰 갈래, 14개 대표 스타일의 색·쓴맛·도수, 세계 주요 맥주 브랜드 {nb}곳의 이력과 이야기, 세계 맥주 그룹 순위. 욧빠라테 맥주저장창고.',
                     h1='<small>맥주저장창고</small> 맥주의 세계', sub=f'효모가 몇 도에서 일하느냐로 갈리는 세 갈래. {len(STYLES)}개 스타일과 세계의 브랜드 {nb}곳', facts=fc, toc=toc, body=body,
                     foot='잔 그림과 왕관 배지는 직접 그린 그래픽이며, 각 회사의 로고가 아님. 브랜드 사실은 2026.12.11 기준.', pops=''.join(p.pops))


# ── 2. 한일 맥주 계보도 ──────────────────────────────────
C = {'kirin': '#1E8449', 'sapporo': '#2274C4', 'yebisu': '#C99A2E', 'asahi': '#D6323C', 'suntory': '#7B4FA8', 'orion': '#E8862B', 'hite': '#0F7A6E', 'ob': '#C0332F', 'jinro': '#B8860B', 'lotte': '#5B4B9E', 'trunk': '#8A9098', 'jp': '#8A9098'}
NAMES = {'kirin': '기린', 'sapporo': '삿포로', 'yebisu': '에비스', 'asahi': '아사히', 'suntory': '산토리', 'orion': '오리온', 'trunk': '대일본맥주', 'hite': '하이트진로', 'ob': 'OB맥주', 'jinro': '진로', 'lotte': '롯데칠성'}
soft = lambda k: lt(C[k], .24)
_K = {'k': 'kirin', 's': 'sapporo', 'y': 'yebisu', 'a': 'asahi', 'u': 'suntory', 'o': 'orion', 'h': 'hite', 'b': 'ob', 'j': 'jinro', 'g': 'jp'}


def tree_rules(n):
    """그림 속 부품의 생김새. (클래스들, 속성)"""
    k = 1.1 if n == 'kr' else 1
    fs = lambda v: f'{v * k:.1f}px'
    r = [('rib', dict(fill='none', stroke_width='11', stroke_linecap='round', stroke_linejoin='round')), ('rib thin', dict(stroke_width='7')), ('rib trunk', dict(stroke=soft('trunk'), stroke_width='19')),
         ('rib gh', dict(stroke_width='6', stroke_dasharray='3 11', opacity='.75')), ('rib soju', dict(stroke_width='5.5', opacity='.6')), ('disc', dict(fill='#FFFEFC', stroke_width='5')), ('yr', dict(font_size='19px', font_weight='600', fill='#2B2623')),
         ('grid', dict(stroke='#EBE6DF', stroke_width='1.5', stroke_dasharray='2 7')), ('pr', dict(font_weight='600', fill='#A4492E')), ('hd', dict(font_size=fs(17.6), font_weight='600', fill='#2B2623')), ('bd', dict(font_size=fs(14.4), fill='#5C5550')),
         ('nm', dict(font_size=fs(16), font_weight='600')), ('shp', dict(font_size=fs(15), font_weight='600')), ('shn', dict(font_size=fs(12.6), fill='#7B736C')), ('axn', dict(font_size=fs(12.6), fill='#7B736C')), ('tst', dict(font_size='12.8px', fill='#5C5550')),
         ('svglab', dict(font_weight='600', fill='#7B736C'))]
    r += [(a, dict(stroke=soft(c))) for a, c in _K.items()] + [('f' + a, dict(fill=dk(C[c], .1))) for a, c in _K.items()]
    e = 'trunk' if n == 'jp' else 'lotte'
    return r + [('t', dict(stroke=soft(e))), ('ft', dict(fill=dk(C[e], .1)))]


def tree(n, big=False):
    """계보 그림. 클래스를 속성으로 풀어 어디에 놓아도 같은 모양. big=True는 폰용으로 해와 이름을 크게."""
    s = open(os.path.join(HERE, f'beer_tree_{n}.svg'), encoding='utf-8').read().strip()
    s = re.sub(r'<!--.*?-->\n?', '', s, flags=re.S)
    s = re.sub(r'var\(--(\w+)\)', lambda m: {'panel': '#FFFEFC', 'rule': '#EBE6DF'}.get(m.group(1)) or soft(m.group(1)), s)
    rules = tree_rules(n) + ([('yr', dict(font_size='40px')), ('nm', dict(font_size='36px')), ('shp', dict(font_size='34px'))] if big else [])

    def one(m):
        tag, at = m.group(1), m.group(2)
        a = dict(re.findall(r'([\w-]+)="([^"]*)"', at))
        cl = a.pop('class').split()
        st = {}
        for need, d in rules:
            if all(x in cl for x in need.split()):
                st.update({k.replace('_', '-'): v for k, v in d.items()})
        st.update({k: a.pop(k) for k in list(a) if k in ('stroke', 'fill', 'stroke-width', 'opacity')})
        st.update(x.split(':', 1) for x in a.pop('style', '').split(';') if x)
        if big:
            st.update({k.replace('_', '-'): v for need, d in rules[-3:] if need in cl for k, v in d.items()})
        return f'<{tag} ' + ' '.join(f'{k}="{v}"' for k, v in {**a, **st}.items()) + m.group(3)
    s = re.sub(r'<(\w+) ([^>]*class="[^"]*"[^>]*?)(/?>)', one, s)
    return s.replace(' — ', ', ').replace(' —<', '<').replace('font-weight:700', 'font-weight:600').replace('font-weight="700"', 'font-weight="600"')


def events(n):
    """그림 속 사건: (해, 이름, 설명, 색 이름, 가로, 세로)."""
    raw = open(os.path.join(HERE, f'beer_tree_{n}.svg'), encoding='utf-8').read()
    mk = [(float(a), float(b), c) for a, b, c in re.findall(r'<circle (?:class="disc" )?cx="(\d+)" cy="(\d+)" r="\d+"[^>]*? stroke="var\(--(\w+)\)"', raw)]
    mk += [(float(a) + 12, float(b) + 12, c) for a, b, c in re.findall(r'<rect x="(\d+)" y="(\d+)" width="24" height="24" rx="4" fill="var\(--(\w+)\)"', raw)]
    hint = {'fk': 'kirin', 'fs': 'sapporo', 'fa': 'asahi', 'fu': 'suntory', 'fo': 'orion', 'fb': 'ob', 'fj': 'jinro', 'ft': 'lotte'}
    out, cur = [], None
    for at, t in re.findall(r'<text ([^>]*)>(.*?)</text>', raw, re.S):
        a = dict(re.findall(r'([\w-]+)="([^"]*)"', at))
        cl, x, y = a['class'].split(), float(a['x']), float(a['y'])
        if cl[0] == 'hd':
            h = next((hint[c] for c in cl if c in hint), None)
            near = [m for m in mk if abs(m[1] - y) < 70 and (h is None or m[2] == h) and m[0] < x]
            m = min(near, key=lambda m: (abs(m[1] - y) > 24, x - m[0]))
            yr, nm = re.sub('<[^>]+>', '', t).split(' · ', 1)
            cur = dict(yr=yr, nm=nm.replace(' — ', ', '), tx=[], c=m[2], x=m[0], y=m[1], tx_x=x, ly=y)
            out.append(cur)
        elif cl[0] == 'bd' and cur and x == cur['tx_x'] and 0 < y - cur['ly'] < (26 if cur['tx'] else 44) and not a.get('text-anchor'):
            cur['tx'].append(re.sub(r'<tspan class="pr">(.*?)</tspan>', r'<b>\1</b>', re.sub(r'<tspan style[^>]*>(.*?)</tspan>', r'<b>\1</b>', t)))
            cur['ly'] = y
    for e in out:
        e['tx'] = ' '.join(e['tx']).replace(' — ', ', ').lstrip('← ')
    return sorted(out, key=lambda e: float(re.match(r'[\d.]+', e['yr']).group(0)))


def tree_phone(n, ev, ids):
    """폰용 그림: 선과 동그라미, 해, 회사 이름만. 동그라미를 누르면 그때의 이야기."""
    s = tree(n, True)
    s = re.sub(r'<text [^>]*font-size="(?!40px|36px|34px)[^"]*"[^>]*>.*?</text>\n?', '', s, flags=re.S)
    s = re.sub(r'<path d="M[\d.]+ [\d.]+ H1195"[^>]*/>\n?', '', s)
    s = re.sub(r'<path[^>]*d="M[\d.]+ [\d.]+ H1060"[^>]*/>\n?', '', s)
    s = re.sub(r'<(path|line)[^>]*stroke-dasharray="3 6"[^>]*/>\n?', '', s)
    s = re.sub(r'id="(g\d+)"', r'id="\1t"', s).replace('url(#g99)', 'url(#g99t)').replace('url(#g05)', 'url(#g05t)')
    vb = '0 132 1060 2184' if n == 'jp' else '0 112 1190 2062'
    s = re.sub(r'viewBox="[^"]*"', f'viewBox="{vb}"', s, count=1)
    s = s.replace('y="2269"', 'y="2288"').replace('y="2126"', 'y="2146"')          # 점유율 숫자를 막대 아래로
    tap = ''.join(f'<g role="button" tabindex="0" data-pop="{i}" data-g="ev-{n}t" aria-label="{e["yr"]} {html.escape(e["nm"])}"><circle cx="{e["x"]:.0f}" cy="{e["y"]:.0f}" r="58" fill="#fff" fill-opacity="0"/></g>' for e, i in zip(ev, ids))
    lab = f'<text x="134" y="{2288 if n == "jp" else 2146}" font-size="34px" text-anchor="end" fill="#6E675E">점유율</text>'
    return s.replace('</svg>', lab + tap + '</svg>')


def genealogy():
    p = new('beer/genealogy.html')

    def part(n, title, lead, fct, note, alt):
        ev = events(n)
        ids = [p.pop(f'<div class="dlg-h" style="grid-template-columns:1fr"><div><p class="pl">{NAMES[e["c"]]}</p><h3>{e["yr"]} {e["nm"]}</h3></div></div><p>{e["tx"]}</p>', f'ev-{n}-{k + 1}') for k, e in enumerate(ev)]
        tl = '<ol class="tl">' + ''.join(f'<li><b style="color:{dk(C[e["c"]], .1)}">{e["yr"]}</b><p><strong>{e["nm"]}</strong>{e["tx"]}</p></li>' for e in ev) + '</ol>'
        f = (f'<figure class="fig gene {n}"><div class="tree-w wideout">{tree(n)}</div><div class="tree-t"><p class="memo" style="margin:0 0 10px">동그라미를 누르면 그때의 이야기</p>{tree_phone(n, ev, ids)}</div>'
             f'<p class="go-r"><a class="go" href="{alt}.svg">글자까지 있는 그림 크게 보기</a></p></figure>')
        return sec(n, title, facts(fct) + f + folds(p.fold('연표로 읽기', f'사건 {len(ev)}가지를 해 순서로', tl), p.fold('그림 읽는 법', '선이 모이면 합병, 갈라지면 분할', note)), lead)
    b = part('jp', '일본 맥주 150년: 통합과 분리', '합쳐졌다가 쪼개진 역사.',
             [('혈통', '6갈래', '기린, 삿포로, 에비스, 아사히, 산토리, 오리온'), ('합병', '1906년', '삿포로·에비스·아사히가 대일본맥주로. 점유율 70% 넘는 독점'), ('분할', '1949년', '점령군 사령부가 삿포로와 아사히 둘로 쪼갬'), ('기린', '156년', '대일본맥주에 끼지 않은 갈래')],
             '<p>1906년 세 선이 회색 하나로 모이는 것은, 43년 동안 세 이름이 회사로 없었다는 뜻. 1949년 갈라질 때 돌아온 색은 둘뿐이고, 1943년에 이름을 잃은 에비스는 1971년에야 삿포로의 가지로 돌아옴. 기린의 초록 선만 처음부터 끝까지 어디에도 닿지 않음.</p>'
             '<p>산토리의 점선은 회사는 있었지만 맥주가 없던 때. 선 위의 병은 그 회사를 지금의 자리로 올린 맥주. 삿포로의 흑라벨(1977), 아사히의 수퍼드라이(1987), 기린의 이치방시보리(1990), 산토리의 더 프리미엄 몰츠(2003).</p>'
             '<h4>오늘의 여섯 이름</h4>' + today_jp(p), 'genealogy-japan')
    chip = lambda t, k, sm='': f'<span class="cp" style="--k:{lt(C[k], .82)}">{t}{f"<small>{sm}</small>" if sm else ""}</span>'
    ar = lambda t: f'<span class="ar">{t}</span>'
    b += sec('link1933', '1933년, 일본의 두 자본이 한반도에 세운 두 회사',
             '<div class="fig br2" role="img" aria-label="대일본맥주는 1933년 조선맥주를 세웠고 조선맥주는 오늘의 하이트진로가 됨. 기린맥주는 1933년 소화기린맥주를 세웠고 소화기린맥주는 오늘의 OB맥주가 됨. 일본 자본과의 관계는 1945년에 끊김.">'
             f'<div>{chip("대일본맥주", "sapporo", "現 삿포로 · 아사히 계열")}{ar("1933 설립, 1945 단절")}{chip("조선맥주", "hite")}{ar("오늘")}{chip("하이트진로", "hite")}</div>'
             f'<div>{chip("기린맥주", "kirin", "現 기린홀딩스")}{ar("1933 설립, 1945 단절")}{chip("소화기린맥주", "ob")}{ar("오늘")}{chip("OB맥주", "ob")}</div></div>'
             + folds(p.fold('지금도 일본 회사와 이어져 있나', '', '<p>아님. 광복과 함께 두 회사 모두 일본인이 두고 간 재산, 곧 적산으로 나라에 넘어가며 자본 관계가 끊김. 지금은 지분도 경영도 무관.</p>')))
    b += part('kr', '한국 맥주 90년: 평행선과 엇갈린 교차', '한 번도 만나지 않은 두 회사와 진로.',
              [('설립', '1933년', '8월 조선맥주, 12월 소화기린맥주. 넉 달 차이로 태어난 두 축'), ('역전', '1996년', '하이트가 OB를 제침. 40년 만에 바뀐 1위'), ('교차', '1999년', '카스는 진로쿠어스를 인수한 OB로 이전'), ('교차', '2005년', '소주 본체 진로는 반대편 하이트로 이전')],
              '<p>굵은 두 선은 끝까지 닿지 않음. 움직이는 것은 진로뿐. 1992년 맥주에 뛰어들어 카스를 낳았지만 1997년 부도가 나며 둘로 갈라짐. 맥주 카스는 1999년 오른쪽 OB로, 가는 선인 소주는 2005년 왼쪽 하이트로.</p>'
              '<p>회사의 이름은 뒤늦게 맥주의 이름을 따라감. 상표 OB는 1996년에, 1993년에 나온 맥주 하이트는 1998년에 회사 이름이 됨. OB는 1998년 벨기에 인터브루와 손잡았고, 지금의 주인은 그 뒤를 이은 AB 인베브(2014년부터).</p>'
              '<h4>오늘의 세 회사</h4><dl class="kv"><div><dt>하이트진로</dt><dd>테라, 켈리, 하이트. 점유율 30%</dd></div><div><dt>OB맥주</dt><dd>카스, 한맥, 오비라거. 점유율 60%</dd></div><div><dt>롯데칠성</dt><dd>클라우드. 점유율 5%</dd></div><div><dt>크래프트</dt><dd>170여 곳, 합계 4%대</dd></div></dl><p class="memo">점유율은 어림값.</p>', 'genealogy-korea')
    dl = [('genealogy.png', 'PNG', '일본·한국 맥주 계보도', '계보 그림 전체를 한 장으로'), ('genealogy-japan.svg', 'SVG', '일본 맥주 계보', '크게 늘려도 깨지지 않는 그림'), ('genealogy-korea.svg', 'SVG', '한국 맥주 계보', '크게 늘려도 깨지지 않는 그림'), ('craft-beer-korea.svg', 'SVG', '한국 수제맥주 흥망', '2013~2023년 시장 규모')]
    b += sec('dl', '그림 내려받기', '<div class="cards k2 dls">' + ''.join(f'<a class="card" href="{h}" download="{n.replace(" ", "_")}.{e.lower()}"><span class="ext">{e}</span><div><h3>{n}</h3><p>{t}</p></div></a>' for h, e, n, t in dl) + '</div>', '그림 파일에는 제작처 표기 포함. 아이콘과 제품 그림은 브랜드 로고가 아닌 자체 제작.')
    fc = [('150<small>년</small>', '일본. 1906년에 합쳐졌다가 1949년에 쪼개짐'), ('90<small>년</small>', '한국. 만나지 않는 두 회사, 둘로 갈라진 진로'), ('1933<small>연결</small>', '일본의 두 맞수가 조선에도 회사를 하나씩'), ('1945<small>단절</small>', '광복과 함께 일본 자본과 끊김')]
    toc = [('#jp', '일본 150년'), ('#link1933', '1933년의 연결'), ('#kr', '한국 90년'), ('#dl', '그림 내려받기')]
    return skin.page(p, title='일본·한국 맥주 계보도 — 두 나라의 혈통 | 욧빠라테', search='일본 맥주 150년과 한국 맥주 90년의 계보도. 기린, 삿포로, 에비스, 아사히, 산토리, 오리온의 합병과 분할, 조선맥주와 소화기린맥주에서 하이트진로와 OB맥주까지. 욧빠라테 맥주저장창고.',
                     h1='<small>한 장으로 잇는 두 나라의 혈통</small> 한일 맥주 계보도', sub='일본은 합병과 강제 분할의 역사, 한국은 평행선과 엇갈린 교차의 역사. 두 그림은 뿌리에서 연결', facts=fc, toc=toc, body=b,
                     foot='아이콘과 제품 그림은 브랜드 로고가 아닌 자체 제작.', pops=''.join(p.pops))


def today_jp(p):
    raw = open(os.path.join(HERE, 'beer_tree_jp.svg'), encoding='utf-8').read()
    get = lambda c, x: [t for a, t in re.findall(rf'<text class="{c}[^"]*" x="{x}" y="(\d+)"[^>]*>(.*?)</text>', raw)]
    o = ''
    for x in (230, 430, 560, 690, 840, 980):
        prod = re.search(rf'<text class="bd" x="{x}" y="2129"[^>]*>(.*?)</text>', raw).group(1)
        sh = (get('shp', x) or ['삿포로에 포함'])[0]
        nm, share = get("nm", x)[0], "점유율 " + sh if "%" in sh else "점유율은 " + sh
        pid = p.pop(f'<div class="dlg-t"><p class="pl">{nm}</p><h3>{prod}</h3></div><p>{" ".join(get("tst", x))}. {share}</p>')
        o += f'<li><button type="button" data-pop="{pid}" data-g="today-jp"><b>{nm}</b><small>{prod}<br>{share}</small></button></li>'
    return f'<ul class="gd">{o}</ul><p class="memo">점유율은 발포주까지 넣은 2025년 중반의 어림값. 2025년 말 아사히가 사이버 공격을 받아 흔들린 때는 뺌. 에비스는 삿포로에 포함.</p>'


def tree_files():
    """내려받기용 SVG: 스타일을 품은 한 파일."""
    o = {}
    for n, name in (('jp', 'genealogy-japan'), ('kr', 'genealogy-korea')):
        s = tree(n)
        vb = re.search(r'viewBox="([\d.-]+) ([\d.-]+) ([\d.]+) ([\d.]+)"', s).groups()
        s = s.replace('<svg ', f'<svg xmlns="http://www.w3.org/2000/svg" class="gene {n}" width="{vb[2]}" height="{vb[3]}" ', 1)
        i = s.index('>') + 1
        o[f'beer/{name}.svg'] = s[:i] + '<style>svg{font-family:"IBM Plex Sans KR","Apple SD Gothic Neo","Noto Sans KR","Malgun Gothic",sans-serif}' + f'</style><rect x="{vb[0]}" y="{vb[1]}" width="{vb[2]}" height="{vb[3]}" fill="#FFFEFC"/>' + s[i:]
    return o


# ── 3. 수입맥주 원산지 ───────────────────────────────────
CANC = {'버드와이저': '#B8102D', '호가든': '#2E6DB4', '기린': '#C9862B', '아사히': '#7D8B97', '삿포로': '#C99A2E', '칭다오': '#0E6E50', '기네스': '#3A3431', '하이네켄': '#1E7A3C', '스텔라': '#9E1B32', 'AB': '#8A7440', '블루문': '#3E6FA3', '산미겔': '#C99A2E', '칼스버그': '#2E6E4E', '크로넨버그': '#1D5FA7', '1664': '#1D5FA7', '파울라너': '#1C3F94', '주문': '#9AA3A8', '나라마다': '#9E1B32'}
KIND = {'확인': '#1E8449', '부분 확인': '#C99A2E', '미확인': '#8A9098', '정정': '#C0332F'}


def origin():
    p = new('beer/origin.html')

    def grid(rows, where, say=0):
        o = ''
        if say:
            for n, who, ls in rows:
                c = next((v for k, v in CANC.items() if n.startswith(k)), '#8A7440')
                o += f'<div class="card say">{cancan(c)}<div><h3>{n}</h3><p>{who}</p></div><div class="tx">' + ''.join(f'<p>{x}</p>' for x in ls) + '</div></div>'
            return f'<div class="cards q{say}">{o}</div>'
        for n, who, ls in rows:
            c = next((v for k, v in CANC.items() if n.startswith(k)), '#8A7440')
            short = who.split(' · ')[0]
            pid = p.pop(f'<div class="dlg-h">{skin.COPY}<div><h3>{n}</h3>{f"<p class=ln>{who}</p>" if who else ""}<p class="pl">{where}</p></div></div><ul class="wl">' + ''.join(f'<li>{x}</li>' for x in ls) + '</ul>')
            o += f'<button type="button" class="card" data-pop="{pid}">{cancan(c)}<div><h3>{n}</h3>{f"<p>{short}</p>" if short else ""}</div></button>'
        return f'<div class="cards mini or" style="--n:{min(5, len(rows))}">{o}</div>'
    ov = ''
    for (a, h, ls), ic in zip(OD.OVER, (tanks(), art._ship('#5E88A8'), art._globe('#7C9A6A'))):
        pid = p.pop(f'<div class="dlg-h">{skin.COPY}<div><h3>{a}</h3><p class="ln">{h}</p></div></div><ul class="wl">' + ''.join(f'<li>{x.replace(" — ", ", ")}</li>' for x in ls) + '</ul>')
        ov += f'<button type="button" class="card" data-pop="{pid}"><svg class="pic" viewBox="0 0 80 80" aria-hidden="true">{ic}</svg><div><h3>{a}</h3><p>{h}</p></div></button>'
    b = sec('ways', '세 갈래로 나누면', f'<div class="cards k3">{ov}</div>', '외국 이름의 맥주라도 빚은 곳은 셋 가운데 하나. 한국의 공장, 브랜드의 본국, 아니면 제3의 나라. 이름이 아니라 <b>라벨</b>이 알려 줌.')
    b += sec('license', '① 국내 라이선스 생산: 이름은 외국, 공장은 한국', grid(OD.LIC, '국내 라이선스 생산')
             + folds(p.fold('라이선스 생산이란', '', '<p>본사의 레시피와 효모를 받아 국내 공장에서 빚는 맥주.</p>'),
                     p.fold('역수입 사례: 블루걸', '외국 브랜드처럼 보이지만 처음부터 한국산', "<p>홍콩 1위 맥주 블루걸은 오비맥주가 1988년부터 만들어 수출해 온 술. 최근 같은 500 ml 캔이 국내에도 나옴.</p>")), '캔을 누르면 자세한 이야기.')
    b += sec('import', '② 해외 완제품 수입: 본국에서 빚어 병째', grid(OD.IMP, '', 4)
             + folds(p.fold('필스너 우르켈 · 코젤', '수입사가 2026년 말로 판매를 마침', '<p>두 맥주를 들여오던 아사히 계열 수입사가 2026년 12월 31일로 판매를 마침. 맥주가 사라지는 것은 아니고, 다른 회사가 들여올지는 정해지지 않음.</p>')),
             '배를 타고 온 맥주. 라벨에 원산지가 적혀 있음. 같은 맥주라도 들여오는 회사는 계약에 따라 자주 바뀜.')
    b += sec('third', '③ 제3국 생산 수입: 본국이 아닌 나라에서', grid(OD.THIRD, '', 3))
    tl = '<ol class="tl">' + ''.join(f'<li><b>{a.replace(" · ", "<br>")}</b><p>{t}</p></li>' for a, t in OD.KIRIN) + '</ol>'
    b += sec('kirin', '기린 이치방시보리: 2026년의 가장 큰 변화', '<p class="one">일본에서만 오던 캔을 2026년 10월부터 전주에서도 생산. 2025년 수입맥주의 41.7%가 일본산일 만큼 많이 팔리니, 배로 한 달 반 걸리는 길을 줄인 것. 그래서 한 매대에 일본산과 전주산이 함께</p>' + tl
             + folds(p.fold('일본산과 전주산 구별하기', '', '<p>국내에서 빚는 것은 <b>캔뿐</b>. 캔 뒷면에 「제조원 하이트진로 전주공장」이 있으면 전주산, 「원산지 일본」이 있으면 일본산.</p>')))
    cnt = [(k, sum(1 for r in OD.CHECK if r[1] == k), c) for k, c in KIND.items()]
    n = len(OD.CHECK)
    tag = lambda k: f'<span class="vt" style="--k:{lt(KIND[k], .8)}">{k}</span>'
    bar = '<div class="share">' + ''.join(f'<i style="width:{100 * v / n:.2f}%;background:{lt(c, .5)}">{k} {v}</i>' for k, v, c in cnt) + '</div>'
    vl = '<ul class="vl">' + ''.join(f'<li><p>{a}</p>{tag(k)}<span>{"" if m == "—" else m}</span></li>' for a, k, m in OD.CHECK) + '</ul>'
    b += sec('check', '브랜드마다 확인해 보니', fig(f'{n}가지 말, 얼마나 맞나', '', bar) + folds(p.fold(f'{n}가지 하나씩 보기', '맞는 말, 틀린 말', '<p>' + tag('확인') + ' 맞는 말, ' + tag('부분 확인') + ' 절반만 맞는 말, ' + tag('미확인') + ' 근거를 찾지 못한 말, ' + tag('정정') + ' 틀려서 바로잡은 말.</p>' + vl)), '수입맥주의 원산지에는 확실하지 않은 말이 많음. 열여덟 가지를 보도와 공식 자료에 대어 본 결과. 그대로 믿어도 되는 것은 다섯뿐.')
    b += sec('how', '내 손의 캔이 어디산인지 확인하는 법', '<ol class="nl solo" style="margin-top:22px">' + ''.join(f'<li><i>{i + 1}</i><span><b>{t}</b><small>{d}</small></span></li>' for i, (t, d) in enumerate([
        ('한글 표시사항', '국내산에는 <b>제조원 ○○공장</b>(예: 오비맥주 광주공장), 수입품에는 <b>원산지: 나라 이름</b>과 해외 제조업소. 가장 확실한 방법.'),
        ('바코드는 참고만', '앞자리 880은 한국에 등록한 상품이라는 뜻일 뿐. 본사의 바코드를 그대로 쓰는 국내산도 있어, 만든 나라는 알 수 없음.'),
        ('같은 이름도 병과 캔이 다름', '공장은 용기마다 따로 정해짐. 기린도 국내에서 빚는 것은 캔뿐. 스텔라도 330 ml는 벨기에, 740 ml는 미국. 740 ml는 미국 단위로 25온스라, 낯선 크기는 다른 나라에서 왔다는 귀띔.')])) + '</ol>')
    b += srcs(p, OD.SOURCES)
    fc = [('3<small>갈래</small>', '한국의 공장, 브랜드의 본국, 제3의 나라'), ('2020<small>년</small>', '맥주 세금이 바뀌어 국내 생산으로 돌아오기 시작'), ('10월<small>2026년</small>', '기린 이치방시보리 캔을 전주에서 빚기 시작'), ('12.31<small>2026년</small>', '필스너 우르켈과 코젤, 지금 수입사의 판매 종료')]
    toc = [('#ways', '세 갈래'), ('#license', '국내 생산'), ('#import', '해외 수입'), ('#third', '제3국'), ('#kirin', '기린'), ('#check', '맞는 말, 틀린 말'), ('#how', '확인하는 법'), ('#sources', '출처')]
    return skin.page(p, title='수입맥주, 실제로 어디서 만드나 | 욧빠라테', search='매대의 수입맥주가 실제로 어느 나라 공장에서 만들어지는지. 국내 라이선스 생산, 해외 완제품 수입, 제3국 생산. 기린 이치방시보리 전주공장, 버드와이저, 호가든, 스텔라, 1664 블랑, 삿포로 실버컵. 욧빠라테 맥주저장창고.',
                     h1='<small>실제로 어디서 만드나</small> 수입맥주 원산지', sub='국내 공장에서 라이선스로, 본국 양조장에서, 본국이 아닌 제3국에서. 같은 브랜드라도 캔·병·생맥주에 따라 갈리는 세 갈래', facts=fc, toc=toc, body=b,
                     foot='2026년 12월 기준. 생산지는 계약과 세금에 따라 자주 바뀜.', pops=''.join(p.pops))
