"""욧빠라테의 그림: 병, 잔, 작은 그림(픽토), 페이지 머리의 풍경. 모두 직접 그린 SVG.
병은 갈래(몰트, 버번, 보르도 꼴…)의 일반적인 실루엣이고 특정 상표의 병이나 라벨을 옮기지 않음.
좌표를 미리 셈해 path로만 그리므로 id(그라데이션, clipPath)가 없음. 같은 그림을 한 쪽에 여러 번 놓아도 안전."""
import math

INK = '#2A2522'


# ── 색 ────────────────────────────────────────────────
def rgb(h):
    h = h.lstrip('#')
    return [int(h[i:i + 2], 16) for i in (0, 2, 4)]


def mix(a, b, t):
    """a에서 b로 t만큼."""
    A, B = rgb(a), rgb(b)
    return '#%02X%02X%02X' % tuple(round(x + (y - x) * t) for x, y in zip(A, B))


def lt(c, t=.3):
    return mix(c, '#FFFFFF', t)


def dk(c, t=.2):
    return mix(c, '#231A14', t)


def f(v):
    return ('%.1f' % v).rstrip('0').rstrip('.')


# ── 병 ────────────────────────────────────────────────
# (목 반폭, 목 위 y, 어깨 시작 y, 어깨 끝 y, 몸통 반폭, 바닥 반폭, 곡선 a, 곡선 b, 채운 높이 y, 마개 꼴)
SHAPES = {
    'malt':     (5.2, 16, 46, 60, 16.5, 16.5, .55, .35, 54, 'cork'),
    'malt2':    (5.6, 18, 42, 66, 18, 16.5, .75, .35, 54, 'cork'),
    'islay':    (5.6, 18, 47, 54, 17, 17, .85, .55, 52, 'cork'),
    'taper':    (5.2, 14, 40, 58, 18.5, 14.5, .55, .35, 50, 'cork'),
    'square':   (5.4, 18, 48, 55, 15, 15, 1, .7, 52, 'screw'),
    'round':    (5.6, 34, 58, 78, 23, 21, .5, .2, 68, 'cork'),
    'flask':    (6, 40, 62, 74, 23.5, 22, .8, .4, 70, 'cork'),
    'bourbon':  (6, 26, 52, 64, 19.5, 19.5, .7, .4, 60, 'screw'),
    'wax':      (6, 30, 56, 68, 20, 19, .7, .35, 64, 'wax'),
    'decanter': (5.6, 36, 56, 68, 21.5, 19.5, .85, .45, 64, 'ball'),
    'bordeaux': (4.6, 12, 48, 60, 14.6, 14.6, .7, .35, 35, 'foil'),
    'burgundy': (4.6, 12, 42, 82, 17, 17, .45, .45, 35, 'foil'),
    'champ':    (5, 12, 40, 84, 18, 17.5, .5, .4, 38, 'muselet'),
    'flute':    (4.4, 8, 36, 92, 13, 13, .5, .45, 31, 'foil'),
    'port':     (5.6, 18, 48, 60, 16.4, 16.4, .8, .45, 46, 'cork'),
    'half':     (4, 46, 74, 84, 11.4, 11.4, .7, .35, 68, 'foil'),
    'sake':     (5, 10, 40, 72, 16.5, 16.5, .5, .4, 36, 'screw'),
    'tokkuri':  (6, 60, 78, 104, 19, 15, .3, .1, 58, 'none'),
}


def prof(shape):
    """오른쪽 옆모습의 점들 (반폭, y). 위에서 아래로."""
    nw, yt, ys, ye, bw, bb, a, b, fill, cap = SHAPES[shape]
    P = [(nw, yt), (nw, ys)]
    h = ye - ys
    for i in range(1, 9):                      # 어깨: 3차 베지어를 미리 셈함
        t = i / 8
        x = (1 - t) ** 3 * nw + 3 * (1 - t) ** 2 * t * nw + 3 * (1 - t) * t * t * bw + t ** 3 * bw
        y = (1 - t) ** 3 * ys + 3 * (1 - t) ** 2 * t * (ys + h * a) + 3 * (1 - t) * t * t * (ye - h * b) + t ** 3 * ye
        P.append((x, y))
    P += [(bb, 141), (bb - 1.2, 144.6), (bb - 4, 146)]
    return P


def poly(P, cx, k=1.0, dx=0.0):
    L = [(cx - w * k + dx, y) for w, y in P]
    R = [(cx + w * k + dx, y) for w, y in reversed(P)]
    return 'M' + 'L'.join(f'{f(x)},{f(y)}' for x, y in L + R) + 'Z'


def below(P, y0):
    """y0 아래쪽만 남긴 옆모습."""
    out = []
    for (w0, a), (w1, b) in zip(P, P[1:]):
        if a <= y0 <= b and b > a:
            out.append((w0 + (w1 - w0) * (y0 - a) / (b - a), y0))
        if b > y0:
            out.append((w1, b))
    return out


def strip(P, cx, a, b, c, op):
    """옆모습을 따라 휘는 세로 띠. a, b는 반폭에 대한 비율(-1 왼쪽 끝, 1 오른쪽 끝). 그늘과 반사광에 사용."""
    L = [(cx + w * a, y) for w, y in P]
    R = [(cx + w * b, y) for w, y in reversed(P)]
    return '<path d="M' + 'L'.join(f'{f(x)},{f(y)}' for x, y in L + R) + f'Z" fill="{c}" opacity="{op}"/>'


def thin(P, n=2):
    """띠에 쓰는 점은 절반만(파일 크기)."""
    return P[:1] + P[1:-1][::n] + P[-1:]


def round_(P, cx, dark='#1C120C', hi=.5):
    """둥근 유리의 명암: 양끝은 어둡고 왼쪽에 긴 반사광, 오른쪽 끝에 되비친 빛."""
    Q = thin(P)
    return (strip(Q, cx, .3, 1, dark, .1) + strip(Q, cx, .56, 1, dark, .12) + strip(Q, cx, .78, 1, dark, .14)
            + strip(Q, cx, -1, -.8, dark, .16) + strip(Q, cx, -1, -.9, dark, .12)
            + strip(Q, cx, -.74, -.34, '#FFFFFF', f(hi * .4) if hi * .4 >= .1 else .1) + strip(Q, cx, -.66, -.5, '#FFFFFF', hi) + strip(Q, cx, .84, .9, '#FFFFFF', .28))


def bottle(shape='malt', liquid='#C9822F', cap='#3B2F28', label='#FBF6EA', mark='', accent=None, glass='#EAF0EC', cx=30):
    """60 x 150 안에 선 병 하나(그룹 안쪽 내용만). mark: 라벨에 적는 짧은 글(숙성 연수 등)."""
    nw, yt, ys, ye, bw, bb, a, b, fill, ck = SHAPES[shape]
    P = prof(shape)
    accent = accent or dk(liquid, .15)
    clear = fill > ys                                   # 투명한 병: 유리 두께가 보임. 나머지는 병 자체가 색유리
    if clear:
        B = [(w * .9, min(y, 141.5)) for w, y in below(P, fill)]
        r = B[0][0]
        o = [f'<path d="{poly(P, cx)}" fill="{mix(glass, liquid, .1)}"/>', f'<path d="{poly(P, cx)}" fill="none" stroke="{mix(dk(glass, .3), liquid, .25)}" stroke-width=".8"/>',
             f'<path d="{poly(B, cx)}" fill="{liquid}"/>', f'<ellipse cx="{cx}" cy="{f(B[0][1])}" rx="{f(r)}" ry="{f(r * .13)}" fill="{lt(liquid, .32)}"/>',
             strip(thin(B), cx, -.45, .5, lt(liquid, .5), .22)]
    else:
        o = [f'<path d="{poly(P, cx)}" fill="{liquid}"/>', strip(thin(P), cx, -.5, .35, lt(liquid, .45), .2)]
    o.append(round_(P, cx, hi=.5 if clear else .42))
    o.append(f'<path d="M{f(cx - bb + 3)},144.4H{f(cx + bb - 3)}" stroke="#fff" stroke-width=".9" stroke-linecap="round" opacity=".45"/>')
    # 라벨: 병을 따라 살짝 휜 종이
    if label:
        lw = min(bw, bb) * (.9 if shape not in ('square', 'flask') else .82)
        top = max(ye + 12, 84)
        lh = 141 - top - 9
        x, y, w = cx - lw, top, lw * 2
        paper = lambda x0, x1, c, op='': f'<path d="M{f(x0)},{f(y)}Q{f((x0 + x1) / 2)},{f(y + 1.6 * (x1 - x0) / w)} {f(x1)},{f(y)}V{f(y + lh)}Q{f((x0 + x1) / 2)},{f(y + lh + 1.6 * (x1 - x0) / w)} {f(x0)},{f(y + lh)}Z" fill="{c}"{op}/>'
        arc = lambda dy, sw, op, k=.0: f'<path d="M{f(x + w * k)},{f(y + dy)}Q{cx},{f(y + dy + 1.6)} {f(x + w * (1 - k))},{f(y + dy)}" stroke="{accent}" stroke-width="{sw}" fill="none" opacity="{op}"/>'
        o += [paper(x, x + w, label), arc(2.8, 1.5, .85), arc(5, .5, .6), arc(lh - 2.8, .7, .6)]
        if mark:
            fs = 13 if len(mark) < 3 else 9.5
            o.append(f'<text x="{cx}" y="{f(top + lh / 2 + fs * .36 + 2.2)}" font-size="{fs}" font-weight="600" fill="{dk(accent, .3)}" text-anchor="middle" class="sf">{mark}</text>')
        else:
            m = y + lh * .42
            q = min(4.6, lh * .13)
            o.append(f'<circle cx="{cx}" cy="{f(m)}" r="{f(q)}" fill="{accent}" opacity=".8"/><circle cx="{cx}" cy="{f(m)}" r="{f(q * .62)}" fill="none" stroke="{label}" stroke-width=".7"/>')
            m += q + lh * .13
            o.append(f'<path d="M{f(cx - lw * .56)},{f(m)}H{f(cx + lw * .56)}" stroke="{dk(accent, .35)}" stroke-width="1.5" stroke-linecap="round" opacity=".75"/><path d="M{f(cx - lw * .34)},{f(m + 4)}H{f(cx + lw * .34)}" stroke="{accent}" stroke-width=".9" stroke-linecap="round" opacity=".6"/>')
        o += [paper(x + w * .68, x + w, '#4A3626', ' opacity=".08"'), paper(x + w * .86, x + w, '#4A3626', ' opacity=".1"'), paper(x, x + w * .1, '#4A3626', ' opacity=".09"')]
    # 마개
    tube = lambda x0, w, y0, h, c, r=1.4: (f'<rect x="{f(x0)}" y="{f(y0)}" width="{f(w)}" height="{f(h)}" rx="{r}" fill="{c}"/><rect x="{f(x0 + w * .66)}" y="{f(y0)}" width="{f(w * .34)}" height="{f(h)}" rx="{r}" fill="#1C120C" opacity=".24"/>'
                                           f'<rect x="{f(x0 + w * .18)}" y="{f(y0 + .8)}" width="{f(w * .16)}" height="{f(h - 1.6)}" rx=".6" fill="#fff" opacity=".38"/>')
    if ck == 'cork':
        o.append(tube(cx - nw * .8, nw * 1.6, yt - 1, 9, '#D3AE7C', .6) + f'<rect x="{f(cx - nw - .7)}" y="{yt + .4}" width="{f(nw * 2 + 1.4)}" height="3.4" rx="1.5" fill="{lt(glass, .3)}" stroke="{dk(glass, .3)}" stroke-width=".5" opacity=".85"/>'
                 + tube(cx - nw - 1.4, nw * 2 + 2.8, yt - 9, 8.6, cap, 1.8))
    elif ck == 'screw':
        o.append(tube(cx - nw - .7, nw * 2 + 1.4, yt - 5, 13, cap) + f'<path d="M{f(cx - nw - .5)},{yt + 5.4}h{f(nw * 2 + 1)}" stroke="#fff" stroke-width=".6" opacity=".45"/>')
    elif ck == 'wax':
        w = nw + .8
        o.append(f'<path d="M{f(cx - w)},{yt - 6}h{f(2 * w)}v14q-1,5 -2.4,1 q-1.2,-3 -2.4,3 q-1.4,5 -2.8,-1 q-1.2,-4 -2.6,2 q-1.4,3 -{f(2 * w - 10.2)},-5 z" fill="{cap}"/><path d="M{f(cx - w * .55)},{yt - 4}v11" stroke="#fff" stroke-width="1.5" stroke-linecap="round" opacity=".45"/><path d="M{f(cx + w * .4)},{yt - 6}h{f(w * .6)}v13h-{f(w * .6)}z" fill="#1C120C" opacity=".2"/>')
    elif ck == 'ball':
        c = lt(liquid, .55)
        o.append(f'<circle cx="{cx}" cy="{yt - 9}" r="7" fill="{c}" stroke="{dk(c, .3)}" stroke-width=".6"/><path d="M{cx + 1},{yt - 15.6}a7,7 0 0 1 0,13.2q6,-6 0,-13.2z" fill="#1C120C" opacity=".2"/><path d="M{cx - 4.2},{yt - 10}q.4,-3.600 3.600,-4.200" fill="none" stroke="#fff" stroke-width="1.6" stroke-linecap="round" opacity=".9"/>' + tube(cx - nw - .8, 2 * nw + 1.6, yt - 3, 6, cap, 1))
    elif ck in ('foil', 'muselet'):
        e = yt + (24 if ck == 'foil' else 30)
        Q = [(w + .5, y) for w, y in P if y < e]
        Q.append((Q[-1][0] + (0 if e <= ys else (e - ys) * .06), e))
        o.append(f'<path d="{poly(Q, cx)}" fill="{cap}"/>' + strip(Q, cx, .35, 1, '#1C120C', .2) + strip(Q, cx, .72, 1, '#1C120C', .16) + strip(Q, cx, -1, -.8, '#1C120C', .16) + strip(Q, cx, -.62, -.28, '#FFFFFF', .42))
        if ck == 'muselet':
            o.append(f'<path d="M{f(cx - nw - 1.6)},{yt + 2}q0,-8 {f(nw + 1.6)},-8 q{f(nw + 1.6)},0 {f(nw + 1.6)},8 z" fill="{lt(cap, .2)}"/><path d="M{f(cx - nw - .8)},{yt + 3}l{f(nw * 2 + 1.6)},7M{f(cx + nw + .8)},{yt + 3}l-{f(nw * 2 + 1.6)},7" stroke="{dk(cap, .35)}" stroke-width=".5" opacity=".7"/>')
        else:
            o.append(tube(cx - nw - 1, 2 * nw + 2, yt, 3.2, dk(cap, .12), 1))
    return ''.join(o)


def bottle_svg(cls='bt', **k):
    return f'<svg class="{cls}" viewBox="4 2 52 146" aria-hidden="true">{bottle(**k)}</svg>'


def at(x, y, s, inner):
    """그림 조각을 (x, y)에 s배로."""
    return f'<g transform="translate({f(x)},{f(y)}) scale({f(s) if s >= 1 else "%.3g" % s})">{inner}</g>'


def stand(x, base, h, **k):
    """바닥선 base 위에 높이 h로 병을 세움."""
    s = h / 146
    return at(x - 30 * s, base - 146 * s, s, bottle(**k))


# ── 잔. 모두 60 x 80, 바닥 y=78 ─────────────────────────
def curve(pts, n=4):
    """점들을 지나는 부드러운 옆모습."""
    P = [pts[0]] + list(pts) + [pts[-1]]
    out = []
    for i in range(1, len(P) - 2):
        p0, p1, p2, p3 = P[i - 1:i + 3]
        for j in range(n):
            t = j / n
            out.append(tuple(.5 * (2 * p1[k] + (p2[k] - p0[k]) * t + (2 * p0[k] - 5 * p1[k] + 4 * p2[k] - p3[k]) * t * t + (3 * p1[k] - p0[k] - 3 * p2[k] + p3[k]) * t ** 3) for k in (0, 1)))
    return out + [pts[-1]]


# 이름: (옆모습 (반폭, y), 술이 차는 y, 받침 반폭(없으면 0))
CUPS = {
    'tulip':   (curve([(8.4, 16), (9.4, 24), (12.4, 34), (14.4, 43), (13.8, 51), (9.6, 58), (2, 62)]), 42, 11),
    'wine':    (curve([(12.4, 5), (14.6, 14), (15.6, 23), (14.4, 32), (9.8, 39), (1.6, 43)]), 23, 12.5),
    'champ':   (curve([(6, 2), (7.3, 12), (7.8, 24), (6.6, 36), (1.4, 48)]), 12, 10),
    'snifter': (curve([(9.4, 20), (13.6, 29), (17, 39), (17.2, 47), (13.6, 54.5), (2.4, 60)]), 43, 11.5),
    'martini': ([(24, 16), (1.3, 44)], 21, 12),
    'glencairn': (curve([(9.2, 17), (9.8, 27), (12.2, 38), (15.2, 48), (15.4, 56), (11.6, 64), (4.6, 68.500)]), 53, 9.5),
    'rocks':   ([(18.6, 36), (18, 56), (17, 77.6)], 54, 0),
    'tall':    ([(14, 8), (13.2, 44), (12.2, 77.6)], 18, 0),
    'shot':    ([(11.4, 46), (10.4, 62), (9.2, 77.6)], 52, 0),
}


def cup(kind='rocks', liquid='#C9822F'):
    e, L, cx = '#A7B5B8', liquid, 30
    if kind in CUPS:
        P, y0, foot = CUPS[kind]
        w0, yt = P[0]
        ry = lambda w: w * .15
        B = [(w * .93, y) for w, y in below(P, y0)]
        if not foot:                                                # 두꺼운 유리 바닥
            B = [(w, y) for w, y in B if y < 70] + [(P[-1][0] * .9, 72)]
        r = B[0][0]
        o = [f'<path d="{poly(P, cx)}" fill="#fff" opacity=".5"/>', f'<ellipse cx="{cx}" cy="{f(yt)}" rx="{f(w0)}" ry="{f(ry(w0))}" fill="#fff" opacity=".55" stroke="{e}" stroke-width=".8"/>',
             f'<path d="{poly(B, cx)}" fill="{L}"/>', f'<ellipse cx="{cx}" cy="{f(B[-1][1])}" rx="{f(B[-1][0])}" ry="{f(ry(B[-1][0]))}" fill="{L}"/>' if not foot else '',
             strip(B, cx, -.4, .4, lt(L, .55), .25), strip(B, cx, .5, 1, dk(L, .5), .2), strip(B, cx, .78, 1, dk(L, .5), .18), strip(B, cx, -1, -.84, dk(L, .5), .22),
             f'<ellipse cx="{cx}" cy="{f(y0)}" rx="{f(r)}" ry="{f(ry(r))}" fill="{lt(L, .3)}" stroke="{mix(L, dk(L, .4), .35)}" stroke-width=".4"/>']
        if kind in ('rocks', 'tall'):
            ys = (56, 60) if kind == 'rocks' else (24, 42)
            ice = lambda x, y, s, t: f'<g transform="translate({x},{y}) rotate({t}) scale({s})"><path d="M-5,-5h10v10h-10z" fill="#fff" opacity=".5"/><path d="M-5,-5l2.400,-2.400h10l-2.400,2.400z" fill="#fff" opacity=".8"/><path d="M5,-5l2.400,-2.400v10l-2.400,2.400z" fill="#fff" opacity=".32"/></g>'
            o.append(ice(23, ys[0], .95, -12) + ice(35, ys[1], .9, 14))
        if kind == 'champ':
            o.append(''.join(f'<circle cx="{x}" cy="{y}" r="{q}" fill="#fff" opacity=".85"/>' for x, y, q in ((30, 41, .6), (29.4, 36, .7), (30.6, 31, .7), (29.6, 26, .8), (30.4, 21, .9), (32.4, 28, .6), (27.4, 23, .6), (33, 18, .7))))
        if kind == 'martini':
            o.append('<path d="M20,13.500L40,27" stroke="#B08A4E" stroke-width="1"/><ellipse cx="31" cy="21" rx="4" ry="3.200" fill="#8FA35B" transform="rotate(34 31 21)"/><circle cx="33.200" cy="22.600" r="1" fill="#C2452D"/><path d="M28.600,19.400q1,-1.200 2.400,-1" stroke="#fff" stroke-width=".7" fill="none" opacity=".8"/>')
        o.append(f'<path d="{poly(P, cx)}" fill="none" stroke="{e}" stroke-width=".9" stroke-linejoin="round"/>')
        T = thin(P) if len(P) > 6 else P
        o.append(strip(T, cx, -.78, -.52, '#FFFFFF', .5) + strip(T, cx, -.72, -.62, '#FFFFFF', .5) + strip(T, cx, .8, .88, '#FFFFFF', .5))
        yb = P[-1][1]
        if kind == 'glencairn':                                     # 짧고 두꺼운 받침
            o.append(f'<path d="M{cx - 4.6},{f(yb - .6)}Q{cx - 4},72 {f(cx - foot)},75.400L{f(cx - foot)},77H{f(cx + foot)}L{f(cx + foot)},75.400Q{cx + 4},72 {cx + 4.6},{f(yb - .6)}Z" fill="#E6EDEE" stroke="{e}" stroke-width=".7"/>'
                     f'<path d="M{cx - 3},{f(yb + 1)}Q{cx - 3},73 {cx - 6},75.400" stroke="#fff" stroke-width="1.1" fill="none"/>')
        elif foot:
            o.append(f'<path d="M{cx - 1.5},{f(yb - 1)}Q{cx - 1.1},{f(yb + 12)} {cx - 1.3},{72}Q{cx - 2},75 {f(cx - foot)},76.400H{f(cx + foot)}Q{cx + 2},75 {cx + 1.3},72Q{cx + 1.1},{f(yb + 12)} {cx + 1.5},{f(yb - 1)}Z" fill="#E6EDEE" stroke="{e}" stroke-width=".6"/>'
                     f'<ellipse cx="{cx}" cy="76.400" rx="{foot}" ry="1.700" fill="#EEF3F3" stroke="{e}" stroke-width=".7"/><path d="M{f(cx - foot * .6)},76.200q{f(foot * .3)},-.7 {f(foot * .7)},-.7" stroke="#fff" stroke-width=".9" fill="none"/><path d="M{cx - .4},{f(yb + 2)}V72" stroke="#fff" stroke-width=".8"/>')
        else:
            w = P[-1][0]
            o.append(f'<path d="M{f(cx - w * .8)},75.600Q{cx},77.800 {f(cx + w * .8)},75.600" stroke="{e}" stroke-width=".8" fill="none"/><path d="M{f(cx - w * .7)},73.800Q{cx},75.600 {f(cx + w * .3)},74.600" stroke="#fff" stroke-width="1.1" fill="none" opacity=".9"/>')
        return ''.join(o)
    ware = lambda P, c, d: (f'<path d="{poly(P, cx)}" fill="{c}"/>' + strip(P, cx, .3, 1, d, .13) + strip(P, cx, .62, 1, d, .16) + strip(P, cx, -1, -.84, d, .13) + strip(P, cx, -.66, -.4, '#FFFFFF', .55))
    if kind == 'ochoko':
        P = curve([(15.6, 50), (15, 58), (12.4, 67), (8, 74)])
        return ('<path d="M22,73h16l1,4.600h-18z" fill="#DAD3C4"/><path d="M33,73h5l1,4.600h-7z" fill="#5A4A38" opacity=".15"/>' + ware(P, '#F7F4ED', '#5A4A38')
                + f'<ellipse cx="30" cy="50" rx="15.600" ry="3.600" fill="#FDFBF7" stroke="#CFC7B6" stroke-width=".7"/><ellipse cx="30" cy="50.600" rx="13.600" ry="2.700" fill="{L}"/><ellipse cx="30" cy="50.600" rx="5" ry="1" fill="none" stroke="#4F7396" stroke-width="1"/><path d="M15,57Q30,62 45,57" stroke="#4F7396" stroke-width="1.100" fill="none" opacity=".75"/>')
    if kind == 'bowl':
        P = curve([(22, 48), (21, 57), (16.6, 68), (9, 75)])
        return ('<path d="M21,74h18l1,3.800h-20z" fill="#B29468"/>' + ware(P, '#D6BE96', '#4A3420') + f'<ellipse cx="30" cy="48" rx="22" ry="5" fill="#E6D3B0" stroke="#BDA377" stroke-width=".8"/><ellipse cx="30" cy="48.800" rx="19.600" ry="3.900" fill="{L}"/><path d="M16,48q6,-2.600 14,-2.600" stroke="#fff" stroke-width="1" fill="none" opacity=".8"/>')
    # 맥주잔
    P = [(15.6, 22), (15.2, 50), (14.8, 77.6)]
    B = [(14, 25), (13.6, 50), (13.2, 73.6)]
    foam = '<path d="M12.600,27q-4.600,-1 -3.600,-6.400q.6,-5 6,-4.800q1.600,-5.400 7.400,-4.200q3.800,-4.400 9,-1.600q5,-2.200 7.800,2q6,-.4 6.400,5.200q3,3.800 -.4,7.200q-1.600,3 -5.600,2.400q-2.400,3.200 -6,1.200q-2.800,3 -6.600,.6q-3.400,2.600 -6.600,-.2q-3.600,1.600 -7.800,-1.400z"'
    return (f'<path d="M44,34h5q6.500,0 6.500,7v15q0,7 -6.500,7h-5" fill="none" stroke="{e}" stroke-width="5"/><path d="M44,34h5q6.500,0 6.500,7v15q0,7 -6.500,7h-5" fill="none" stroke="#F1F5F5" stroke-width="3.200"/><path d="M45,33h4q7.600,0 7.600,8" fill="none" stroke="#fff" stroke-width="1"/>'
            f'<path d="{poly(P, cx)}" fill="#EDF2F2" stroke="{e}" stroke-width=".9"/><path d="{poly(B, cx)}" fill="{L}"/>' + strip(B, cx, -.3, .3, lt(L, .55), .3) + strip(B, cx, .45, 1, dk(L, .5), .16) + strip(B, cx, .76, 1, dk(L, .5), .16) + strip(B, cx, -1, -.84, dk(L, .5), .2)
            + ''.join(f'<path d="M{x},33V70" stroke="{dk(L, .3)}" stroke-width=".9" opacity=".3"/><path d="M{x + 1.3},33V70" stroke="#fff" stroke-width="1.3" opacity=".35"/>' for x in (21.5, 27, 32.5, 38))
            + ''.join(f'<circle cx="{x}" cy="{y}" r="{q}" fill="#fff" opacity=".7"/>' for x, y, q in ((25, 62, .8), (30, 54, .7), (35, 64, .8), (24, 46, .7), (36, 45, .8), (30, 40, .8))) + strip(P, cx, -.78, -.6, '#FFFFFF', .6)
            + foam + ' fill="#FFFCF3" stroke="#E2D8BF" stroke-width=".8"/><path d="M14,24q4,2.600 8,.6q4,2.600 8,.2q4,2.200 8,.2q4,1.400 6.600,-1.400" fill="none" stroke="#D9CBA6" stroke-width="1" opacity=".55"/><circle cx="19" cy="17.500" r="1.300" fill="#fff" stroke="#E6DDC6" stroke-width=".5"/><circle cx="32" cy="14.500" r="1.500" fill="#fff" stroke="#E6DDC6" stroke-width=".5"/><circle cx="40" cy="19" r="1.100" fill="#fff" stroke="#E6DDC6" stroke-width=".5"/>')


def can(x, base, h):
    s = h / 78
    return at(x - 30 * s, base - 78 * s, s, '<path d="M18,14L15,20V70L18,77H42L45,70V20L42,14Z" fill="#D5DEE3"/><path d="M32,14H42L45,20V70L42,77H32Z" fill="#B3C1C9" opacity=".7"/><ellipse cx="30" cy="14" rx="12" ry="2.600" fill="#EEF2F4"/><rect x="15" y="30" width="30" height="28" fill="#E3A93C"/><rect x="22" y="37" width="16" height="13" rx="3" fill="#FBF3DF"/>')


def tokkuri(x, base, h):
    s = h / 78
    return at(x - 30 * s, base - 78 * s, s, '<path d="M14,22H28Q28,34 33,42Q38,52 36,64Q34,77 21,77T6,64Q4,52 9,42Q14,34 14,22Z" fill="#E9E2D2"/><path d="M21,22H28Q28,34 33,42Q38,52 36,64Q34,77 21,77Z" fill="#CFC4AC" opacity=".6"/><ellipse cx="21" cy="22" rx="8.500" ry="2.400" fill="#D8CDB6"/><path d="M42,62H58L55,77H45Z" fill="#F4EFE4" stroke="#CFC4AC" stroke-width="1.200"/>')


def cup_at(x, base, h, kind, liquid):
    s = h / 78
    return at(x - 30 * s, base - 78 * s, s, cup(kind, liquid))


# ── 풍경의 재료 ─────────────────────────────────────────
W, H = 1200, 420
BAND = [False]                                       # 페이지 머리의 얇은 띠를 그리는 동안만 True


def flat(y, k=.34, y0=252):
    """얇은 띠에서는 먼 산과 해를 낮춤. 앞쪽 물건이 놓인 땅(y0 아래)은 그대로."""
    return y0 - (y0 - y) * k if BAND[0] and y < y0 else y


def far(ys, x0, x1):
    """띠는 가로로 되풀이하는 그림. 땅과 산은 좌우로 거울처럼 이어 이음매를 없앰."""
    if not BAND[0]:
        return ys, x0, x1
    ys = [flat(y) for y in ys]
    return (ys[::-1][:-1] + ys + ys[::-1][1:], -W, 2 * W) if (x0, x1) == (0, W) else (ys, x0, x1)


def ridge(ys, c, x0=0, x1=W, to=H, op=None):
    """높이 목록을 부드럽게 이은 능선."""
    ys, x0, x1 = far(ys, x0, x1)
    n = len(ys)
    X = [x0 + (x1 - x0) * i / (n - 1) for i in range(n)]
    d = [f'M{f(x0)},{f(to)}L{f(X[0])},{f(ys[0])}']
    for i in range(n - 1):
        m = (X[i] + X[i + 1]) / 2
        d.append(f'C{f(m)},{f(ys[i])} {f(m)},{f(ys[i + 1])} {f(X[i + 1])},{f(ys[i + 1])}')
    return f'<path d="{"".join(d)}L{f(x1)},{f(to)}Z" fill="{c}"{f" opacity={chr(34)}{op}{chr(34)}" if op else ""}/>'


def rowline(ys, c, w=5, dash='7 9', x0=0, x1=W, op=1):
    """능선을 따라가는 점선: 포도나무 줄, 밭고랑."""
    ys, x0, x1 = far(ys, x0, x1)
    n = len(ys)
    X = [x0 + (x1 - x0) * i / (n - 1) for i in range(n)]
    d = [f'M{f(X[0])},{f(ys[0])}']
    for i in range(n - 1):
        m = (X[i] + X[i + 1]) / 2
        d.append(f'C{f(m)},{f(ys[i])} {f(m)},{f(ys[i + 1])} {f(X[i + 1])},{f(ys[i + 1])}')
    da = f' stroke-dasharray="{dash}"' if dash else ''
    return f'<path d="{"".join(d)}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round"{da} opacity="{op}"/>'


def rows(ys, c, n=5, dy=18, grow=1.12, w=5, dash='7 9', x0=0, x1=W, op=1):
    o, off, ww, st = [], 0, w, dy
    for _ in range(n):
        o.append(rowline([y + off for y in ys], c, f(ww), dash, x0, x1, op))
        off += st
        st *= grow
        ww *= grow
    return ''.join(o)


def peaks(pts, c, light=None, snow=None, base=H):
    """뾰족한 산들. pts: (x, y, 반폭). 왼쪽 면이 밝음."""
    o = []
    if BAND[0]:
        pts = [(q, flat(y), w) for x, y, w in pts for q in ((x, -x, 2 * W - x) if x < W else (x,))]
    for x, y, w in pts:
        o.append(f'<path d="M{f(x - w)},{base}L{f(x)},{f(y)}L{f(x + w)},{base}Z" fill="{c}"/>')
        o.append(f'<path d="M{f(x - w)},{base}L{f(x)},{f(y)}L{f(x + w * .1)},{f(y + (base - y) * .42)}L{f(x - w * .16)},{base}Z" fill="{light or lt(c, .22)}"/>')
        if snow:
            h = (base - y) * .26
            k = w * h / (base - y)
            o.append(f'<path d="M{f(x)},{f(y)}L{f(x + k)},{f(y + h)}l{f(-k * .45)},{f(-h * .22)}l{f(-k * .35)},{f(h * .34)}l{f(-k * .4)},{f(-h * .3)}l{f(-k * .4)},{f(h * .18)}Z" fill="{snow}"/>')
    return ''.join(o)


def sun(x, y, r, c, halo=True):
    if BAND[0]:
        y, r = flat(y) + 6, r * .62
    return (f'<circle cx="{x}" cy="{y}" r="{r * 1.55:.0f}" fill="{c}" opacity=".18"/>' if halo else '') + f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>'


def cloud(x, y, s=1, c='#fff', op=.8):
    if BAND[0]:
        y, s = flat(y), s * .62
    return f'<path d="M{f(x)},{f(y)}h{f(120 * s)}q{f(14 * s)},{f(-1 * s)} {f(10 * s)},{f(-13 * s)}q{f(-6 * s)},{f(-10 * s)} {f(-22 * s)},{f(-7 * s)}q{f(-10 * s)},{f(-22 * s)} {f(-36 * s)},{f(-14 * s)}q{f(-20 * s)},{f(-14 * s)} {f(-36 * s)},{f(8 * s)}q{f(-26 * s)},{f(-4 * s)} {f(-30 * s)},{f(12 * s)}q{f(-14 * s)},{f(2 * s)} {f(-6 * s)},{f(14 * s)}z" fill="{c}" opacity="{op}"/>'


def sea(y, c, x0=0, x1=W, n=5, to=H, wave='#fff'):
    if BAND[0] and (x0, x1) == (0, W):
        x0, x1 = -W, 2 * W
    o = [f'<rect x="{x0}" y="{y}" width="{x1 - x0}" height="{to - y}" fill="{c}"/>']
    for i in range(n):
        yy = y + 9 + i * i * 4 + i * 7
        if yy < to:
            o.append(f'<path d="M{x0 + (i * 137) % 90},{f(yy)}H{x1}" stroke="{wave}" stroke-width="{f(1.2 + i * .4)}" stroke-linecap="round" stroke-dasharray="{40 + i * 14} {90 + (i * 53) % 70} {16 + i * 6} {60 + (i * 31) % 50}" opacity=".55"/>')
    return ''.join(o)


def cask_end(x, y, r, c='#B07A45'):
    o = [f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(r)}" fill="{dk(c, .28)}"/><circle cx="{f(x)}" cy="{f(y)}" r="{f(r * .9)}" fill="{mix(c, "#6B7076", .55)}"/><circle cx="{f(x)}" cy="{f(y)}" r="{f(r * .8)}" fill="{lt(c, .14)}"/>']
    for k in (-.5, -.17, .17, .5):
        hh = r * .8 * math.sqrt(1 - k * k * 1.5625) if abs(k) < .8 else 0
        o.append(f'<path d="M{f(x + r * k)},{f(y - hh)}V{f(y + hh)}" stroke="{dk(c, .22)}" stroke-width="{f(max(1, r * .035))}"/>')
    o.append(f'<circle cx="{f(x)}" cy="{f(y + r * .42)}" r="{f(r * .07)}" fill="{dk(c, .45)}"/>')
    return ''.join(o)


def casks(x, base, r, layout=(3, 2, 1), c='#B07A45'):
    """쌓아 둔 통. x는 맨 아래 줄의 왼쪽 끝."""
    o = []
    for i, n in enumerate(layout):
        yy = base - r - i * r * 1.74
        for j in range(n):
            o.append(cask_end(x + r + i * r + j * 2 * r, yy, r * .985, c))
    return ''.join(o)


def cask_side(x, base, w, h, c='#B07A45'):
    y = base - h
    b = h * .13
    o = [f'<path d="M{f(x)},{f(y + b)}Q{f(x + w / 2)},{f(y - b)} {f(x + w)},{f(y + b)}V{f(base - b)}Q{f(x + w / 2)},{f(base + b)} {f(x)},{f(base - b)}Z" fill="{c}"/>']
    for k in (.26, .5, .74):
        yy = y + h * k
        o.append(f'<path d="M{f(x)},{f(yy)}Q{f(x + w / 2)},{f(yy + (k - .5) * h * .3)} {f(x + w)},{f(yy)}" fill="none" stroke="{dk(c, .22)}" stroke-width="1.4"/>')
    for k in (.1, .28, .72, .9):
        o.append(f'<path d="M{f(x + w * k)},{f(y + b * (1 - min(k, 1 - k) * 3.2))}V{f(base - b * (1 - min(k, 1 - k) * 3.2))}" stroke="{mix(c, "#5C6066", .7)}" stroke-width="{f(w * .045)}"/>')
    o.append(f'<path d="M{f(x)},{f(base - h * .3)}Q{f(x + w / 2)},{f(base - h * .22)} {f(x + w)},{f(base - h * .3)}V{f(base - b)}Q{f(x + w / 2)},{f(base + b)} {f(x)},{f(base - b)}Z" fill="{dk(c, .5)}" opacity=".2"/>')
    return ''.join(o)


COPPER = '#C9824E'


def still(x, base, s=1.0, c=COPPER, flip=False, neck=1.0):
    """단식 증류기. 가운데 x, 바닥 base. s=1이면 높이 약 200."""
    n = 92 * neck
    body = (f'<path d="M-58,0Q-66,-8 -62,-26Q-52,-72 -20,-84Q-12,-92 -10,-{f(96 + n * .5)}L-7,-{f(100 + n)}H7L10,-{f(96 + n * .5)}Q12,-92 20,-84Q52,-72 62,-26Q66,-8 58,0Z" fill="{c}"/>'
            f'<path d="M58,0Q66,-8 62,-26Q52,-72 20,-84Q12,-92 10,-{f(96 + n * .5)}L7,-{f(100 + n)}H1Q4,-90 10,-80Q36,-50 28,0Z" fill="{dk(c, .3)}" opacity=".5"/>'
            f'<path d="M-46,-14Q-44,-46 -22,-66" fill="none" stroke="{lt(c, .62)}" stroke-width="6" stroke-linecap="round" opacity=".85"/>'
            f'<path d="M-3,-{f(102 + n)}Q0,-{f(116 + n)} 16,-{f(114 + n)}L104,-{f(92 + n * .92)}Q114,-{f(90 + n * .9)} 114,-{f(78 + n * .85)}V-40" fill="none" stroke="{c}" stroke-width="11" stroke-linejoin="round" stroke-linecap="round"/>'
            f'<path d="M6,-{f(117 + n)}L106,-{f(94 + n * .92)}" stroke="{lt(c, .55)}" stroke-width="2.4" stroke-linecap="round" opacity=".8"/>'
            f'<rect x="98" y="-46" width="32" height="46" rx="4" fill="{mix(c, "#7A8288", .6)}"/><rect x="98" y="-46" width="10" height="46" rx="4" fill="#fff" opacity=".2"/>'
            f'<rect x="-64" y="-5" width="128" height="7" rx="3" fill="{dk(c, .45)}"/><circle cx="0" cy="-40" r="9" fill="{dk(c, .22)}"/><circle cx="0" cy="-40" r="5.500" fill="{lt(c, .3)}"/>')
    return f'<g transform="translate({f(x)},{f(base)}) scale({-s if flip else s},{s})">{body}</g>'


def house(x, base, w, h, wall='#FBF7EF', roof='#6E7C86', door=None, win=3, wc=None):
    rh = h * .42
    o = [f'<rect x="{f(x)}" y="{f(base - h)}" width="{f(w)}" height="{f(h)}" fill="{wall}"/><rect x="{f(x + w * .8)}" y="{f(base - h)}" width="{f(w * .2)}" height="{f(h)}" fill="{dk(wall, .1)}"/>',
         f'<path d="M{f(x - 5)},{f(base - h)}L{f(x + w * .06)},{f(base - h - rh)}H{f(x + w * .94)}L{f(x + w + 5)},{f(base - h)}Z" fill="{roof}"/>']
    wc = wc or mix(roof, wall, .25)
    for i in range(win):
        o.append(f'<rect x="{f(x + w * (i + .5) / win - h * .09)}" y="{f(base - h * .66)}" width="{f(h * .18)}" height="{f(h * .28)}" rx="1" fill="{wc}"/>')
    if door:
        o.append(f'<path d="M{f(x + w * .44)},{f(base)}v{f(-h * .5)}q{f(w * .06)},{f(-h * .16)} {f(w * .12)},0v{f(h * .5)}z" fill="{door}"/>')
    return ''.join(o)


def kiln(x, base, s=1.0, wall='#FBF7EF', roof='#5F6E79'):
    """몰트 가마의 뾰족지붕. 스코틀랜드 증류소의 흔한 지붕 꼴."""
    g = (f'<rect x="-26" y="-70" width="52" height="70" fill="{wall}"/><rect x="14" y="-70" width="12" height="70" fill="{dk(wall, .1)}"/>'
         f'<path d="M-32,-70Q-14,-84 -9,-112H9Q14,-84 32,-70Z" fill="{roof}"/><path d="M9,-112Q14,-84 32,-70H12Q4,-88 3,-112Z" fill="{dk(roof, .2)}"/>'
         f'<rect x="-7" y="-124" width="14" height="13" fill="{wall}"/><path d="M-15,-123Q-6,-128 -3,-142H3Q6,-128 15,-123Z" fill="{roof}"/><path d="M0,-142v-10" stroke="{roof}" stroke-width="2.400" stroke-linecap="round"/>'
         f'<rect x="-7" y="-52" width="14" height="20" rx="1" fill="{mix(roof, wall, .25)}"/>')
    return at(x, base, s, g)


def tree(x, base, h, c, trunk='#8A6B4C'):
    r = h * .34
    return (f'<rect x="{f(x - h * .035)}" y="{f(base - h * .5)}" width="{f(h * .07)}" height="{f(h * .5)}" fill="{trunk}"/>'
            f'<circle cx="{f(x)}" cy="{f(base - h * .64)}" r="{f(r)}" fill="{c}"/><circle cx="{f(x - r * .7)}" cy="{f(base - h * .5)}" r="{f(r * .66)}" fill="{c}"/><circle cx="{f(x + r * .7)}" cy="{f(base - h * .5)}" r="{f(r * .66)}" fill="{dk(c, .12)}"/>'
            f'<circle cx="{f(x - r * .3)}" cy="{f(base - h * .74)}" r="{f(r * .5)}" fill="{lt(c, .2)}"/>')


def cypress(x, base, h, c='#6F8F66'):
    w = h * .13
    return (f'<path d="M{f(x)},{f(base - h)}Q{f(x + w * 1.5)},{f(base - h * .4)} {f(x + w * .7)},{f(base)}H{f(x - w * .7)}Q{f(x - w * 1.5)},{f(base - h * .4)} {f(x)},{f(base - h)}Z" fill="{c}"/>'
            f'<path d="M{f(x)},{f(base - h)}Q{f(x + w * 1.5)},{f(base - h * .4)} {f(x + w * .7)},{f(base)}H{f(x + w * .1)}Q{f(x + w * .5)},{f(base - h * .4)} {f(x)},{f(base - h)}Z" fill="{dk(c, .18)}"/>')


def pine(x, base, h, c='#6E8F7A', snow=None):
    o = [f'<rect x="{f(x - h * .03)}" y="{f(base - h * .16)}" width="{f(h * .06)}" height="{f(h * .16)}" fill="#8A6B4C"/>']
    for k, w in ((.1, .3), (.36, .23), (.62, .15)):
        y = base - h * k
        o.append(f'<path d="M{f(x - h * w)},{f(y)}L{f(x)},{f(y - h * .4)}L{f(x + h * w)},{f(y)}Z" fill="{c}"/><path d="M{f(x)},{f(y - h * .4)}L{f(x + h * w)},{f(y)}H{f(x + h * w * .1)}Z" fill="{dk(c, .15)}"/>')
        if snow:
            o.append(f'<path d="M{f(x - h * w * .42)},{f(y - h * .23)}L{f(x)},{f(y - h * .4)}L{f(x + h * w * .42)},{f(y - h * .23)}q{f(-h * w * .2)},{f(h * .04)} {f(-h * w * .42)},0q{f(-h * w * .22)},{f(h * .04)} {f(-h * w * .42)},0Z" fill="{snow}"/>')
    return ''.join(o)


def palm(x, base, h, c='#6FA37B', lean=.12):
    h *= .8 if BAND[0] else 1
    tx_, ty = x + h * lean, base - h
    o = [f'<path d="M{f(x - h * .03)},{f(base)}Q{f(x)},{f(base - h * .5)} {f(tx_ - h * .015)},{f(ty)}h{f(h * .03)}Q{f(x + h * .05)},{f(base - h * .5)} {f(x + h * .03)},{f(base)}Z" fill="#A9835A"/>']
    for a, r in ((-168, .42), (-140, .44), (-100, .36), (-62, .38), (-30, .44), (-4, .42)):
        ex, ey = tx_ + math.cos(math.radians(a)) * h * r, ty + math.sin(math.radians(a)) * h * r * .6 + h * .1
        mx, my = tx_ + math.cos(math.radians(a)) * h * r * .55, ty + math.sin(math.radians(a)) * h * r * .9 - h * .04
        o.append(f'<path d="M{f(tx_)},{f(ty)}Q{f(mx)},{f(my - h * .05)} {f(ex)},{f(ey)}Q{f(mx)},{f(my + h * .06)} {f(tx_)},{f(ty + h * .02)}Z" fill="{c if a < -90 else dk(c, .12)}"/>')
    return ''.join(o)


def agave(x, base, s=1.0, c='#7FA79A'):
    o = []
    for i, (a, l) in enumerate(((-172, 74), (-8, 74), (-155, 92), (-25, 92), (-136, 104), (-44, 104), (-116, 112), (-64, 112), (-98, 116), (-82, 116))):
        r = math.radians(a)
        ex, ey = math.cos(r) * l, math.sin(r) * l
        nx, ny = -math.sin(r) * 9, math.cos(r) * 9
        o.append(f'<path d="M0,-4Q{f(ex * .45 + nx)},{f(ey * .45 + ny)} {f(ex)},{f(ey)}Q{f(ex * .45 - nx)},{f(ey * .45 - ny)} 0,-4Z" fill="{(dk(c, .1) if i % 2 else c) if i < 6 else (c if i % 2 else lt(c, .2))}"/>')
    return at(x, base, s, ''.join(o))


def cane(x, base, h, c='#8DB07A'):
    o = [f'<path d="M{f(x)},{f(base)}Q{f(x + h * .02)},{f(base - h * .5)} {f(x + h * .05)},{f(base - h * .82)}" fill="none" stroke="{mix(c, "#C9A45A", .5)}" stroke-width="{f(h * .045)}" stroke-dasharray="{f(h * .1)} {f(h * .012)}"/>']
    for a, l in ((-150, .34), (-120, .4), (-95, .3), (-60, .4), (-30, .36)):
        r = math.radians(a)
        X, Y = x + h * .05, base - h * .8
        ex, ey = X + math.cos(r) * h * l, Y + math.sin(r) * h * l * .6
        o.append(f'<path d="M{f(X)},{f(Y)}Q{f((X + ex) / 2)},{f(ey - h * .1)} {f(ex)},{f(ey + h * .08)}Q{f((X + ex) / 2)},{f(ey - h * .02)} {f(X)},{f(Y + h * .04)}Z" fill="{c if a < -90 else dk(c, .1)}"/>')
    return ''.join(o)


def ear(x, base, h, c='#D9B25A', lean=0.1, awn=True):
    """보리·벼·수수 이삭 하나. 왼쪽 낟알, 오른쪽 낟알, 까끄라기를 한 획씩."""
    tx_, ty = x + h * lean, base - h
    a, b, w = [], [], []
    u, v = h * .03, h * .075
    for i in range(6):
        px, py = tx_ - h * lean * .15 * i / 6, ty + h * .057 * i
        a.append(f'M{px:.0f},{py + v * .6:.0f}q{-u * 1.9:.1f},{-v * .4:.1f} {-u * 1.5:.1f},{-v * 1.2:.1f}q{u * 1.7:.1f},{v * .3:.1f} {u * 1.5:.1f},{v * 1.2:.1f}')
        b.append(f'M{px:.0f},{py + v * .6:.0f}q{u * 1.9:.1f},{-v * .4:.1f} {u * 1.5:.1f},{-v * 1.2:.1f}q{-u * 1.7:.1f},{v * .3:.1f} {-u * 1.5:.1f},{v * 1.2:.1f}')
        if i % 2 == 0:
            w.append(f'M{px - u:.0f},{py - v * .5:.0f}l{-h * .05:.0f},{-h * .14:.0f}M{px + u:.0f},{py - v * .5:.0f}l{h * .05:.0f},{-h * .14:.0f}')
    sw = max(1.4, h * .014)
    return (f'<path d="M{x:.0f},{base:.0f}Q{x + h * lean * .1:.0f},{base - h * .6:.0f} {tx_:.0f},{ty:.0f}" fill="none" stroke="{dk(c, .12)}" stroke-width="{f(sw)}"/><path d="{"".join(a)}" fill="{c}"/><path d="{"".join(b)}" fill="{dk(c, .12)}"/>'
            + (f'<path d="{"".join(w)}" stroke="{c}" stroke-width="1.1"/>' if awn else ''))


def field(x0, x1, base, h, c, n=26, awn=True, seed=3):
    o = []
    for i in range(n):
        k = (i * 7919 + seed * 104729) % 97 / 97
        x = x0 + (x1 - x0) * (i + k * .8) / n
        o.append(ear(x, base + 6, h * (.8 + k * .35), c, .04 + k * .1, awn))
    return ''.join(o)


def grapes(x, y, s=1.0, c='#7B3350', leaf='#8FAA6B'):
    o = [f'<path d="M0,-34q3,-12 12,-16" fill="none" stroke="#8A6B4C" stroke-width="3.400" stroke-linecap="round"/><path d="M2,-36q-28,-18 -40,4q14,2 16,12q14,4 24,-16z" fill="{leaf}"/>']
    for r, n in enumerate((4, 5, 4, 3, 2, 1)):
        for j in range(n):
            cx, cy = (j - (n - 1) / 2) * 13, -22 + r * 11.5
            o.append(f'<circle cx="{f(cx)}" cy="{f(cy)}" r="7.600" fill="{c if (r + j) % 3 else dk(c, .14)}"/><circle cx="{f(cx - 2.4)}" cy="{f(cy - 2.6)}" r="2" fill="#fff" opacity=".45"/>')
    return at(x, y, s, ''.join(o))


def jar(x, base, h, c='#A4694A', lid=True, w=.8):
    """배가 부른 항아리."""
    r = h * w / 2
    return (f'<path d="M{f(x - r * .56)},{f(base - h)}h{f(r * 1.12)}Q{f(x + r * 1.22)},{f(base - h * .82)} {f(x + r)},{f(base - h * .5)}Q{f(x + r * .86)},{f(base - h * .14)} {f(x + r * .56)},{f(base)}h{f(-r * 1.12)}Q{f(x - r * .86)},{f(base - h * .14)} {f(x - r)},{f(base - h * .5)}Q{f(x - r * 1.22)},{f(base - h * .82)} {f(x - r * .56)},{f(base - h)}Z" fill="{c}"/>'
            f'<path d="M{f(x + r * .3)},{f(base - h)}h{f(r * .26)}Q{f(x + r * 1.22)},{f(base - h * .82)} {f(x + r)},{f(base - h * .5)}Q{f(x + r * .86)},{f(base - h * .14)} {f(x + r * .56)},{f(base)}h{f(-r * .3)}Q{f(x + r * .8)},{f(base - h * .5)} {f(x + r * .3)},{f(base - h)}Z" fill="{dk(c, .35)}" opacity=".45"/>'
            f'<path d="M{f(x - r * .68)},{f(base - h * .72)}Q{f(x - r * .8)},{f(base - h * .5)} {f(x - r * .62)},{f(base - h * .3)}" fill="none" stroke="#fff" stroke-width="{f(h * .035)}" stroke-linecap="round" opacity=".35"/>'
            + (f'<path d="M{f(x - r * .7)},{f(base - h)}q{f(r * .7)},{f(-h * .16)} {f(r * 1.4)},0z" fill="{dk(c, .18)}"/><circle cx="{f(x)}" cy="{f(base - h * 1.1)}" r="{f(h * .035)}" fill="{dk(c, .3)}"/>' if lid else
               f'<rect x="{f(x - r * .64)}" y="{f(base - h * 1.03)}" width="{f(r * 1.28)}" height="{f(h * .06)}" rx="{f(h * .02)}" fill="{dk(c, .15)}"/>'))


def shelf_line(y, x0, x1, c='#CBB08E', t=9):
    return f'<rect x="{x0}" y="{y}" width="{x1 - x0}" height="{t}" rx="2" fill="{c}"/><rect x="{x0}" y="{y + t}" width="{x1 - x0}" height="5" fill="{dk(c, .3)}" opacity=".18"/>'


# ── 작은 그림(카드 앞에 놓는 그림). 80 x 80 ────────────────
def _hills(c, kind='vine'):
    a = lt(c, .72)
    g = ridge([44, 34, 42, 30, 40], lt(c, .6), 0, 80, 80) + ridge([58, 48, 54, 46, 56], lt(c, .35), 0, 80, 80)
    if kind == 'vine':
        g += rowline([62, 55, 60, 54, 62], c, 4, '2 6', 0, 80) + rowline([72, 66, 70, 65, 72], c, 4.5, '2 7', 0, 80)
    return f'<circle cx="58" cy="22" r="8" fill="{a}"/>' + g


def _bottle(shape, liq, cap='#3B2F28', **k):
    return stand(40, 76, 70, shape=shape, liquid=liq, cap=cap, **k)


def _cup(kind, liq):
    return cup_at(40, 74, 62, kind, liq)


def _paper(c):
    return (f'<path d="M20,10h30l12,12v48h-42z" fill="#fff" stroke="{lt(c, .35)}" stroke-width="2"/><path d="M50,10l12,12h-12z" fill="{lt(c, .5)}"/><path d="M28,32h26M28,41h26M28,50h16" stroke="{lt(c, .3)}" stroke-width="3" stroke-linecap="round"/>'
            f'<circle cx="54" cy="60" r="8" fill="{c}"/><path d="M50,66l-2,10l6,-3l6,3l-2,-10z" fill="{dk(c, .15)}"/>')


def _koji(c):
    return (f'<path d="M12,34L40,22L68,34V54L40,68L12,54Z" fill="{lt(c, .3)}"/><path d="M12,34L40,46L68,34L40,22Z" fill="{lt(c, .6)}"/><path d="M40,46V68L68,54V34Z" fill="{c}"/>'
            + ''.join(f'<circle cx="{x}" cy="{y}" r="2.4" fill="{dk(c, .2)}" opacity=".5"/>' for x, y in ((30, 33), (42, 30), (52, 35), (38, 39), (22, 46), (30, 56), (50, 54), (58, 46))))


def kojimai(c):
    """코지: 나무 상자에 흩어 담은 찐 쌀알. 낱알마다 곰팡이가 점점이 핌(덩어리로 띄운 누룩과 다름)."""
    gr = ((16, 51, -20), (31, 52, 14), (47, 51, -12), (63, 52, 20), (24, 41, 18), (40, 40, -16), (56, 41, 12), (33, 30, -14), (49, 30, 18))
    g = ''
    for x, y, r in gr:
        g += (f'<g transform="translate({x},{y}) rotate({r})"><ellipse rx="9.4" ry="6.2" fill="#FBF6E6" stroke="{mix(c, "#B9A878", .6)}" stroke-width="1.5"/>'
              + ''.join(f'<circle cx="{a}" cy="{b}" r="2" fill="{lt(c, .15)}"/>' for a, b in ((-4.6, -2.2), (0, -3.4), (4.6, -2), (-1.6, .8), (3, 1.8))) + '</g>')
    return g + '<path d="M5,56H75L71,71H9Z" fill="#C79A63"/><path d="M5,56H75L74,60.500H6Z" fill="#A87C48"/>'


def _leafcane(c):
    return cane(26, 76, 66, '#8DB07A') + cane(42, 76, 72, '#8DB07A') + cane(56, 76, 60, '#8DB07A')


def _corn(c):
    return ('<path d="M40,12Q56,24 52,54Q48,68 40,70Q32,68 28,54Q24,24 40,12Z" fill="#E9BE4C"/><path d="M40,12Q56,24 52,54Q48,68 40,70Z" fill="#D2A134" opacity=".6"/>'
            + ''.join(f'<path d="M{29 + i % 2},{y}h{21 - i % 2}" stroke="#fff" stroke-width="1.200" stroke-dasharray="1.500 4" opacity=".8"/>' for i, y in enumerate(range(24, 62, 6))) + '<path d="M28,74Q12,58 22,34Q30,52 38,72Z M52,74Q68,58 58,34Q50,52 42,72Z" fill="#8FA45C"/>')


def _wheat(c):
    return ear(28, 76, 58, '#D9B25A', .02) + ear(42, 76, 66, '#D9B25A', .03) + ear(56, 76, 56, '#D9B25A', .06)


def _rice(c):
    return ear(28, 76, 58, '#DDC47A', .1, False) + ear(42, 76, 66, '#DDC47A', .1, False) + ear(54, 76, 56, '#DDC47A', .12, False)


def _thermo(c):
    return f'<rect x="33" y="8" width="14" height="50" rx="7" fill="#fff" stroke="{lt(c, .4)}" stroke-width="2.400"/><circle cx="40" cy="62" r="12" fill="{c}"/><rect x="37" y="26" width="6" height="36" fill="{c}"/><path d="M52,18h8M52,28h5M52,38h8M52,48h5" stroke="{lt(c, .3)}" stroke-width="2.400" stroke-linecap="round"/>'


def _clock(c):
    return f'<path d="M22,10H58M22,70H58" stroke="{dk(c, .1)}" stroke-width="5" stroke-linecap="round"/><path d="M26,12Q26,30 40,40Q54,30 54,12ZM26,68Q26,50 40,40Q54,50 54,68Z" fill="#fff" stroke="{lt(c, .35)}" stroke-width="2"/><path d="M31,24Q34,33 40,38Q46,33 49,24ZM29,67Q30,56 40,52Q50,56 51,67Z" fill="{c}"/><path d="M40,38V54" stroke="{c}" stroke-width="2"/>'


def _drop(c):
    return f'<path d="M40,10Q62,38 62,52A22,22 0 0 1 18,52Q18,38 40,10Z" fill="{lt(c, .15)}"/><path d="M40,10Q62,38 62,52A22,22 0 0 1 40,74Q56,60 40,10Z" fill="{dk(c, .12)}" opacity=".5"/><path d="M27,50q0,12 9,15" fill="none" stroke="#fff" stroke-width="3.400" stroke-linecap="round" opacity=".7"/>'


def _smoke(c):
    return f'<path d="M10,72Q40,58 70,72V78H10Z" fill="#6B5A48"/><path d="M18,68l10,-8h24l10,8z" fill="#8A7258"/><path d="M30,56q-10,-10 0,-20t0,-20M42,56q-10,-12 0,-24t0,-22M54,56q-9,-10 0,-18t0,-18" fill="none" stroke="{lt(c, .45)}" stroke-width="5" stroke-linecap="round"/>'


def _yeast(c):
    return (f'<path d="M18,22H62V64Q62,72 54,72H26Q18,72 18,64Z" fill="#fff" stroke="{lt(c, .4)}" stroke-width="2.400"/><path d="M20,36Q30,30 40,36T60,36V63Q60,70 53,70H27Q20,70 20,63Z" fill="{lt(c, .3)}"/>'
            + ''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" opacity=".85"/>' for x, y, r in ((30, 50, 4), (42, 58, 5), (50, 46, 3.5), (36, 40, 2.6), (47, 34, 2.2), (28, 62, 2.6))) + f'<path d="M14,22H66" stroke="{c}" stroke-width="4" stroke-linecap="round"/>')


def _globe(c):
    return f'<circle cx="40" cy="40" r="28" fill="{lt(c, .8)}" stroke="{lt(c, .2)}" stroke-width="2.400"/><path d="M12,40H68M40,12V68M40,12Q16,40 40,68M40,12Q64,40 40,68M17,26H63M17,54H63" fill="none" stroke="{lt(c, .2)}" stroke-width="1.800"/>'


def _gavel(c):
    return f'<path d="M40,12V66M22,70H58" stroke="{dk(c, .1)}" stroke-width="4" stroke-linecap="round"/><path d="M16,22H64" stroke="{dk(c, .1)}" stroke-width="4" stroke-linecap="round"/><path d="M18,22L8,46H28ZM62,22L52,46H72Z" fill="none" stroke="{lt(c, .3)}" stroke-width="2"/><path d="M6,46H30Q28,56 18,56T6,46ZM50,46H74Q72,56 62,56T50,46Z" fill="{lt(c, .15)}"/>'


def _factory(c):
    return at(40, 70, .62, '') + house(14, 70, 52, 26, roof=dk(c, .05), win=3) + kiln(26, 70, .42, roof=dk(c, .05))


def wineglass(name):
    k, q, h = {'레드': ('wine', '#8C2340', 72), '화이트': ('wine', '#E9D98C', 72), '로제': ('wine', '#EDA5A8', 72), '스파클링': ('champ', '#EBCB72', 74),
               '스위트': ('tulip', '#E3A93C', 62), '주정강화': ('tulip', '#9A4B2A', 62)}.get(name.strip(), ('wine', '#8C2340', 72))
    return f'<svg class="pic" viewBox="0 0 80 80" aria-hidden="true">{cup_at(40, 77, h, k, q)}</svg>'


def _tub(c):
    return ('<path d="M12,30H68L62,72H18Z" fill="#C99A63"/><path d="M40,30H68L62,72H40Z" fill="#A9794A" opacity=".45"/><path d="M24,30l3,42M40,30v42M56,30l-3,42" stroke="#8F6238" stroke-width="1.4" opacity=".6"/>'
            f'<path d="M13.500,41H66.500M16,60H64" stroke="#7A6A5C" stroke-width="3.400"/><ellipse cx="40" cy="30" rx="28" ry="8" fill="#F4ECD8"/><ellipse cx="40" cy="30" rx="23" ry="5.500" fill="{lt(c, .7)}"/>'
            '<circle cx="32" cy="29" r="2.600" fill="#fff"/><circle cx="44" cy="31" r="3.200" fill="#fff"/><circle cx="52" cy="28.500" r="2" fill="#fff"/>')


def _press(c):
    return (f'<path d="M16,14H64" stroke="#A9794A" stroke-width="5" stroke-linecap="round"/><path d="M22,16H58L48,50Q40,58 32,50Z" fill="#F4ECD8"/><path d="M40,16H58L48,50Q44,54 40,54.500Z" fill="#E3D4B4"/>'
            f'<path d="M40,58q4,6 0,9q-4,-3 0,-9z" fill="{c}"/><path d="M22,68H58L54,78H26Z" fill="{lt(c, .55)}"/>')


def _potato(c):
    return ('<ellipse cx="32" cy="46" rx="24" ry="17" fill="#D8B57C" transform="rotate(-14 32 46)"/><ellipse cx="52" cy="58" rx="20" ry="14" fill="#C9A265" transform="rotate(10 52 58)"/>'
            + ''.join(f'<ellipse cx="{x}" cy="{y}" rx="2.400" ry="1.400" fill="#A9814A"/>' for x, y in ((22, 44), (34, 38), (40, 50), (28, 54), (50, 54), (60, 60), (46, 63))))


def _coal(c):
    return ('<path d="M8,70L20,44L36,38L44,56L40,72Z" fill="#6A625D"/><path d="M36,72L46,46L62,42L74,64L68,74Z" fill="#544D49"/><path d="M24,42L34,20L50,18L58,36L44,46Z" fill="#7C736D"/>'
            '<path d="M20,44L36,38L30,54ZM46,46L62,42L56,58ZM34,20L50,18L44,32Z" fill="#A79D96" opacity=".7"/>')


def _oven(c):
    return ('<path d="M10,74V40Q10,14 40,14Q70,14 70,40V74Z" fill="#D59A78"/><path d="M40,14Q70,14 70,40V74H40Z" fill="#B97B5A" opacity=".5"/><path d="M12,34H68M10,52H70M28,16V34M52,16V34M20,34V52M60,34V52" stroke="#F0CDB6" stroke-width="1.600" opacity=".8"/>'
            '<path d="M24,74V56Q24,42 40,42Q56,42 56,56V74Z" fill="#5F4638"/><path d="M40,48q10,10 6,18q-2,6 -6,6t-7,-6q-2,-6 2,-9q1,4 3,4q3,-6 2,-13z" fill="#F0A255"/><path d="M40,60q4,4 2,8t-4,2q-2,-4 2,-10z" fill="#F9D98C"/>')


def _pina(c):
    return ('<ellipse cx="40" cy="48" rx="25" ry="24" fill="#DDE2B4"/><path d="M40,24A25,24 0 0 1 40,72Q56,60 40,24Z" fill="#B9C58C" opacity=".6"/>'
            '<path d="M22,34L58,64M17,46L46,70M31,27L63,52M58,34L22,64M63,46L34,70M49,27L17,52" stroke="#8FA06A" stroke-width="1.800"/>'
            '<path d="M40,26L36,8L44,8ZM32,28L22,12L30,10ZM48,28L58,12L50,10Z" fill="#7FA08C"/>')


def _column(c):
    return ('<path d="M20,74V16Q20,8 29,8T38,16V74Z" fill="#C98255"/><path d="M29,8Q38,8 38,16V74H29Z" fill="#A9623A" opacity=".5"/><path d="M20,24H38M20,36H38M20,48H38M20,60H38" stroke="#F0C4A0" stroke-width="1.800"/>'
            '<path d="M46,74V28Q46,20 54,20T62,28V74Z" fill="#B8C6CD"/><path d="M54,20Q62,20 62,28V74H54Z" fill="#93A6AF" opacity=".5"/><path d="M38,16H54V22" fill="none" stroke="#C98255" stroke-width="4"/><path d="M12,75H70" stroke="#8A7460" stroke-width="4" stroke-linecap="round"/>')


def _cutmark(c):
    return f'<rect x="8" y="30" width="16" height="24" rx="4" fill="{lt(c, .75)}"/><rect x="27" y="24" width="26" height="36" rx="4" fill="{lt(c, .15)}"/><rect x="56" y="30" width="16" height="24" rx="4" fill="{lt(c, .75)}"/><path d="M25.500,14V70M54.500,14V70" stroke="#C2452D" stroke-width="2.400" stroke-dasharray="5 4"/>'


def _medal(c):
    return f'<path d="M24,8L36,40L26,44L12,12ZM56,8L44,40L54,44L68,12Z" fill="{lt(c, .45)}"/><circle cx="40" cy="52" r="20" fill="#E9C46A"/><circle cx="40" cy="52" r="14" fill="#F6E2A8"/><path d="M40,42l3,6.500l7,.8l-5.200,4.800l1.400,7L40,57.600l-6.200,3.500l1.400,-7L30,49.300l7,-.8z" fill="{lt(c, .1)}"/>'


def _bowl(liq):
    return lambda c: cup_at(40, 70, 72, 'bowl', liq)


def _root(c):
    return f'<path d="M34,26Q28,50 40,76Q52,50 46,26Z" fill="#D9BE8E"/><path d="M40,76Q52,50 46,26H40Z" fill="#BF9F6A" opacity=".6"/><path d="M33,42q-12,4 -18,14M47,46q12,2 18,14M36,58q-8,4 -10,12" stroke="#C9A974" stroke-width="3" fill="none" stroke-linecap="round"/><path d="M36,26Q22,20 20,6Q34,8 39,24ZM44,26Q58,20 60,6Q46,8 41,24ZM40,24Q34,12 40,2Q46,12 40,24Z" fill="#8FB08A"/>'


def _citrus(c):
    s = ''.join(f'<path d="M44,46L{44 + 19 * a:.1f},{46 + 19 * b:.1f}" stroke="#FBE7C0" stroke-width="2.400"/>' for a, b in ((1, 0), (.5, .87), (-.5, .87), (-1, 0), (-.5, -.87), (.5, -.87)))
    return f'<circle cx="28" cy="38" r="20" fill="#F0B455"/><path d="M28,18Q34,6 46,8Q42,18 30,20Z" fill="#8FB08A"/><circle cx="44" cy="46" r="24" fill="#EFA13C"/><circle cx="44" cy="46" r="20.500" fill="#FBE7C0"/><circle cx="44" cy="46" r="18.500" fill="#F6BE62"/>{s}'


def _ship(c):
    return f'<rect x="38" y="10" width="3" height="46" fill="#8A6B4C"/><path d="M42,12Q66,26 62,48H42ZM36,18Q20,30 18,48H36Z" fill="#fff" stroke="{lt(c, .6)}" stroke-width="1.600"/><path d="M8,54H72Q68,70 56,70H22Q12,70 8,54Z" fill="{lt(c, .15)}"/><path d="M2,72q8,-6 16,0t16,0t16,0t16,0t16,0v8H2z" fill="#A9CBD8"/>'


def _herb(c):
    lf = ''.join(f'<path d="M40,{64 - i * 12}q{s * 4},-15 {s * 23},-14q{-s * 3},15 {-s * 23},14z" fill="{"#8DB08A" if s > 0 else "#A6C59C"}"/>' for i in range(4) for s in (-1, 1))
    return f'<path d="M40,76V16" stroke="#7A9A72" stroke-width="3" stroke-linecap="round"/>{lf}<circle cx="40" cy="13" r="5" fill="{lt(c, .25)}"/><circle cx="33" cy="18" r="3.600" fill="{lt(c, .45)}"/><circle cx="47" cy="18" r="3.600" fill="{lt(c, .45)}"/>'


def _anise(c):
    import math
    return ''.join(f'<path d="M40,40Q{40 + 14 * math.cos(t - .35):.1f},{40 + 14 * math.sin(t - .35):.1f} {40 + 31 * math.cos(t):.1f},{40 + 31 * math.sin(t):.1f}Q{40 + 14 * math.cos(t + .35):.1f},{40 + 14 * math.sin(t + .35):.1f} 40,40Z" fill="#A9714A"/><circle cx="{40 + 17 * math.cos(t):.1f}" cy="{40 + 17 * math.sin(t):.1f}" r="3" fill="#E2B77E"/>' for t in [k * math.pi / 4 for k in range(8)])


def _book(c):
    return f'<path d="M40,20Q26,10 8,14V64Q26,60 40,70Q54,60 72,64V14Q54,10 40,20Z" fill="{lt(c, .2)}"/><path d="M40,22Q28,14 13,17V58Q28,55 40,63Q52,55 67,58V17Q52,14 40,22Z" fill="#FFFDF8"/><path d="M40,22V63M19,26q9,-1 15,3M19,35q9,-1 15,3M19,44q9,-1 15,3M61,26q-9,-1 -15,3M61,35q-9,-1 -15,3M61,44q-9,-1 -15,3" fill="none" stroke="{lt(c, .5)}" stroke-width="1.800" stroke-linecap="round"/>'


def _flask(c):
    return f'<path d="M32,10H48V32L66,64Q69,74 58,74H22Q11,74 14,64L32,32Z" fill="#F4F8FA" stroke="#B5C4CC" stroke-width="2"/><path d="M25,48H55L64,64.500Q66,72 58,72H22Q14,72 16,64.500Z" fill="{lt(c, .35)}"/><path d="M29,10H51" stroke="#B5C4CC" stroke-width="4" stroke-linecap="round"/><circle cx="34" cy="60" r="3.400" fill="#fff" opacity=".8"/><circle cx="46" cy="56" r="2.400" fill="#fff" opacity=".8"/>'


def _forest(c):
    return ridge([64, 58, 62, 57, 63], '#C9D9BE', 0, 80, 80) + pine(22, 70, 46, '#8FAF92') + pine(58, 72, 50, '#7E9F86') + pine(40, 74, 60, '#6E9078')


def _mix(c):
    return stand(20, 52, 44, shape='malt', liquid=lt(c, .3), cap='#3B2F28') + stand(60, 52, 44, shape='round', liquid=lt(c, .55), cap='#3B2F28') + f'<path d="M20,58Q22,68 32,70M60,58Q58,68 48,70" fill="none" stroke="{lt(c, .3)}" stroke-width="2.600" stroke-linecap="round"/><circle cx="40" cy="70" r="7" fill="{c}"/>'


def _crate(c):
    return stand(28, 48, 40, shape='square', liquid=lt(c, .5), cap='#3B2F28') + stand(40, 48, 42, shape='square', liquid=lt(c, .3), cap='#3B2F28') + stand(52, 48, 40, shape='square', liquid=lt(c, .5), cap='#3B2F28') + '<path d="M10,42H70V74H10Z" fill="#CFA873"/><path d="M10,53H70M10,64H70" stroke="#A9804C" stroke-width="2"/><path d="M10,42V74M70,42V74" stroke="#A9804C" stroke-width="3"/>'


def _aroma(c):
    return cup_at(40, 78, 52, 'tulip', lt(c, .2)) + f'<path d="M30,28q-6,-7 0,-13t0,-12M42,26q-6,-7 0,-13t0,-12M54,28q-6,-7 0,-13t0,-12" fill="none" stroke="{lt(c, .4)}" stroke-width="2.800" stroke-linecap="round"/>'


PICT = [  # (낱말들, 그림). 앞의 것이 먼저.
    (('감자',), _potato),
    (('자작나무숯', '숯', '여과'), _coal),
    (('가마', '굽기'), _oven),
    (('피냐',), _pina),
    (('연속식',), _column),
    (('컷', '몸통'), _cutmark),
    (('메달', '식품명인', '금상'), _medal),
    (('사발맑은',), _bowl('#EED9A0')),
    (('사발', '막걸리'), _bowl('#F4EFE2')),
    (('담금', '모로미', '주모', '술덧'), _tub),
    (('거르기', '압착', '짜서'), _press),
    (('안젤리카', '오리스', '뿌리'), _root),
    (('오렌지', '레몬', '쿠앵트로'), _citrus),
    (('네이비', '해군'), _ship),
    (('아니스', '파스티스', '삼부카', '그 밖에'), _anise),
    (('샤르트뢰즈', '베네딕틴', '캄파리', '페르네트', '약초'), _herb),
    (('사슴', '사냥'), _forest),
    (('수도사', '기원', '이야기', '재판', '무형유산'), _book),
    (('멘델레예프',), _flask),
    (('무역', '수입 금지', '주인', '거래', '펩시', '스미르노프'), _crate),
    (('블렌딩', '섞'), _mix),
    (('향과 맛', '문화'), _aroma),
    (('술바다',), lambda c: jar(40, 74, 60, '#B98A5E')),
    (('풀',), lambda c: agave(40, 72, .5)),
    (('데메라라',), _leafcane),
    (('베르무트',), lambda c: cup_at(40, 74, 62, 'wine', '#A9433B')),
    (('올드 톰',), lambda c: _bottle('decanter', '#EADFB8', '#6B9076', glass='#F2F7F4')),
    (('오마치',), _rice),
    (('내리기',), lambda c: still(32, 74, .34, neck=.8)),
    (('셰리', '포트', '와인을 담았던'), lambda c: casks(12, 66, 27, (1,), '#9C5A3C') + cup_at(60, 74, 40, 'wine', '#8A2F3E')),
    (('쓸 수 없는', '근거 없는', '아님'), lambda c: _paper(c)),
    (('오크', '통 ', '통의', '버번 통', '배럴', '캐스크', '참나무', '미즈나라', '숙성', '아녜호', '레포사도'), lambda c: casks(10, 72, 30, (1,), mix(c, '#B98A5E', .85) if c != '#474E54' else '#B07A45')),
    (('증류기', '증류', '시루', '스틸', '팟 스틸', '더블러'), lambda c: still(32, 74, .34, neck=.8)),
    (('옥수수', '콘 '), _corn),
    (('사탕수수', '당밀', '아그리콜'), _leafcane),
    (('용설란', '아가베', '테킬라', '메스칼', '블루 웨버'), lambda c: agave(40, 72, .5)),
    (('쌀', '야마다', '벼', '니혼슈', '준마이', '긴조', '찹쌀', '막걸리'), _rice),
    (('수수',), lambda c: ear(28, 76, 58, '#C46A4A', .04, False) + ear(42, 76, 66, '#C46A4A', .04, False) + ear(55, 76, 56, '#C46A4A', .06, False)),
    (('몰트', '맥아', '보리', '밀', '호밀', '그레인', '라이', '곡물', '곡식'), _wheat),
    (('누룩', '곡(曲)', '대곡', '소곡', '부곡', '고온', '중온', '저온', '곰팡이'), _koji),
    (('코지', '황국', '흑국', '백국'), kojimai),
    (('효모', '발효', '미생물'), _yeast),
    (('항아리', '도기', '옹기', '질그릇', '타나자', '구스', '아와모리', '구덩이'), lambda c: jar(40, 74, 58, mix(c, '#A4694A', .6))),
    (('도수', '온도', '알코올'), _thermo),
    (('기간', '햇수', '시간', '나이', '년산', '해마다'), _clock),
    (('노간주', '주니퍼', '식물', '허브'), lambda c: ''.join(f'<path d="M40,74Q42,{40} {40 + 4},12" fill="none" stroke="#8A6B4C" stroke-width="3"/>' for _ in (1,)) + ''.join(f'<path d="M41,{70 - i * 8}l{s * 20},{-10}l{-s * 16},14z" fill="{"#7FA287" if s < 0 else "#6B9076"}"/>' for i in range(7) for s in (-1, 1)) + ''.join(f'<circle cx="{x}" cy="{y}" r="5.500" fill="#5E6F9C"/>' for x, y in ((32, 52), (50, 44), (34, 34), (48, 26)))),
    (('법률', '법은', '법의', '주세법', '국가 ', '규정', '정의', '면허', '등급', '조건', 'EU', '미국법', '표시', '인정'), _gavel),
    (('물', '샘'), _drop),
    (('사과', '배 '), lambda c: '<path d="M40,26Q24,16 16,32Q10,52 28,68Q34,72 40,68Q46,72 52,68Q70,52 64,32Q56,16 40,26Z" fill="#C9564A"/><path d="M40,26Q56,16 64,32Q70,52 52,68Q46,72 40,68Z" fill="#A9433B" opacity=".5"/><path d="M40,26Q40,14 48,8" stroke="#8A6B4C" stroke-width="3" fill="none" stroke-linecap="round"/><path d="M42,18Q54,6 62,16Q52,24 42,18Z" fill="#8FAA6B"/>'),
    (('포도', '과일', '귀부', '레드', '품종'), lambda c: grapes(38, 46, .78, c)),
    (('화이트', '로제'), lambda c: grapes(38, 46, .78, c)),
    (('스파클링', '샹파뉴', '샴페인', '카바', '프로세코'), lambda c: _cup('champ', '#EBCB72')),
    (('리큐르', '예거', '체리'), lambda c: _bottle('square', lt(c, .1))),
    (('진 ', '런던 드라이', '예네버르'), lambda c: _bottle('round', '#DCE9E2', '#6B9076', glass='#F2F7F4')),
    (('보드카',), lambda c: _bottle('square', '#E3EDF3', '#7C9FC4', glass='#F4F8FA')),
    (('럼',), lambda c: _bottle('bourbon', '#B5651D', '#6A4A34')),
    (('코냑', '브랜디', '아르마냑', '칼바도스', '피스코', '그라파', '마르'), lambda c: _bottle('decanter', lt(c, .05), '#6A4A34')),
    (('소주', '소츄', '바이주', '증류주', '블렌디드', '위스키'), lambda c: _bottle('malt', lt(c, .1))),
    (('병',), lambda c: _bottle('malt', lt(c, .1))),
    (('세계', '수출', '유럽', '벨트'), _globe),
    (('연기', '피트', '이탄'), _smoke),
]


def soften(c):
    """진한 칠을 연하게. 막대와 띠에."""
    if not c.startswith('#') or len(c) != 7:
        return c
    r, g, b = rgb(c)
    y = (.299 * r + .587 * g + .114 * b) / 255
    return lt(c, .44) if y < .28 else lt(c, .34) if y < .42 else lt(c, .28) if y < .56 else lt(c, .18) if y < .68 else c


MISS = []          # 맞는 그림이 없던 카드(만들 때 확인용)
GRAPE = ('누아', '메를로', '시라', '쉬라즈', '카베르네', '템프라니요', '산지오베제', '네비올로', '말벡', '샤르도네', '소비뇽', '리슬링', '블랑', '가메', '그르나슈', '무르베드르', '카르메네르', '보나르다',
         '토론테스', '알바리뇨', '진판델', '피노타주', '고슈', '머스캣', '토리가', '아이렌', '가르나차', '베르데호', '글레라', '바르베라', '몬테풀치아노', '트레비아노', '베르멘티노', '피노 그리')


def _vista(c, k):
    """작은 풍경 다섯 가지: 언덕 밭, 설산, 강, 바다, 해 드는 비탈. 산지와 나라 카드에."""
    s1, s2 = lt(c, .62), lt(c, .36)
    gr = '#A9BE86'
    v = rowline([64, 58, 62, 57, 64], '#7F9A62', 4, '2 6', 0, 80) + rowline([73, 68, 71, 67, 73], '#7F9A62', 4.5, '2 7', 0, 80)
    if k == 0:
        return _hills(c)
    if k == 1:
        return peaks([(24, 24, 26), (54, 16, 32)], lt(c, .3), lt(c, .5), '#fff', 66) + ridge([58, 53, 57, 52, 58], gr, 0, 80, 80) + v
    if k == 2:
        return (sun(58, 20, 7, '#F6D28A', False) + ridge([40, 32, 38, 30, 36], s1, 0, 80, 80) + ridge([52, 46, 50, 45, 52], gr, 0, 80, 80)
                + '<path d="M46,47Q30,54 44,60Q60,67 34,80H62Q78,66 58,58Q46,53 52,47Z" fill="#9CC4D6"/>' + rowline([60, 58, 58], '#7F9A62', 4, '2 6', 0, 34))
    if k == 3:
        return sun(22, 20, 7, '#F6D28A', False) + ridge([44, 36, 34, 40, 46], s1, 20, 80, 80) + '<rect x="0" y="48" width="80" height="16" fill="#9CC4D6"/><path d="M6,53h12M26,57h14M50,52h12" stroke="#fff" stroke-width="1.6" stroke-linecap="round" opacity=".8"/>' + ridge([66, 60, 62, 58, 63], gr, 0, 80, 80) + rowline([74, 69, 71, 67, 72], '#7F9A62', 4.5, '2 7', 0, 80)
    return sun(40, 30, 12, '#F6C98A') + ridge([50, 42, 40, 46, 54], s2, 0, 80, 80) + ridge([60, 54, 56, 52, 60], gr, 0, 80, 80) + v + cypress(66, 62, 26) + cypress(74, 64, 20)


VISTA = ((('안데스', '산맥', '알프스', '고지', '우코', '알토', '피에몬테', '콜로라도', '동쪽'), 1), (('강', '밸리', '계곡', '론', '루아르', '두에로', '모젤', '도루'), 2),
         (('섬', '바다', '태평양', '해안', '코스트', '남부', '리아스', '시칠리아', '말버러', '만', '프로방스', '코르스', '서쪽'), 3), (('사막', '더운', '햇', '중부', '라 만차', '안달루시아', '토스카나'), 4))
# 글과 풍경이 어긋나지 않게 이름으로 정한 것(프랑스의 열두 산지)
VISTA_AT = {'루아르': 2, '알자스': 0, '보졸레': 4, '쥐라': 0, '사부아': 1, '론 북부': 2, '론 남부': 4, '프로방스': 3, '랑그도크': 0, '루시용': 3, '남서부': 4, '코르스': 3}
NAMEONLY = ('포도', '화이트', '스파클링', '물', '병', '세계', '법', '기간', '도수')


def picto(words, color, fallback='hill', used=None):
    """words: 이름, 그다음 한 줄 설명(문자열 또는 목록). 이름에서 먼저 찾고, 같은 묶음에서 이미 쓴 그림은 피함."""
    words = [words] if isinstance(words, str) else words
    if any(g in words[0] for g in GRAPE):
        return f'<svg class="pic" viewBox="0 0 80 80" aria-hidden="true">{grapes(38, 46, .78, color)}</svg>'
    vine = fallback == 'vista'
    if vine and words[0].strip() in VISTA_AT:
        return f'<svg class="pic full" viewBox="0 0 80 80" aria-hidden="true">{_vista(color, VISTA_AT[words[0].strip()])}</svg>'
    hits = [i for n, w in enumerate(words) for i, (keys, _fn) in enumerate(PICT) if any(k in w + ' ' for k in keys) and not (vine and n and keys[0] in NAMEONLY)]
    if vine:
        hits = [i for i in hits if PICT[i][0][0] in NAMEONLY]
    pickd = next((i for i in hits if used is None or i not in used), hits[0] if hits and any(k in words[0] + ' ' for k in PICT[hits[0]][0]) else None)
    if pickd is not None:
        if used is not None:
            used.add(pickd)
        return f'<svg class="pic" viewBox="0 0 80 80" aria-hidden="true">{PICT[pickd][1](color)}</svg>'
    if vine:
        used = used if used is not None else set()
        n = sum(isinstance(u, tuple) for u in used)
        k = next((v for keys, v in VISTA if any(x in ' '.join(words[:2]) for x in keys) and ('v', v) not in used), None)
        if k is None:
            k = next((v for v in (0, 2, 4, 1, 3) if ('v', v) not in used), n % 5)
        used.add(('v', k) if ('v', k) not in used else ('v', k, n))
        return f'<svg class="pic full" viewBox="0 0 80 80" aria-hidden="true">{_vista(color, k)}</svg>'
    MISS.append((words[0], words[1] if len(words) > 1 else '', fallback))
    g = {'hill': lambda: _hills(color), 'land': lambda: _hills(color, ''), 'drop': lambda: _drop(color), 'factory': lambda: _factory(color)}[fallback]()
    return f'<svg class="pic full" viewBox="0 0 80 80" aria-hidden="true">{g}</svg>'
