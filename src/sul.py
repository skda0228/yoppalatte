"""욧빠라테 주제 01 — 술이란 무엇인가.
당 → 발효 → (증류) → 숙성 → 병과 잔의 순서로 술을 풀고, 술의 갈래를 거꾸로 선 나무 한 장으로 그린다.
그림은 모두 여기서 직접 그린 SVG. sul/index.html 자리에 놓인다(build 인자로 주소를 받는다)."""
import json, os
from lib import (tint, FONTS, CSS as BASE_CSS, INK, INK2, INK3, RULE, SANS, MONO, SERIF, uid, sec, chart, box, table, glass, ranges)

HERE = os.path.dirname(os.path.abspath(__file__))
STAMP = '2026.12.17'
PC, PS, PL, MARK = '#9A4A22', '#F9EEE6', '#EED9C9', '#EFC9AE'      # 이 페이지의 색: 증류기의 구리빛
GRAIN, FRUIT, PLANT = '#A8701A', '#7B1E3A', '#2F7D4F'                 # 세 줄기: 곡식, 과일, 풀
GRAIN_S, FRUIT_S, PLANT_S = '#FBF1DC', '#FBEEF0', '#E6F2EA'
WOOD = '#5E4634'


def tx(x, y, s, size=12, weight=600, fill=INK, anchor='start', font=SANS, extra=''):
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-family="{font}" font-size="{size}" font-weight="{weight}" fill="{fill}" '
            f'text-anchor="{anchor}"{extra}>{s}</text>')


# ── 술의 갈래: 줄기(재료) → 가지(재료별) → 발효주 → 증류주 ───────────
# ferm, dist: (이름, 덧말). none: 따로 마시는 발효주가 없을 때 그 자리에 적는 두 줄.
BOUGHS = [
    dict(name='곡식', color=GRAIN, soft=GRAIN_S, cap='녹말을 당으로 바꾸는 단계가 먼저', cols=[
        dict(mat='보리', how='맥아의 효소로 당화', ferm=[('맥주', '보리 맥아 + 홉')], dist=[('위스키', '보리 · 옥수수 · 호밀')]),
        dict(mat='쌀', how='누룩 · 코지로 당화', ferm=[('막걸리', '탁주 · 뿌연 술'), ('약주', '누룩 · 맑게 거름'), ('청주 · 사케', '코지로 빚어 거름'), ('황주', '중국 · 찹쌀')],
             dist=[('증류식 소주', '단식 증류기로 증류'), ('본격소주 · 아와모리', '일본 · 고구마 · 보리 · 쌀')]),
        dict(mat='수수', how='누룩으로 고체 발효', ferm=[], none=('고체로 발효한 술덧을', '그대로 증류'), dist=[('바이주', '중국 · 수수가 주원료')]),
        dict(mat='곡식 · 감자', how='맑은 주정으로 증류', ferm=[], none=('발효액을 아주 높은', '도수로 증류'),
             dist=[('보드카', '맑게 증류한 술'), ('진', '노간주 열매 향'), ('희석식 소주', '주정 + 물')]),
    ]),
    dict(name='과일', color=FRUIT, soft=FRUIT_S, cap='당이 이미 든 즙을 바로 발효', cols=[
        dict(mat='포도', how='으깬 즙을 그대로', ferm=[('와인', '레드 · 화이트 · 스파클링')],
             dist=[('브랜디', '코냑이 대표'), ('그라파', '짜고 남은 껍질 증류')]),
        dict(mat='사과 · 배', how='짠 즙을 그대로', ferm=[('사이더 · 시드르', '사과'), ('페리', '배')], dist=[('칼바도스', '프랑스 노르망디')]),
    ]),
    dict(name='풀', color=PLANT, soft=PLANT_S, cap='줄기와 속살에 쌓인 당', cols=[
        dict(mat='용설란', how='속살을 구워 즙을 짬', ferm=[('풀케', '수액을 발효')], dist=[('테킬라', '블루 아가베'), ('메스칼', '테킬라도 그 한 갈래')]),
        dict(mat='사탕수수', how='즙과 당밀이 곧 당', ferm=[], none=('즙이나 당밀을', '발효해 바로 증류'), dist=[('럼', '주로 당밀'), ('카샤사', '사탕수수 즙')]),
    ]),
]
# 나무 맨 아래 띠: 증류주(또는 와인)에 향 · 단맛 · 증류주를 더한 술
MIX = [('리큐르', '증류주 + 향 · 단맛 · 예거마이스터'), ('주정강화 와인', '와인 + 포도 증류주 · 포트 · 셰리')]
N_MIX = len(MIX)
# 잎 → 그 술을 다룬 챕터. 주소는 body_html이 채움(LINKS).
LEAF_CH = {'맥주': 'beer', '와인': 'wine', '위스키': 'whisky', '청주 · 사케': 'nihonshu', '본격소주 · 아와모리': 'nihonshu', '바이주': 'baijiu',
           '테킬라': 'rum', '메스칼': 'rum', '럼': 'rum', '카샤사': 'rum', '막걸리': 'jeontongju', '약주': 'jeontongju', '증류식 소주': 'jeontongju',
           '희석식 소주': 'jeontongju', '보드카': 'vodka', '브랜디': 'brandy', '그라파': 'brandy', '칼바도스': 'brandy', '진': 'gin',
           '리큐르': 'gin'}
CH_NO = {'beer': '02', 'wine': '03', 'whisky': '04', 'nihonshu': '05', 'baijiu': '06', 'rum': '07', 'jeontongju': '08', 'vodka': '09',
         'brandy': '10', 'gin': '11'}
LINKS = {}
N_FERM = sum(len(c['ferm']) for b in BOUGHS for c in b['cols'])
N_DIST = sum(len(c['dist']) for b in BOUGHS for c in b['cols'])
KO_N = ['영', '하나', '둘', '셋', '넷', '다섯', '여섯', '일곱', '여덟', '아홉', '열', '열하나', '열둘']
TREE_ARIA = ('술의 갈래를 거꾸로 선 나무로 그린 그림. 맨 위 뿌리는 술. 큰 줄기 셋은 곡식, 과일, 풀. '
             + ' '.join(f'{b["name"]} 줄기: ' + ', '.join(
                 f'{c["mat"]}에서 ' + (f'발효주 {"·".join(n for n, _ in c["ferm"])}, ' if c['ferm'] else '')
                 + f'증류주 {"·".join(n for n, _ in c["dist"])}' for c in b['cols']) + '.' for b in BOUGHS)
             + ' 맨 아래 더한 술: ' + ', '.join(n for n, _ in MIX) + '.')


def chip(x, y, w, h, name, sub, col, soft, solid, ns=13, ss=10):
    """잎 하나. 발효주는 옅은 바탕, 증류주는 짙은 바탕. 챕터가 있으면 오른쪽 위에 번호를 달고 그 챕터로 연결."""
    k = LEAF_CH.get(name)
    if k and k in LINKS:
        no = CH_NO[k]
        return (f'<a href="{LINKS[k]}"><title>{name}: {no}번 챕터로</title>' + chip0(x, y, w, h, name, sub, col, soft, solid, ns, ss)
                + f'<circle cx="{x + w - 2:.1f}" cy="{y + 2:.1f}" r="8" fill="#fff" stroke="{col}" stroke-width="1.4"/>'
                + tx(x + w - 2, y + 5.3, no, 9, 800, col, 'middle') + '</a>')
    return chip0(x, y, w, h, name, sub, col, soft, solid, ns, ss)


def chip0(x, y, w, h, name, sub, col, soft, solid, ns=13, ss=10):
    o = [f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h}" rx="9" fill="{tint(col, .3) if solid else soft}" stroke="{col}" stroke-width="{2.2 if solid else 1.3}"/>']
    tc, sc = (col, INK) if solid else (INK, INK2)
    if sub:
        o.append(tx(x + w / 2, y + h / 2 - 2.5, name, ns, 700, tc, 'middle'))
        o.append(tx(x + w / 2, y + h / 2 + 11.5, sub, ss, 500, sc, 'middle', extra=''))
    else:
        o.append(tx(x + w / 2, y + h / 2 + 4.5, name, ns, 700, tc, 'middle'))
    return ''.join(o)


def soil(x0, x1, y):
    """거꾸로 선 나무의 땅. 맨 위에 놓인다."""
    o = [f'<line x1="{x0}" y1="{y}" x2="{x1}" y2="{y}" stroke="{WOOD}" stroke-width="2.2" stroke-linecap="round"/>']
    x = x0 + 6
    while x < x1 - 4:
        o.append(f'<line x1="{x:.0f}" y1="{y - 2}" x2="{x + 6:.0f}" y2="{y - 9}" stroke="{WOOD}" stroke-width="1.2" stroke-linecap="round" stroke-opacity=".55"/>')
        x += 13
    return ''.join(o)


def tree_wide():
    """넓은 화면용. 줄기 셋이 옆으로 벌어지고, 가지마다 발효주가 위, 증류주가 아래에 달린다."""
    W, GUT, GAP, PADR = 1180, 100, 18, 8
    ncol = sum(len(b['cols']) for b in BOUGHS)
    cw = (W - GUT - PADR - GAP * (len(BOUGHS) - 1)) / ncol
    x = GUT
    for b in BOUGHS:
        b['x0'] = x
        for c in b['cols']:
            c['cx'] = x + cw / 2
            x += cw
        b['x1'] = x
        b['cx'] = (b['x0'] + b['x1']) / 2
        x += GAP
    RX = (GUT + W - PADR) / 2
    CH, CG = 38, 6
    nf = max(len(c['ferm']) for b in BOUGHS for c in b['cols'])
    nd = max(len(c['dist']) for b in BOUGHS for c in b['cols'])
    Y_B, BH = 112, 50                    # 줄기 이름표
    Y_M, MH = 200, 46                    # 재료 이름표
    Y_FL = Y_M + MH + 22                 # '발효' 선
    Y_F0 = Y_FL + 14
    FH = nf * CH + (nf - 1) * CG + 24
    Y_F1 = Y_F0 + FH
    Y_DL = Y_F1 + 22                     # '증류' 선
    Y_D0 = Y_DL + 22
    DH = nd * CH + (nd - 1) * CG + 24
    Y_D1 = Y_D0 + DH
    Y_XL = Y_D1 + 22                     # '더하기' 선
    Y_X0 = Y_XL + 22
    XH = CH + 24
    Y_X1 = Y_X0 + XH
    H = Y_X1 + 12
    o = [f'<svg class="tree-w" viewBox="0 0 {W} {H}" role="img" aria-label="{TREE_ARIA}" xmlns="http://www.w3.org/2000/svg">']
    # 띠
    o.append(f'<rect x="{GUT - 8}" y="{Y_F0}" width="{W - GUT + 8 - 2}" height="{FH}" rx="14" fill="#FBFAF6" stroke="{RULE}"/>')
    o.append(f'<rect x="{GUT - 8}" y="{Y_D0}" width="{W - GUT + 8 - 2}" height="{DH}" rx="14" fill="#F1EEE6" stroke="{RULE}"/>')
    # 왼쪽 이름
    o.append(tx(4, Y_F0 + 30, '발효주', 19, 900, INK, font=SERIF))
    o.append(tx(4, Y_F0 + 50, '효모가 만든', 10.5, 500, INK2))
    o.append(tx(4, Y_F0 + 64, '그대로의 술', 10.5, 500, INK2))
    o.append(tx(4, Y_F0 + 84, '도수 약 20%까지', 10, 700, INK3))
    o.append(tx(4, Y_D0 + 30, '증류주', 19, 900, INK, font=SERIF))
    o.append(tx(4, Y_D0 + 50, '끓여서 모은', 10.5, 500, INK2))
    o.append(tx(4, Y_D0 + 64, '진한 술', 10.5, 500, INK2))
    o.append(tx(4, Y_D0 + 84, '발효주보다 센 술', 10, 700, INK3))
    # 맨 아래 띠: 더한 술
    o.append(f'<rect x="{GUT - 8}" y="{Y_X0}" width="{W - GUT + 8 - 2}" height="{XH}" rx="14" fill="{tint(PC, .07)}" stroke="{RULE}"/>')
    o.append(tx(4, Y_X0 + 24, '더한 술', 17, 900, INK, font=SERIF))
    o.append(tx(4, Y_X0 + 42, '향 · 단맛이나', 9.5, 500, INK2))
    o.append(tx(4, Y_X0 + 55, '증류주를 더함', 9.5, 500, INK2))
    xw = (W - 2 - (GUT - 8)) / len(MIX)
    for i, (n, s_) in enumerate(MIX):
        mx = GUT - 8 + xw * (i + .5)
        o.append(chip(mx - 115, Y_X0 + 12, 230, CH, n, s_, PC, PS, False))
    # 땅과 뿌리
    o.append(soil(RX - 250, RX + 250, 12))
    o.append(tx(RX + 258, 16, '땅이 위, 잎이 아래', 10.5, 600, INK3))
    # 굵은 가지: 뿌리 → 줄기
    for b in BOUGHS:
        o.append(f'<path d="M{RX:.1f},62 C{RX:.1f},{Y_B - 8} {b["cx"]:.1f},70 {b["cx"]:.1f},{Y_B + 4}" fill="none" stroke="{WOOD}" '
                 f'stroke-width="9" stroke-linecap="round"/>')
    o.append(f'<line x1="{RX}" y1="12" x2="{RX}" y2="24" stroke="{WOOD}" stroke-width="9"/>')
    o.append(f'<rect x="{RX - 118}" y="20" width="236" height="48" rx="24" fill="#fff" stroke="{INK}" stroke-width="2"/>')
    o.append(tx(RX - 62, 53, '술', 27, 900, INK, 'middle', SERIF))
    o.append(tx(RX - 34, 41, '당 + 효모', 11.5, 700, INK))
    o.append(tx(RX - 34, 57, '→ 알코올과 이산화탄소', 11.5, 500, INK2))
    for b in BOUGHS:
        col = b['color']
        # 가는 가지: 줄기 → 재료
        for c in b['cols']:
            o.append(f'<path d="M{b["cx"]:.1f},{Y_B + BH - 4} C{b["cx"]:.1f},{Y_M - 10} {c["cx"]:.1f},{Y_B + BH + 8} {c["cx"]:.1f},{Y_M + 4}" '
                     f'fill="none" stroke="{WOOD}" stroke-width="5" stroke-linecap="round"/>')
        bw = min(b['x1'] - b['x0'] - 22, 330)
        o.append(f'<rect x="{b["cx"] - bw / 2:.1f}" y="{Y_B}" width="{bw:.1f}" height="{BH}" rx="{BH / 2}" fill="{b['soft']}" stroke="{col}" stroke-width="2"/>')
        o.append(tx(b['cx'], Y_B + 23, b['name'], 20, 900, col, 'middle', SERIF))
        o.append(tx(b['cx'], Y_B + 40, b['cap'], 11, 500, INK2, 'middle'))
        for c in b['cols']:
            cx = c['cx']
            nfc, ndc = len(c['ferm']), len(c['dist'])
            yd_end = Y_D0 + DH / 2 + (ndc * CH + (ndc - 1) * CG) / 2 - 6
            dash = '' if nfc else ' stroke-dasharray="2 6"'
            # 몸통: 재료 → 발효주 띠 → 증류주
            o.append(f'<line x1="{cx:.1f}" y1="{Y_M + MH - 2}" x2="{cx:.1f}" y2="{Y_F0:.1f}" stroke="{WOOD}" stroke-width="3" stroke-linecap="round"/>')
            o.append(f'<line x1="{cx:.1f}" y1="{Y_F0:.1f}" x2="{cx:.1f}" y2="{Y_F1:.1f}" stroke="{WOOD}" stroke-width="3" stroke-linecap="round"{dash}/>')
            o.append(f'<line x1="{cx:.1f}" y1="{Y_F1:.1f}" x2="{cx:.1f}" y2="{yd_end:.1f}" stroke="{WOOD}" stroke-width="3" stroke-linecap="round"/>')
            # 재료 이름표
            mw = cw - 10
            o.append(f'<rect x="{cx - mw / 2:.1f}" y="{Y_M}" width="{mw:.1f}" height="{MH}" rx="10" fill="#fff" stroke="{col}" stroke-width="1.6"/>')
            o.append(tx(cx, Y_M + 19.5, c['mat'], 14, 800, col, 'middle'))
            o.append(tx(cx, Y_M + 35.5, c['how'], 10.5, 500, INK2, 'middle'))
            # 발효주
            chw = cw - 14
            if nfc:
                y = Y_F0 + FH / 2 - (nfc * CH + (nfc - 1) * CG) / 2
                for n, s in c['ferm']:
                    o.append(chip(cx - chw / 2, y, chw, CH, n, s, col, b['soft'], False))
                    y += CH + CG
            else:
                yy = Y_F0 + FH / 2
                o.append(f'<rect x="{cx - chw / 2:.1f}" y="{yy - 21:.1f}" width="{chw:.1f}" height="42" rx="9" fill="#FBFAF6" stroke="{INK3}" '
                         f'stroke-width="1" stroke-dasharray="3 3"/>')
                o.append(tx(cx, yy - 3, c['none'][0], 10.5, 600, INK2, 'middle'))
                o.append(tx(cx, yy + 11, c['none'][1], 10.5, 600, INK2, 'middle'))
            # 증류주
            y = Y_D0 + DH / 2 - (ndc * CH + (ndc - 1) * CG) / 2
            for n, s in c['dist']:
                o.append(chip(cx - chw / 2, y, chw, CH, n, s, col, b['soft'], True))
                y += CH + CG
    # 공정 선: 발효, 증류
    for yl, name, cap in ((Y_FL, '발효', '효모가 당을 알코올로'), (Y_DL, '증류', '끓여서 알코올을 농축'), (Y_XL, '더하기', '향 · 단맛 · 증류주')):
        o.append(f'<line x1="{GUT - 8}" y1="{yl}" x2="{W - 2}" y2="{yl}" stroke="{PC}" stroke-width="1.2" stroke-dasharray="5 5"/>')
        o.append(f'<rect x="0" y="{yl - 11}" width="{GUT - 14}" height="22" rx="11" fill="{tint(PC, .14)}" stroke="{PC}" stroke-width="1.4"/>')
        o.append(tx((GUT - 14) / 2, yl + 4.5, name + ' ↓', 12, 800, PC, 'middle'))
        for b in BOUGHS:
            for c in b['cols']:
                o.append(f'<circle cx="{c["cx"]:.1f}" cy="{yl}" r="5.5" fill="#fff" stroke="{PC}" stroke-width="2.4"/>')
    o.append('</svg>')
    return ''.join(o)


def tree_tall():
    """휴대폰용. 몸통이 왼쪽을 따라 내려가고, 줄기마다 재료별로 발효주(왼쪽)와 증류주(오른쪽)를 나란히 둔다."""
    W, XT, XS, XL = 400, 16, 40, 56
    XR = W - 10                           # 오른쪽 잎의 챕터 번호가 잘리지 않게
    LW = 158                              # 잎 폭
    X1, X2 = XL, XR - LW                  # 발효주 칸, 증류주 칸
    CH, CG = 38, 6
    o = []
    o.append(soil(70, 330, 12))
    o.append(f'<line x1="200" y1="12" x2="200" y2="22" stroke="{WOOD}" stroke-width="8"/>')
    y = 82
    body = []
    for b in BOUGHS:
        col = b['color']
        b['ty'] = y + 23
        body.append(f'<rect x="{XS - 6}" y="{y}" width="{XR - XS + 6}" height="46" rx="23" fill="{b['soft']}" stroke="{col}" stroke-width="2"/>')
        body.append(tx(XS + 14, y + 30, b['name'], 21, 900, col, font=SERIF))
        body.append(tx(XR - 16, y + 28, b['cap'], 11.5, 500, INK2, 'end'))
        y += 46 + 12
        body.append(tx(X1 + LW / 2, y + 10, '발효주', 11, 800, INK2, 'middle'))
        body.append(tx((X1 + LW + X2) / 2, y + 10, '→', 12, 800, PC, 'middle'))
        body.append(tx(X2 + LW / 2, y + 10, '증류주', 11, 800, INK2, 'middle'))
        y += 20
        spine_top = b['ty'] + 23
        for i, c in enumerate(b['cols']):
            nfc, ndc = len(c['ferm']), len(c['dist'])
            n = max(nfc, ndc, 1)
            bh = n * CH + (n - 1) * CG
            c['ty'] = y + 11
            body.append(f'<path d="M{XS},{y + 11} h{XL - XS - 3}" stroke="{WOOD}" stroke-width="3" stroke-linecap="round" fill="none"/>')
            body.append(tx(XL + 2, y + 15.5, c['mat'], 14, 800, col))
            body.append(tx(XR - 2, y + 15, c['how'], 11, 500, INK2, 'end'))
            y += 24
            ym = y + bh / 2
            if nfc:
                yy = ym - (nfc * CH + (nfc - 1) * CG) / 2
                for nme, s in c['ferm']:
                    body.append(chip(X1, yy, LW, CH, nme, s, col, b['soft'], False, 13.5, 10.5))
                    yy += CH + CG
            else:
                body.append(f'<rect x="{X1}" y="{ym - 21:.1f}" width="{LW}" height="42" rx="9" fill="#FBFAF6" stroke="{INK3}" stroke-width="1" stroke-dasharray="3 3"/>')
                body.append(tx(X1 + LW / 2, ym - 3, c['none'][0], 10.5, 600, INK2, 'middle'))
                body.append(tx(X1 + LW / 2, ym + 11, c['none'][1], 10.5, 600, INK2, 'middle'))
            ax = (X1 + LW + X2) / 2
            body.append(f'<path d="M{X1 + LW + 3},{ym:.1f} H{X2 - 4}" stroke="{PC}" stroke-width="1.8" fill="none"/>'
                        f'<path d="M{X2 - 8},{ym - 4:.1f} l5,4 l-5,4" stroke="{PC}" stroke-width="1.8" fill="none" stroke-linejoin="round" stroke-linecap="round"/>')
            yy = ym - (ndc * CH + (ndc - 1) * CG) / 2
            for nme, s in c['dist']:
                body.append(chip(X2, yy, LW, CH, nme, s, col, b['soft'], True, 13.5, 10.5))
                yy += CH + CG
            y += bh + 16
        b['spine'] = (spine_top, b['cols'][-1]['ty'])
        y += 14
    # 맨 아래: 더한 술
    mix_ty = y + 23
    body.append(f'<rect x="{XS - 6}" y="{y}" width="{XR - XS + 6}" height="46" rx="23" fill="{PS}" stroke="{PC}" stroke-width="2"/>')
    body.append(tx(XS + 14, y + 30, '더한 술', 19, 900, PC, font=SERIF))
    body.append(tx(XR - 16, y + 28, '향 · 단맛 · 증류주를 더함', 11.5, 500, INK2, 'end'))
    y += 46 + 12
    for n, s_ in MIX:
        body.append(chip(XL, y, XR - XL - 8, CH, n, s_, PC, PS, False, 13.5, 10.5))
        y += CH + CG
    y += 14
    H = y
    # 몸통과 가지
    last = mix_ty
    o.append(f'<path d="M200,66 C200,84 {XT},60 {XT},96 V{last}" fill="none" stroke="{WOOD}" stroke-width="7" stroke-linecap="round"/>')
    o.append(f'<path d="M{XT},{mix_ty} H{XS - 4}" stroke="{WOOD}" stroke-width="6" stroke-linecap="round" fill="none" stroke-dasharray="2 7"/>')
    for b in BOUGHS:
        o.append(f'<path d="M{XT},{b["ty"]} H{XS - 4}" stroke="{WOOD}" stroke-width="6" stroke-linecap="round" fill="none"/>')
        o.append(f'<path d="M{XS},{b["spine"][0]} V{b["spine"][1]}" stroke="{WOOD}" stroke-width="3" stroke-linecap="round" fill="none"/>')
    o.append(f'<rect x="92" y="20" width="216" height="48" rx="24" fill="#fff" stroke="{INK}" stroke-width="2"/>')
    o.append(tx(124, 53, '술', 27, 900, INK, 'middle', SERIF))
    o.append(tx(150, 41, '당 + 효모', 11.5, 700, INK))
    o.append(tx(150, 57, '→ 알코올과 이산화탄소', 11.5, 500, INK2))
    return (f'<svg class="tree-t" viewBox="0 0 {W} {H:.0f}" role="img" aria-label="{TREE_ARIA}" xmlns="http://www.w3.org/2000/svg">'
            + ''.join(o) + ''.join(body) + '</svg>')


def tree_mini(W=640, H=300):
    """첫 화면 카드에 넣는 작은 나무. 글자는 줄기 이름만, 잎은 점으로."""
    ncol = [len(b['cols']) for b in BOUGHS]
    tot = sum(ncol)
    x0, x1 = 84, W - 14
    cw = (x1 - x0 - 2 * 22) / tot
    o = [f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="거꾸로 선 나무. 맨 위 술에서 곡식, 과일, 풀 세 줄기가 갈라지고, '
         f'가지마다 옅은 잎은 발효주, 짙은 잎은 증류주." xmlns="http://www.w3.org/2000/svg">']
    o.append(soil(W / 2 - 150, W / 2 + 150, 14))
    x = x0
    pos = []
    for b, n in zip(BOUGHS, ncol):
        cxs = [x + cw * (i + .5) for i in range(n)]
        pos.append((b, (x + x + cw * n) / 2, cxs))
        x += cw * n + 22
    for b, bx, cxs in pos:
        o.append(f'<path d="M{W / 2},50 C{W / 2},86 {bx:.1f},58 {bx:.1f},96" fill="none" stroke="{WOOD}" stroke-width="8" stroke-linecap="round"/>')
    o.append(f'<line x1="{W / 2}" y1="14" x2="{W / 2}" y2="24" stroke="{WOOD}" stroke-width="8"/>')
    o.append(f'<rect x="{W / 2 - 46}" y="20" width="92" height="40" rx="20" fill="#fff" stroke="{INK}" stroke-width="2"/>')
    o.append(tx(W / 2, 49, '술', 24, 900, INK, 'middle', SERIF))
    for b, bx, cxs in pos:
        col = b['color']
        for c, cx in zip(b['cols'], cxs):
            o.append(f'<path d="M{bx:.1f},124 C{bx:.1f},146 {cx:.1f},128 {cx:.1f},152 V{262 - (0 if len(c["dist"]) > 1 else 0)}" fill="none" stroke="{WOOD}" '
                     f'stroke-width="3.6" stroke-linecap="round"/>')
        o.append(f'<rect x="{bx - 44:.1f}" y="92" width="88" height="36" rx="18" fill="{b['soft']}" stroke="{col}" stroke-width="2"/>')
        o.append(tx(bx, 117, b['name'], 19, 900, col, 'middle', SERIF))
        for c, cx in zip(b['cols'], cxs):
            # 발효주 잎(옅게): 위 칸, 증류주 잎(짙게): 아래 칸
            for k in range(len(c['ferm'])):
                yy = 156 + k * 15
                o.append(f'<rect x="{cx - 21:.1f}" y="{yy}" width="42" height="12" rx="6.5" fill="{b["soft"]}" stroke="{col}" stroke-width="1.4"/>')
            for k in range(len(c['dist'])):
                yy = 230 + k * 17
                o.append(f'<rect x="{cx - 21:.1f}" y="{yy}" width="42" height="13" rx="6.5" fill="{tint(col, .45)}" stroke="{col}" stroke-width="1.4"/>')
    o.append(f'<line x1="72" y1="219" x2="{W - 10}" y2="219" stroke="{PC}" stroke-width="1.2" stroke-dasharray="5 5"/>')
    o.append(f'<rect x="8" y="209" width="58" height="20" rx="10" fill="{tint(PC, .14)}" stroke="{PC}" stroke-width="1.4"/>')
    o.append(tx(37, 223, '증류 ↓', 11, 800, PC, 'middle'))
    o.append(tx(37, 182, '발효주', 11.5, 800, INK2, 'middle'))
    o.append(tx(37, 255, '증류주', 11.5, 800, INK2, 'middle'))
    o.append('</svg>')
    return ''.join(o)


# ── 다섯 단계 그림 ────────────────────────────────────────
def ico(kind):
    """64×64 그림글자."""
    S = f'stroke="{INK}" stroke-width="1.7" stroke-linejoin="round" stroke-linecap="round"'
    if kind == 'sugar':      # 낟알 → 당
        b = (f'<path d="M14,50 C6,40 8,26 18,16 C28,26 30,40 22,50 Z" fill="#E9C46A" {S}/><path d="M18,22 V46" fill="none" {S}/>'
             f'<path d="M30,34 h8 m-4,-4 l4,4 l-4,4" fill="none" {S}/>'
             f'<path d="M51,20 l9,5.2 v10.6 l-9,5.2 l-9,-5.2 v-10.6 z" fill="#fff" {S}/>'
             + tx(51, 35, '당', 10.5, 800, INK, 'middle'))
    elif kind == 'ferment':  # 발효통과 기포
        b = (f'<path d="M14,18 h36 v30 q0,8 -8,8 h-20 q-8,0 -8,-8 z" fill="#F4E3B5" {S}/><path d="M14,28 h36" fill="none" {S}/>'
             f'<rect x="10" y="12" width="44" height="6" rx="3" fill="#fff" {S}/>'
             + ''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" {S}/>' for x, y, r in ((23, 44, 3.2), (33, 38, 2.4), (41, 46, 2.8), (30, 49, 1.8))))
    elif kind == 'still':    # 증류기
        b = (f'<path d="M10,54 h26 M12,54 c-6,-14 0,-22 6,-25 c2,-1 3,-3 3,-6 h4 c0,3 1,5 3,6 c6,3 12,11 6,25" fill="#D9925B" {S}/>'
             f'<path d="M23,23 c0,-10 4,-13 12,-13 h8 c6,0 8,3 8,9 v15" fill="none" {S}/>'
             f'<rect x="44" y="34" width="14" height="20" rx="3" fill="#DCEBF2" {S}/><path d="M51,38 v4 m0,3 v4" fill="none" {S}/>'
             f'<path d="M18,60 q2,-4 0,-6 M24,61 q2,-4 0,-6 M30,60 q2,-4 0,-6" fill="none" stroke="#D1492E" stroke-width="1.7" stroke-linecap="round"/>')
    elif kind == 'age':      # 오크통과 항아리
        b = (f'<ellipse cx="22" cy="34" rx="16" ry="20" fill="#C99A62" {S}/><path d="M8,26 h28 M8,42 h28 M22,14 v40" fill="none" {S}/>'
             f'<path d="M44,30 h12 c0,3 5,6 5,14 c0,8 -4,12 -11,12 c-7,0 -11,-4 -11,-12 c0,-8 5,-11 5,-14 z" fill="#B7A58A" {S}/>'
             f'<rect x="42" y="26" width="16" height="5" rx="2" fill="#fff" {S}/>')
    else:                    # 병과 잔
        b = (f'<path d="M17,6 h8 v14 c0,5 6,6 6,13 v22 q0,3 -3,3 h-14 q-3,0 -3,-3 v-22 c0,-7 6,-8 6,-13 z" fill="#2E3D33" {S}/>'
             f'<rect x="13.5" y="36" width="15" height="13" rx="1.5" fill="#fff" {S}/>'
             f'<path d="M40,24 h18 c0,12 -3,18 -9,18 c-6,0 -9,-6 -9,-18 z" fill="#fff" {S}/><path d="M41,32 h16 c-1,6 -3,10 -8,10 c-5,0 -7,-4 -8,-10 z" fill="#B83A52"/>'
             f'<path d="M40,24 h18 c0,12 -3,18 -9,18 c-6,0 -9,-6 -9,-18 z M49,42 v14 M42,58 h14" fill="none" {S}/>')
    return f'<svg viewBox="0 0 64 64" aria-hidden="true">{b}</svg>'


STEPS = [
    ('sugar', '① 당', '술의 재료', '효모가 먹을 수 있는 것은 당뿐. 과일은 당을 이미 갖고 있고, 곡식은 녹말을 당으로 바꾸는 <b>당화</b>가 먼저.'),
    ('ferment', '② 발효', '알코올의 탄생', '효모가 당을 먹고 <b>알코올과 이산화탄소</b>를 배출. 여기서 멈추면 맥주, 와인, 막걸리 같은 발효주.'),
    ('still', '③ 증류', '도수 올리기', '발효한 술을 끓여 알코올이 많은 증기만 모으는 과정. 거치면 위스키, 브랜디, 소주 같은 증류주. <b>선택 단계</b>.'),
    ('age', '④ 숙성', '풍미와 부드러움', '오크통, 항아리, 병 속에서 보내는 시간. 그릇이 향을 보태고 시간이 거친 맛을 둥글게 다듬음.'),
    ('serve', '⑤ 병과 잔', '문화', '어디에 담고 어떤 잔으로 어떻게 마시는가. 같은 술도 그릇과 자리에 따라 다른 문화로 정착.'),
]


def steps_html():
    o = ['<ol class="su-steps">']
    for k, n, t, d in STEPS:
        o.append(f'<li>{ico(k)}<div><p class="n">{n}</p><h3>{t}</h3><p>{d}</p></div></li>')
    o.append('</ol>')
    return ''.join(o)


# ── 발효 식 ──────────────────────────────────────────────
def eq_html():
    return ('<div class="chem" role="img" aria-label="포도당 1분자가 효모를 거쳐 에탄올 2분자와 이산화탄소 2분자로 바뀌는 식">'
            '<div style="--k:#FBF1DC"><b>C₆H₁₂O₆</b><span>포도당 1</span></div><p><small>효모</small><i>→</i><small>산소 없이</small></p>'
            '<div style="--k:#F6E0D6"><b>2 C₂H₅OH</b><span>알코올 2</span></div><p><i>+</i></p>'
            '<div style="--k:#E9F0F3"><b>2 CO₂</b><span>이산화탄소 2</span></div></div>')


# ── 당과 효모가 오는 곳: 포도, 몰트, 누룩, 입국 ─────────────────
def start_html():
    import art
    # 싹 튼 보리 낟알 셋
    grain = lambda x, y, r: (f'<g transform="translate({x},{y}) rotate({r})"><path d="M0,-15q-2,-13 7,-21" fill="none" stroke="#8FAA6B" stroke-width="3.4" stroke-linecap="round"/>'
                             '<path d="M-3,14q-5,6 -4,12M1,15q0,7 3,12M4,13q5,4 9,9" fill="none" stroke="#D8C69A" stroke-width="1.8" stroke-linecap="round"/>'
                             '<ellipse rx="8.5" ry="16" fill="#D9B25A"/><path d="M0,-14v28" stroke="#B98E38" stroke-width="1.6"/></g>')
    malt = grain(24, 46, -14) + grain(48, 40, 6) + grain(71, 47, 18)
    # 둥글게 디딘 떡누룩
    dots = ((30, 38), (42, 33), (56, 36), (66, 41), (36, 45), (50, 43), (60, 48), (44, 50))
    nuruk = ('<path d="M12,42v13q0,16 36,16t36,-16v-13z" fill="#C79F5E"/><ellipse cx="48" cy="42" rx="36" ry="17" fill="#E3C68F"/>'
             '<ellipse cx="48" cy="42" rx="24" ry="10" fill="none" stroke="#C9A566" stroke-width="1.6"/>'
             + ''.join(f'<circle cx="{x}" cy="{y}" r="{2.6 if i % 2 else 2}" fill="{"#FFFDF6" if i % 3 else "#A9B98A"}"/>' for i, (x, y) in enumerate(dots)))
    # 낱알마다 곰팡이가 하얗게 핀 찐 쌀
    rice = lambda x, y, r: (f'<g transform="translate({x},{y}) rotate({r})"><ellipse rx="13" ry="7.8" fill="#D9C9A2"/><ellipse cx="-.6" cy="-1" rx="11.4" ry="5.900" fill="#F6EEDB"/>'
                            + ''.join(f'<circle cx="{a}" cy="{b}" r="1.9" fill="#FFFFFF" stroke="#C3B48E" stroke-width=".8"/>' for a, b in ((-9, -4), (-2, -7), (6, -6), (11, 0), (5, 6), (-5, 6), (-11, 1))) + '</g>')
    koji = rice(30, 36, -18) + rice(58, 30, 14) + rice(48, 48, 4) + rice(22, 58, 12) + rice(74, 52, -20) + rice(50, 67, -8)
    pic = lambda g: f'<svg viewBox="0 0 96 88" aria-hidden="true">{g}</svg>'
    head = [(pic(art.grapes(48, 50, .84, FRUIT)), '포도', '와인'), (pic(malt), '몰트', '맥주 · 위스키'), (pic(nuruk), '누룩', '한국의 청주 · 막걸리'), (pic(koji), '입국', '일본의 니혼슈')]
    rows = [('당', [(1, '즙에 이미 있음'), (0, '녹말을 쪼개 만듦'), (0, '녹말을 쪼개 만듦'), (0, '녹말을 쪼개 만듦')]),
            ('효소', [(0, '필요 없음'), (1, '싹트며 생긴 아밀라<wbr>아제'), (1, '곰팡이가 낸 아밀라<wbr>아제'), (1, '곰팡이가 낸 아밀라<wbr>아제')]),
            ('효모', [(1, '껍질에 이미 있음'), (0, '따로 넣음'), (1, '누룩에 이미 있음'), (0, '따로 넣음')])]
    th = ''.join(f'<th scope="col">{g}<b>{n}</b><small>{d}</small></th>' for g, n, d in head)
    tr = ''.join('<tr>' + ''.join(f'<td{" class=on" if on else ""}><small>{k}</small>{t}</td>' for on, t in c) + '</tr>' for k, c in rows)
    return f'<div class="st3 c4"><table><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table></div>'


# ── 증류기 그림 ──────────────────────────────────────────
def still_svg():
    import art
    g = (art.still(150, 236, .95, neck=.9) + ''.join(f'<path d="M{x},268q9,-16 0,-28q-9,12 0,28z" fill="#EE9A5C"/>' for x in (108, 136, 164, 192))
         + ''.join(f'<text x="{x}" y="{y}" class="nb" text-anchor="middle">{n}</text>' for n, x, y in ()))
    pts = [(1, 60, 236), (2, 92, 60), (3, 292, 150), (4, 330, 262)]
    b = ''.join(f'<circle cx="{x}" cy="{y}" r="14" fill="#fff" stroke="#C2452D" stroke-width="2"/><text x="{x}" y="{y + 5}" text-anchor="middle" font-size="15" font-weight="600" fill="#C2452D">{n}</text>' for n, x, y in pts)
    s_ = f'<svg viewBox="30 10 340 270" role="img" aria-label="단식 증류기의 얼개. 솥에서 끓인 알코올이 증기가 되어 목을 넘고 찬물 속 관에서 식어 다시 액체로">{g}{b}</svg>'
    L = [('발효한 술을 가열', '솥(단식 증류기)'), ('알코올이 먼저 증기로', '끓는점: 알코올 약 78℃, 물 100℃'), ('찬물 속에서 식어 다시 액체로', '냉각'), ('도수가 높아진 술', '처음과 끝은 빼고 가운데만 모음')]
    return f'<div class="stillbox">{s_}<ol class="nl solo">' + ''.join(f'<li><i>{i + 1}</i><span><b>{a}</b><small>{b_}</small></span></li>' for i, (a, b_) in enumerate(L)) + '</ol></div>'


# ── 그릇과 잔 ─────────────────────────────────────────────
def vessels_html():
    import art
    import parts
    v = lambda g: f'<svg viewBox="0 0 100 100" aria-hidden="true">{g}</svg>'
    c = lambda k, q, h=84: v(art.cup_at(50, 94, h, k, q))
    return parts.picrow([(c('wine', '#8C2340'), '와인잔', '향이 풀림'), (c('champ', '#EBCB72'), '플루트', '거품을 지킴'), (c('mug', '#E9A93C'), '맥주잔', '거품 넉넉히'),
                         (v(art.can(50, 94, 78)), '캔', '들고 다님'), (c('shot', '#DDE9EE', 66), '소주잔', '한 모금'), (v(art.tokkuri(50, 94, 84)), '도쿠리와 잔', '데운 술'),
                         (c('bowl', '#F4EFE2', 84), '사발', '막걸리'), (c('glencairn', '#C98A2B', 78), '글렌캐런 잔', '향을 모음')], 8)


CSS = r'''
.su-steps{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:12px}
.su-steps li{background:#fff;border:1px solid var(--rule);border-radius:16px;padding:16px 16px 18px;position:relative;min-width:0}
.su-steps li+li::before{content:"";position:absolute;left:-10px;top:44px;width:8px;height:8px;border-top:2.5px solid var(--pc);border-right:2.5px solid var(--pc);transform:rotate(45deg)}
.su-steps svg{display:block;width:64px;height:64px;flex:none}
.su-steps li>div{min-width:0}
.su-steps .n{margin:10px 0 0;font-family:var(--mono);font-size:.78rem;font-weight:700;letter-spacing:.08em;color:var(--pc)}
.su-steps h3{margin:2px 0 6px;font-family:var(--serif);font-weight:900;font-size:1.22rem;letter-spacing:-.03em;line-height:1.25}
.su-steps p{margin:0;font-size:.88rem;line-height:1.6;color:var(--ink-2)}
.su-steps p b{color:var(--ink)}
.su-one{margin:0;padding:18px 22px;border-radius:14px;background:var(--ps);border:1px solid var(--pl);border-left:6px solid var(--pc);color:var(--ink);font-family:var(--serif);font-weight:800;font-size:clamp(1rem,1.7vw,1.14rem);letter-spacing:-.02em;line-height:1.65}
.su-one em{font-style:normal;color:var(--pc)}
.treebox .tree-t{display:none}
.treebox svg{display:block;width:100%;height:auto}
.su-key{display:flex;flex-wrap:wrap;gap:8px 18px;margin:0 0 14px;font-size:.84rem;color:var(--ink-2)}
.su-key span{display:inline-flex;align-items:center;gap:7px;white-space:nowrap}
.su-key i{display:inline-block;width:26px;height:14px;border-radius:7px;border:1.4px solid var(--c);background:var(--s)}
.su-key i.d{background:color-mix(in srgb,var(--c) 30%,#fff);border-width:2.2px}
.su-3{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px}
.su-c{background:#fff;border:1px solid var(--rule);border-top:6px solid var(--c);border-radius:16px;padding:18px 20px 20px;min-width:0}
.su-c .k{margin:0;font-family:var(--mono);font-size:.72rem;font-weight:700;letter-spacing:.12em;color:var(--c)}
.su-c h3{margin:2px 0 0;font-family:var(--serif);font-weight:900;font-size:1.4rem;letter-spacing:-.03em;color:var(--c)}
.su-c .l{margin:4px 0 0;font-weight:700;font-size:.93rem}
.su-c p.d{margin:12px 0 0;font-size:.9rem;color:var(--ink-2)}
.su-c p.d b{color:var(--ink)}
.su-c ul{list-style:none;margin:12px 0 0;padding:0;display:grid;gap:6px}
.su-c li{font-size:.86rem;line-height:1.5;color:var(--ink-2);padding:8px 12px;border-radius:10px;background:var(--s)}
.su-c li b{color:var(--ink)}
.su-eq{display:flex;flex-wrap:wrap;align-items:center;justify-content:center;gap:10px 14px;padding:6px 0 2px}
.su-eq .m{min-width:150px;padding:14px 18px;border-radius:14px;text-align:center;border:1.6px solid var(--rule);background:#fff}
.su-eq .m b{display:block;font-family:var(--mono);font-size:1.3rem;font-weight:700;letter-spacing:-.01em;white-space:nowrap}
.su-eq .m span{display:block;margin-top:2px;font-size:.84rem;font-weight:700;color:var(--ink-2)}
.su-eq .m.in{background:#FBF1DC;border-color:#E9C46A}
.su-eq .m.a{background:var(--ps);border-color:var(--pc)}
.su-eq .m.a b{color:var(--pc)}
.su-eq .m.c{background:#EEF3F5;border-color:#B8C7CE}
.su-eq .ar{display:flex;flex-direction:column;align-items:center;color:var(--pc);font-size:.8rem;font-weight:700}
.su-eq .ar i{font-style:normal;line-height:1.3}
.su-eq .ar svg{width:60px;height:14px}
.su-eq .pl{font-family:var(--mono);font-size:1.4rem;font-weight:700;color:var(--ink-3)}
.su-pairs{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:8px 16px}
.su-pairs li{display:grid;grid-template-columns:minmax(0,1fr) 34px minmax(0,1fr);align-items:center;gap:6px;font-size:.9rem}
.su-pairs b,.su-pairs strong{display:block;padding:8px 12px;border-radius:10px;border:1.4px solid var(--c);line-height:1.35;min-width:0}
.su-pairs b{background:var(--s);font-weight:700}
.su-pairs strong{background:color-mix(in srgb,var(--c) 22%,#fff);border-width:2.2px;color:var(--ink);font-weight:800}
.su-pairs small{display:block;font-size:.76rem;font-weight:500;opacity:.85}
.su-pairs i{font-style:normal;text-align:center;color:var(--pc);font-weight:800;font-size:.72rem;line-height:1.2}
.su-vs{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(8,minmax(0,1fr));gap:6px;text-align:center}
.su-vs li{min-width:0;padding:8px 4px 4px}
.su-vs svg{display:block;height:84px;width:auto;margin:0 auto 8px}
.su-vs b{display:block;font-size:.9rem}
.su-vs span{display:block;font-size:.76rem;line-height:1.4;color:var(--ink-3)}
.su-next{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:16px}
.su-next a{display:block;background:#fff;border:1px solid var(--rule);border-left:8px solid var(--c);border-radius:16px;padding:18px 22px 20px;text-decoration:none;min-width:0}
.su-next a:hover,.su-next a:focus-visible{border-color:var(--c);outline:none;box-shadow:0 10px 26px rgba(23,25,27,.08)}
.su-next .k{margin:0;font-family:var(--mono);font-size:.74rem;font-weight:700;letter-spacing:.12em;color:var(--c)}
.su-next h3{margin:2px 0 6px;font-family:var(--serif);font-weight:900;font-size:1.5rem;letter-spacing:-.03em}
.su-next p{margin:0;font-size:.9rem;color:var(--ink-2)}
.sb-home i{background:linear-gradient(90deg,#E9A320 50%,#7B1E3A 50%)}
@media (max-width:1000px){
  .su-steps{grid-template-columns:repeat(3,minmax(0,1fr))}
  .su-steps li+li::before{display:none}
  .su-3{grid-template-columns:minmax(0,1fr)}
  .su-vs{grid-template-columns:repeat(4,minmax(0,1fr))}
}
@media (max-width:760px){
  .treebox .tree-w{display:none}
  .treebox .tree-t{display:block}
}
@media (max-width:640px){
  .su-steps{grid-template-columns:minmax(0,1fr)}
  .su-steps li{display:flex;align-items:flex-start;gap:14px;padding:14px 16px}
  .su-steps svg{width:56px;height:56px}
  .su-steps .n{margin:0}
  .su-one{padding:18px 18px}
  .su-eq{gap:6px}
  .su-eq .m{min-width:0;flex:1 1 100%;padding:12px 10px}
  .su-eq .pl{flex-basis:100%;text-align:center;line-height:1}
  .su-eq .m b{font-size:1.1rem}
  .su-eq .ar{flex-basis:100%;flex-direction:row;justify-content:center;gap:8px}
  .su-eq .ar svg{transform:rotate(90deg);width:34px}
  .su-pairs,.su-next{grid-template-columns:minmax(0,1fr)}
}
'''


def body_html(beer_href, wine_href, whisky_href=None, nihonshu_href=None, baijiu_href=None, more=()):
    import re
    LINKS.clear()
    for k, h in (('beer', beer_href), ('wine', wine_href), ('whisky', whisky_href), ('nihonshu', nihonshu_href), ('baijiu', baijiu_href)):
        if h:
            LINKS[k] = h
    for m in more:
        g = re.search(r'\.\./(\w+)/', m[0])
        if g:
            LINKS[g.group(1)] = m[0]
    o = []
    # 01 한눈에
    o.append(sec('01', 'story', '한 줄로 줄인 술', '재료가 무엇이든 술이 되는 길은 하나. 당이 있어야 하고, 효모가 그 당을 알코올로 바꿔야 함. 나머지는 그 위에 쌓는 선택.'))
    o.append('<p class="su-one">술 = <span style="white-space:nowrap"><em class="hi">당</em>을</span> 효모가 <span style="white-space:nowrap"><em class="hi">알코올</em>로</span> 바꾼 음료.<br>알코올은 <span style="white-space:nowrap"><em class="hi">기분</em>을</span>, 남은 재료의 향과 맛은 술의 <span style="white-space:nowrap"><em class="hi">개성</em>을</span>, 숙성은 부드러움을, 병과 잔은 <span style="white-space:nowrap"><em class="hi">문화</em>를</span> 담당.</p>')
    o.append(steps_html())

    # 02 나무
    key = ''.join(f'<span><i style="--c:{b["color"]};--s:{b["soft"]}"></i><i class="d" style="--c:{b["color"]};--s:{b["soft"]}"></i>{b["name"]} 줄기</span>'
                  for b in BOUGHS)
    o.append('</section>')
    o.append(sec('02', 'tree', '술의 갈래: 거꾸로 선 나무',
                 '뿌리는 하나, 큰 줄기는 재료에 따라 셋. 가지마다 <b>발효한 그대로 마시면 발효주</b>, <b>그것을 끓여 모으면 증류주</b>. '
                 '맨 아래는 이미 만든 술에 향이나 단맛, 증류주를 더한 술. 아래로 내려갈수록 손이 더 간 술. 잎의 번호는 그 술을 다룬 챕터, 누르면 이동.'))
    o.append(chart('재료에서 한 잔까지', f'<div class="su-key">{key}<span>옅은 잎 = 발효주</span><span>짙은 잎 = 증류주</span><span>구리빛 잎 = 더한 술</span><span>동그라미 번호 = 챕터</span></div>'
                   f'<div class="treebox">{tree_wide()}{tree_tall()}</div>',
                   f'줄기 3 · 가지 8 · 발효주 {N_FERM} · 증류주 {N_DIST} · 더한 술 {N_MIX}',
                   '같은 가지의 위아래는 재료가 같은 짝. 맥주와 위스키는 보리에서, 와인과 브랜디는 포도에서, 막걸리와 증류식 소주는 쌀에서 출발. '
                   '다만 위의 술을 그대로 끓인다는 뜻은 아님. 같은 용설란이라도 풀케는 수액을 발효한 술, 테킬라는 구운 속살의 즙을 발효해 증류한 술.'))
    o.append(box('맨 아래 띠와 나무에 달지 않은 술', '<b>더한 술</b>은 바탕이 되는 술이 여러 가지에 걸치므로 맨 아래 띠에 따로 둠. 포트와 셰리 같은 주정강화 와인은 와인에 포도 증류주를 더한 술. 리큐르는 증류한 알코올에 식물의 향과 단맛을 더한 술로, 약초와 과일 56가지를 우린 예거마이스터가 여기. '
                 '<b>나무 밖의 재료</b>도 있음. 꿀을 물에 타서 발효하면 미드, 말젖을 발효하면 쿠미스.'))

    # 03 당
    o.append('</section>')
    o.append(sec('03', 'sugar', '출발점은 당', '효모가 알코올로 바꾸는 것은 당. 녹말은 먼저 당으로 바꿔야 함. 그래서 재료가 무엇이냐에 따라 술의 첫 단계가 갈림.'))
    o.append(chart('포도, 몰트, 누룩, 입국: 당과 효모가 오는 곳', start_html(), '붉은 글씨 = 재료가 이미 갖춘 것',
                   '<b>몰트</b>: 보리가 싹트는 동안 아밀라아제 두 가지가 깨어남. 하나가 긴 녹말을 토막 내면, 다른 하나가 끝에서부터 맥아당을 떼어 냄. 그대로 두면 싹이 녹말을 먹고 자라니, 가마에서 말려 싹은 멈추고 효소는 살려 둠. '
                   '<b>포도</b>: 껍질의 야생 효모가 발효를 시작하면, 알코올에 강한 양조 효모(사카로미세스)가 이어받아 끝까지 발효. 이 효모는 포도에는 드물고 양조장에 살던 것인 경우가 많음. '
                   '<b>누룩</b>: 곰팡이와 효모가 함께 자란 덩어리. 곰팡이의 효소가 녹말을 쪼개면 효모가 알코올로 바꿈. <b>입국</b>: 찐 쌀에 곰팡이만 키운 것으로 일본 이름은 코지. 효소만 있어 효모는 따로 길러 넣음.'))
    o.append('<p class="memo">위는 옛 방식의 뼈대. 요즘은 와인에도 배양한 효모를 넣는 곳이 많고, 증류식 소주도 누룩 대신 쌀에 곰팡이만 키운 「입국」을 주로 사용.</p>')
    c3 = [
        (GRAIN, GRAIN_S, 'GRAIN', '곡식', '녹말을 당으로: 당화',
         '보리, 쌀, 수수, 옥수수의 알갱이는 <b>녹말</b> 덩어리. 녹말은 당이 길게 이어진 사슬이라 효소로 끊어 줘야 발효 시작. 밥을 오래 씹으면 달아지는 것도 침 속 효소가 사슬을 끊기 때문.',
         [('맥아(몰트)', '싹을 틔워 말린 보리가 스스로 만든 효소 아밀라아제로 당화. 맥주와 위스키의 방식'),
          ('누룩 · 코지', '곡식에 피운 곰팡이의 효소로 당화. 청주와 막걸리, 사케, 황주, 바이주의 방식')]),
        (FRUIT, FRUIT_S, 'FRUIT', '과일', '당이 이미 있음',
         '포도와 사과의 즙에는 효모가 바로 먹을 수 있는 <b>당</b>이 들어 있음. 으깨거나 짜면 곧바로 발효 가능.',
         [('포도', '즙의 당이 그대로 알코올로. 와인'), ('사과 · 배', '짠 즙을 발효. 사이더와 페리')]),
        (PLANT, PLANT_S, 'PLANT', '풀', '줄기와 속살의 당',
         '사탕수수는 볏과의 풀, 용설란은 잎이 두꺼운 다육식물. 둘 다 열매가 아닌 <b>몸통</b>에 당분을 저장.',
         [('용설란', '속살(피냐)을 구운 뒤 으깨 즙을 얻음. 테킬라의 첫 단계'), ('사탕수수', '줄기 즙이 곧 설탕물. 즙이나 설탕을 뽑고 남은 당밀을 발효')]),
    ]
    o.append('<div class="su-3">' + ''.join(
        f'<article class="su-c" style="--c:{c};--s:{s}"><p class="k">{en}</p><h3>{n}</h3><p class="l">{l}</p><p class="d">{d}</p>'
        f'<ul>{"".join(f"<li><b>{a}</b> · {b_}</li>" for a, b_ in li)}</ul></article>' for c, s, en, n, l, d, li in c3) + '</div>')
    o.append(chart('당화와 발효의 순서로 본 세 가지 방식', table(
        ['방식', '순서', '대표 술'],
        [['단발효', '당이 이미 있어 발효만 진행', '와인 같은 과실주'],
         ['단행복발효', '당화를 먼저 끝낸 뒤 발효', '맥주'],
         ['병행복발효', '한 통 안에서 당화와 발효가 동시에 진행', '약주, 청주, 사케, 막걸리(탁주)']], minw=520),
        '발효주의 세 갈래', '당이 생기는 대로 효모가 알코올로 바꾸니 도수가 높이 오름. 사케가 발효만으로 약 20%까지 가는 까닭.'))

    # 04 발효
    o.append('</section>')
    o.append(sec('04', 'ferment', '발효: 효모가 하는 일', '효모는 눈에 보이지 않는 작은 생물. 산소가 없는 곳에서 당을 먹고 알코올과 이산화탄소를 내놓음.'))
    o.append(chart('당 하나가 알코올 둘, 이산화탄소 둘로', eq_html(), '알코올 발효의 식',
                   '당 100 g이 모두 바뀌면 알코올 약 51 g, 이산화탄소 약 49 g. 이 이산화탄소를 가두면 맥주와 샴페인의 거품, 날려 보내면 잔잔한 와인과 청주.'))
    o.append('<div class="su-3">'
             f'<article class="su-c" style="--c:{PC};--s:{PS}"><p class="k">ALCOHOL</p><h3>알코올</h3><p class="l">기분을 바꾸는 성분</p>'
             '<p class="d">술의 알코올은 <b>에탄올</b>. 마신 사람을 취하게 하는 성분. '
             '주세법은 알코올분 1도 이상의 음료를 술로 정의.</p></article>'
             f'<article class="su-c" style="--c:{PC};--s:{PS}"><p class="k">LIMIT</p><h3>도수의 한계</h3><p class="l">알코올은 효모에게도 독</p>'
             '<p class="d">알코올이 짙어질수록 효모가 버티기 어려워 발효에는 한계. <b>발효만으로 닿는 도수는 사케의 약 20%가 가장 높은 축</b>. 그보다 센 술은 증류가 필요.</p></article>'
             f'<article class="su-c" style="--c:{PC};--s:{PS}"><p class="k">FLAVOR</p><h3>향과 맛</h3><p class="l">알코올 뒤에 남는 것</p>'
             '<p class="d">발효주는 도수가 낮은 대신 재료에서 온 성분이 그대로 남는 술. <b>재료 자체의 향</b>(포도, 볶은 맥아, 홉, 구운 용설란)이 술마다 다른 개성 형성.</p></article>'
             '</div>')

    # 05 증류
    o.append('</section>')
    o.append(sec('05', 'distill', '증류: 끓여서 알코올만 모으기', '알코올은 물보다 낮은 온도(약 78℃)에서 끓음. 발효한 술을 데우면 알코올이 많은 증기가 먼저 올라오고, 이를 식히면 도수 높은 술.'))
    pairs = [(GRAIN, GRAIN_S, '곡식 술덧', '맥주처럼 당화해 발효', '위스키', ''), (FRUIT, FRUIT_S, '와인', '포도', '브랜디', '코냑이 대표'),
             (GRAIN, GRAIN_S, '쌀 술덧', '누룩으로 빚은 술', '증류식 소주', ''), (FRUIT, FRUIT_S, '사이더', '사과', '칼바도스', ''),
             (GRAIN, GRAIN_S, '수수 술덧', '고체 발효', '바이주', ''), (PLANT, PLANT_S, '용설란 즙', '구운 속살', '테킬라', '메스칼도 용설란 증류주'),
             (GRAIN, GRAIN_S, '곡식 · 감자', '발효액', '보드카 · 진', ''), (PLANT, PLANT_S, '사탕수수', '즙 또는 당밀', '럼 · 카샤사', '')]
    ph = '<ul class="gd">' + ''.join(f'<li><div><small>{a}{f" · {a2}" if a2 else ""}</small><b>→ {d}</b>{f"<small>{d2}</small>" if d2 else ""}</div></li>' for c, s, a, a2, d, d2 in pairs) + '</ul>'
    o.append('<div class="g2">' + chart('단식 증류기의 얼개', still_svg(), '솥 하나로 한 번씩 끓이는 방식',
                                        '솥으로 한 번 끓여서는 도수가 덜 오름. 코냑은 약 9%의 와인을 한 번 끓이면 28~32%, 그 술을 다시 끓여야 70~72%. '
                                        '그래서 스카치 몰트 위스키와 테킬라도 두 번이 기본이고, 아일랜드 팟 스틸 위스키는 세 번이 전통. '
                                        '반대로 일본의 본격소주와 아와모리는 원료의 풍미를 살리려 <b>한 번만</b> 증류.')
             + chart('발효한 것을 증류하면', ph, '위의 술을 끓여 모으면 아래의 술', '') + '</div>')
    o.append(chart('증류기의 두 가지', table(
        ['', '단식 증류기', '연속식 증류기'],
        [['방식', '솥에 넣고 한 번씩 끓임', '탑 안에서 쉬지 않고 연속 증류'],
         ['결과', '도수는 덜 오르지만 재료의 향이 많이 남음', '도수가 높고 맛이 깨끗함'],
         ['대표 술', '코냑, 몰트 위스키, 증류식 소주, 일본의 본격소주', '보드카, 블렌디드 위스키에 섞는 곡물 위스키, 주정, 일본의 갑류소주'],
         ], minw=560), '어떤 증류기를 쓰느냐가 술의 성격을 결정',
        '소주가 둘로 갈리는 까닭도 증류기. 탑에서 85% 이상으로 뽑은 깨끗한 알코올 「주정」에 물을 타면 희석식 소주, 솥으로 한두 번 끓여 원료의 향을 남기면 증류식 소주. '
        '일본의 갑류소주와 본격소주도 이렇게 갈림.'))

    # 06 숙성
    o.append('</section>')
    o.append(sec('06', 'aging', '숙성: 그릇과 시간', '갓 만든 술을 어떤 그릇에서 얼마나 쉬게 하느냐가 마지막 맛을 정함. 그릇마다 술에 보태는 것이 다르기 때문.'))
    ag = [
        ('OAK', '오크통', '나무의 성분이 술에 녹아듦', '안쪽을 불로 그을린 통에 술을 담으면 나무의 타닌과 리그닌이 녹아 나와 색과 향과 떫은맛이 됨. 그래서 스카치는 3년, 코냑은 2년처럼 통에서 보낼 햇수를 법으로 정한 술이 많음. 기다리는 동안 술은 해마다 조금씩 증발하고, 그 몫의 이름이 「천사의 몫」.',
         '위스키, 브랜디, 럼, 레드 와인'),
        ('CLAY', '항아리', '향 대신 시간을 주는 그릇', '구운 흙은 제 맛을 거의 보태지 않음. 그래서 나무 향 없이 술 자체의 맛으로 익음. 중국의 황주는 도기 항아리에서 1~3년. 조지아의 크베브리는 땅에 묻는 달걀 모양의 큰 토기로, 와인을 빚고 익히고 보관하는 일을 한 그릇에서 마침.',
         '황주, 크베브리 와인'),
        ('PIT', '구덩이', '숙성보다 먼저, 발효할 때 향을 주는 흙', '중국의 바이주 가운데 향이 짙은 농향형은 찐 곡식을 진흙 구덩이에 묻어 발효. 진흙에 사는 미생물이 특유의 향을 만들어, 구덩이가 곧 술의 성격.',
         '농향형 바이주'),
        ('TIME', '병과 시간', '와인은 변하고 위스키는 멈춤', '와인은 병 속에서도 천천히 변해, 샴페인은 병에서 15개월 이상 익힌 뒤에야 세상에 나옴. 반대로 위스키는 나무에서 맛을 얻는 술이라 병에 담는 순간 멈춤. 12년산은 통에서 보낸 햇수가 12년이라는 뜻.',
         '와인, 샴페인'),
    ]
    o.append('<div class="fcards c4">' + ''.join(
        f'<article class="fcard" style="--fc:{PC};--fs:{PS}"><div class="fc-top"><div><p class="fc-no">{k}</p><h3>{n}</h3><p class="fc-line">{l}</p></div></div>'
        f'<p class="fc-desc">{d}</p><div class="fc-chips">{"".join(f"<span>{e}</span>" for e in ex.split(", "))}</div></article>' for k, n, l, d, ex in ag) + '</div>')
    o.append(box('숙성하지 않는 것도 선택', '보드카와 진, 일부 테킬라와 럼처럼 바로 병에 담는 술도 많음. '
                 '숙성은 좋은 술의 조건이 아니라 술의 성격을 정하는 갈림길.'))
    def _l(k, t):
        return f'<a href="{LINKS[k]}">{t}</a>' if k in LINKS else t
    o.append(chart('섞어서 맞추기, 그리고 물 말고 더할 수 있는 것', table(['술', '법과 공식 문서가 정한 것'], [
        [_l('whisky', '스카치 위스키'), '색을 맞추는 캐러멜만. 여러 통을 섞으면 가장 어린 위스키의 나이를 적음'],
        [_l('whisky', '버번 · 스트레이트'), '색·향·블렌딩 재료 모두 불가(미국)'],
        [_l('brandy', '코냑'), '캐러멜, 설탕, 참나무 조각 우린 물. 셋을 합쳐 도수계 눈금이 4도 넘게 어긋나지 않을 만큼'],
        [_l('rum', '럼(EU)'), '캐러멜은 색 맞춤만, 단맛 1 L에 20 g 이하. 향료 금지'],
        [_l('rum', '테킬라'), '캐러멜·참나무 추출물·글리세린·설탕 시럽을 무게의 1% 이하(블랑코는 불가)'],
        [_l('vodka', '보드카(EU)'), '단맛 1 L에 8 g 이하. 색 금지'],
        [_l('gin', '런던 진'), '단맛 1 L에 0.1 g 이하. 색 금지'],
        [_l('gin', '리큐르(EU)'), '단맛 1 L에 100 g 이상이 리큐르의 조건. 색 가능'],
        [_l('nihonshu', '준마이 니혼슈'), '쌀·쌀 코지·물만. 혼조조·긴조는 양조 알코올을 백미 무게의 10% 이하'],
        [_l('nihonshu', '본격소주'), '증류 뒤 설탕 등을 더하면 「본격소주」 표시 불가'],
        [_l('baijiu', '바이주'), '발효에서 저절로 생긴 것 말고는 색도 향도 맛도 더할 수 없음. 해가 다른 같은 술끼리 섞어 맛을 맞춤'],
        [_l('jeontongju', '탁주(막걸리)'), '감미료, 산, 아미노산류, 식물 등 시행령이 정한 재료 가능'],
    ], minw=340), '많은 술이 여러 통·여러 해의 원액을 섞어 맛을 맞춤. 그 뒤 무엇을 더할 수 있는지는 술마다 법이 다름',
        '근거 법령은 각 챕터의 같은 이름 표에.'))

    # 07 병과 잔
    o.append('</section>')
    o.append(sec('07', 'serve', '병과 잔: 마시는 방식이 문화', '같은 술도 어디에 담아 어떤 잔으로 마시느냐에 따라 맛과 자리가 달라짐. 넓은 볼은 <b>향</b>을 풀어 주고, 좁은 플루트는 <b>거품</b>을 지키고, 작은 잔은 독한 술을 <b>한 모금</b>으로 나눔.'))
    o.append(chart('술마다 다른 그릇', vessels_html(), '모양마다 있는 까닭', '잔의 크기가 한 번에 마시는 양을, 병의 크기가 나누는 사람 수를 정함.'))

    # 08 이어지는 이야기
    o.append('</section>')
    o.append(sec('08', 'next', '이어지는 이야기', f'나무의 가지 하나하나가 따로 풀어 갈 주제. 지금 열려 있는 가지는 {KO_N[2 + sum(1 for h in (whisky_href, nihonshu_href, baijiu_href) if h) + len(more)]}.'))
    o.append(f'<div class="su-next"><a href="{beer_href}" style="--c:{GRAIN}"><p class="k">곡식 줄기 · 보리 가지의 발효주</p><h3>맥주저장창고</h3>'
             '<p>라거, 에일, 자연발효 세 갈래와 14개 스타일, 세계의 브랜드.</p></a>'
             f'<a href="{wine_href}" style="--c:{FRUIT}"><p class="k">과일 줄기 · 포도 가지의 발효주</p><h3>와인의 세계</h3>'
             '<p>큰 갈래와 품종, 만드는 법, 여덟 쪽으로 나눈 나라별 산지와 대표 와인.</p></a>'
             + (f'<a href="{whisky_href}" style="--c:#9C5B14"><p class="k">곡식 줄기 · 보리 가지의 증류주</p><h3>위스키의 풍미</h3>'
                '<p>곡물, 피트, 증류기, 통, 기후와 시간. 한 잔의 향이 오는 길.</p></a>' if whisky_href else '')
             + (f'<a href="{nihonshu_href}" style="--c:#2F4B7C"><p class="k">곡식 줄기 · 쌀 가지의 발효주와 증류주</p><h3>니혼슈와 본격소주</h3>'
                '<p>코지로 빚는 두 술. 곰팡이, 빚는 단계, 정미비율, 산지 지도.</p></a>' if nihonshu_href else '')
             + (f'<a href="{baijiu_href}" style="--c:#A3352B"><p class="k">곡식 줄기 · 수수 가지의 증류주</p><h3>바이주?백주?빼갈?</h3>'
                '<p>곡을 띄우고 구덩이에 묻어 시루로 내리는 중국의 술. 열두 향형, 산지 지도, 규칙과 마시는 법.</p></a>' if baijiu_href else '')
             + ''.join(f'<a href="{h}" style="--c:{c}"><p class="k">{k}</p><h3>{t}</h3><p>{d}</p></a>' for h, c, k, t, d in more) + '</div>')
    o.append('</section>')
    return ''.join(o)


SOURCES = [   # (제목, 주소) — 직접 열어 읽은 자료만 적는다.
    ('식품안전나라(식품의약품안전처), 술의 정의와 종류: 주세법의 술 정의, 발효주와 증류주, 발효 방식 세 갈래, 리큐르', 'https://www.foodsafetykorea.go.kr/portal/healthyfoodlife/alType.do'),
    ('Comprehensive Reviews in Food Science and Food Safety (2025), 제분과 당화 총설: 싹트는 보리의 아밀라아제와 녹말 분해', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC12333336'),
    ('The Open University OpenLearn, 맥아 만들기: 싹이 트며 깨어나는 아밀라아제', 'https://www.open.edu/openlearn/mod/oucontent/view.php?id=83423&section=1.4'),
    ('Truth in wine yeast (2022): 포도 껍질의 효모와 사카로미세스, 배양 효모를 넣는 관행', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC9049622'),
    ('Frontiers in Microbiology (2016), 포도밭의 효모: 사카로미세스는 포도에 드물고 양조장의 효모가 뒤를 이음', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC4770031'),
    ('IntechOpen (2017), Concept of Nuruk on Brewing Technology: 누룩의 곰팡이, 효모, 젖산균과 아밀라아제', 'https://www.intechopen.com/chapters/56133'),
    ('국내 전통누룩에서 분리한 증류식 소주용 효모의 특성 (2015): 누룩 속의 효모, 희석식 소주의 등장', 'https://www.koreascience.or.kr/article/JAKO201530861234979.pdf'),
    ('무증자 쌀 발효 증류식 소주의 제조 가능성 (2023): 요즘 증류식 소주의 입국과 누룩', 'https://koreascience.kr/article/JAKO202307957740787.pdf'),
    ('The Open University OpenLearn, The science of alcohol: 효모의 알코올 발효', 'https://www.open.edu/openlearn/mod/oucontent/view.php?id=83424&section=2.3'),
    ('The Canadian Encyclopedia, Yeast: 효모는 단세포 균류', 'https://www.thecanadianencyclopedia.ca/en/article/yeast'),
    ('LibreTexts Chemistry, Distilled Spirits: 에탄올의 끓는점, 증류기, 증류주의 재료, 통 숙성', 'https://chem.libretexts.org/Bookshelves/Biological_Chemistry/Fermentation_in_Food_Chemistry_(Graham)/01:_Modules/1.16:_Distilled_Spirits'),
    ("Difford's Guide, Distillation: Pot v Column distillation: 단식 증류기와 연속식 증류기의 차이", 'https://www.diffordsguide.com/encyclopedia/209/bws/distillation-pot-v-column-distillation'),
    ('JETRO 게재 자료, Skills of Sake Making: 코지의 당화, 병행복발효, 발효만으로 약 20%', 'https://www.jetro.go.jp/ext_images/austria/Sake/SkillsOfSakeMaking.pdf'),
    ('JETRO, Shochu 101: 본격 쇼추와 갑류 쇼추, 아와모리', 'https://www.jetro.go.jp/en/discovershochu/shochu101.html'),
    ('경남신문 (2022.7.14): 희석식 소주와 증류식 소주의 차이, 주정', 'https://knnews.co.kr/news/articleView.php?idxno=1381205'),
    ('일본 정부 홍보 Highlighting Japan (2025.3), 사쓰마 쇼추: 모로미를 1회 증류, 원료의 향과 풍미를 살리는 방법', 'https://www.gov-online.go.jp/hlj/ja/march_2025/march_2025-05.html'),
    ('일본 국토교통성 다언어 해설, 아와모리의 제조 공정: 보통 한 번만 증류', 'https://www.mlit.go.jp/tagengo-db/R1-01305.html'),
    ('일본 국세청 「酒のしおり」 2025, 주류의 품목 정의: 연속식 증류 소주(36도 미만)와 단식 증류 소주(45도 이하)', 'https://www.nta.go.jp/taxes/sake/shiori-gaikyo/shiori/2025/pdf/0009.pdf'),
    ('Frontiers in Microbiology (2022), 농향형 바이주의 고체 발효: 재료, 진흙 구덩이와 미생물', 'https://frontiersin.org/articles/10.3389/fmicb.2021.811788/full'),
    ('Frontiers in Microbiology (2022), Chinese Baijiu: 수수와 대곡', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC9245514'),
    ('Frontiers in Microbiology (2020), 황주의 향 형성: 재료와 누룩, 도기 항아리 1~3년 저장', 'https://www.frontiersin.org/articles/10.3389/fmicb.2020.580247/full'),
    ('UNESCO 인류무형문화유산, 조지아의 전통 크베브리 와인 양조법 (2013년 등재)', 'https://ich.unesco.org/en/RL/ancient-georgian-traditional-qvevri-wine-making-method-00870'),
    ('WIPO, Liquid Gold from the Agave: 테킬라 만드는 순서, 풀케', 'https://www.wipo.int/en/web/ip-advantage/w/stories/liquid-gold-from-the-agave'),
    ('Regulation (EU) 2019/787 부속서 I: 럼, 위스키, 브랜디, 그라파, 사과와 배 증류주, 보드카, 진의 정의', 'https://www.legislation.gov.uk/eur/2019/787/annexes/adopted/data.pdf'),
    ('BNIC(코냑 사무국), 코냑의 두 번 증류', 'https://china.cognac.fr/en/knowhow.php?no=160'),
    ('Scotch Whisky Technical File(2019, 영국 정부 게시): 몰트 스카치 위스키는 보통 두 번 증류(워시 스틸, 스피릿 스틸)', 'https://assets.publishing.service.gov.uk/media/5fd36667e90e07662ed92c85/Scotch_Whisky_Technical_File_-_June_2019.pdf'),
    ('Irish Whiskey 제품 명세(영국 정부 게시): 아일랜드 위스키는 세 번 증류가 전통, 두 번 증류도 허용', 'https://assets.publishing.service.gov.uk/media/5fd34980d3bf7f305ffa7ed2/irish-whiskey-spec.pdf'),
    ('Scotch Whisky Association, FAQs: 위스키는 병 속에서 더 익지 않음', 'https://scotch-whisky.org.uk/discover/faqs'),
    ('Smithsonian Magazine (2014.6.30): 럼과 카샤사의 차이', 'https://www.smithsonianmag.com/arts-culture/you-know-rum-what-cachaca-180951700/'),
    ('San Diego Zoo, Sugarcane: 사탕수수는 볏과의 큰 풀, 줄기에 당분', 'https://animals.sandiegozoo.org/plants/sugarcane'),
    ('프랑스 경제부 게재 자료, 시드르와 페리의 정의', 'https://entreprises.gouv.fr/files/directions_services/free-movement-goods/ciders.pdf'),
    ('Wikipedia, Calvados · Agave · Mead: 칼바도스, 용설란과 메스칼, 미드', 'https://en.wikipedia.org/wiki/Calvados'),
    ('Food Science & Nutrition (2021), 쿠미스 개관: 말젖을 발효한 음료', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC8565204'),
    ('Texas A&M AgriLife (2024.12.11): 넓은 볼과 플루트, 와인잔의 모양이 하는 일', 'https://agrilifetoday.tamu.edu/2024/12/11/why-your-wine-glass-matters-and-how-to-pick-the-right-one'),
    ('Comité Champagne: 샴페인의 병 속 숙성 최소 15개월', 'https://www.champagne.fr/'),
]

TOC = [('story', '한 줄로 줄인 술', PC), ('tree', '술의 갈래 나무', INK), ('sugar', '당', GRAIN), ('ferment', '발효', PC), ('distill', '증류', PC),
       ('aging', '숙성', PC), ('serve', '병과 잔', PC), ('next', '이어지는 이야기', FRUIT)]


def build(home='../index.html', beer_href='https://skda0228.github.io/beer/', wine_href='../wine/index.html', whisky_href=None, nihonshu_href=None, baijiu_href=None, more=()):
    search = ('술이란 무엇인가. 욧빠라테의 첫 번째 주제. 술은 당을 효모가 알코올로 바꾼 음료. 곡식은 녹말을 당으로 바꾸는 당화, 과일은 즙의 당을 바로 발효. '
              '발효, 증류, 숙성(오크통, 항아리, 구덩이), 병과 잔의 문화까지 다섯 단계. 술의 갈래를 곡식, 과일, 풀 세 줄기와 발효주, 증류주로 나눈 거꾸로 선 나무 그림.')
    facts = [('3', '줄기', '곡식 · 과일 · 풀'), ('2', '갈래', '발효주 · 증류주'), ('5', '단계', '당 · 발효 · 증류 · 숙성 · 한 잔'),
             (str(N_FERM + N_DIST + N_MIX), '가지 술', '나무 한 그루에 단 이름')]
    facts_h = ''.join(f'<div><dt>{a}<small>{b}</small></dt><dd>{c}</dd></div>' for a, b, c in facts)
    toc_h = ''.join(f'<a href="#{i}"><i style="--c:{c}"></i>{t}</a>' for i, t, c in TOC)
    src_h = ''.join(f'<li><a href="{u}">{t}</a></li>' for t, u in SOURCES)
    src_sec = (f'<section class="sec" id="sources"><div class="sec-h"><span class="no">출처</span><h2>수치와 사실의 근거</h2></div>'
               f'<ol class="src">{src_h}</ol></section>') if SOURCES else ''
    return f'''<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="utf-8">
<title>술이란 무엇인가 — 욧빠라테</title>
<meta name="claude:search" content="{search}">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="description" content="{search}">
{FONTS}
<style>{BASE_CSS}{CSS}</style>
</head>
<body style="--pc:{PC};--ps:{PS};--pl:{PL};--mark:{MARK};--acc:{PC}">
<!-- 이 파일은 src/build.py가 생성. 내용은 src/sul.py에서 수정. -->
<div class="sitebar"><div class="sitebar-in">
<a class="sb-home" href="{home}" title="욧빠라테 첫 화면으로"><i></i>SK YOPPALATTE LAB</a>
<div class="sb-right"><nav class="sb-nav" aria-label="바로가기"><a href="index.html" aria-current="page">술이란 무엇인가</a><a href="{beer_href}">맥주저장창고</a><a href="{wine_href}">와인의 세계</a>{f'<a href="{whisky_href}">위스키의 풍미</a>' if whisky_href else ''}{f'<a href="{nihonshu_href}">니혼슈·본격소주</a>' if nihonshu_href else ''}{f'<a href="{baijiu_href}">바이주</a>' if baijiu_href else ''}</nav>
<a class="sb-cmp" href="{home}"><span aria-hidden="true">←</span> <span class="yo" style="color:#C2452D">욧</span>빠라테</a></div>
</div></div>
<div class="wrap">
<header class="phero">
<div><p class="ph-kicker"><a href="{home}"><span class="yo" style="color:#C2452D">욧</span>빠라테</a> · 주제 01</p><h1><em>술</em>이란 무엇인가</h1>
<p class="sub">재료도 나라도 달라 보이지만 뼈대는 하나. <b>당을 효모가 알코올로 바꾸고</b>, 재료가 향을, 숙성이 부드러움을, 병과 잔이 문화를 보탬. 맥주와 와인으로 들어가기 전에 보는 지도.</p></div>
<dl class="ph-facts">{facts_h}</dl>
</header>
<nav class="toc" aria-label="이 페이지 차례">{toc_h}</nav>
{body_html(beer_href, wine_href, whisky_href, nihonshu_href, baijiu_href, more)}
{src_sec}
<footer class="sitefoot"><span><b>SK YOPPALATTE LAB</b> 제작 · {STAMP} 작성</span>
<span>나무·증류기·잔 그림은 직접 그린 그래픽. 어느 회사의 로고도 사용하지 않음.</span></footer>
</div>
</body>
</html>
'''
