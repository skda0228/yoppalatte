"""욧빠라테 주제 04 — 위스키의 풍미.
한 잔의 향과 맛이 어디서 오는지를 곡물 → 피트 → 발효 → 증류 → 통 → 기후와 시간 → 병의 순서로 풀고,
스코틀랜드 산지 지도와 나라별 규칙, 맛을 말하는 말(플레이버 휠)로 정리한다.
그림은 모두 여기서 직접 그린 SVG. 지도 좌표는 make_whisky_geo.py가 만든 whisky_geo.json(Natural Earth, 퍼블릭 도메인).
whisky/index.html 자리에 놓인다(build 인자로 주소를 받는다)."""
import json, os
from lib import blend
import whisky_more as wm
from lib import (tint, FONTS, CSS as BASE_CSS, INK, INK2, INK3, RULE, SANS, MONO, SERIF, T, badge, sec, chart, box, table, cards,
                 numlist, mapbox, num)

HERE = os.path.dirname(os.path.abspath(__file__))
STAMP = '2026.12.16'
with open(os.path.join(HERE, 'whisky_geo.json'), encoding='utf-8') as _f:
    WG = json.load(_f)

PC, PS, PL, MARK = '#9C5B14', '#FAF0E1', '#EED8B8', '#F1CD94'      # 이 페이지의 색: 호박색
DEEP = '#5A3410'
GRAIN, GRAIN_S = '#A8701A', '#FBF1DC'
PEAT, PEAT_S = '#4F5D52', '#E9EEEA'
FERM, FERM_S = '#B04A5A', '#F8E8EB'
STILL, STILL_S = '#B4622D', '#F8EADF'
OAK, OAK_S = '#7A4E2A', '#F2E8DE'
CLIM, CLIM_S = '#2E6E8E', '#E3EFF5'
BOT, BOT_S = '#5B4A8A', '#ECE8F4'
REG = dict(highland=('#B07A2A', '하일랜드'), lowland=('#7FA35B', '로랜드'), speyside=('#A3462B', '스페이사이드'),
           islay=('#3F5A4C', '아일라'), campbeltown=('#3E6FA0', '캠벨타운'))


def tx(x, y, s, size=12, weight=600, fill=INK, anchor='start', font=SANS, extra=''):
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-family="{font}" font-size="{size}" font-weight="{weight}" fill="{fill}" '
            f'text-anchor="{anchor}"{extra}>{s}</text>')


def P(m, lon, lat):
    p = WG[m]['proj']
    return (lon - p['lon0']) * p['c'] * p['k'], (p['lat1'] - lat) * p['k']


# ── 01 한 잔까지의 일곱 단계 ─────────────────────────────
STAGES = [
    ('grain', '01', '곡물', GRAIN, GRAIN_S, '무엇으로 빚나', '보리 맥아만 쓰면 몰트, 옥수수가 절반을 넘으면 버번. <b>곡물의 비율</b>이 술의 뼈대.'),
    ('peat', '02', '피트', PEAT, PEAT_S, '맥아를 무엇으로 말리나', '이탄(피트)을 태운 연기로 맥아를 말리면 <b>연기와 약품 같은 향</b>. 수치는 ppm.'),
    ('still', '03', '발효', FERM, FERM_S, '얼마나 오래 띄우나', '약 8~9%의 워시. <b>발효 시간</b>이 증류소마다 다른 선택.'),
    ('still', '04', '증류', STILL, STILL_S, '어떤 증류기로 몇 번', '증류기의 <b>모양과 구리</b>, 몇 번 거르는지, 어디서 끊는지(컷)가 술의 무게를 결정.'),
    ('cask', '05', '통', OAK, OAK_S, '어떤 나무, 그 전에 무엇', '나무의 종류, <b>안쪽을 굽고 태운 정도</b>, 먼저 담겼던 술이 향과 색을 보탬.'),
    ('climate', '06', '기후와 시간', CLIM, CLIM_S, '어디서 얼마나', '더운 곳은 빨리 익고 많이 날아감. 스코틀랜드는 <b>해마다 약 2%</b>가 증발.'),
    ('bottle', '07', '병', BOT, BOT_S, '얼마나 묽혀 담나', '물을 타서 도수를 맞추고 병에 담음. 병 속에서는 <b>더 익지 않음</b>.'),
]


def stages_html():
    return ('<ol class="wk-steps">' + ''.join(
        f'<li style="--c:{c};--s:{s}"><a href="#{sid}"><p class="n">{no}</p><h3>{n}</h3><p class="q">{q}</p><p>{d}</p></a></li>'
        for sid, no, n, c, s, q, d in STAGES) + '</ol>')


def strength_svg():
    """도수의 계단: 워시에서 병까지."""
    rows = [('워시', '발효를 마친 술', 8, 9, FERM, '약 8~9%'),
            ('로 와인', '첫 증류(워시 스틸)', 23, 23, STILL, '약 23%'),
            ('뉴메이크', '두 번째 증류(스피릿 스틸)', 70, 70, STILL, '약 70%'),
            ('통에 넣을 때', '스카치: 물로 낮춰서', 60, 70, OAK, '60~70%'),
            ('통에 넣을 때', '버번: 법의 상한', 0, 62.5, OAK, '62.5% 이하'),
            ('병에 담을 때', '스카치 · 버번 · 일본 기준', 40, 40, BOT, '40% 이상')]
    W, LW, RW, RH, TOP = 760, 190, 96, 40, 30
    pw = W - LW - RW
    X = lambda v: LW + v / 80 * pw
    H = TOP + RH * len(rows) + 10
    o = [f'<svg class="wk-svg" viewBox="0 0 {W} {H}" role="img" aria-label="위스키 도수의 계단. 워시 약 8~9%, 로 와인 약 23%, 뉴메이크 약 70%, '
         f'스카치는 통에 넣기 전 60~70%로 낮추고, 버번은 62.5% 이하로 통에 넣고, 병에는 40% 이상.">']
    for t in (0, 20, 40, 60, 80):
        o.append(f'<line x1="{X(t):.1f}" y1="{TOP - 6}" x2="{X(t):.1f}" y2="{H - 8}" stroke="{RULE}"/>')
        o.append(tx(X(t), TOP - 12, f'{t}%', 10.5, 500, INK3, 'middle', MONO))
    for i, (a, b, lo, hi, c, lab) in enumerate(rows):
        y = TOP + i * RH
        o.append(tx(LW - 12, y + 17, a, 13, 700, INK, 'end'))
        o.append(tx(LW - 12, y + 31, b, 10.5, 500, INK2, 'end'))
        if lo == 0:      # 상한만 있는 경우: 0부터 상한까지 옅게, 끝에 선
            o.append(f'<rect x="{X(0):.1f}" y="{y + 9}" width="{X(hi) - X(0):.1f}" height="{RH - 18}" rx="5" fill="{c}" fill-opacity=".22"/>')
            o.append(f'<line x1="{X(hi):.1f}" y1="{y + 5}" x2="{X(hi):.1f}" y2="{y + RH - 5}" stroke="{c}" stroke-width="3"/>')
        else:
            o.append(f'<rect x="{X(0):.1f}" y="{y + 9}" width="{X(lo) - X(0):.1f}" height="{RH - 18}" rx="5" fill="{c}"/>')
            if hi > lo:
                o.append(f'<rect x="{X(lo) - 4:.1f}" y="{y + 9}" width="{X(hi) - X(lo) + 4:.1f}" height="{RH - 18}" rx="5" fill="{c}" fill-opacity=".45"/>')
        o.append(tx(X(max(lo, hi)) + 9, y + 25, lab, 12, 700, c, 'start', MONO))
    o.append('</svg>')
    return ''.join(o)


# ── 02 곡물의 비율 ───────────────────────────────────────
def mash_html():
    """법이 정한 곡물의 최소 비율. 칸: (값, 색, 글자)"""
    MALT, BAR, CORN, RYE, FREE = '#C98A2B', '#E7C07A', '#E2B73A', '#8E6B4A', 'repeating-linear-gradient(135deg,#EFEBE2 0 6px,#E2DDD1 6px 12px)'
    rows = [('스카치 싱글 몰트', '물과 맥아 보리만', [(100, MALT, '맥아 보리 100%')]),
            ('아일랜드 팟 스틸', '두 보리를 30% 이상씩', [(30, MALT, '맥아 보리 30% 이상'), (30, BAR, '싹 틔우지 않은 보리 30% 이상'), (40, FREE, '나머지 (다른 곡물 5%까지)')]),
            ('버번', '옥수수가 절반 넘게', [(51, CORN, '옥수수 51% 이상'), (49, FREE, '나머지 자유')]),
            ('라이 위스키', '호밀이 절반 넘게', [(51, RYE, '호밀 51% 이상'), (49, FREE, '나머지 자유')]),
            ('콘 위스키', '옥수수가 대부분', [(80, CORN, '옥수수 80% 이상'), (20, FREE, '')])]
    o = ['<ol class="wk-mash">']
    for name, sub, segs in rows:
        bar = ''.join(f'<i style="width:{v}%;background:{tint(c, .45)}"><span>{t}</span></i>' for v, c, t in segs)
        o.append(f'<li><p><b>{name}</b><small>{sub}</small></p><div>{bar}</div></li>')
    o.append('</ol>')
    return ''.join(o)


# ── 03 피트 ppm ─────────────────────────────────────────
PEATS = [  # (이름, 산지, 아래값, 위값, 덧말)
    ('탈리스커 10년', '하일랜드(스카이 섬)', 22, 22, '22'),
    ('라가불린', '아일라', 35, 35, '35'),
    ('쿨 일라 12년', '아일라', 35, 35, '35'),
    ('라프로익', '아일라', 40, 45, '40~45'),
    ('아드벡', '아일라', 50, 65, '50~65 (출처마다)'),
    ('옥토모어 16.1', '아일라 · 브룩라디', 101.4, 101.4, '101.4'),
    ('옥토모어 16.3', '아일라 · 브룩라디', 189.5, 189.5, '189.5'),
    ('옥토모어 8.3', '아일라 · 브룩라디', 309, 309, '약 309'),
]


def peat_svg():
    W, LW, RH, TOP = 760, 168, 34, 28
    pw = W - LW - 120
    X = lambda v: LW + v / 320 * pw
    H = TOP + RH * len(PEATS) + 34
    o = [f'<svg class="wk-svg" viewBox="0 0 {W} {H}" role="img" aria-label="맥아의 페놀 함량(ppm). '
         + ', '.join(f'{a} {e}' for a, b, c, d, e in PEATS) + '.">']
    for t in (0, 50, 100, 150, 200, 250, 300):
        o.append(f'<line x1="{X(t):.1f}" y1="{TOP - 6}" x2="{X(t):.1f}" y2="{TOP + RH * len(PEATS)}" stroke="{RULE}"/>')
        o.append(tx(X(t), TOP - 12, f'{t}', 10.5, 500, INK3, 'middle', MONO))
    o.append(tx(X(320), TOP - 12, 'ppm', 10.5, 700, INK3, 'end', MONO))
    for i, (a, b, lo, hi, lab) in enumerate(PEATS):
        y = TOP + i * RH
        c = PEAT if lo < 100 else '#22302A'
        o.append(tx(LW - 12, y + 15, a, 12.5, 700, INK, 'end'))
        o.append(tx(LW - 12, y + 28, b, 10, 500, INK2, 'end'))
        o.append(f'<rect x="{X(0):.1f}" y="{y + 8}" width="{X(lo) - X(0):.1f}" height="{RH - 16}" rx="4" fill="{c}"/>')
        if hi > lo:
            o.append(f'<rect x="{X(lo) - 3:.1f}" y="{y + 8}" width="{X(hi) - X(lo) + 3:.1f}" height="{RH - 16}" rx="4" fill="{c}" fill-opacity=".4"/>')
        o.append(tx(X(hi) + 8, y + 22, lab, 11.5, 700, c, 'start', MONO))
    y = TOP + RH * len(PEATS) + 22
    o.append(f'<rect x="{X(0):.1f}" y="{y - 10}" width="{X(2) - X(0) + 2:.1f}" height="12" rx="2" fill="{PEAT}" fill-opacity=".5"/>')
    o.append(tx(X(0) + 10, y, '수치는 맥아에 든 페놀의 양. 당화와 증류를 거치며 크게 줄어 병 속 술의 수치와는 다름', 11, 500, INK2))
    o.append('</svg>')
    return ''.join(o)


# ── 04 증류기 모양 ───────────────────────────────────────
def stills_svg():
    """목이 길고 좁은 증류기, 등불 모양, 짧고 넓은 양파 모양."""
    W, H = 760, 300
    cu, cu2 = '#C87A43', '#E6A776'
    o = [f'<svg class="wk-svg" viewBox="0 0 {W} {H}" role="img" aria-label="증류기 모양 세 가지. 목이 길고 좁은 증류기는 무거운 증기가 되돌아가 가벼운 술, '
         f'가운데가 잘록한 등불 모양, 짧고 넓은 양파 모양은 무거운 성분까지 넘어가 무겁고 기름진 술.">']
    o.append(f'<defs><linearGradient id="wkcu" x1="0" x2="1"><stop offset="0" stop-color="{cu}"/><stop offset=".55" stop-color="{cu2}"/>'
             f'<stop offset="1" stop-color="{cu}"/></linearGradient></defs>')
    base = 250

    def pot(cx, rw, rh, neck_w, neck_top, lyne_y, lantern=False):
        top_y = base - rh * 2
        body = (f'M{cx - rw},{base} C{cx - rw - 8},{base - rh * .9} {cx - rw * .8},{top_y + 10} {cx - neck_w},{top_y} '
                f'L{cx - neck_w},{neck_top} L{cx + neck_w},{neck_top} L{cx + neck_w},{top_y} '
                f'C{cx + rw * .8},{top_y + 10} {cx + rw + 8},{base - rh * .9} {cx + rw},{base} Z')
        s = [f'<path d="{body}" fill="#D99160" stroke="#8A4A22" stroke-width="1.6" stroke-linejoin="round"/>']
        if lantern:
            ly = (top_y + neck_top) / 2 + 12
            s.append(f'<ellipse cx="{cx}" cy="{ly}" rx="{neck_w + 14}" ry="16" fill="#D99160" stroke="#8A4A22" stroke-width="1.6"/>')
        s.append(f'<path d="M{cx + neck_w},{neck_top + 8} Q{cx + neck_w + 40},{neck_top - 6} {cx + neck_w + 78},{lyne_y}" fill="none" '
                 f'stroke="#8A4A22" stroke-width="7" stroke-linecap="round"/>')
        s.append(f'<path d="M{cx + neck_w},{neck_top + 8} Q{cx + neck_w + 40},{neck_top - 6} {cx + neck_w + 78},{lyne_y}" fill="none" '
                 f'stroke="{cu2}" stroke-width="3.6" stroke-linecap="round"/>')
        s.append(f'<rect x="{cx - rw - 6}" y="{base}" width="{rw * 2 + 12}" height="8" rx="3" fill="#6B5446"/>')
        return ''.join(s), top_y

    items = [(130, 52, 34, 9, 38, 70, False, '목이 길고 좁은 증류기', '무거운 증기가 목에서 식어 되돌아감', '→ 가볍고 섬세한 술', '#2E6E8E'),
             (380, 60, 40, 11, 70, 98, True, '등불 모양 증류기', '목 가운데가 잘록하게 부푼 모양', '→ 증류소마다 개성', STILL),
             (630, 74, 44, 15, 128, 150, False, '짧고 넓은 증류기', '무거운 성분까지 넘어감', '→ 무겁고 기름진 술', DEEP)]
    for cx, rw, rh, nw, nt, ly, lan, a, b, c_, col in items:
        s, top_y = pot(cx, rw, rh, nw, nt, ly, lan)
        o.append(s)
        if not lan and nt < 60:   # 되돌아감(환류) 화살표
            for k in range(3):
                yy = nt + 30 + k * 26
                o.append(f'<path d="M{cx - nw - 14},{yy} v16" stroke="#2E6E8E" stroke-width="2" marker-end="url(#wkar)" fill="none"/>')
        o.append(tx(cx, 284, a, 13, 800, INK, 'middle'))
        o.append(tx(cx, 299, c_, 11.5, 700, col, 'middle'))
    o.insert(2, '<defs><marker id="wkar" viewBox="0 0 8 8" refX="4" refY="4" markerWidth="6" markerHeight="6" orient="auto">'
                '<path d="M0,0 L8,4 L0,8 z" fill="#2E6E8E"/></marker></defs>')
    o.append(tx(18, 22, '파란 화살표 = 목에서 식어 솥으로 되돌아가는 증기(환류)', 11, 600, '#2E6E8E'))
    o.append('</svg>')
    return ''.join(o)


def cut_svg():
    """한 번의 증류에서 흘러나오는 술을 셋으로 나누는 컷."""
    W, H = 760, 170
    x0, x1 = 40, 720
    xs = [x0, x0 + 120, x0 + 430, x1]
    o = [f'<svg class="wk-svg" viewBox="0 0 {W} {H}" role="img" aria-label="두 번째 증류에서 흘러나오는 술을 초류, 중류(하트), 후류로 나눔. '
         f'중류만 통에 담고 초류와 후류는 다음 증류로 되돌림.">']
    parts = [('초류', 'FORESHOTS', '#C9B79A', '먼저 나오는 독한 부분'), ('중류 · 하트', 'HEART · MIDDLE CUT', STILL, '이 부분만 통에 담음'),
             ('후류', 'FEINTS', '#8C7A66', '나중에 나오는 무거운 부분')]
    for i, (a, en, c, d) in enumerate(parts):
        o.append(f'<rect x="{xs[i]}" y="40" width="{xs[i + 1] - xs[i] - 4}" height="46" rx="8" fill="{tint(c, .3)}" stroke="{c}" stroke-width="{2.4 if i == 1 else 1.4}"/>')
        o.append(tx((xs[i] + xs[i + 1]) / 2, 61, a, 14, 800, INK, 'middle'))
        o.append(tx((xs[i] + xs[i + 1]) / 2, 77, en, 9.5, 600, INK2, 'middle', MONO))
        o.append(tx((xs[i] + xs[i + 1]) / 2, 104, d, 11.5, 600, INK2, 'middle'))
    for xc in (xs[1] - 2, xs[2] - 2):
        o.append(f'<path d="M{xc},30 v66" stroke="{INK}" stroke-width="2" stroke-dasharray="4 3"/>')
        o.append(tx(xc, 24, '컷', 11, 800, INK, 'middle'))
    o.append(tx(x0, 20, '시간 →', 11, 700, INK3, 'start', MONO))
    o.append(f'<path d="M{(xs[0] + xs[1]) / 2},118 q0,28 40,28 H{(xs[2] + xs[3]) / 2 - 40} q40,0 40,-28" fill="none" stroke="{INK3}" stroke-width="1.6"/>')
    o.append(tx((xs[1] + xs[2]) / 2, 162, '초류와 후류는 다음 증류의 솥으로 되돌림', 12, 700, INK2, 'middle'))
    o.append('</svg>')
    return ''.join(o)


# ── 05 통 ────────────────────────────────────────────────
def stave_svg():
    """통 널 한 장의 단면: 탄 층, 구운 층, 생나무."""
    W, H = 760, 250
    o = [f'<svg class="wk-svg" viewBox="0 0 {W} {H}" role="img" aria-label="통 널 단면. 안쪽부터 숯이 된 층(차), 열로 구운 층(토스트), 생나무. '
         f'숯층은 황 화합물 같은 거친 성분을 걸러내고, 구운 층에서는 헤미셀룰로스가 당으로, 리그닌이 바닐린과 과이어콜로 바뀜. 술이 나무 속을 드나들며 성분을 녹여냄.">']
    layers = [(60, 56, '#2B211B', '숯층 · 차', 'CHAR', '#fff'), (116, 70, '#9A5A2B', '구운 층 · 토스트', 'TOAST', '#fff'),
              (186, 230, '#E3C79E', '생나무', 'OAK', INK)]
    o.append(f'<rect x="0" y="40" width="60" height="150" fill="#F3C552" fill-opacity=".55"/>')
    o.append(tx(30, 112, '술', 15, 800, DEEP, 'middle'))
    o.append(tx(30, 130, 'SPIRIT', 9, 600, DEEP, 'middle', MONO))
    for x, w, c, a, en, tc in layers:
        o.append(f'<rect x="{x}" y="40" width="{w}" height="150" fill="{c}"/>')
        o.append(tx(x + w / 2, {'CHAR': 16, 'TOAST': 32}.get(en, 30), a, 12, 800, INK, 'middle'))
        o.append(tx(x + w / 2, 205, en, 9.5, 700, INK3, 'middle', MONO))
    for k in range(9):   # 나뭇결
        yy = 52 + k * 16
        o.append(f'<path d="M190,{yy} C260,{yy - 6} 330,{yy + 6} 414,{yy}" fill="none" stroke="#C9A877" stroke-width="1"/>')
    o.append(f'<path d="M20,70 C80,60 120,84 170,76" fill="none" stroke="{DEEP}" stroke-width="2" marker-end="url(#wkar2)"/>')
    o.append(f'<path d="M170,160 C120,166 80,150 24,158" fill="none" stroke="{DEEP}" stroke-width="2" marker-end="url(#wkar2)"/>')
    o.insert(1, f'<defs><marker id="wkar2" viewBox="0 0 8 8" refX="4" refY="4" markerWidth="6" markerHeight="6" orient="auto">'
                f'<path d="M0,0 L8,4 L0,8 z" fill="{DEEP}"/></marker></defs>')
    notes = [(116 - 28, 228, '거름', '숯이 황 화합물 같은 거친 성분을 붙잡음'),
             (151, 242, '단맛', '열이 헤미셀룰로스를 당으로 바꿈(캐러멜 같은 층)'),
             (151, 256, '향', '리그닌이 바닐린, 과이어콜로 바뀜')]
    xs = 436
    rows = [('숯층', '거름', '황 화합물(예: 다이메틸 설파이드)처럼 거친 성분을 붙잡아 줄임', '#2B211B'),
            ('구운 층', '단맛', '열이 헤미셀룰로스를 당으로 바꿈. 숯층 아래 캐러멜 같은 층', '#9A5A2B'),
            ('구운 층', '향', '리그닌이 바닐린(바닐라), 과이어콜(연기) 같은 성분으로 바뀜', '#9A5A2B'),
            ('생나무', '향 · 떫음', '오크 락톤(코코넛 같은 향), 타닌이 술에 녹아듦', '#B88A55')]
    for i, (a, b, d, c) in enumerate(rows):
        y = 52 + i * 40
        o.append(f'<rect x="{xs}" y="{y - 12}" width="8" height="32" rx="2" fill="{c}"/>')
        o.append(tx(xs + 18, y, f'{a} · {b}', 12.5, 800, INK))
        o.append(tx(xs + 18, y + 16, d, 10.5, 500, INK2))
    o.append(tx(20, 236, '술은 통 안에서 나무 속으로 스며들었다 나오기를 거듭하며 성분을 녹여냄', 11, 600, INK2))
    o.append('</svg>')
    return ''.join(o)


CASKS = [  # (이름, 원어, 아래 L, 위 L, 덧말)
    ('쿼터 캐스크', 'Quarter cask', 125, 125, '약 125 L까지'),
    ('배럴', 'American Standard Barrel', 200, 200, '약 200 L (53갤런)'),
    ('혹스헤드', 'Hogshead', 250, 250, '약 250 L'),
    ('포트 파이프', 'Port pipe', 350, 350, '350 L 이상'),
    ('벗', 'Butt', 500, 500, '약 500 L'),
    ('펀천', 'Puncheon', 500, 700, '500~700 L (출처마다)'),
]


def casks_svg():
    W, LW, RH, TOP = 760, 190, 38, 40
    pw = W - LW - 150
    X = lambda v: LW + v / 700 * pw
    H = TOP + RH * len(CASKS) + 12
    o = [f'<svg class="wk-svg" viewBox="0 0 {W} {H}" role="img" aria-label="통의 크기. '
         + ', '.join(f'{a} {e}' for a, b, c, d, e in CASKS) + '. 스카치, 아일랜드, 일본, 캐나다 규칙의 상한은 700 L.">']
    for t in (0, 100, 200, 300, 400, 500, 600, 700):
        o.append(f'<line x1="{X(t):.1f}" y1="{TOP - 6}" x2="{X(t):.1f}" y2="{H - 8}" stroke="{RULE}"/>')
        o.append(tx(X(t), TOP - 12, f'{t}', 10.5, 500, INK3, 'middle', MONO))
    o.append(f'<line x1="{X(700):.1f}" y1="14" x2="{X(700):.1f}" y2="{H - 8}" stroke="{INK}" stroke-dasharray="4 3" stroke-width="1.4"/>')
    o.append(tx(X(700) - 6, 18, '법의 상한 700 L', 11, 800, INK, 'end'))
    for i, (a, b, lo, hi, lab) in enumerate(CASKS):
        y = TOP + i * RH
        o.append(tx(LW - 12, y + 17, a, 13, 700, INK, 'end'))
        o.append(tx(LW - 12, y + 31, b, 10, 500, INK3, 'end', MONO))
        o.append(f'<rect x="{X(0):.1f}" y="{y + 9}" width="{X(lo) - X(0):.1f}" height="{RH - 18}" rx="10" fill="{OAK}"/>')
        for k in (0.33, 0.66):
            o.append(f'<line x1="{X(lo * k):.1f}" y1="{y + 9}" x2="{X(lo * k):.1f}" y2="{y + RH - 9}" stroke="#fff" stroke-opacity=".45" stroke-width="2"/>')
        if hi > lo:
            o.append(f'<rect x="{X(lo) - 6:.1f}" y="{y + 9}" width="{X(hi) - X(lo) + 6:.1f}" height="{RH - 18}" rx="10" fill="{OAK}" fill-opacity=".3"/>')
        o.append(tx(X(hi) + 8, y + 24, lab, 11, 700, OAK, 'start'))
    o.append('</svg>')
    return ''.join(o)


# ── 06 기후 ──────────────────────────────────────────────
ANGEL = [  # (이름, 덧말, 아래, 위, 색, 글자, 열린 끝)
    ('스코틀랜드', '보통의 해', 1, 3, CLIM, '약 2% (1~3%)', False),
    ('스코틀랜드', '처음 몇 해', 3.5, 4, CLIM, '3.5~4%', False),
    ('켄터키', '첫해 (나무가 빨아들이는 몫 포함)', 6, 6, '#C0662B', '6%', False),
    ('켄터키', '둘째 해부터', 3, 3, '#C0662B', '3%', False),
    ('대만', '카발란', 4, 10, '#B8243B', '스코틀랜드의 2~3배 ~ 10% 넘게', True),
]


def angel_svg():
    W, LW, RH, TOP = 760, 200, 36, 30
    pw = W - LW - 200
    X = lambda v: LW + v / 12 * pw
    H = TOP + RH * len(ANGEL) + 10
    o = [f'<svg class="wk-svg" viewBox="0 0 {W} {H}" role="img" aria-label="1년에 통에서 날아가는 양(천사의 몫). '
         + ', '.join(f'{a} {b} {f}' for a, b, c, d, e, f, g in ANGEL) + '.">']
    for t in (0, 2, 4, 6, 8, 10, 12):
        o.append(f'<line x1="{X(t):.1f}" y1="{TOP - 6}" x2="{X(t):.1f}" y2="{H - 8}" stroke="{RULE}"/>')
        o.append(tx(X(t), TOP - 12, f'{t}%', 10.5, 500, INK3, 'middle', MONO))
    for i, (a, b, lo, hi, c, lab, op) in enumerate(ANGEL):
        y = TOP + i * RH
        o.append(tx(LW - 12, y + 16, a, 13, 700, INK, 'end'))
        o.append(tx(LW - 12, y + 30, b, 10, 500, INK2, 'end'))
        o.append(f'<rect x="{X(0):.1f}" y="{y + 9}" width="{X(lo) - X(0):.1f}" height="{RH - 18}" rx="5" fill="{c}"/>')
        if hi > lo:
            o.append(f'<rect x="{X(lo) - 4:.1f}" y="{y + 9}" width="{X(hi) - X(lo) + 4:.1f}" height="{RH - 18}" rx="5" fill="{c}" fill-opacity=".35"/>')
        xe = X(hi)
        if op:
            o.append(f'<path d="M{xe:.1f},{y + 9} l10,{(RH - 18) / 2} l-10,{(RH - 18) / 2} z" fill="{c}" fill-opacity=".35"/>')
            xe += 10
        o.append(tx(xe + 8, y + 23, lab, 11.5, 700, c, 'start'))
    o.append('</svg>')
    return ''.join(o)


# ── 07 스코틀랜드 지도 ───────────────────────────────────
DISTS = [  # (번호, 이름, 산지, lon, lat, 한 줄)
    (1, '라프로익', 'islay', -6.152, 55.630, '맥아 40~45 ppm. 거의 모든 술을 메이커스 마크의 버번 통에서 숙성. 초류를 45분 흘려보낸 뒤 첫 컷(업계에서 가장 늦다는 설명)'),
    (2, '라가불린', 'islay', -6.126, 55.636, '맥아 35 ppm'),
    (3, '아드벡', 'islay', -6.108, 55.641, '맥아 50~65 ppm(출처마다 다름)'),
    (4, '쿨 일라', 'islay', -6.109, 55.855, '맥아 35 ppm'),
    (5, '브룩라디', 'islay', -6.362, 55.766, '옥토모어 시리즈는 80 ppm 넘게, 16.3은 189.5 ppm'),
    (6, '탈리스커', 'highland', -6.356, 57.302, '스카이 섬. 법으로는 하일랜드. 10년이 22 ppm'),
    (7, '글렌모렌지', 'highland', -4.035, 57.828, '목이 긴 증류기와 볼(boil ball)로 환류가 많아 깨끗하고 섬세한 술이라는 설명'),
    (8, '맥캘란', 'speyside', -3.208, 57.485, '작고 땅딸막한 양파 모양 증류기. 무거운 알코올과 향 성분이 넘어온다는 설명'),
    (9, '더 글렌리벳', 'speyside', -3.336, 57.344, '창업자 조지 스미스가 1800년대 초에 처음 쓴 등불 모양 구리 증류기'),
    (10, '스프링뱅크', 'campbeltown', -5.607, 55.425, '롱로우는 최대 50 ppm까지 피트를 입힌 맥아'),
    (11, '오켄토션', 'lowland', -4.439, 55.922, '글래스고 근교. 모든 원액을 세 번 증류'),
    (12, '글렌킨치', 'lowland', -2.891, 55.891, '에든버러 근교. 업계에서 가장 큰 워시 스틸과 웜 텁'),
    (13, '발베니', 'speyside', -3.129, 57.459, '플로어 몰팅, 통 장인과 구리 장인을 증류소에'),
    (14, '글렌피딕', 'speyside', -3.129, 57.454, '1887년부터 한 가족. 15년의 솔레라 통'),
    (15, '글렌 그란트', 'speyside', -3.211, 57.532, '키 크고 가는 증류기와 정류기'),
    (16, '글렌파클라스', 'speyside', -3.315, 57.427, '가스 불 직화, 셰리 통 비중이 큰 편'),
]
DIST_POP = {1: 'laphroaig', 2: 'lagavulin', 3: 'ardbeg', 4: 'caolila', 5: 'bruichladdich', 6: 'talisker', 7: 'glenmorangie',
            8: 'macallan', 9: 'glenlivet', 10: 'springbank', 11: 'auchentoshan', 12: 'glenkinchie', 13: 'balvenie',
            14: 'glenfiddich', 15: 'glengrant', 16: 'glenfarclas'}


def scot_map():
    m = WG['scot']
    w, h = m['proj']['w'], m['proj']['h']
    o = [f'<svg class="gmap wk-map" viewBox="0 0 {w} {h:.0f}" role="img" aria-label="스코틀랜드 위스키 산지 지도. 법이 정한 선의 북쪽이 하일랜드, 남쪽이 로랜드. '
         f'북동쪽의 스페이사이드, 서쪽 섬 아일라, 킨타이어 반도 끝의 캠벨타운. 번호는 이 페이지에 나오는 증류소.">',
         f'<rect width="{w}" height="{h:.0f}" fill="#EDF3F5"/>',
         f'<path d="{m["ctx"]}" fill="#ECE9E0" stroke="#D8D4C8" stroke-width=".6"/>']
    for k in ('highland', 'lowland', 'speyside', 'islay', 'campbeltown'):
        c = REG[k][0]
        o.append(f'<path d="{m["regions"][k]["d"]}" fill="{c}" fill-opacity=".72" stroke="#fff" stroke-width=".7" stroke-linejoin="round"/>')
    o.append(f'<path d="{m["regions"]["bs"]["d"]}" fill="{REG["speyside"][0]}" fill-opacity=".55" stroke="{REG["speyside"][0]}" stroke-width="1" stroke-dasharray="3 2.5"/>')
    o.append(f'<path d="{m["land"]}" fill="none" stroke="{INK}" stroke-width=".7" stroke-linejoin="round"/>')
    o.append(f'<path d="{m["line"]}" fill="none" stroke="{INK}" stroke-width="2" stroke-dasharray="6 4" stroke-linecap="round"/>')
    lab = [(-4.6, 57.6, '하일랜드', 'highland', 15), (-3.6, 55.55, '로랜드', 'lowland', 15), (-2.75, 57.75, '스페이사이드', 'speyside', 13),
           (-6.95, 55.62, '아일라', 'islay', 13), (-5.12, 55.25, '캠벨타운', 'campbeltown', 12)]
    for lon, lat, t, k, s in lab:
        x, y = P('scot', lon, lat)
        o.append(T(x, y, t, s, 800, REG[k][0] if k != 'highland' else '#7A4E12', 'middle', True, SANS))
    x, y = P('scot', -3.92, 56.14)
    o.append(T(x + 6, y + 22, '법이 정한 하일랜드·로랜드 경계선', 10.5, 700, INK, 'start', True))
    for n, name, r, lon, lat, d in DISTS:
        x, y = P('scot', lon, lat)
        dx, dy = {1: (-10, 6), 2: (0, 16), 3: (10, 6), 15: (-20, -22), 8: (-32, -4), 16: (-32, 16), 9: (-14, 30),
                  13: (26, -12), 14: (28, 14)}.get(n, (0, 0))
        if dx or dy:
            o.append(f'<line x1="{x:.1f}" y1="{y:.1f}" x2="{x + dx:.1f}" y2="{y + dy:.1f}" stroke="{INK}" stroke-width=".8"/>')
        o.append(badge(x + dx, y + dy, n, INK))
    o.append('</svg>')
    return ''.join(o)


# ── 08 세계 지도와 규칙 ──────────────────────────────────
NATIONS = [  # (ISO, 이름, 색, lon, lat, 숙성 최소, 글자 위치 보정)
    ('GBR', '스코틀랜드', '#B07A2A', -4.2, 57.0, '3년', (-60, -26)),
    ('IRL', '아일랜드', '#2F7D4F', -8.0, 53.3, '3년', (-40, 26)),
    ('USA', '미국', '#B8243B', -98, 39, '버번은 규정 없음 · 스트레이트 2년', (0, 0)),
    ('CAN', '캐나다', '#C0662B', -105, 57, '3년', (0, 0)),
    ('JPN', '일본', '#3E6FA0', 138.5, 36.5, '3년 (업계 기준)', (-14, -44)),
    ('KOR', '한국', '#5B4A8A', 127.8, 36.4, '1년', (-74, -40)),
    ('TWN', '대만', '#9C5B14', 121, 23.7, '', (16, 18)),
    ('IND', '인도', '#7A4E2A', 79, 22, '', (0, 6)),
]


def world_map():
    m = WG['world']
    w, h = m['proj']['w'], m['proj']['h']
    o = [f'<svg class="gmap wk-map" viewBox="0 0 {w} {h:.0f}" role="img" aria-label="위스키를 빚는 주요 나라 지도. '
         + ', '.join(f'{n}{f" 최소 숙성 {a}" if a else ""}' for _, n, c, x, y, a, d in NATIONS) + '.">',
         f'<rect width="{w}" height="{h:.0f}" fill="#EDF3F5"/>',
         f'<path d="{m["land"]}" fill="#ECE9E0" stroke="#D8D4C8" stroke-width=".5"/>']
    for iso, n, c, lon, lat, a, d in NATIONS:
        if iso == 'GBR':
            o.append(f'<path d="{m["admin"][iso]}" fill="#E2DCCB" stroke="#CFC8B5" stroke-width=".5"/>')
            o.append(f'<path d="{m["scot"]}" fill="{c}" stroke="#fff" stroke-width=".5"/>')
        else:
            o.append(f'<path d="{m["admin"][iso]}" fill="{tint(c, .45)}" stroke="{c}" stroke-width=".8"/>')
    for iso, n, c, lon, lat, a, d in NATIONS:
        x, y = P('world', lon, lat)
        x, y = x + d[0], y + d[1]
        o.append(T(x, y, n, 14, 800, INK, 'middle', True, SANS))
        if a:
            o.append(T(x, y + 15, a, 10.5, 700, INK2, 'middle', True, SANS))
    o.append('</svg>')
    return ''.join(o)


def minage_html():
    rows = [('한국', 1, '#5B4A8A', '나무통 1년 이상(주세법 시행령)'), ('미국 스트레이트', 2, '#B8243B', '버번 자체는 최소 기간 규정 없음'),
            ('스코틀랜드', 3, '#B07A2A', '스코틀랜드 안에서'), ('아일랜드', 3, '#2F7D4F', '아일랜드 섬 안에서'),
            ('캐나다', 3, '#C0662B', '700 L 이하 나무통'), ('일본', 3, '#3E6FA0', '업계 자율 기준, 일본 안에서'),
            ('미국 보틀드 인 본드', 4, '#B8243B', '한 증류소, 한 철에 증류')]
    o = ['<ol class="hb" style="--lw:9.5em">']
    for n, v, c, d in rows:
        o.append(f'<li><span class="hb-l">{n}<small>{d}</small></span><span class="hb-t"><i style="width:{v / 4 * 100:.1f}%;background:{c}"></i></span>'
                 f'<span class="hb-v">{v}년</span></li>')
    o.append('</ol>')
    return ''.join(o)


# ── 09 플레이버 휠 ──────────────────────────────────────
WHEEL = [('곡물', 'Cereal', GRAIN), ('과일', 'Fruity · 에스터', '#C9563E'), ('꽃', 'Floral · 알데하이드', '#C27BA0'),
         ('피트', 'Peaty · 페놀', PEAT), ('후류', 'Feinty', '#8C7A66'), ('황', 'Sulphury', '#B9A23A'),
         ('나무', 'Woody', OAK), ('와인', 'Winey · 추출물', '#7B1E3A')]
WHEEL_FROM = {'곡물': '곡물', '피트': '피트', '후류': '증류의 컷', '황': '구리가 줄임', '나무': '통', '와인': '통의 이전 내용물'}


def wheel_svg():
    import math
    W, H, cx, cy, r0, r1 = 520, 440, 260, 220, 62, 170
    o = [f'<svg class="wk-svg wk-wheel" viewBox="0 0 {W} {H}" role="img" aria-label="위스키 맛을 말하는 여덟 갈래: '
         + ', '.join(f'{a}({b})' for a, b, c in WHEEL) + '.">']
    n = len(WHEEL)
    for i, (a, b, c) in enumerate(WHEEL):
        t0, t1 = (i / n) * 2 * math.pi - math.pi / 2, ((i + 1) / n) * 2 * math.pi - math.pi / 2
        p = lambda r, t: (cx + r * math.cos(t), cy + r * math.sin(t))
        (ax, ay), (bx, by), (cx2, cy2), (dx, dy) = p(r0, t0), p(r1, t0), p(r1, t1), p(r0, t1)
        o.append(f'<path d="M{ax:.1f},{ay:.1f} L{bx:.1f},{by:.1f} A{r1},{r1} 0 0 1 {cx2:.1f},{cy2:.1f} L{dx:.1f},{dy:.1f} '
                 f'A{r0},{r0} 0 0 0 {ax:.1f},{ay:.1f} Z" fill="{tint(c, .28)}" stroke="#fff" stroke-width="2.5"/>')
        tm = (t0 + t1) / 2
        lx, ly = p((r0 + r1) / 2 + 4, tm)
        o.append(tx(lx, ly - 2, a, 15, 800, INK, 'middle'))
        o.append(tx(lx, ly + 13, b.split(' · ')[0], 9.5, 600, INK2, 'middle', MONO))
        if a in WHEEL_FROM:
            ox, oy = p(r1 + 26, tm)
            anc = 'start' if math.cos(tm) > .2 else ('end' if math.cos(tm) < -.2 else 'middle')
            o.append(tx(ox, oy + 4, '← ' + WHEEL_FROM[a] if anc == 'start' else (WHEEL_FROM[a] + ' →' if anc == 'end' else WHEEL_FROM[a]),
                        11, 700, c, anc))
    o.append(f'<circle cx="{cx}" cy="{cy}" r="{r0 - 6}" fill="{PS}" stroke="{PL}"/>')
    o.append(tx(cx, cy - 3, '한 잔의', 12, 700, INK2, 'middle'))
    o.append(tx(cx, cy + 15, '여덟 갈래', 15, 900, PC, 'middle'))
    o.append('</svg>')
    return ''.join(o)


# ── 첫 화면 카드 그림 ───────────────────────────────────
def whisky_art(W=640, H=300):
    """구리 증류기 둘, 쌓인 통, 글렌캐런 모양이 아닌 낮은 잔. 직접 그린 그림."""
    cu, cu2 = '#C87A43', '#E6A776'
    o = [f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="구리 증류기 두 대와 쌓아 둔 나무통, 위스키가 담긴 잔 그림">',
         f'<defs><linearGradient id="wkcu2" x1="0" x2="1"><stop offset="0" stop-color="{cu}"/><stop offset=".55" stop-color="{cu2}"/>'
         f'<stop offset="1" stop-color="{cu}"/></linearGradient></defs>']
    o.append(f'<line x1="10" y1="262" x2="{W - 10}" y2="262" stroke="{OAK}" stroke-width="2"/>')
    for cx, rw, nt in ((90, 46, 40), (200, 56, 92)):
        top = 262 - 84
        o.append(f'<path d="M{cx - rw},262 C{cx - rw - 8},210 {cx - rw * .8},{top + 10} {cx - 9},{top} L{cx - 9},{nt} L{cx + 9},{nt} L{cx + 9},{top} '
                 f'C{cx + rw * .8},{top + 10} {cx + rw + 8},210 {cx + rw},262 Z" fill="#D99160" stroke="#8A4A22" stroke-width="1.5"/>')
        o.append(f'<path d="M{cx + 9},{nt + 6} Q{cx + 40},{nt - 8} {cx + 70},{nt + 26}" fill="none" stroke="#8A4A22" stroke-width="5" stroke-linecap="round"/>')
    def cask(x, y, s=1):
        w, h = 74 * s, 54 * s
        return (f'<ellipse cx="{x}" cy="{y}" rx="{w / 2}" ry="{h / 2}" fill="#B7854F" stroke="{DEEP}" stroke-width="1.4"/>'
                f'<ellipse cx="{x}" cy="{y}" rx="{w / 2 - 7}" ry="{h / 2 - 6}" fill="#C99A63" stroke="{DEEP}" stroke-width=".8"/>'
                f'<ellipse cx="{x}" cy="{y}" rx="{w / 2}" ry="{h / 2}" fill="none" stroke="#3A3A3A" stroke-width="3" stroke-opacity=".7"/>'
                f'<circle cx="{x}" cy="{y}" r="3" fill="{DEEP}"/>')
    for x, y in ((340, 235), (414, 235), (488, 235), (377, 182), (451, 182), (414, 129)):
        o.append(cask(x, y))
    gx = 575
    o.append(f'<path d="M{gx - 26},180 h52 l-4,76 q-.6,6 -6,6 h-32 q-5.4,0 -6,-6 z" fill="#fff" stroke="{INK}" stroke-width="1.6"/>')
    o.append(f'<path d="M{gx - 23.5},222 h47 l-2,34 q-.6,6 -6,6 h-31 q-5.4,0 -6,-6 z" fill="#D08A2A"/>')
    o.append(f'<path d="M{gx - 26},180 h52 l-4,76 q-.6,6 -6,6 h-32 q-5.4,0 -6,-6 z" fill="none" stroke="{INK}" stroke-width="1.6"/>')
    o.append('</svg>')
    return ''.join(o)


CSS = r'''
.wk-steps{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(7,minmax(0,1fr));gap:10px}
.wk-steps li{min-width:0}
.wk-steps a{display:block;height:100%;box-sizing:border-box;background:#fff;border:1px solid var(--rule);border-top:6px solid var(--c);border-radius:14px;padding:12px 12px 14px;text-decoration:none;color:inherit}
.wk-steps a:hover,.wk-steps a:focus-visible{border-color:var(--c);outline:none;box-shadow:0 8px 20px rgba(23,25,27,.08)}
.wk-steps .n{margin:0;font-family:var(--mono);font-size:.74rem;font-weight:700;letter-spacing:.1em;color:var(--c)}
.wk-steps h3{margin:2px 0 0;font-family:var(--serif);font-weight:900;font-size:1.2rem;letter-spacing:-.03em;color:var(--c)}
.wk-steps .q{margin:2px 0 8px;font-size:.8rem;font-weight:700;color:var(--ink)}
.wk-steps p{margin:0;font-size:.82rem;line-height:1.55;color:var(--ink-2)}
.wk-steps p b{color:var(--ink)}
.wk-svg{display:block;width:100%;height:auto}
.wk-wheel{max-width:520px;margin:0 auto}
.wk-mash{list-style:none;margin:0;padding:0;display:grid;gap:10px}
.wk-mash li{display:grid;grid-template-columns:170px minmax(0,1fr);gap:12px;align-items:center}
.wk-mash p{margin:0;line-height:1.3}
.wk-mash p b{display:block;font-size:.95rem}
.wk-mash p small{display:block;font-size:.78rem;color:var(--ink-2)}
.wk-mash div{display:flex;height:34px;border-radius:8px;overflow:hidden;border:1px solid var(--rule)}
.wk-mash i{display:flex;align-items:center;justify-content:center;font-style:normal;min-width:0;border-right:2px solid #fff}
.wk-mash i:last-child{border-right:0}
.wk-mash span{font-size:.76rem;font-weight:700;color:#17191B;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;padding:0 6px}
.wk-one{margin:0;padding:18px 22px;border-radius:14px;background:var(--ps);border:1px solid var(--pl);border-left:6px solid var(--pc);color:var(--ink);font-family:var(--serif);font-weight:800;font-size:clamp(1rem,1.7vw,1.14rem);letter-spacing:-.02em;line-height:1.65}
.wk-one em{font-style:normal;color:var(--pc)}
.wk-map{display:block;width:100%;height:auto}
.wk-key{display:flex;flex-wrap:wrap;gap:6px 14px;margin:10px 0 0;font-size:.82rem;color:var(--ink-2)}
.wk-key span{display:inline-flex;align-items:center;gap:6px;white-space:nowrap}
.wk-key i{display:inline-block;width:14px;height:14px;border-radius:4px;background:var(--c)}
.wk-key i.dash{background:transparent;border:2px dashed var(--c)}
.wk-next{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px}
.wk-next a{display:block;background:#fff;border:1px solid var(--rule);border-left:8px solid var(--c);border-radius:16px;padding:18px 22px 20px;text-decoration:none;color:inherit;min-width:0}
.wk-next a:hover,.wk-next a:focus-visible{border-color:var(--c);outline:none;box-shadow:0 10px 26px rgba(23,25,27,.08)}
.wk-next .k{margin:0;font-family:var(--mono);font-size:.72rem;font-weight:700;letter-spacing:.12em;color:var(--c)}
.wk-next h3{margin:4px 0 6px;font-family:var(--serif);font-weight:900;font-size:1.3rem;letter-spacing:-.03em}
.wk-next p{margin:0;font-size:.88rem;color:var(--ink-2)}
@media (max-width:1100px){.wk-steps{grid-template-columns:repeat(4,minmax(0,1fr))}}
@media (max-width:760px){
  .wk-steps{grid-template-columns:repeat(2,minmax(0,1fr))}
  .wk-mash li{grid-template-columns:minmax(0,1fr)}
  .wk-mash span{font-size:.68rem;padding:0 3px}
  .wk-next{grid-template-columns:minmax(0,1fr)}
}
'''


def body_html(home, sul_href, beer_href, wine_href):
    o = []
    # 01 한눈에
    o.append(sec('01', 'map', '한 잔의 풍미는 어디서 오나',
                 '위스키는 곡물로 빚은 술을 증류해 나무통에서 익힌 술. 같은 이름 아래에서도 맛이 크게 갈리는 까닭은 <b>일곱 단계마다 고르는 길</b>이 다르기 때문.'))
    o.append('<p class="wk-one">위스키 = <em>곡물</em>로 빚은 술을 <em>증류</em>해 <em>나무통</em>에서 익힌 술.<br>'
             '곡물과 피트가 바탕을, 발효와 증류가 무게를, 통과 기후와 시간이 색과 단맛과 둥근 맛을 담당.</p>')
    o.append(stages_html())
    o.append(chart('도수의 계단: 워시에서 병까지', strength_svg(), '스카치 몰트 위스키를 기준으로, 버번의 법정 상한을 나란히',
                   '워시와 뉴메이크 도수는 디아지오 설명, 통에 넣기 전 60~70%는 스카치 위스키 기술 문서, 버번의 62.5%(125 proof)와 병의 40%는 미국 연방 규정. '
                   '증류는 도수를 올리는 일이고, 통과 병 앞에서는 물로 다시 낮춤.'))
    o.append('</section>')

    # 02 곡물
    o.append(sec('02', 'grain', '곡물: 무엇으로 빚나',
                 '보리의 녹말은 그대로는 발효가 안 되어 싹을 틔운 <b>맥아</b>의 효소로 당을 만듦. 맥아만 쓰느냐, 다른 곡물을 얼마나 섞느냐가 각 나라 법의 첫 갈림길.'))
    o.append(chart('법이 정한 곡물의 비율', mash_html(), '최소 비율. 줄무늬는 법이 정하지 않은 몫',
                   '스카치 싱글 몰트는 한 증류소에서 물과 맥아 보리만으로 단식 증류기에서 증류. 아일랜드 팟 스틸은 싹 틔우지 않은 보리가 <b>매운 향과 크림 같은 질감</b>을 보탠다는 것이 아일랜드 정부 명세의 설명. '
                   '버번은 옥수수, 라이는 호밀이 51% 이상, 콘 위스키는 옥수수 80% 이상.'))
    o.append(cards([
        dict(no='MALT', name='몰트', color=GRAIN, soft=GRAIN_S, line='맥아 보리만으로 빚은 위스키',
             desc='스코틀랜드에서는 단식 증류기에서 증류해야 싱글 몰트. 한 증류소의 개성이 가장 잘 드러나는 갈래.'),
        dict(no='GRAIN', name='그레인', color='#C9A24A', soft='#FBF4E0', line='다른 곡물을 섞어 연속식 증류기로',
             desc='스카치 그레인은 대개 코페이(Coffey) 방식의 연속식 증류기에서 증류. 몰트보다 가볍고 깨끗한 술.'),
        dict(no='BLEND', name='블렌디드', color=PC, soft=PS, line='몰트와 그레인을 섞은 술',
             desc='스카치 법의 다섯 갈래: 싱글 몰트, 싱글 그레인, 블렌디드 몰트, 블렌디드 그레인, 블렌디드 스카치. 블렌디드 스카치는 몰트와 그레인을 섞은 술.'),
    ], cols=3))
    o.append('</section>')

    # 03 피트
    o.append(sec('03', 'peat', '피트: 연기의 숫자',
                 '피트(이탄)는 식물이 오랜 세월 덜 썩은 채 쌓인 흙. 싹 틔운 보리를 말리는 가마에 피트를 때면 연기의 <b>페놀</b>이 맥아에 스며 연기와 약품 같은 향이 됨.'))
    o.append(chart('맥아의 페놀 함량', peat_svg(), '단위 ppm. 맥아에 든 페놀의 양',
                   '라프로익은 산토리(일본 수입사) 설명, 옥토모어 16.1과 16.3은 브룩라디의 2025년 발표, 그 밖은 위스키 전문지(Whisky Advocate) 기사. '
                   '아드벡은 같은 매체 안에서도 50~55와 55~65로 엇갈려 둘을 합쳐 표시.'))
    o.append('<div class="g2">' + box('ppm은 병 속 연기의 양이 아님',
                                      '수치는 <b>맥아</b>에서 잰 값. 당화와 증류를 거치며 최대 60~80% 줄어든다는 것이 위스키 매거진의 설명. '
                                      '같은 ppm의 맥아라도 컷을 어디서 하느냐에 따라 연기의 세기가 달라진다는 것이 아드벡 쪽의 설명. 80 ppm으로 피트를 입혀도 가벼운 뉴메이크가 가능하다는 스프링뱅크 쪽의 말도 있음.')
             + box('연기를 쐬는 시간',
                   '라프로익은 가마에서 약 10~12시간 피트 연기를 쐬어 맥아를 말림. 쓰는 맥아의 15%는 증류소의 플로어 몰팅에서 직접 만듦. '
                   '아일랜드 위스키는 대부분 피트를 쓰지 않은 맥아로 빚음(아일랜드 정부 명세).') + '</div>')
    o.append('</section>')

    # 04 발효와 증류
    o.append(sec('04', 'still', '발효와 증류: 증류소의 지문',
                 '같은 맥아로도 증류소마다 다른 술이 나오는 까닭. <b>발효 시간, 증류기의 모양과 구리, 몇 번 증류하는지, 어디서 끊는지</b>가 모두 증류소의 선택.'))
    o.append(chart('증류기의 모양과 술의 무게', stills_svg(), '직접 그린 그림. 실제 증류기는 증류소마다 다름',
                   '목이 길고 좁을수록 증기가 목에서 식어 솥으로 되돌아가는 일(환류)이 많아져 가벼운 술. 짧고 넓을수록 무겁고 기름진 술(더 글렌리벳, 위스키 애드버킷 설명). '
                   '구리는 발효에서 생긴 황 화합물과 반응해 거친 냄새를 줄임.'))
    o.append(chart('한 번의 증류를 셋으로 나누는 컷', cut_svg(), '두 번째 증류(스피릿 스틸)에서',
                   '처음과 끝을 떼어 내고 가운데(하트)만 통에 담음(스카치 위스키 기술 문서). 어디서 끊느냐가 증류소의 비밀. '
                   '라프로익은 초류를 45분 동안 흘려보낸 뒤 첫 컷을 하고, 이것이 업계에서 가장 늦다는 것이 라프로익의 설명.'))
    o.append(wm.macallan_block())
    o.append(chart('증류소가 고르는 것들', table(
        ['고르는 것', '선택의 폭', '풍미에 미치는 쪽'],
        [['발효 시간', '보통 48~60시간, 60~75시간은 긴 편, 75~120시간은 아주 긴 편(디퍼즈 가이드)', '이틀이 안 된 워시로 만든 술은 크게 다르다는 디아지오의 설명'],
         ['증류 횟수', '스카치 몰트는 두 번(워시 스틸, 스피릿 스틸), 아일랜드는 세 번이 전통', '세 번 증류는 더 가볍고 부드러운 술(아일랜드 정부 명세)'],
         ['증류기 모양', '목이 길고 좁은 것부터 짧고 넓은 것까지', '긴 목은 가볍게, 짧고 넓은 몸통은 무겁게'],
         ['냉각기', '웜 텁(구불구불한 구리관을 물통에 담근 것), 셸 앤드 튜브', '웜 텁은 고기 같은, 황 냄새 섞인 술. 셸 앤드 튜브는 구리 면이 넓어 더 깨끗한 술'],
         ['컷', '초류와 후류를 어디서 끊나', '후류가 많이 섞일수록 무거운 냄새(플레이버 휠의 후류 갈래)'],
         ], minw=640), '위스키 애드버킷, 디퍼즈 가이드, 디아지오, 아일랜드 정부 명세 정리'))
    o.append(box('테네시의 한 단계 더', '테네시 위스키는 주법에 따라 <b>통에 넣기 전에 단풍나무 숯으로 거름</b>(링컨 카운티 공정). 옥수수 51% 이상, 새로 그을린 오크통, 테네시 안에서 숙성. '
                 '다만 주법에 특정 조건의 카운티 증류소는 이 단계를 빼도 된다는 예외가 있음.'))
    o.append('</section>')

    # 05 통
    o.append(sec('05', 'cask', '통: 나무와 그 전의 술',
                 '스카치 위스키 기술 문서는 숙성이 술을 세 가지로 바꾼다고 설명. <b>거친 성분을 덜어 내고, 나무의 성분을 보태고, 술의 화학 조성을 바꿈</b>. 색도 이때 생김.'))
    o.append(chart('통 널 한 장의 단면', stave_svg(), '직접 그린 그림',
                   '토스트는 열로 굽는 것, 차는 불길로 안쪽을 숯이 되게 태우는 것. 굽는 동안 과이어콜, 바닐린, 푸르푸랄이 늘어난다는 것이 학술 리뷰(Molecules, 2023)의 정리. '
                   '숯층이 다이메틸 설파이드 같은 황 화합물을 줄인다는 연구도 있음(Molecules, 2022).'))
    o.append(cards([
        dict(no='QUERCUS ALBA', name='미국 화이트 오크', color='#B08040', soft='#F7EEDF', line='버번 통의 나무',
             desc='세 가지 오크를 비교한 통 제작사(인디펜던트 스테이브)의 시험에서 <b>오크 락톤(코코넛 같은 향)이 가장 많이</b> 나온 나무. 바닐린도 많은 나무. '
                  '버번을 담았던 미국 오크 통은 단 바닐라와 코코넛 향, 옅은 색을 준다는 것이 디아지오의 설명.'),
        dict(no='QUERCUS ROBUR', name='유럽 오크', color='#7A4E2A', soft='#F2E8DE', line='셰리 통, 와인 통의 나무',
             desc='미국 오크보다 <b>타닌(엘라지타닌)이 많은</b> 나무라는 것이 여러 학술 리뷰의 공통된 정리. 떫고 단단한 쪽.'),
        dict(no='MIZUNARA', name='미즈나라', color='#3E6FA0', soft='#E6EEF6', line='일본의 참나무',
             desc='20세기 중반 외국 통을 들여오기 어렵던 시절 일본에서 쓰기 시작. 다루기 어렵고 <b>술이 잘 새는</b> 나무. '
                  '야마자키 18년 미즈나라는 백단향, 코코넛, 향 같은 향이라는 것이 산토리의 설명. 제 향이 나오려면 적어도 15년.'),
    ], cols=3))
    o.append(chart('통의 크기', casks_svg(), '이름은 같아도 통마다 조금씩 다름',
                   '벗 500 L, 혹스헤드 250 L, 미국 표준 배럴 200 L는 디아지오 설명. 미국 표준 배럴은 53갤런(약 200 L). 쿼터 캐스크와 펀천, 포트 파이프는 더 글렌리벳과 위스키 매거진. '
                   '스카치, 아일랜드, 캐나다, 일본 기준은 모두 700 L 이하의 통.'))
    o.append(chart('굽고 태운 정도', table(
        ['', '하는 일', '예'],
        [['토스트', '열로 천천히 구움. 헤미셀룰로스는 당으로, 리그닌은 바닐린으로', '숯층 아래 캐러멜 같은 층'],
         ['차 1~4단계', '불길로 안쪽을 태움. 태운 시간에 따라 단계', '약 15초에서 1분 안팎, 업체마다 다름'],
         ['차 3단계의 한 예', '헤븐 힐: 40초, 약 6 mm(¼인치) 깊이의 숯층', '62.5%(125 proof)로 통에 넣음'],
         ['차 4단계', '가장 깊게 태운 통. 표면이 악어가죽처럼 갈라짐', '와일드 터키가 쓰는 단계'],
         ], minw=600), '통을 태우는 시간은 표준이 아니라 업체마다 다름',
        '헤븐 힐은 증류소 설명, 단계별 시간은 칵테일 매체(Tales of the Cocktail)와 위스키 애드버킷의 설명이 서로 조금 다름. 우드포드 리저브의 기본 차는 25초.'))
    o.append(cards([
        dict(no='EX-BOURBON', name='버번 통', color='#B08040', soft='#F7EEDF', line='스코틀랜드 통의 대부분',
             desc='미국 법은 버번을 <b>새로 그을린 오크통</b>에만 담게 함. 한 번 쓴 통은 바다를 건너 스코틀랜드로. 대부분의 통이 버번을 한 번 담았던 미국 화이트 오크(영국 왕립화학회 자료).'),
        dict(no='SHERRY · PORT', name='셰리 · 포트 통', color='#7B1E3A', soft='#F6E9EC', line='와인을 담았던 통',
             desc='스카치는 새 오크통이나 와인(일반·주정강화), 맥주, 증류주를 담았던 통을 쓸 수 있음. 버번 통에서 익힌 뒤 셰리나 포트 통에서 더 익히는 <b>피니시</b>로 성격을 바꿈.'),
        dict(no='NOT ALLOWED', name='쓸 수 없는 통', color=INK2, soft='#F1F0EC', line='스카치의 예외',
             desc='핵과(복숭아, 자두 같은 씨 굵은 과일)로 만든 술, 발효나 증류 뒤에 맛이나 단맛을 더한 맥주와 증류주를 담았던 통은 금지. 통은 비운 뒤에 위스키를 채움.'),
    ], cols=3))
    o.append('</section>')

    # 06 기후와 시간
    o.append(sec('06', 'climate', '기후와 시간: 천사의 몫',
                 '통은 숨을 쉬는 그릇. 해마다 술의 일부가 나무를 통해 날아가는데 이를 <b>천사의 몫</b>이라 부름. 더울수록 많이 날아가고 빨리 익음.'))
    o.append(chart('1년에 통에서 날아가는 양', angel_svg(), '통 한 개의 내용물 대비',
                   '스코틀랜드와 그 처음 몇 해는 더 글렌리벳, 1~3%는 디퍼즈 가이드, 켄터키는 헤븐 힐 증류소. 대만은 출처마다 달라 범위로 표시: '
                   '위스키 매거진(카발란 협찬 기사)은 스코틀랜드의 2~3배, 다른 매체(Alcohol Professor)는 10% 넘게. 인도는 한 달에 최대 2%까지라는 위스키 애드버킷 기사.'))
    o.append('<div class="g2">' + box('습도가 가르는 것',
                                      '공기가 습하면 물이 덜 날아가 <b>알코올이 먼저</b> 줄고, 건조하면 물이 먼저 날아가 도수가 오름(위스키 워시 설명). '
                                      '같은 통이라도 창고의 위치와 높이에 따라 다르게 익는 이유.')
             + box('더운 곳의 시간',
                   '대만 카발란은 2005년 12월 문을 연 증류소. 최고급 위스키가 약 8년이면 정점에 닿는데 스코틀랜드에서는 비슷한 과정이 30년 가까이 걸린다는 설명(파인 앤드 레어). '
                   '인도 싱글 몰트는 보통 4~6년, 길어야 8년 숙성(위스키 애드버킷). 한국은 여름과 겨울의 온도 차가 커 빨리 익는 기후라는 것이 쓰리소사이어티스 대표의 말.') + '</div>')
    o.append('</section>')

    # 07 스코틀랜드
    side = numlist([(n, INK, f'{wm.pn(DIST_POP[n], name)} · {REG[r][1]}', d) for n, name, r, lon, lat, d in DISTS])
    key = ''.join(f'<span><i style="--c:{REG[k][0]}"></i>{REG[k][1]}</span>' for k in ('highland', 'lowland', 'speyside', 'islay', 'campbeltown'))
    key += f'<span><i class="dash" style="--c:{REG["speyside"][0]}"></i>스페이사이드에 드는 하일랜드 의회 선거구(대략)</span>'
    o.append(sec('07', 'scotland', '스코틀랜드의 다섯 산지',
                 '스코틀랜드 법은 지명 다섯을 지킴. 아일라와 캠벨타운은 <b>보호 지역</b>, 하일랜드, 로랜드, 스페이사이드는 <b>보호 지방</b>. 그 이름을 라벨에 쓰려면 그곳에서 증류해야 함.'))
    o.append(chart('산지와 이 페이지에 나오는 증류소', mapbox(scot_map(), side, below=f'<div class="wk-key">{key}</div>'), '경계는 법 조문을 따라 그린 대략의 위치',
                   '하일랜드와 로랜드의 경계는 법이 적은 선: 클라이드만 남쪽 해안을 따라 그리녹, 카드로스 역, 캠시 펠스의 얼스 시트, 월리스 기념탑, 밀너손, 브리지 오브 언, 테이 강 남쪽 해안을 따라 북해까지. '
                   '스페이사이드는 머리(Moray) 의회의 여러 선거구와 하일랜드 의회의 배드녹·스트래스스페이 선거구.'))
    o.append('<div class="g2">' + box('섬은 법으로는 하일랜드',
                                      '흔히 말하는 "아일랜즈(섬)"는 법의 지명이 아님. 스카이 섬의 탈리스커, 오크니의 증류소들은 법으로는 하일랜드. 스카치 위스키 협회의 지도도 "다섯 산지".')
             + box('지명은 맛의 규칙이 아님',
                   '법이 정한 것은 <b>증류한 곳</b>뿐, 맛의 기준은 없음. 아일라에도 2 ppm 남짓의 거의 피트 없는 맥아를 쓰는 곳(분나하벤, 한 매체의 수치)이 있고, 하일랜드의 탈리스커는 22 ppm. '
                   '산지는 맛을 짐작하는 출발점일 뿐.') + '</div>')
    o.append('</section>')

    # 08 나라별 규칙
    o.append(sec('08', 'rules', '나라마다 다른 규칙',
                 '"위스키"라는 이름을 붙이는 조건은 나라마다 다름. 규칙이 다르면 곡물과 통과 시간이 달라지고, 그것이 곧 <b>나라별 스타일</b>.'))
    o.append(chart('위스키를 빚는 주요 나라', mapbox(world_map()), '이름 아래는 법(일본은 업계 기준)이 정한 최소 숙성',
                   '대만과 인도는 이 페이지에서 기후의 예로 든 나라. 두 나라의 숙성 규칙은 다루지 않음.'))
    o.append('<div class="g2">' + chart('통 안에서 보내야 하는 최소 시간', minage_html(), '단위 년',
                                        '미국 버번은 새로 그을린 오크통에 넣기만 하면 되고 최소 기간은 따로 없음. "스트레이트"를 붙이려면 2년 이상.')
             + chart('일본의 두 단계', table(
                 ['', '내용'],
                 [['2021년 업계 기준', '일본양주주조조합이 2021년 2월 제정, 4월 시행, 2024년 4월부터 본격 적용. 맥아 반드시 사용, 일본에서 당화·발효·증류, 700 L 이하 나무통에서 일본 안에서 3년 이상, 일본에서 병입, 40% 이상'],
                  ['2026년 국세청 안', '"재패니즈 위스키"를 법의 지리적 표시로 지정하는 안. 2026년 11월 30일 의견 접수 마감, 아직 시행 전'],
                  ], minw=360), '자율 기준에서 법으로')
             + '</div>')
    o.append(chart('나라별 위스키 규칙 한눈에', table(
        ['', '곡물', '증류', '통과 숙성', '병입'],
        [['스코틀랜드', '싱글 몰트는 맥아 보리와 물만. 곡물 자신의 효소로 당화', '94.8% 미만', '오크통 700 L 이하, 스코틀랜드에서 3년 이상', '40% 이상. 물과 캐러멜(E150a)만 더할 수 있음'],
         ['아일랜드', '맥아 곡물. 팟 스틸은 두 보리 30% 이상씩', '94.8% 미만, 세 번 증류가 전통', '나무통 700 L 이하, 아일랜드 섬에서 3년 이상', '40% 이상. 물과 캐러멜만'],
         ['미국 버번', '옥수수 51% 이상', '80%(160 proof) 이하', '새로 그을린 오크통에 62.5% 이하로. 스트레이트는 2년 이상', '40% 이상. 색이나 향 더할 수 없음'],
         ['캐나다', '—', '—', '700 L 이하 나무통에서 3년 이상', '—'],
         ['일본(업계 기준)', '맥아 반드시 사용, 일본에서 뜬 물', '95% 미만, 일본 안에서', '700 L 이하 나무통, 일본에서 3년 이상', '일본에서 병입, 40% 이상'],
         ['한국', '발아한 곡류와 물', '—', '나무통에 1년 이상', '—'],
         ], minw=760), '— 는 이 페이지에서 원문으로 확인하지 못한 칸',
        '스코틀랜드는 Scotch Whisky Regulations 2009, 아일랜드는 아일랜드 정부의 위스키 명세(2014), 미국은 연방규정 27 CFR 5.143, 캐나다는 식품의약품 규정 B.02.023, '
        '일본은 일본양주주조조합 기준, 한국은 주세법 별표와 시행령 별표 3.'))
    o.append(box('한국의 싱글 몰트', '주세법은 위스키를 "발아된 곡류와 물을 원료로 하여 발효시킨 술덧을 증류해서 나무통에 넣어 저장한 것" 등으로 정의, 시행령은 나무통 1년 이상 저장을 요구. '
                 '2020년 남양주에 문을 연 <b>쓰리소사이어티스</b>는 2023년 2월 싱글 몰트 "기원"의 첫 정규 배치를 출시(이투데이 2024년 보도). '
                 '<b>김창수위스키</b>는 2020년 김포에 첫 증류소를 세우고 2022년 첫 제품, 안동에 규모를 10배 넘게 키운 제2증류소를 짓는 중이라는 2026년 7월 보도(한국경제).'))
    o.append('</section>')

    o.append(wm.japan_section(sec))
    o.append(wm.kavalan_section(sec))

    # 11 플레이버 휠
    o.append(sec('11', 'wheel', '맛을 말하는 말: 플레이버 휠',
                 '1979년 스카치 위스키 연구소 과학자들이 블렌더들과 함께 처음 만든 위스키 맛 바퀴. 회사끼리 위스키를 사고팔 때 <b>같은 말로 맛을 말하려고</b> 만든 것. 좋은 향뿐 아니라 잡내도 함께 실음.'))
    o.append('<div class="g2">' + chart('여덟 갈래의 맛', wheel_svg(), '위스키 매거진에 실린 일반 독자용 바퀴의 큰 갈래',
                                        '찰스 맥린이 처음의 업계용 바퀴를 바탕으로 다듬은 판. 바깥 글자는 이 페이지에서 그 갈래와 이어지는 단계.')
             + chart('갈래와 단계 잇기', table(
                 ['갈래', '이어지는 단계'],
                 [['곡물', '02 곡물. 맥아와 곡물의 비율'],
                  ['피트(페놀)', '03 피트. 맥아를 말린 연기'],
                  ['후류', '04 컷. 후류를 어디서 끊나'],
                  ['황', '04 구리와 냉각기, 05 숯층이 줄임'],
                  ['나무', '05 통의 나무, 굽고 태운 정도'],
                  ['와인(추출물)', '05 셰리, 포트 등 이전 내용물'],
                  ['과일 · 꽃', '에스터, 알데하이드 계열. 이 페이지에서는 단계를 못박지 않음'],
                  ], minw=320), '맛을 거꾸로 읽어 들어가기') + '</div>')
    o.append('</section>')

    # 10 병
    o.append(sec('12', 'bottle', '병: 마지막 손질',
                 '통에서 꺼낸 술은 물을 타 도수를 맞추고 병에 담음. 스카치는 <b>물과 캐러멜 색소만</b> 더할 수 있고, 캐러멜도 통에서 날 수 있는 색의 범위를 넘으면 안 됨.'))
    o.append('<div class="g2">' + box('캐러멜 색소(E150a)', '19세기부터 이어진 관행. 병마다 색을 고르게 맞추는 용도. 색의 진하기만으로 숙성 기간이나 통을 짐작하기 어려운 이유(스카치 위스키 기술 문서).')
             + box('병 속에서는 그대로', '위스키는 병에 담긴 뒤로는 더 익지 않음(스카치 위스키 협회). 와인과 다른 점. 숫자로 적힌 숙성 연수는 통 안에서 보낸 시간.') + '</div>')
    o.append(blend([
        ('스코틀랜드', '블렌디드 스카치는 싱글 몰트 하나 이상과 싱글 그레인 하나 이상을 섞은 것, 블렌디드 몰트는 두 곳 이상 증류소의 싱글 몰트를 섞은 것. 라벨의 숙성 연수는 병 속 <b>가장 어린 위스키</b> 기준',
         '<b>물과 플레인 캐러멜 색소만</b>. 원료와 만드는 법, 숙성에서 온 색·향·맛을 그대로 지녀야 함'),
        ('미국', '스트레이트 위스키끼리는 같은 주에서 만든 것만 섞어도 스트레이트. 블렌디드 위스키는 스트레이트 20% 이상에 위스키나 중성 주정',
         '버번과 스트레이트는 색·향·블렌딩 재료 모두 불가. 그 밖의 위스키는 해가 없는 색·향·블렌딩 재료를 쓸 수 있고, 완제품 부피의 2.5% 이하면 종류가 바뀌지 않음'),
        ('일본', '업계 기준의 재패니즈 위스키는 일본에서 당화·발효·증류·숙성·병입. 주세법은 위스키에 알코올·스피릿·향미료·색소·물을 더한 술도 위스키로 봄(위스키의 알코올이 전체의 10% 이상일 때)',
         '업계 기준은 플레인 캐러멜 색소 허용'),
        ('한국', '주세법 별표는 발아한 곡류로만 빚은 위스키와, 발아한 곡류로 다른 곡류까지 발효한 위스키를 섞은 술도 위스키',
         '시행령 별표 1은 위스키에 주정(물 탄 주정 포함)을 섞고 당분·산분·조미료·향료·색소를 더하는 것을 허용. 섞는 비율의 하한은 찾지 못함'),
    ], '스카치 위스키 규정 3조·12조(12조가 EU의 “가장 어린 원액” 규칙을 끌어 씀), 미국 27 CFR 5.143 표와 5.155, 일본양주주조조합 기준(영문 번역), '
       '일본 주세법 3조 15호(위키북스 조문 전재본으로 확인, e-Gov 원문은 열지 못함), 한국 주세법 별표와 시행령 별표 1(2024. 2. 29. 개정).'))
    o.append('</section>')

    # 11 이어지는 이야기
    o.append(sec('13', 'next', '이어지는 이야기', '위스키는 「술이란 무엇인가」 나무의 곡식 줄기, 보리 가지에 달린 증류주. 같은 가지의 발효주가 맥주.'))
    o.append(f'<div class="wk-next"><a href="{sul_href}" style="--c:#9A4A22"><p class="k">01 · 주제의 뿌리</p><h3>술이란 무엇인가</h3>'
             '<p>당, 발효, 증류, 숙성, 병과 잔. 위스키가 달린 나무 전체.</p></a>'
             f'<a href="{beer_href}" style="--c:#A8701A"><p class="k">같은 보리 가지의 발효주</p><h3>맥주저장창고</h3>'
             '<p>맥아와 효모가 만드는 술. 라거, 에일, 자연발효 세 갈래.</p></a>'
             f'<a href="{wine_href}" style="--c:#7B1E3A"><p class="k">셰리 통 · 포트 통의 고향</p><h3>와인의 세계</h3>'
             '<p>스페인의 셰리, 포르투갈의 포트. 위스키를 피니시하는 통의 원래 술.</p></a></div>')
    o.append('</section>')
    return ''.join(o)


SOURCES = [   # (제목, 주소) — 열어 읽은 자료만 적는다.
    ('The Scotch Whisky Regulations 2009 제3조: 스카치의 정의(94.8% 미만, 오크통 700 L 이하, 3년 이상, 물과 캐러멜만, 40% 이상)와 다섯 갈래', 'https://www.legislation.gov.uk/uksi/2009/2890/regulation/3'),
    ('The Scotch Whisky Regulations 2009 제10조: 보호 지역(캠벨타운, 아일라)과 보호 지방(하일랜드, 로랜드, 스페이사이드), 하일랜드·로랜드 경계선', 'https://www.legislation.gov.uk/uksi/2009/2890/regulation/10'),
    ('Scotch Whisky Technical File (2019년 6월, 영국 정부 게시): 몰팅, 피트, 두 번 증류, 컷, 60~70%로 희석, 숙성의 세 가지 작용, 쓸 수 있는 통, 피니시, 캐러멜 E150a', 'https://assets.publishing.service.gov.uk/media/5fd36667e90e07662ed92c85/Scotch_Whisky_Technical_File_-_June_2019.pdf'),
    ('Scotch Whisky Association, Facts & Figures: 운영 중인 증류소 158곳(2026년 10월), 2025년 수출 53억 6천만 파운드, 숙성 중인 통 약 2,200만 개', 'https://scotch-whisky.org.uk/industry-insights/facts-figures/'),
    ('Scotch Whisky Association, 2025 export figures (2026.2.12): 70 cl 병으로 13억 4천만 병', 'https://scotch-whisky.org.uk/newsroom/2025-export-figures/'),
    ('Scotch Whisky Association, Distillery map: 스코틀랜드의 다섯 위스키 산지', 'https://scotch-whisky.org.uk/discover-scotch/distillery-map/'),
    ('Scotch Whisky Association, FAQs: 위스키는 병 속에서 더 익지 않음', 'https://scotch-whisky.org.uk/discover/faqs'),
    ('Irish Whiskey 제품 명세 (아일랜드 농림부, 2014, 영국 정부 게시): 팟 스틸의 곡물 비율, 세 번 증류, 3년, 700 L, 피트 없는 맥아', 'https://assets.publishing.service.gov.uk/media/5fd34980d3bf7f305ffa7ed2/irish-whiskey-spec.pdf'),
    ('Diageo malts.com, How to make whisky (2024.8.7): 워시 8~9%, 뉴메이크 약 70%, 발효 시간, 벗·혹스헤드·배럴 크기, 버번 통의 향', 'https://malts.com/en/articles/how-to-make-whisky'),
    ('Laphroaig, How to make whisky: 증류기 일곱 대, 첫 컷 45분, 가마 10~12시간, 메이커스 마크 통', 'https://laphroaig.com/how-to-make-whisky'),
    ('산토리, 라프로익 제조 과정: 맥아 페놀 40~45 ppm, 15%는 증류소에서 몰팅', 'https://www.suntory.co.jp/whisky/laphroaig/process/'),
    ('Bruichladdich, Octomore 16 시리즈 발표 (2025.9.2): 16.1은 101.4 ppm, 16.3은 189.5 ppm, 시리즈는 80 ppm 넘게', 'https://www.bevnet.com/pr/2025/09/02/bruichladdich-distillery-unveils-octomore-series-16'),
    ('Whisky Advocate, The most heavily peated whiskies (2017.6.20): 아드벡, 라가불린, 쿨 일라, 옥토모어 수치와 컷의 영향', 'https://whiskyadvocate.com/most-heavily-peated-whiskies-peatiest'),
    ('Whisky Advocate, What does PPM mean (2017.12.18): ppm은 원료의 수치, 탈리스커 10년, 아드벡 10년', 'https://whiskyadvocate.com/what-does-ppm-mean'),
    ('Whisky Magazine, Phenolic fancies (2010.4.23): ppm의 뜻, 당화와 증류에서 최대 60~80% 감소, 스프링뱅크 쪽의 말', 'https://www.whiskymag.com/articles/phenolic-fancies/'),
    ('Drinkhacker, Peat, phenols and ppm (2017.10.8): 분나하벤 약 2 ppm', 'https://drinkhacker.com/2017/10/08/peat-phenols-and-ppm-why-scotch-tastes-smoky/'),
    ('scotchwhisky.com Whiskypedia, Longrow: 최대 50 ppm', 'https://www.scotchwhisky.com/whiskypedia/2062/longrow/'),
    ('The Glenlivet, Whisky stills: 증류기 모양과 술의 무게, 구리와 황, 등불 모양 증류기', 'https://www.theglenlivet.com/en/our-community/articles/whisky-stills/'),
    ('Whisky Advocate, Why stills matter (2016.6.1): 글렌모렌지의 환류, 맥캘란의 증류기, 웜 텁과 셸 앤드 튜브', 'https://whiskyadvocate.com/why-stills-matter/'),
    ("Difford's Guide, Single malt Scotch whisky: 발효 시간의 구분, 증류, 1~3%의 증발", 'https://www.diffordsguide.com/g/1168/single-malt-scotch-whisky/fermentation'),
    ('The Glenlivet, Types of whisky casks: 통 크기(혹스헤드, 벗, 펀천, 쿼터 캐스크, 포트 파이프)', 'https://www.theglenlivet.com/en/our-community/articles/types-of-whisky-casks/'),
    ('Whisky Magazine, Sizing up casks (2013.6.7): 배럴, 혹스헤드, 벗, 펀천, 쿼터 캐스크', 'https://www.whiskymag.com/articles/sizing-up-casks/'),
    ('The Glenlivet, Angel\'s share: 스코틀랜드 해마다 약 2%, 처음 몇 해 3.5~4%', 'https://www.theglenlivet.com/en/our-community/articles/angels-share-meaning/'),
    ('Heaven Hill Distillery, The barrel: 53갤런, 차 3단계 40초와 ¼인치, 62.5%로 입통, 첫해 6%와 그 뒤 3%', 'https://heavenhilldistillery.com/barrel.php'),
    ('The Whiskey Wash, Whiskey science: angel\'s share (2016.6.1): 습도와 증발', 'https://thewhiskeywash.com/bourbon/whiskey-science-angels-share/'),
    ('Whisky Advocate, India whisky hotspot (2018.7.30): 한 달 최대 2%, 인도 싱글 몰트 숙성 기간', 'https://www.whiskyadvocate.com/india-whisky-hotspot/'),
    ('Whisky Magazine, Kavalan 20 years (2025.6.12, 카발란 협찬): 2005년 12월 개장, 스코틀랜드의 2~3배', 'https://whiskymag.com/articles/kavalan-celebrating-20-years-of-sub-tropical-single-malt-whisky/'),
    ('Alcohol Professor, Kavalan distillery (2019.1.23): 대만은 10% 넘게', 'https://alcoholprofessor.com/blog-posts/field-trips-kavalan-distillery-in-taiwan'),
    ('FINE+RARE, Kavalan: 약 8년에 정점, 스코틀랜드는 30년 가까이', 'https://www.frw.co.uk/editorial/kavalan-taiwans-first-whisky-distillery'),
    ('eCFR 27 CFR 5.143: 미국 위스키 정의(버번, 라이, 스트레이트, 콘 위스키)', 'https://www.ecfr.gov/current/title-27/chapter-I/subchapter-A/part-5/subpart-I/section-5.143'),
    ('27 CFR 5.88 (Cornell LII): 보틀드 인 본드 4년', 'https://www.law.cornell.edu/cfr/text/27/5.88'),
    ('Tenn. Code Ann. § 57-2-106 (Justia, 2019): 테네시 위스키, 단풍나무 숯 거름과 예외', 'https://law.justia.com/codes/tennessee/2019/title-57/chapter-2/section-57-2-106/'),
    ('Whisky Advocate, Charring and toasting (2018.6.6): 헤미셀룰로스와 리그닌, 차 단계, 우드포드 25초', 'https://whiskyadvocate.com/charring-toasting-wood-flavor/'),
    ('Tales of the Cocktail, Barrel char primer (2017.7.12): 차 1~4단계, 악어가죽, 와일드 터키', 'https://talesofthecocktail.org/what-you-need-know-about-barrel-char-primer-four-levels/'),
    ('Royal Society of Chemistry, A whisky tour (2008): 화이트 오크의 바닐린, 락톤, 숯층, 대부분 버번 통', 'https://rsc.org/images/Whisky_tcm18-138981.pdf'),
    ('Wanikawa & Sugimoto, Molecules 27(5):1672 (2022): 위스키의 황 화합물, 숯층과 구리', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC8911989'),
    ('Tarko 외, Molecules 28(2):620 (2023): 나무에서 녹아 나오는 성분, 토스트와 과이어콜·바닐린, 유럽 오크의 엘라지타닌', 'https://www.mdpi.com/1420-3049/28/2/620'),
    ('Independent Stave Company, Trial 4: 미국·유럽·프랑스 오크의 락톤 비교', 'https://www.iscbarrels.com/?p=22492'),
    ('Martínez-Gil 외, Molecules 25(6):1474 (2020): 오크 종류별 엘라지타닌', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC7146178'),
    ('House of Suntory, The story of Mizunara: 미즈나라의 역사와 성질, 야마자키 18년 미즈나라의 향, 15년', 'https://house.suntory.com/stories/the-mysteries-of-mizunara'),
    ('일본양주주조조합, Standards for Labeling Japanese Whisky (2021): 재패니즈 위스키 기준', 'https://www.yoshu.or.jp/files/libs/552/202303291555304944.pdf'),
    ('Impress Gourmet Watch (2025.3.27): 기준의 2024년 4월 본격 시행', 'https://gourmet.watch.impress.co.jp/docs/news/2001591.html'),
    ('e-Gov 의견 모집: 재패니즈 위스키 지리적 표시 지정안(국세청)', 'https://public-comment.e-gov.go.jp/pcm/download?seqNo=0000323245'),
    ('Vinetur (2026.12.7): 지리적 표시 안의 의견 접수 11월 30일 마감', 'https://www.vinetur.com/ja/20261207112741/japan-proposes-reserving-the-japanese-whisky-label-for-spirits-made-entirely-in-the-country.html'),
    ('Canada Food and Drug Regulations B.02.002, B.02.023: 700 L 이하 나무통에서 3년', 'https://laws.justice.gc.ca/eng/regulations/C.R.C.,_c._870/page-19.html'),
    ('주세법 별표, 주류의 종류별 세부 내용: 위스키의 정의', 'https://www.law.go.kr/LSW/flDownload.do?flSeq=136122141'),
    ('주세법 시행령 별표 3 (2022.2.15 개정): 나무통 1년 이상 저장', 'https://www.law.go.kr/LSW/flDownload.do?flSeq=138286211'),
    ('The Scotch Whisky Regulations 2009 제12조: 숙성·나이 표시', 'https://www.legislation.gov.uk/uksi/2009/2890/regulation/12'),
    ('eCFR 27 CFR 5.155: 종류의 변경(블렌딩 재료 2.5%, 스트레이트 위스키에 더하는 것)', 'https://www.ecfr.gov/current/title-27/chapter-I/subchapter-A/part-5/subpart-I/section-5.155'),
    ('酒税法第3条(위키북스, 조문 전재): 15호 위스키, 알코올 10% 조건', 'https://ja.wikibooks.org/wiki/%E9%85%92%E7%A8%8E%E6%B3%95%E7%AC%AC3%E6%9D%A1'),
    ('주세법 시행령 별표 1 (2024. 2. 29. 개정): 주류에 혼합하거나 첨가할 수 있는 주류 또는 재료', 'https://www.law.go.kr/LSW/flDownload.do?flSeq=159647705'),
    ('이투데이 (2024.3.7): 쓰리소사이어티스, 기원, 한국 기후와 숙성', 'https://www.etoday.co.kr/news/view/2337535'),
    ('한국경제 (2026.7.2): 김창수위스키 김포 증류소와 안동 제2증류소', 'https://www.hankyung.com/article/202607021636i'),
    ('Scotch Whisky Research Institute, 1979: 첫 스카치 위스키 플레이버 휠', 'https://swri.co.uk/timeline/1979-2'),
    ('Whisky Magazine, Tasting wheel (2017.3.31): 여덟 갈래의 휠과 찰스 맥린', 'https://www.whiskymag.com/articles/tasting-wheel/'),
    ('Natural Earth: 지도의 나라와 행정 구역 경계(퍼블릭 도메인)', 'https://www.naturalearthdata.com/'),
]

TOC = [('map', '한 잔까지', PC), ('grain', '곡물', GRAIN), ('peat', '피트', PEAT), ('still', '발효 · 증류', STILL), ('cask', '통', OAK),
       ('climate', '기후와 시간', CLIM), ('scotland', '스코틀랜드', '#B07A2A'), ('rules', '나라별 규칙', BOT), ('japan', '일본 위스키', '#3E6FA0'),
       ('kavalan', '카발란 솔리스트', '#B8243B'), ('wheel', '플레이버 휠', FERM),
       ('bottle', '병', BOT), ('next', '이어지는 이야기', INK)]


def build(home='../index.html', sul_href='../sul/index.html', beer_href='https://skda0228.github.io/beer/', wine_href='../wine/index.html', nihonshu_href=None, baijiu_href=None):
    search = ('위스키의 풍미. 욧빠라테 주제. 위스키의 향과 맛이 어디서 오는지: 곡물과 맥아, 피트와 페놀 ppm, 발효 시간, 증류기 모양과 구리, 증류 횟수와 컷, '
              '오크통(미국 화이트 오크, 유럽 오크, 미즈나라), 토스트와 차, 버번 통과 셰리 통, 통 크기, 천사의 몫과 기후, 스코틀랜드 다섯 산지 지도, '
              '스코틀랜드·아일랜드·미국·캐나다·일본·한국의 위스키 규칙, 플레이버 휠, 캐러멜 색소. 증류소 설명 창: 라프로익, 맥캘란, 오켄토션, 글렌킨치, 발베니, 글렌피딕, 글렌 그란트, 글렌파클라스 등. '
              '맥캘란 미들컷 16%. 특집: 재패니즈 위스키(야마자키, 하쿠슈, 히비키, 요이치, 미야기쿄, 다케츠루, 지치부, 마르스, 후지 고텐바, 2021년 표시 기준), 대만 카발란 솔리스트와 STR 통.')
    facts = [('7', '단계', '곡물에서 병까지'), ('158', '곳', '스코틀랜드 증류소(2026.10)'), ('700', 'L', '통의 상한'), ('3', '년', '스카치의 최소 숙성')]
    facts_h = ''.join(f'<div><dt>{a}<small>{b}</small></dt><dd>{c}</dd></div>' for a, b, c in facts)
    toc_h = ''.join(f'<a href="#{i}"><i style="--c:{c}"></i>{t}</a>' for i, t, c in TOC)
    _seen = {u for t, u in SOURCES}
    srcs = SOURCES + [x for x in wm.SOURCES if x[1] not in _seen]
    src_h = ''.join(f'<li><a href="{u}">{t}</a></li>' for t, u in srcs)
    src_sec = (f'<section class="sec" id="sources"><div class="sec-h"><span class="no">출처</span><h2>수치와 사실의 근거</h2></div>'
               f'<p class="sec-lead">법령, 정부 문서, 증류소와 업계 단체, 학술 자료를 우선. 위스키 전문지와 기사에서 가져온 수치는 본문에 매체 이름을 함께 표시. 출처끼리 다른 수치는 범위로 표시.</p>'
               f'<ol class="src">{src_h}</ol></section>')
    return f'''<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="utf-8">
<title>위스키의 풍미 — 욧빠라테</title>
<meta name="claude:search" content="{search}">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="description" content="{search}">
{FONTS}
<style>{BASE_CSS}{CSS}{wm.CSS}</style>
</head>
<body style="--pc:{PC};--ps:{PS};--pl:{PL};--mark:{MARK};--acc:{PC}">
<!-- 이 파일은 src/build.py가 생성. 내용은 src/whisky.py에서 수정. -->
<div class="sitebar"><div class="sitebar-in">
<a class="sb-home" href="{home}" title="욧빠라테 첫 화면으로"><i></i>SK YOPPALATTE LAB</a>
<div class="sb-right"><nav class="sb-nav" aria-label="바로가기"><a href="{sul_href}">술이란 무엇인가</a><a href="{beer_href}">맥주저장창고</a><a href="{wine_href}">와인의 세계</a><a href="index.html" aria-current="page">위스키의 풍미</a>{f'<a href="{nihonshu_href}">니혼슈·본격소주</a>' if nihonshu_href else ''}{f'<a href="{baijiu_href}">바이주</a>' if baijiu_href else ''}</nav>
<a class="sb-cmp" href="{home}"><span aria-hidden="true">←</span> <span class="yo" style="color:#C2452D">욧</span>빠라테</a></div>
</div></div>
<div class="wrap">
<header class="phero">
<div><p class="ph-kicker"><a href="{home}"><span class="yo" style="color:#C2452D">욧</span>빠라테</a> · 주제 04</p><h1><em>위스키</em>의 풍미</h1>
<p class="sub">같은 위스키라도 연기, 바닐라, 과일, 셰리의 향이 제각각. 그 향이 <b>곡물, 피트, 발효, 증류, 통, 기후와 시간, 병</b>의 어느 단계에서 오는지를 지도와 도표로 따라가는 페이지.</p></div>
<dl class="ph-facts">{facts_h}</dl>
</header>
<nav class="toc" aria-label="이 페이지 차례">{toc_h}</nav>
{body_html(home, sul_href, beer_href, wine_href)}
{src_sec}
<footer class="sitefoot"><span><b>SK YOPPALATTE LAB</b> 제작 · {STAMP} 작성</span>
<span>증류기·통·잔·지도는 직접 그린 그래픽(지도 경계는 Natural Earth). 어느 회사의 로고도 사용하지 않음.</span></footer>
</div>
{wm.symbols()}{wm.pop_templates()}{wm.POP_DIALOG}{wm.POP_JS}
</body>
</html>
'''


if __name__ == '__main__':
    import sys
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(HERE), 'whisky.html')
    html = build()
    open(out, 'w', encoding='utf-8').write(html)
    print(out, f'{len(html.encode()) / 1024:.1f} KB')
