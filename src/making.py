"""와인의 세계 — 02 만드는 법. 갈래가 갈리는 네 지점을 그림으로 그린다(hub.py가 불러 쓴다)."""
from lib import *

JUICE = '#EFE6B8'            # 갓 짠 즙
WINE = '#EBD98A'             # 병 속 와인
LEES = '#9C8450'             # 효모 찌꺼기
GLASS_F, GLASS_S = '#E3EACF', '#33402A'
STEEL_F, STEEL_S = '#E7EAEC', '#7C8790'
SK_RED, SK_WHITE = '#5A1F3C', '#8F9A3A'   # 적포도 껍질, 청포도 껍질
ORANGE = '#C9772A'
ICE_F, ICE_S = '#C6E3F3', '#6FA9CC'
CHAMP = ('M24,6 h12 v9 h-1.5 v24 c0,28 16.5,38 16.5,66 v85 q0,6 -6,6 h-30 q-6,0 -6,-6 v-85 '
         'c0,-28 16.5,-38 16.5,-66 v-24 h-1.5 z')   # hub.py의 샴페인 병과 같은 윤곽


def tx(x, y, s, size=12, weight=600, fill=INK, anchor='start', font=SANS, extra=''):
    return (f'<text x="{x}" y="{y}" font-family="{font}" font-size="{size}" font-weight="{weight}" fill="{fill}" '
            f'text-anchor="{anchor}"{extra}>{s}</text>')


# ── ① 색: 껍질을 언제 걸러 내는가 ─────────────────────────
def skin_chart():
    W, H = 900, 424
    X0, X1, X2, X3 = 124, 330, 650, 862
    rows = [
        dict(n='화이트', c=WHITE, g='청포도 · 적포도', sk=SK_WHITE, xp=176, end='#E6D36E', cap='',
             at='껍질째 눌러 즙을 짜고, 껍질은 여기서 제거', z=['맑은 즙만 남음', '즙만 발효', '숙성 · 병입']),
        dict(n='로제', c=ROSE, g='적포도', sk=SK_RED, xp=300, end='#F2A4AE', cap='껍질과 2~20시간',
             at='색이 살짝 밴 즙을 짜냄', z=['색이 조금 배어듦', '즙만 발효', '병입']),
        dict(n='레드', c=RED, g='적포도', sk=SK_RED, xp=650, end='#7B1E3A', cap='껍질 · 씨와 함께: 발효가 끝날 때까지',
             at='발효 뒤에 압착', z=['으깬 포도를 통째로', '껍질째 발효 · 색과 타닌이 우러남', '숙성 · 병입']),
        dict(n='오렌지', c=ORANGE, g='청포도', sk=SK_WHITE, xp=786, end='#D98A2B', cap='청포도의 껍질 · 씨와 함께: 한 달 이상',
             at='', z=['으깬 청포도를 통째로', '껍질째 발효', '껍질과 더 접촉']),
    ]
    o = [f'<svg class="xscroll" viewBox="0 0 {W} {H}" role="img" aria-label="껍질을 걸러 내는 때를 견준 그림. 화이트는 발효 전에 바로 눌러 짜서 '
         f'껍질을 걸러 내고 즙만 발효. 로제는 껍질과 2시간에서 20시간 둔 뒤 압착. 레드는 껍질과 함께 발효를 마친 뒤에 압착. '
         f'오렌지 와인은 청포도를 껍질과 함께 발효하고 한 달 이상 접촉.">']
    # 머리줄
    o.append(tx(0, 29, '시간 →', 11, 700, INK3))
    for a, b_, t in [(X0, X1, '발효 전'), (X1, X2, '발효: 효모가 당을 알코올로 전환'), (X2, X3, '발효 뒤')]:
        o.append(f'<rect x="{a + 2}" y="12" width="{b_ - a - 4}" height="26" rx="7" fill="#EFEDE5"/>')
        o.append(tx((a + b_) / 2, 29.5, t, 11.5, 700, INK2, 'middle'))
    y_end = 52 + 3 * 86 + 70
    for x in (X1, X2):
        o.append(f'<line x1="{x}" y1="42" x2="{x}" y2="{y_end}" stroke="#CFCABD" stroke-width="1" stroke-dasharray="3 4"/>')
    halo = ' stroke="#fff" stroke-width="4" stroke-linejoin="round"'
    for i, r in enumerate(rows):
        y0 = 52 + i * 86
        xp = r['xp']
        gid = uid('sk')
        o.append(f'<defs><linearGradient id="{gid}" gradientUnits="userSpaceOnUse" x1="{X0}" y1="0" x2="{X3}" y2="0">'
                 f'<stop offset="0" stop-color="{JUICE}"/><stop offset="{(xp - X0) / (X3 - X0):.3f}" stop-color="{r["end"]}"/>'
                 f'<stop offset="1" stop-color="{r["end"]}"/></linearGradient></defs>')
        # 이름
        o.append(tx(0, y0 + 50, r['n'], 20, 900, r['c'], font=SERIF))
        o.append(tx(1, y0 + 66, r['g'], 10.5, 600, INK3))
        # 즙이 지나는 길 + 색 띠
        o.append(f'<rect x="{X0}" y="{y0 + 36}" width="{X3 - X0}" height="34" rx="7" fill="#fff" stroke="{RULE}"/>')
        o.append(f'<rect x="{X0 + 1}" y="{y0 + 62}" width="{X3 - X0 - 2}" height="7" rx="3.5" fill="url(#{gid})"/>')
        o.append(f'<circle cx="{X3 + 19}" cy="{y0 + 53}" r="12.5" fill="{r["end"]}" stroke="#fff" stroke-width="2.5"/>')
        # 껍질 띠
        o.append(f'<rect x="{X0}" y="{y0 + 18}" width="{xp - X0}" height="16" rx="8" fill="{tint(r["sk"], .3)}" stroke="{r["sk"]}" stroke-width="1.4"/>')
        if r['cap']:
            o.append(tx(X0 + 11, y0 + 29.8, r['cap'], 10.5, 700, INK))
        # 구간 글자
        z1, z2, z3 = r['z']
        c1 = (xp + X1) / 2 + 4 if xp - X0 < 90 else (X0 + min(xp, X1)) / 2
        o.append(tx(c1, y0 + 54, z1, 11.5, 600, INK2, 'middle'))
        o.append(tx((X1 + X2) / 2, y0 + 54, z2, 11.5, 700 if '껍질째' in z2 else 600, INK if '껍질째' in z2 else INK2, 'middle'))
        if xp > X2 + 60:
            o.append(tx((X2 + xp) / 2, y0 + 54, z3, 11.5, 600, INK2, 'middle'))
            o.append(tx((xp + X3) / 2, y0 + 54, '병입', 11.5, 600, INK2, 'middle'))
        else:
            o.append(tx((X2 + X3) / 2, y0 + 54, z3, 11.5, 600, INK2, 'middle'))
        # 압착
        o.append(f'<line x1="{xp}" y1="{y0 + 14}" x2="{xp}" y2="{y0 + 70}" stroke="{INK}" stroke-width="2.2"/>')
        o.append(f'<rect x="{xp - 21}" y="{y0}" width="42" height="17" rx="8.5" fill="#fff" stroke="{INK}" stroke-width="1.6"/>')
        o.append(tx(xp, y0 + 12.2, '압착', 10.5, 700, INK, 'middle'))
        if r['at']:
            o.append(tx(xp + 10, y0 + 30, r['at'], 11, 600, '#fff', extra=halo) + tx(xp + 10, y0 + 30, r['at'], 11, 600, INK2))
    # 범례
    ly = y_end + 26
    o.append(f'<rect x="{X0}" y="{ly - 10}" width="30" height="12" rx="6" fill="{tint(SK_RED, .3)}" stroke="{SK_RED}" stroke-width="1.4"/>'
             f'<rect x="{X0 + 34}" y="{ly - 10}" width="30" height="12" rx="6" fill="{tint(SK_WHITE, .3)}" stroke="{SK_WHITE}" stroke-width="1.4"/>')
    o.append(tx(X0 + 72, ly, '껍질 · 씨가 즙과 함께 있는 동안(자주 적포도, 연두 청포도)', 11, 600, INK2))
    o.append(f'<rect x="{X0 + 392}" y="{ly - 12}" width="38" height="16" rx="8" fill="#fff" stroke="{INK}" stroke-width="1.6"/>')
    o.append(tx(X0 + 411, ly - 0.5, '압착', 10, 700, INK, 'middle'))
    o.append(tx(X0 + 438, ly, '눌러 짜서 껍질을 걸러 내는 때', 11, 600, INK2))
    lg = uid('sk')
    o.append(f'<defs><linearGradient id="{lg}" gradientUnits="userSpaceOnUse" x1="{X0 + 620}" y1="0" x2="{X0 + 664}" y2="0">'
             f'<stop offset="0" stop-color="{JUICE}"/><stop offset="1" stop-color="#7B1E3A"/></linearGradient></defs>'
             f'<rect x="{X0 + 620}" y="{ly - 8}" width="44" height="7" rx="3.5" fill="url(#{lg})"/>')
    o.append(tx(X0 + 672, ly, '즙의 색', 11, 600, INK2))
    o.append('</svg>')
    return ''.join(o)


# ── 작은 그림(병·통·포도) ────────────────────────────────
def btl(cx, cy, rot=0, sc=.36, inner='', over=''):
    """샴페인 병. inner는 병 안(잘라 넣는다), over는 병 위에 덧그리는 것. 좌표는 병 기준(폭 60, 높이 196)."""
    u = uid('b')
    return (f'<g transform="translate({cx},{cy}) rotate({rot}) scale({sc}) translate(-30,-101)">'
            f'<clipPath id="{u}"><path d="{CHAMP}"/></clipPath><path d="{CHAMP}" fill="{GLASS_F}"/>'
            f'<g clip-path="url(#{u})">{inner}</g>'
            f'<path d="{CHAMP}" fill="none" stroke="{GLASS_S}" stroke-width="{2 / sc:.1f}" stroke-linejoin="round"/>{over}</g>')


def bubbles(pts, r=5):
    return ''.join(f'<circle cx="{x}" cy="{y}" r="{r if len(p) < 3 else p[2]}" fill="#fff" fill-opacity=".92"/>' for p in pts for x, y in [p[:2]])


CROWN = f'<rect x="20" y="0" width="20" height="9" rx="2.5" fill="#8A8F96"/>'
CORK = (f'<path d="M22,7 v-7 q0,-12 8,-12 q8,0 8,12 v7 z" fill="#DDBE8E" stroke="#8B6B3E" stroke-width="3" stroke-linejoin="round"/>'
        f'<path d="M22,3 h16 M24,-6 l-2,13 M36,-6 l2,13" stroke="#6B6F75" stroke-width="2" fill="none"/>')


def pic(body, h=84):
    return f'<svg viewBox="0 0 120 {h}" aria-hidden="true">{body}</svg>'


def p_press():
    g = []
    for j, (y, xs) in enumerate([(49, (40, 48, 56, 64, 72, 80)), (56, (44, 52, 60, 68, 76)), (63, (40, 48, 56, 64, 72, 80))]):
        for k, x in enumerate(xs):
            g.append(f'<circle cx="{x}" cy="{y}" r="4" fill="{"#5A1F3C" if (j + k) % 2 else "#7B2A4E"}"/>')
    slats = ''.join(f'<line x1="{x}" y1="31" x2="{x}" y2="68" stroke="#D5C6A3" stroke-width="1"/>' for x in (42, 51, 60, 69, 78))
    return pic(
        f'<rect x="20" y="71" width="80" height="9" rx="3" fill="#CFCABD"/><rect x="24" y="71" width="72" height="4.5" rx="1.5" fill="{WINE}"/>'
        f'<rect x="33" y="30" width="54" height="39" rx="3" fill="#F5EEDD" stroke="#8B6B3E" stroke-width="1.6"/>{slats}'
        + ''.join(g)
        + f'<path d="M51,45 l3,5 M69,45 l-3,5" stroke="#6B7F3A" stroke-width="1.5" stroke-linecap="round"/>'
        f'<rect x="35" y="37" width="50" height="6" rx="1" fill="#8B6B3E"/><rect x="57" y="10" width="6" height="27" fill="#6E5330"/>'
        f'<rect x="40" y="6" width="40" height="5.5" rx="2.7" fill="#6E5330"/>'
        f'<path d="M26,20 v12 m-3.5,-4 l3.5,4 l3.5,-4 M94,20 v12 m-3.5,-4 l3.5,4 l3.5,-4" fill="none" stroke="{INK3}" stroke-width="1.6" '
        f'stroke-linecap="round" stroke-linejoin="round"/>'
        f'<path d="M46,69 v3 M60,69 v3 M74,69 v3" stroke="{WINE}" stroke-width="2.4" stroke-linecap="round"/>')


def p_tank():
    return pic(
        f'<rect x="43" y="72" width="4" height="8" fill="{STEEL_S}"/><rect x="73" y="72" width="4" height="8" fill="{STEEL_S}"/>'
        f'<rect x="55" y="15" width="10" height="8" fill="{STEEL_S}"/>'
        f'<rect x="36" y="22" width="48" height="51" rx="10" fill="{STEEL_F}" stroke="{STEEL_S}" stroke-width="1.6"/>'
        f'<path d="M38.5,36 h43 v27 a8,8 0 0 1 -8,8 h-27 a8,8 0 0 1 -8,-8 z" fill="{WINE}"/>'
        + f'<g>{bubbles([(50, 60, 2.2), (62, 52, 2.6), (71, 62, 2), (56, 44, 2.2), (68, 42, 1.8)])}</g>'
        f'<circle cx="60" cy="9" r="2.6" fill="none" stroke="{STEEL_S}" stroke-width="1.2"/>'
        f'<circle cx="66.5" cy="4.5" r="2" fill="none" stroke="{STEEL_S}" stroke-width="1.2"/>'
        f'<circle cx="54" cy="4" r="1.7" fill="none" stroke="{STEEL_S}" stroke-width="1.2"/>'
        f'<path d="M80,15 v-10 m-3.5,4 l3.5,-4 l3.5,4" fill="none" stroke="{INK3}" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/>'
        + tx(88, 13, '탄산', 9.5, 700, INK3))


def p_blend():
    o = []
    for y, c in [(8, '#F3E9B8'), (33, '#EBD98A'), (58, '#DDBF55')]:
        o.append(f'<rect x="10" y="{y}" width="28" height="19" rx="5" fill="{c}" stroke="{STEEL_S}" stroke-width="1.4"/>')
        o.append(f'<path d="M38,{y + 9.5} C56,{y + 9.5} 52,42.5 70,42.5" fill="none" stroke="{INK3}" stroke-width="1.5"/>')
    o.append(f'<path d="M65.5,39 l5,3.5 l-5,3.5" fill="none" stroke="{INK3}" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>')
    o.append(f'<rect x="72" y="20" width="38" height="46" rx="8" fill="{STEEL_F}" stroke="{STEEL_S}" stroke-width="1.6"/>'
             f'<path d="M74.5,34 h33 v23 a6.5,6.5 0 0 1 -6.5,6.5 h-20 a6.5,6.5 0 0 1 -6.5,-6.5 z" fill="#E6CF72"/>')
    return pic(''.join(o))


def p_tirage():
    yeast = ''.join(f'<circle cx="{x}" cy="{y}" r="2.1" fill="{LEES}"/>' for x, y in [(80, 56), (86, 53), (91, 58), (84, 61), (89, 64)])
    return pic(
        btl(44, 44, 0, .37, f'<rect x="0" y="50" width="60" height="150" fill="{WINE}"/>', CROWN)
        + tx(66, 43, '+', 17, 700, INK3, 'middle')
        + f'<rect x="79" y="18" width="13" height="13" rx="2.5" fill="#fff" stroke="{INK3}" stroke-width="1.4"/>'
        + tx(98, 29, '당', 10, 700, INK2) + yeast + tx(98, 62, '효모', 10, 700, INK2))


def p_second():
    return pic(
        f'<rect x="10" y="63" width="96" height="4" rx="2" fill="#D5C6A3"/>'
        + btl(57, 50, 90, .5, f'<rect x="0" y="0" width="60" height="200" fill="{WINE}"/>'
              + bubbles([(18, 170), (30, 150), (22, 128), (38, 118), (26, 96), (34, 78), (30, 52, 4), (40, 165, 4), (16, 108, 4), (30, 30, 3.5)]), CROWN)
        + tx(60, 23, '약 6기압', 12, 800, '#5F5C14', 'middle'))


def p_lees():
    return pic(
        f'<rect x="10" y="63" width="96" height="4" rx="2" fill="#D5C6A3"/>'
        + btl(57, 50, 90, .5, f'<rect x="0" y="0" width="60" height="200" fill="{WINE}"/>'
              f'<path d="M51,58 v140 h-9 c2,-50 2,-96 -1,-128 z" fill="{LEES}"/>', CROWN)
        + tx(60, 23, '15개월 이상', 12, 800, '#5F5C14', 'middle'))


def p_riddle():
    return pic(
        f'<path d="M92,80 L40,6" stroke="#D5C6A3" stroke-width="5" stroke-linecap="round"/>'
        + btl(56, 42, 135, .41, f'<rect x="0" y="0" width="60" height="200" fill="{WINE}"/>'
              f'<rect x="29" y="0" width="12" height="44" fill="{LEES}"/><path d="M34.5,39 c0,28 16.5,38 16.5,66 l-6,0 c-2,-24 -12,-34 -16,-66 z" fill="{LEES}"/>', CROWN)
        + f'<path d="M14,40 a17,17 0 0 1 22,-22" fill="none" stroke="{INK3}" stroke-width="1.7" stroke-linecap="round"/>'
        f'<path d="M30.5,15 l5.5,3 l-3,5.5" fill="none" stroke="{INK3}" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"/>')


def p_disgorge():
    return pic(
        f'<rect x="41" y="60" width="38" height="20" rx="4" fill="{ICE_F}" stroke="{ICE_S}" stroke-width="1.4"/>'
        + btl(60, 37, 180, .36, f'<rect x="0" y="0" width="60" height="200" fill="{WINE}"/>'
              f'<rect x="0" y="0" width="60" height="36" fill="#EAF6FC"/><rect x="0" y="0" width="60" height="22" fill="{LEES}"/>', CROWN)
        + f'<rect x="41" y="66" width="38" height="14" rx="4" fill="{ICE_F}" fill-opacity=".72"/>'
        + tx(84, 76, '−27°C', 10.5, 800, '#3E7FA6'))


def p_dosage():
    return pic(
        btl(48, 47, 0, .36, f'<rect x="0" y="30" width="60" height="170" fill="{WINE}"/>', CORK)
        + f'<path d="M70,30 h10" stroke="{INK3}" stroke-width="1.6" stroke-linecap="round"/>'
        f'<path d="M73.5,26.5 l-4,3.5 l4,3.5" fill="none" stroke="{INK3}" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/>'
        + tx(84, 34, '당', 11, 800, SWEET)
        + f'<rect x="70" y="48" width="38" height="17" rx="4" fill="#fff" stroke="{RULE}" stroke-width="1.2"/>'
        + tx(89, 60.3, 'BRUT', 9.5, 700, INK2, 'middle', MONO))


def p_charmat():
    return pic(
        f'<rect x="24" y="60" width="4" height="12" fill="{STEEL_S}"/><rect x="62" y="60" width="4" height="12" fill="{STEEL_S}"/>'
        f'<rect x="42" y="14" width="6" height="10" fill="{STEEL_S}"/><circle cx="45" cy="13" r="7" fill="#fff" stroke="{STEEL_S}" stroke-width="1.5"/>'
        f'<path d="M45,13 l3.5,-3.5" stroke="{RED}" stroke-width="1.5" stroke-linecap="round"/>'
        f'<rect x="10" y="24" width="70" height="38" rx="19" fill="{STEEL_F}" stroke="{STEEL_S}" stroke-width="1.6"/>'
        f'<path d="M13.5,40 h63 a16.5,19 0 0 1 -16,19.5 h-31 a16.5,19 0 0 1 -16,-19.5 z" fill="{WINE}"/>'
        + f'<g>{bubbles([(24, 50, 2.2), (34, 45, 2.6), (45, 52, 2), (56, 46, 2.4), (66, 50, 1.9), (40, 55, 1.7)])}</g>'
        f'<path d="M84,44 h9 m-3.5,-3.5 l3.5,3.5 l-3.5,3.5" fill="none" stroke="{INK3}" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/>'
        + btl(106, 44, 0, .27, f'<rect x="0" y="40" width="60" height="160" fill="{WINE}"/>', CORK))


def steps(items, cls='', color=SPARK, run=''):
    """items: (번호, 이름, 설명, 그림, 강조?). run: 한 줄로 이을 「짧은 이름:아이콘」들(쉼표로, 아이콘은 run_icons). 남는 칸은 아래 덧말로"""
    o = [f'<ol class="mk {cls}" style="--c:{color}"{f" data-run={run}" if run else ""}>']
    for no, name, desc, art, *key in items:
        k = key[0] if key else ''
        o.append(f'<li class="{k}">{art}<b><i>{no}</i>{name}</b><span>{desc}</span></li>')
    o.append('</ol>')
    return ''.join(o)


def sparkling_steps():
    return steps([
        ('1', '송이째 압착', '딴 송이를 으깨지 않고 통째로 천천히 압착. 껍질 색이 배기 전에 즙이 빠져, 적포도여도 즙은 맑음.', p_press()),
        ('2', '1차 발효', '즙이 기포 없는 <b>기본 와인</b>이 됨. 이때 생긴 탄산은 통 밖으로 날아감.', p_tank()),
        ('3', '블렌딩', '여러 마을, 품종, 해의 기본 와인을 섞어 그 집의 맛을 맞춤.', p_blend()),
        ('4', '병입: 당과 효모', '섞은 와인에 당과 효모를 넣어 병에 담고 밀봉(티라주). 병은 눕혀 보관.', p_tirage()),
        ('5', '병 속 2차 발효', '효모가 당을 먹고 탄산을 냄. 빠져나갈 곳이 없어 와인에 녹음. 이것이 기포.', p_second(), 'key'),
        ('6', '찌꺼기와 숙성', '일을 마친 효모가 가라앉아 찌꺼기가 됨. 그 위에서 익으며 향을 얻음. 빈티지는 3년 이상.', p_lees()),
        ('7', '병 돌리기', '병을 조금씩 돌리며 거꾸로 세워 찌꺼기를 병목에 모음(르뮈아주). 손으로 4~6주, 기계로 1주.', p_riddle()),
        ('8', '찌꺼기 빼기', '병목을 얼린 뒤 마개를 열면 병 속 압력이 언 찌꺼기를 밀어냄(데고르주망).', p_disgorge()),
        ('9', '당도 맞추기', '빠진 만큼을 당을 녹인 와인으로 채워 Brut 같은 당도를 정하고(도자주) 코르크로 밀봉.', p_dosage()),
        ('↳', '다른 길: 탱크 방식', '프로세코는 병입부터 찌꺼기 빼기까지를 닫힌 큰 탱크의 2차 발효로 대신하고, 걸러서 병입. 포도의 과일 향이 앞섬.', p_charmat(), 'alt'),
    ], 'c5', run='압착:press,발효:발효,섞기:mix,병입:fill,기포:bubbles,숙성:시간,돌림:turn,빼기:pop,당도:sugar')


# ── ③ 도수: 증류주를 언제 넣는가 ─────────────────────────
def fortified_chart():
    W, H = 520, 322
    PX0, PX1 = 98, 424
    SUG, SUGT = '#F3D9A6', '#8A5A0A'

    def panel(ty, name, when, result, xa, xe, a0, a1s, slevel, endl, mid):
        """xa: 증류주 넣는 x, xe: 발효가 끝나는(멈추는) x, a0: 넣기 직전 도수, a1s: 넣은 뒤 도수들, slevel: 남는 당(0~1)"""
        top, bot = ty + 34, ty + 118
        ya = lambda v: bot - (bot - top) * v / 24
        ys = lambda v: bot - (bot - top) * v
        o = [tx(0, ty + 58, name, 21, 900, FORT, font=SERIF), tx(1, ty + 77, when, 11, 600, INK2),
             f'<rect x="0" y="{ty + 88}" width="{len(result) * 12.5 + 16}" height="21" rx="10.5" fill="{tint(FORT, .16)}" stroke="{FORT}" stroke-width="1.4"/>',
             tx(8, ty + 103, result, 11.5, 700, FORT)]
        # 당
        o.append(f'<path d="M{PX0},{bot} V{top} Q{(PX0 + xe) / 2 - 20},{ys(slevel) - 6} {xe},{ys(slevel)} H{PX1} V{bot} Z" fill="{SUG}"/>')
        o.append(tx(PX0 + 8, top + 30, '당', 12, 800, SUGT))
        # 알코올
        pts = f'M{PX0},{bot} L{xe},{ya(a0)}' + (f' H{xa}' if xa > xe else '')
        for a1 in a1s:
            o.append(f'<path d="{pts} V{ya(a1)} H{PX1}" fill="none" stroke="{INK}" stroke-width="2.4" stroke-linejoin="round"/>')
        o.append(f'<line x1="{PX0}" y1="{bot}" x2="{PX1 + 8}" y2="{bot}" stroke="{INK3}" stroke-width="1.2"/>')
        o.append(tx(PX0 + 58, ya(a0 * 74 / (xe - PX0)) - 8, '알코올', 11, 700, INK))
        # 증류주
        o.append(f'<line x1="{xa}" y1="{ty + 24}" x2="{xa}" y2="{bot}" stroke="{FORT}" stroke-width="1.6" stroke-dasharray="4 3"/>')
        o.append(f'<rect x="{xa - 49}" y="{ty + 4}" width="98" height="20" rx="10" fill="#fff" stroke="{FORT}" stroke-width="1.5"/>')
        o.append(tx(xa, ty + 18, '증류주 첨가', 11, 700, FORT, 'middle'))
        for (lv, s) in endl:
            o.append(tx(PX1 + 6, ya(lv) + 4, s, 11, 700, INK))
        o.append(mid(ys, ya, bot))
        o.append(tx(PX0, bot + 16, '발효 시작', 10.5, 600, INK3))
        return ''.join(o)

    o = [f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="주정강화 와인에서 증류주를 넣는 때. 포트는 발효 도중에 넣어 효모를 멈추므로 당이 남아 단맛. '
         f'셰리는 발효가 끝나 당이 없어진 뒤에 넣으므로 드라이.">']
    o.append(panel(4, '포트', '발효 도중에', '단맛', 224, 224, 7, [20], .5, [(20, '19~22%')],
                   lambda ys, ya, bot: tx(326, ys(.5) + 26, '남은 당 = 단맛', 12, 800, SUGT, 'middle')
                   + tx(224, bot + 16, '효모가 멈춤', 10.5, 600, INK3, 'middle')))
    o.append(f'<line x1="0" y1="161" x2="{W}" y2="161" stroke="{RULE}"/>')
    o.append(panel(166, '셰리', '발효가 끝난 뒤에', '드라이', 336, 290, 12, [15, 18.5], 0, [(13.6, '피노 15%'), (19.6, '올로로소 17%~')],
                   lambda ys, ya, bot: tx(290, bot + 16, '당이 모두 발효됨', 10.5, 600, INK3, 'middle')))
    o.append(tx(PX1 + 8, 4 + 118 + 16, '시간 →', 10.5, 700, INK3))
    o.append('</svg>')
    return ''.join(o)


# ── ④ 단맛: 당을 어떻게 모으는가 ─────────────────────────
def bunch(cx, cy, col, r=5.2, shrivel=False, stroke=''):
    o = [f'<path d="M{cx},{cy - 15} v6" stroke="#6B7F3A" stroke-width="2" stroke-linecap="round"/>']
    k = 0
    for j, n in enumerate((3, 2, 1)):
        for i in range(n):
            x = cx + (i - (n - 1) / 2) * r * 1.95
            y = cy - 4 + j * r * 1.7
            k += 1
            if shrivel:
                o.append(f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{r * .92:.1f}" ry="{r * .68:.1f}" transform="rotate({(k * 37) % 50 - 25} {x:.1f} {y:.1f})" fill="{col}"{stroke}/>'
                         f'<path d="M{x - 2.4:.1f},{y:.1f} q2.4,-1.8 4.8,0" fill="none" stroke="#fff" stroke-opacity=".45" stroke-width=".9"/>')
            else:
                o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{col}"{stroke}/>')
    return ''.join(o)


def sun(cx, cy, r=7):
    rays = ''.join(f'<line x1="{cx}" y1="{cy - r - 3}" x2="{cx}" y2="{cy - r - 7}" transform="rotate({a} {cx} {cy})" stroke="#E9A91E" stroke-width="1.8" stroke-linecap="round"/>'
                   for a in range(0, 360, 45))
    return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#F2B632"/>{rays}'


def s_late():
    return pic(f'<path d="M18,10 C40,4 60,14 60,18" fill="none" stroke="#7A5A34" stroke-width="2.6" stroke-linecap="round"/>'
               f'<path d="M40,9 c-8,-8 -18,-4 -17,6 c7,3 14,1 17,-6 z" fill="#8FA04A"/>'
               + bunch(60, 34, '#D2A32E') + sun(96, 20), 64)


def s_rot():
    vap = ''.join(f'<path d="M{x},{26} q-3.5,-4 0,-8 q3.5,-4 0,-8" fill="none" stroke="{ICE_S}" stroke-width="1.6" stroke-linecap="round"/>' for x in (84, 94, 104))
    dots = ''.join(f'<circle cx="{x}" cy="{y}" r="1" fill="#C9C3B6"/>' for x, y in [(45, 29), (52, 25), (60, 24), (68, 26), (74, 30), (48, 37), (71, 38), (56, 47), (65, 46), (60, 55)])
    return pic(bunch(60, 34, '#8A5A46', shrivel=True) + dots + vap + tx(94, 40, '수분', 9.5, 700, '#3E7FA6', 'middle'), 64)


def s_ice():
    flake = ''.join(f'<line x1="96" y1="10" x2="96" y2="30" transform="rotate({a} 96 20)" stroke="{ICE_S}" stroke-width="1.8" stroke-linecap="round"/>' for a in (0, 60, 120))
    return pic(bunch(60, 34, '#D3DC9A', stroke=f' stroke="{ICE_S}" stroke-width="1.6"') + flake
               + f'<path d="M24,30 c-4,6 -5,9 -5,11 a5,5 0 0 0 10,0 c0,-2 -1,-5 -5,-11 z" fill="#E2A31C"/>', 64)


def s_dry():
    mat = ''.join(f'<rect x="26" y="{y}" width="68" height="2.4" rx="1.2" fill="#C9B07A"/>' for y in (50, 55, 60))
    return pic(mat + bunch(60, 30, '#9A6A2E', shrivel=True) + sun(98, 16, 6), 64)


def sweet_steps():
    return steps([
        ('가', '늦게 수확', '나무에 더 두어 당을 올림. 독일의 슈페틀레제가 「늦게 딴 것」이라는 뜻.', s_late()),
        ('나', '귀부균', '곰팡이(보트리티스)가 껍질에 구멍을 내 수분이 날아가고 포도가 쪼그라듦. 소테른, 토카이.', s_rot()),
        ('다', '언 포도', '영하 7도 이하에서 언 채로 따서 압착. 물은 얼음으로 압착기에 남고 진한 즙만 흐름. 아이스바인.', s_ice()),
        ('라', '말린 포도', '포도를 말려 수분 제거. 이탈리아의 파시토가 그렇고, 셰리의 페드로 히메네스는 볕에 말림.', s_dry()),
    ], 'c2', SWEET)


# ── 구역 ──────────────────────────────────────────────────
def section():
    b = [sec('02', 'making', '만드는 법: 갈래가 갈리는 네 지점',
             '포도즙이 와인이 되는 길은 하나. 효모가 당을 알코올로 전환. 갈래는 그 앞뒤의 네 지점에서 갈림. '
             '껍질을 언제 걸러 내는가, 기포를 어디에 가두는가, 증류주를 언제 넣는가, 당을 어떻게 모으는가.')]
    b.append(chart('① 색: 껍질을 언제 걸러 내는가', skin_chart(), '왼쪽에서 오른쪽으로 시간 흐름 · 길이는 실제 비율이 아님',
                   '<b>압착</b>은 포도를 눌러 즙과 껍질을 가르는 일. <b>화이트는 발효 전에, 레드는 발효 뒤에</b> 진행. '
                   '색소는 껍질에만 있고 과육에서 나오는 즙은 맑음. 그래서 껍질을 바로 걸러 내면 적포도로도 화이트 양조 가능. 샴페인의 피노 누아가 그 예. '
                   '로제의 2~20시간은 프로방스의 기준이고, 아주 옅은 로제는 담그지 않고 바로 압착. '
                   '오렌지 와인은 청포도를 레드처럼 만든 것으로, OIV는 껍질과 한 달 이상 두는 것으로 정의.', id='making-color'))
    b.append(chart('② 기포: 샴페인은 병 속에서 한 번 더 발효', sparkling_steps(), '전통 방식 아홉 단계 · 샹파뉴의 규정',
                   '샹파뉴는 포도 4,000 kg에서 즙을 2,550 L까지만 압착. 병 속 압력은 20도에서 약 6기압, 병 속 숙성은 최소 15개월. '
                   '병목은 약 영하 27도로 얼림. 크레망, 카바, 프란차코르타도 병 속 2차 발효로 양조. 숙성 기간 같은 규정은 산지마다 다름. '
                   '나라별 규정은 <a href="france.html#champagne">프랑스</a>, <a href="spain.html#cava">스페인</a>, '
                   '<a href="italy.html#sparkling">이탈리아</a> 페이지 참고.', id='making-sparkling'))
    b.append('<div class="g2">'
             + chart('③ 도수: 증류주를 언제 넣는가', fortified_chart(), '주정강화 와인 · 개념도',
                     '효모는 도수가 높으면 살지 못함. <b>포트</b>는 당의 절반쯤이 발효됐을 때 77% 포도 증류주를 부어 효모를 멈춤. 아직 발효되지 않은 당이 그대로 남음. '
                     '<b>셰리</b>는 당이 다 발효된 드라이 와인에 첨가. 종류와 숙성은 <a href="others.html#portugal">포르투갈</a>, '
                     '<a href="spain.html#sherry">스페인</a> 페이지 참고.', id='making-fortified')
             + chart('④ 단맛: 당을 어떻게 모으는가', sweet_steps(), '스위트 와인 · 네 가지 길',
                     '어느 길이든 즙의 당이 진해짐. 당이 아주 진하면 효모가 다 발효하지 못하고 멈춤. 그래서 당이 남음. '
                     '증류주로 발효를 멈춰 당을 남기는 포트는 ③의 길. 귀부균의 길로 만드는 샤토 디켐의 여섯 단계는 <a href="france.html#yquem">프랑스</a> 페이지에 정리.', id='making-sweet')
             + '</div></section>')
    return ''.join(b)
