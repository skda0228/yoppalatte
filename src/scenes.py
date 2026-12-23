"""페이지 머리의 풍경. 이름마다 (하늘색, SVG 안쪽). 1200 x 420, 주인공은 가운데 750 폭 안(휴대폰에서 보이는 범위).
첫 화면의 문 그림과 나라 카드의 작은 그림도 같은 풍경을 잘라서 씀."""
from art import *

S = {}


def scene(name, sky, low=None):
    def deco(fn):
        S[name] = (sky, low or lt(sky, .55), fn)
        return fn
    return deco


def svg(name, cls='scene', crop=None, label=''):
    sky, low, fn = S[name]
    x, y, w, h = crop or (0, 0, W, H)
    bands = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{sky}"/>'
    if not crop:                                   # 하늘은 아래로 갈수록 연하게: 띠 네 장
        for i, k in enumerate((.25, .5, .75, 1)):
            bands += f'<path d="M0,{110 + i * 52}Q600,{80 + i * 52} 1200,{110 + i * 52}V{H}H0Z" fill="{mix(sky, low, k)}"/>'
    a = f'role="img" aria-label="{label}"' if label else 'aria-hidden="true"'
    return f'<svg class="{cls}" viewBox="{x} {y} {w} {h}" preserveAspectRatio="xMidYMax slice" {a}>{bands}{fn()}</svg>'


def band(name):
    """페이지 머리의 얇은 띠. 2400 폭의 그림을 가로로 되풀이하고, 주인공은 가운데 한 번."""
    sky, low, fn = S[name]
    top, h = 420 - BH, BH - 4
    BAND[0] = True
    try:
        body = fn()
    finally:
        BAND[0] = False
    return f'<svg class="band" viewBox="-600 {top} 2400 {h}">{body}</svg>', 2400, h


BH = 246


# ── 위스키 ─────────────────────────────────────────────
@scene('whisky', '#F8EBD6', '#FFF8EC')
def _():
    return (rect(0, 352, '#EAD5B4') + casks(b(120, 170), 352, b(34, 29), (4, 3, 2)) + still(520, 352, b(1.32, .84)) + still(b(770, 740), 352, b(1.05, .78), neck=.8)
            + casks(905, 352, 30, (4, 3)) + cup_at(398, 392, 96, 'tulip', '#C9822F') + field(-10, 110, 352, 150, '#D9B25A', 7) + field(1090, 1210, 352, 150, '#D9B25A', 7))


def b(full, thin):
    """큰 그림과 얇은 띠에서 크기나 자리가 다른 것."""
    return thin if BAND[0] else full


def rect(x, y, c, w=W, h=None):
    if BAND[0] and (x, w) == (0, W):
        x, w = -W, 3 * W
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h or H - y}" fill="{c}"/>'


@scene('scotland', '#DCE7EA', '#F4F6F0')
def _():
    return (sun(840, 120, 34, '#FBE3B2') + cloud(250, 120, 1.1) + cloud(900, 90, .8)
            + ridge([250, 190, 230, 150, 215, 170, 240, 200], '#C3D2D6') + ridge([280, 250, 210, 270, 240, 285, 250, 270], '#A9BFB6')
            + sea(292, '#C7DCE2', n=3) + ridge([330, 322, 318, 322, 330, 326, 316, 300, 280], '#B9B27E') + ridge([300, 306, 322, 336, 346, 350, 346, 338, 330], '#C2A9BC', op=.75)
            + house(430, 340, 150, 52) + house(585, 340, 96, 44) + kiln(420, 342, .92) + kiln(700, 342, .74)
            + ridge([350, 346, 342, 340, 342, 346, 352, 356], '#A6A86E') + rows([360, 356, 354, 354, 356, 360, 366, 370], '#8F945B', 3, 16, 1.2, 4, '2 12')
            + casks(800, 366, 19, (4, 3)) + field(150, 330, 392, 74, '#D9BC72', 14))


@scene('speyside', '#E3ECE4', '#FBF8EC')
def _():
    river = ('<path d="M560,232Q640,238 628,252T520,276Q430,292 500,312T760,346Q900,368 820,420H470Q560,392 470,366T330,322Q300,292 420,272T560,250Q596,242 552,236Z" fill="#A9CBD8"/>'
             '<path d="M584,244Q600,250 560,260M470,284Q420,298 462,310M560,330Q660,348 700,366M600,392Q700,384 730,400" fill="none" stroke="#fff" stroke-width="3.400" stroke-linecap="round" opacity=".7"/>')
    return (sun(330, 104, 34, '#FBE6B4') + cloud(820, 96, 1.1) + cloud(560, 66, .7)
            + ridge([236, 210, 176, 214, 166, 196, 150, 192, 220], '#C9D6D3') + ridge([262, 244, 222, 240, 232, 246, 214, 226, 250], '#B3C5B4')
            + ridge([300, 282, 262, 250, 240, 242, 252, 268, 286], '#C6BD93') + ridge([330, 306, 284, 274, 268, 270, 282, 300, 318], '#B7B783')
            + river + ridge([318, 330, 350, 384, 430, 470, 480, 480, 480], '#A6AE74') + ridge([480, 480, 480, 480, 460, 408, 362, 338, 326], '#A6AE74')
            + house(676, 306, 116, 40) + kiln(800, 308, .72) + kiln(836, 308, .6) + f'<rect x="654" y="246" width="12" height="60" fill="#C98F72"/><rect x="651" y="244" width="18" height="5" fill="#A8705A"/>'
            + house(352, 268, 58, 22, win=2) + kiln(420, 268, .4) + pine(286, 330, 74, '#7E9A7A') + pine(250, 334, 92, '#6E8F7A') + pine(214, 336, 70, '#7E9A7A') + tree(912, 344, 58, '#8FA873')
            + casks(930, 390, 19, (4, 3)) + field(140, 370, 412, 78, '#D9BC72', 17))


@scene('ireland', '#DDEBE0', '#F6FAF0')
def _():
    wall = ''.join(f'<rect x="{x}" y="{y}" width="{w}" height="11" rx="4" fill="{c}"/>' for x, y, w, c in
                   [(i * 38 + (j % 2) * 18 - 20, 352 + j * 12, 36, ('#C3C2B4', '#B3B4A6', '#CFCEC2')[(i + j) % 3]) for i in range(34) for j in range(3)])
    return (sun(330, 110, 32, '#FBE9BE') + cloud(760, 110, 1.2) + cloud(520, 70, .7)
            + ridge([240, 262, 230, 250, 215, 240, 226, 252], '#C5DCC4') + sea(268, '#C9E0E4', n=3)
            + ridge([250, 262, 280, 296, 300, 302, 300, 296, 286], '#A9CBA0') + ridge([310, 300, 292, 296, 306, 300, 288, 292, 304], '#8FBB86')
            + house(470, 322, 170, 56, roof='#7C8A72') + house(645, 322, 90, 42, roof='#7C8A72', win=2)
            + f'<rect x="752" y="236" width="17" height="88" fill="#C98F72"/><rect x="764" y="236" width="5" height="88" fill="#A8705A"/><rect x="749" y="234" width="23" height="6" fill="#A8705A"/>'
            + ridge([330, 326, 322, 322, 326, 330, 334], '#7DAE78') + tree(380, 330, 88, '#86B27C') + tree(842, 334, 70, '#7BA873')
            + wall + ridge([392, 386, 384, 386, 390, 388, 386], '#9CC790'))


@scene('w-usa', '#F9E6D3', '#FFF6E9')
def _():
    def rick(x, b, w, h, c='#A65A45'):
        o = [f'<rect x="{x}" y="{b - h}" width="{w}" height="{h}" fill="{c}"/><rect x="{x + w * .84}" y="{b - h}" width="{w * .16}" height="{h}" fill="{dk(c, .2)}"/><path d="M{x - 6},{b - h}L{x + w * .5},{b - h - 34}L{x + w + 6},{b - h}Z" fill="{dk(c, .35)}"/>']
        for r in range(4):
            for k in range(6):
                o.append(f'<rect x="{x + 12 + k * (w - 24) / 6:.0f}" y="{b - h + 13 + r * 24}" width="11" height="12" fill="{lt(c, .55)}"/>')
        return ''.join(o)

    def corn(x, b, h):
        return (f'<path d="M{x},{b}V{b - h}" stroke="#8FA45C" stroke-width="5"/>' + ''.join(f'<path d="M{x},{b - h * k}q{sx * h * .2:.0f},{-h * .16:.0f} {sx * h * .34:.0f},{h * .06:.0f}q{-sx * h * .16:.0f},{-h * .06:.0f} {-sx * h * .34:.0f},{h * .02:.0f}z" fill="{"#A3B86C" if sx < 0 else "#8FA45C"}"/>' for k, sx in ((.25, 1), (.42, -1), (.6, 1), (.78, -1)))
                + f'<path d="M{x + 4},{b - h * .52:.0f}q9,-6 8,-26q-8,2 -8,26z" fill="#E3B23F"/>')
    return (sun(690, 150, 44, '#F9C98E') + ridge([260, 236, 250, 226, 246, 232, 252], '#EFD6B6') + ridge([290, 280, 268, 276, 262, 276, 270], '#DCC792')
            + rick(330, 326, 190, 118) + rick(560, 332, 220, 118) + ridge([332, 328, 326, 326, 330, 334], '#C9C083')
            + casks(800, 352, 22, (3, 2, 1)) + ridge([356, 350, 348, 350, 356], '#B5B56F') + ''.join(corn(x, 412, 96 + (x * 7) % 26) for x in range(20, 330, 34)) + ''.join(corn(x, 412, 96 + (x * 5) % 26) for x in range(920, 1200, 34))
            + cask_side(560, 398, 84, 56))


def fuji(x, y, w, c, snow='#fff'):
    b, y = 330, flat(y)
    return (f'<path d="M{x - w},{b}Q{x - w * .36:.0f},{y + (b - y) * .62:.0f} {x - w * .1:.0f},{y}H{x + w * .1:.0f}Q{x + w * .36:.0f},{y + (b - y) * .62:.0f} {x + w},{b}Z" fill="{c}"/>'
            f'<path d="M{x - w * .235:.0f},{y + (b - y) * .4:.0f}Q{x - w * .14:.0f},{y + (b - y) * .16:.0f} {x - w * .1:.0f},{y}H{x + w * .1:.0f}Q{x + w * .14:.0f},{y + (b - y) * .16:.0f} {x + w * .235:.0f},{y + (b - y) * .4:.0f}l{-w * .08:.0f},-14l{-w * .07:.0f},16l{-w * .085:.0f},-18l{-w * .085:.0f},18l{-w * .07:.0f},-16z" fill="{snow}"/>')


@scene('w-japan', '#DEE7F0', '#FBF3EE')
def _():
    return (sun(420, 128, 38, '#F3B7A4') + fuji(660, 110, 330, '#AFC2D4') + ridge([300, 282, 296, 276, 292, 280, 300], '#BFD0C8') + ridge([322, 310, 318, 304, 314, 306, 318], '#97B4A2')
            + house(430, 344, 120, 50, roof='#5E6B7A') + kiln(585, 346, .86, roof='#5E6B7A') + kiln(660, 346, .86, roof='#5E6B7A') + house(705, 346, 120, 44, roof='#5E6B7A')
            + ridge([346, 342, 344, 346, 348, 350], '#83A48F') + ''.join(pine(x, 372 + (x % 7), 88 + (x * 3) % 40, '#6F937E') for x in (180, 232, 290, 345, 870, 925, 985, 1040))
            + ridge([382, 376, 372, 376, 382], '#A9C2A8') + cup_at(610, 408, 60, 'rocks', '#D69A3A'))


@scene('taiwan', '#E0EFE6', '#FFF8EA')
def _():
    return (sun(760, 104, 40, '#FBD79A') + cloud(300, 130, 1) + peaks([(300, 160, 260), (560, 110, 320), (860, 150, 290)], '#A9CDBB', '#BFDccb'.upper()) + ridge([300, 284, 296, 276, 290, 270, 292], '#8FBEA0')
            + sea(322, '#CBE4E2', n=2, to=350) + house(500, 350, 200, 54, roof='#B4694A', win=5) + kiln(485, 350, .74, roof='#B4694A')
            + ridge([352, 348, 346, 350, 356], '#B7D08C') + rows([366, 362, 360, 364, 370], '#8FB36B', 3, 16, 1.2, 5, '1 11')
            + palm(270, 392, 190) + palm(330, 398, 140, lean=-.1) + palm(900, 394, 176, lean=-.12) + casks(735, 372, 20, (4, 3)))


@scene('india', '#FBE8CF', '#FFF7E8')
def _():
    return (sun(420, 140, 46, '#F6B36B') + peaks([(260, 170, 260), (520, 128, 300), (800, 118, 320), (1040, 170, 240)], '#E3CDB6', '#EEDCC8', '#fff') + ridge([310, 296, 304, 290, 300, 292, 306], '#DDBE86')
            + house(520, 344, 190, 60, wall='#FBF1DC', roof='#B9694A', win=5) + f'<rect x="678" y="236" width="16" height="70" fill="#D9A277"/><rect x="674" y="234" width="24" height="6" fill="#B9694A"/>' + ridge([350, 346, 344, 346, 350], '#CDB06C') + still(400, 374, .72) + casks(745, 374, 22, (4, 3, 2)) + palm(270, 384, 170, '#8DB07A') + palm(980, 384, 180, '#8DB07A', -.1) + field(300, 900, 418, 60, '#D9A94A', 22))


def giwa(x, b, w, h, roof='#5F6B70', wall='#FBF6EA'):
    """기와집."""
    t = b - h
    return (f'<rect x="{f(x + w * .1)}" y="{f(t)}" width="{f(w * .8)}" height="{f(h)}" fill="{wall}"/>' + ''.join(f'<rect x="{f(x + w * k)}" y="{f(t)}" width="4" height="{f(h)}" fill="#B08A62"/>' for k in (.1, .3, .5, .7, .885))
            + f'<rect x="{f(x + w * .33)}" y="{f(t + h * .25)}" width="{f(w * .14)}" height="{f(h * .75)}" fill="#EBDCC0"/><rect x="{f(x + w * .53)}" y="{f(t + h * .25)}" width="{f(w * .14)}" height="{f(h * .75)}" fill="#EBDCC0"/>'
            f'<path d="M{f(x - w * .05)},{f(t + h * .02)}Q{f(x + w * .08)},{f(t - h * .1)} {f(x + w * .14)},{f(t - h * .62)}Q{f(x + w * .5)},{f(t - h * .5)} {f(x + w * .86)},{f(t - h * .62)}Q{f(x + w * .92)},{f(t - h * .1)} {f(x + w * 1.05)},{f(t + h * .02)}Q{f(x + w * .5)},{f(t + h * .16)} {f(x - w * .05)},{f(t + h * .02)}Z" fill="{roof}"/>'
            f'<path d="M{f(x + w * .13)},{f(t - h * .66)}Q{f(x + w * .5)},{f(t - h * .54)} {f(x + w * .87)},{f(t - h * .66)}" fill="none" stroke="{dk(roof, .25)}" stroke-width="5" stroke-linecap="round"/>')


@scene('w-korea', '#E4E4F0', '#FBF6F0')
def _():
    return (sun(800, 116, 36, '#F6C9A6') + ridge([250, 200, 236, 170, 226, 186, 244, 210], '#CBCDE0') + ridge([284, 246, 272, 226, 262, 240, 276, 252], '#B0B8CE') + ridge([310, 292, 304, 280, 298, 288, 306], '#96A9A8')
            + giwa(400, 346, 210, 50) + still(720, 352, .78) + ridge([350, 346, 346, 348, 352], '#A9B98E') + casks(845, 374, 22, (4, 3)) + pine(300, 378, 150, '#6E927A') + pine(352, 384, 106, '#7DA088') + jar(640, 392, 54, '#9A5F45') + jar(586, 396, 42, '#A86E50') + pine(1030, 380, 130, '#6E927A'))


@scene('w-others', '#DFE8EE', '#FFF7EC')
def _():
    def maple(x, b, h, c):
        return tree(x, b, h, c)
    return (sun(300, 112, 34, '#FBDFAE') + peaks([(420, 130, 250), (700, 96, 330), (980, 150, 260)], '#B4C4D2', '#CAD6E0', '#fff') + ridge([300, 288, 296, 282, 292, 286, 298], '#A3B9AE') + sea(318, '#BFD8E4', n=4, to=380)
            + ''.join(pine(x, 326, 62 + (x * 3) % 26, '#7A9C8B') for x in range(200, 460, 30)) + ''.join(pine(x, 326, 62 + (x * 5) % 26, '#7A9C8B') for x in range(780, 1080, 30))
            + house(545, 330, 130, 46, wall='#C98464', roof='#7A5648', win=3) + ridge([372, 366, 364, 368, 374], '#C6BE8A') + maple(420, 380, 120, '#D98A55') + maple(500, 386, 84, '#E3A662') + maple(840, 382, 110, '#CC7350') + casks(620, 392, 22, (3, 2)) + field(690, 800, 394, 70, '#D9B25A', 9))


# ── 와인 ───────────────────────────────────────────────
def chateau(x, b, s=1.0, wall='#FBF4E6', roof='#7C8794'):
    g = (f'<rect x="-80" y="-58" width="160" height="58" fill="{wall}"/><rect x="50" y="-58" width="30" height="58" fill="{dk(wall, .08)}"/><path d="M-84,-58L-66,-86H66L84,-58Z" fill="{roof}"/>'
         + ''.join(f'<rect x="{k}" y="-44" width="9" height="17" fill="{mix(roof, wall, .3)}"/><rect x="{k}" y="-20" width="9" height="14" fill="{mix(roof, wall, .3)}"/>' for k in (-66, -42, -18, 10, 34, 58))
         + ''.join(f'<rect x="{k - 15}" y="-76" width="30" height="76" fill="{wall}"/><rect x="{k + 6}" y="-76" width="9" height="76" fill="{dk(wall, .1)}"/><path d="M{k - 19},-76L{k},-122L{k + 19},-76Z" fill="{roof}"/><path d="M{k},-122L{k + 19},-76H{k + 4}Z" fill="{dk(roof, .2)}"/><rect x="{k - 5}" y="-62" width="9" height="17" fill="{mix(roof, wall, .3)}"/>' for k in (-88, 88))
         + f'<path d="M-9,0v-20q9,-13 18,0v20z" fill="{mix(roof, "#8A5A3C", .5)}"/>')
    return at(x, b, s, g)


def vineyard(ys, base, row, n=5, dy=15, grow=1.2, w=7):
    return ridge(ys, base) + rows([y + 12 for y in ys], row, n, dy, grow, w, '5 10')


@scene('wine', '#F7E6E4', '#FFF7EE')
def _():
    return (sun(330, 126, 40, '#F9CDA6') + ridge([262, 236, 252, 222, 244, 230, 254], '#EBD3CF') + ridge([290, 272, 286, 262, 280, 268, 288], '#CDD0AE') + chateau(640, 306, .72)
            + cypress(520, 308, 76) + cypress(545, 310, 60) + cypress(740, 310, 70) + vineyard([318, 304, 300, 304, 318, 312, 304], '#B9C48C', '#8EA365', 6, 13, 1.18, 6)
            + stand(330, 414, 220, shape='bordeaux', liquid='#7A2A3C', cap='#5E1F2E', label='#FBF6EA') + stand(400, 414, 214, shape='burgundy', liquid='#D8C67A', cap='#C9A54A') + cup_at(480, 414, 150, 'wine', '#9A3348')
            + grapes(850, 330, 1.5) + cup_at(945, 414, 150, 'champ', '#EBCB72'))


@scene('france', '#E6E9F4', '#FFF6EA')
def _():
    return (sun(820, 120, 34, '#FBDCAE') + cloud(300, 110, 1.1) + ridge([270, 246, 262, 236, 256, 242, 266], '#CBD2E4') + ridge([296, 280, 290, 270, 284, 276, 292], '#C7D0A8') + chateau(600, 318, 1.12)
            + ''.join(tree(x, 322, 62, '#9DB67E') for x in (440, 474, 730, 764, 798)) + vineyard([330, 320, 318, 320, 330, 326, 318], '#BAC98C', '#8AA35F', 5, 15, 1.2, 7) + cask_side(860, 404, 92, 62) + stand(330, 410, 128, shape='bordeaux', liquid='#7A2A3C', cap='#5E1F2E') + stand(374, 410, 124, shape='champ', liquid='#7E9468', cap='#D8B45A'))


@scene('italy', '#F3EBDC', '#FFF8EA')
def _():
    return (sun(360, 124, 42, '#F8CE94') + ridge([268, 240, 258, 226, 250, 236, 262], '#E0DCBE') + ridge([300, 262, 290, 256, 292, 258, 296], '#C9CC97') + rows([312, 276, 302, 270, 304, 272, 308], '#A9B377', 2, 14, 1, 4, '3 8')
            + house(590, 288, 120, 44, wall='#F6DEBB', roof='#C27A55', win=4) + f'<rect x="700" y="214" width="30" height="76" fill="#F6DEBB"/><rect x="722" y="214" width="8" height="76" fill="#DDBF97"/><path d="M695,214l20,-18l20,18z" fill="#C27A55"/>'
            + ridge([336, 318, 330, 300, 312, 322, 340], '#B5BE82') + ''.join(cypress(x, y, h) for x, y, h in ((430, 336, 108), (462, 332, 122), (494, 326, 110), (524, 318, 98), (770, 316, 104), (800, 322, 116), (830, 328, 100)))
            + vineyard([364, 350, 344, 346, 356, 366, 372], '#C9CF92', '#94A562', 3, 17, 1.2, 8))


@scene('spain', '#FBE6D2', '#FFF7E6')
def _():
    def mill(x, b, s):
        return at(x, b, s, '<path d="M-20,0L-16,-74H16L20,0Z" fill="#FDFAF2"/><path d="M6,-74H16L20,0H8Z" fill="#E4DCCB"/><path d="M-20,-74L0,-98L20,-74Z" fill="#8A6B58"/><g stroke="#A98A6C" stroke-width="3">'
                  '<path d="M0,-74L46,-112M0,-74L-46,-36M0,-74L-38,-120M0,-74L38,-28"/></g><path d="M6,-79L46,-112L52,-104L12,-72Z M-6,-69L-46,-36L-52,-44L-12,-76Z M-5,-80L-38,-120L-30,-126L3,-86Z M5,-68L38,-28L30,-22L-3,-62Z" fill="#F0DEBE" opacity=".9"/>')
    arch = ''.join(f'<path d="M{560 + i * 58},352v-44q23,-38 46,0v44z" fill="#D9A877"/>' for i in range(5))
    return (sun(b(420, 860), 136, 46, '#F6B982') + ridge([276, 250, 268, 242, 262, 248, 272], '#F0D2B0') + ridge([306, 282, 292, 262, 284, 290, 300], '#E3C08A') + mill(330, b(296, 304), b(1.05, .92)) + mill(440, 288, .85) + mill(530, 290, .7)
            + rect(545, 276, '#FDFAF2', 300, 78) + arch + f'<path d="M538,276h314v-9q-157,-16 -314,0z" fill="#C97A52"/>' + ridge([356, 350, 350, 352, 356], '#DDB574') + rows([370, 364, 364, 366, 370], '#A5A85E', 3, 16, 1.2, 10, '1 30')
            + casks(850, 394, 23, (3, 2, 1)) + cup_at(300, 408, 90, 'wine', '#B0523C'))


@scene('usa', '#DDEBEC', '#FFF7E6')
def _():
    return (sun(720, 128, 42, '#FBD59A') + ridge([266, 236, 254, 220, 246, 232, 260], '#C3DBDA') + ridge([298, 270, 286, 256, 278, 266, 290], '#D9C98E') + ''.join(tree(x, y, h, '#93AE78') for x, y, h in ((330, 292, 54), (372, 288, 42), (840, 282, 56), (884, 286, 44)))
            + house(540, 318, 150, 50, wall='#C98A6A', roof='#7A5648', win=4) + f'<path d="M690,318v-60l28,-24l28,24v60z" fill="#C98A6A"/><path d="M684,260l34,-30l34,30" fill="none" stroke="#7A5648" stroke-width="8"/><rect x="706" y="282" width="24" height="36" fill="#F3E3CB"/>'
            + vineyard([328, 320, 318, 320, 328, 324, 320], '#C3C886', '#8DA35F', 5, 15, 1.2, 7) + tree(270, 392, 130, '#7F9F6C') + cask_side(810, 404, 92, 62) + cup_at(930, 408, 110, 'wine', '#7E2A40'))


@scene('chile', '#E9E3F0', '#FFF4EA')
def _():
    return (sun(860, 126, 34, '#FBD3AE') + peaks([(210, 120, 250), (430, 66, 280), (660, 92, 270), (880, 60, 300), (1080, 120, 240)], '#BDB6CF', '#D3CDE0', '#fff') + ridge([300, 286, 296, 280, 292, 284, 298], '#C9BFA0')
            + house(530, 324, 160, 44, wall='#FBF3E3', roof='#C27A55', win=5) + ''.join(cypress(x, 326, 70, '#7C9A72') for x in (470, 498, 730, 758)) + vineyard([332, 326, 324, 326, 332], '#B9C68A', '#87A05C', 5, 15, 1.2, 7) + stand(330, 412, 132, shape='bordeaux', liquid='#8A2F4E', cap='#5E1F2E') + cup_at(900, 408, 116, 'wine', '#8A2F4E'))


@scene('argentina', '#DDEAF4', '#FFF6E8')
def _():
    return (sun(300, 118, 36, '#FBDCA2') + peaks([(260, 130, 260), (520, 58, 330), (800, 96, 300), (1040, 134, 250)], '#A7BED2', '#C3D3E1', '#fff') + ridge([306, 298, 302, 292, 300, 296, 304], '#D8C7A2') + house(560, 330, 130, 40, wall='#F6E2C4', roof='#A9694A', win=4)
            + ''.join(f'<path d="M{x},332q-5,-34 0,-{h}q5,{h - 34} 0,{h}z" fill="#9DB383"/>' for x, h in ((420, 90), (440, 104), (460, 96), (480, 108), (500, 94), (740, 98), (760, 110), (780, 96), (800, 104))) + vineyard([338, 332, 330, 332, 338], '#C7CB8E', '#8EA35C', 5, 14, 1.2, 7) + stand(880, 412, 132, shape='bordeaux', liquid='#6A2C5A', cap='#4B1F40') + cask_side(780, 408, 80, 54) + cup_at(330, 408, 112, 'wine', '#6A2C5A'))


@scene('oceania', '#F6E9D0', '#FFF9EC')
def _():
    gum = lambda x, b, h: (f'<path d="M{x},{b}q-6,{-h * .4:.0f} 6,{-h * .66:.0f}M{x + 2},{b - h * .4:.0f}q16,{-h * .1:.0f} 26,{-h * .28:.0f}" fill="none" stroke="#D9C7AE" stroke-width="{h * .06:.0f}" stroke-linecap="round"/>'
                           f'<ellipse cx="{x + 4}" cy="{b - h * .78:.0f}" rx="{h * .32:.0f}" ry="{h * .16:.0f}" fill="#A3B78B"/><ellipse cx="{x + 34}" cy="{b - h * .68:.0f}" rx="{h * .24:.0f}" ry="{h * .12:.0f}" fill="#8FA678"/><ellipse cx="{x - 24}" cy="{b - h * .66:.0f}" rx="{h * .2:.0f}" ry="{h * .1:.0f}" fill="#B4C59C"/>')
    return (sun(380, 130, 46, '#F7BE7E') + ridge([312, 280, 284, 236, 232, 236, 284, 290], '#E0A277', 0, 760) + ridge([300, 294, 298, 290, 296, 292], '#E8C48C') + peaks([(860, 150, 200), (1010, 118, 230)], '#B7CBD0', '#D0DEE0', '#fff', 330) + sea(326, '#BFE0E0', b(640, 0), W, 3, 372)
            + ridge([334, 330, 332, 340, 356, 372, 384], '#CDBE7C') + vineyard([352, 348, 350, 358, 370, 384], '#BDC582', '#8EA35C', 3, 17, 1.2, 8) + gum(310, 372, 170) + gum(530, 362, 110) + stand(800, 412, 130, shape='burgundy', liquid='#C9C06A', cap='#7E9468') + stand(846, 412, 126, shape='bordeaux', liquid='#6B2338', cap='#4E1A2A'))


@scene('others', '#E8E5F2', '#FFF7EE')
def _():
    return (sun(800, 120, 36, '#FBD9AE') + ridge([240, 206, 232, 190, 222, 200, 236], '#D3CEE4') + ridge([276, 212, 250, 226, 268, 214, 262], '#BFCBA6') + rows([292, 230, 268, 244, 286, 232, 280], '#94A973', 5, 15, 1.02, 5, '4 8')
            + sea(338, '#C5DBE8', n=2, to=384) + f'<rect x="596" y="256" width="30" height="86" fill="#FBF4E6"/><rect x="616" y="256" width="10" height="86" fill="#E3D9C5"/><path d="M590,256L611,206L632,256Z" fill="#7C8794"/>' + house(630, 342, 90, 36, roof='#A86A50', win=3) + house(500, 342, 92, 34, roof='#A86A50', win=3)
            + f'<path d="M700,356q60,20 130,0l-10,14q-55,8 -112,0z" fill="#A86A50"/><path d="M765,352v-46l34,44z" fill="#fff"/><path d="M728,352h40v-9h-40z" fill="#C98F72"/>' + ridge([386, 380, 378, 382, 388], '#A9BF8A') + stand(340, 412, 150, shape='flute', liquid='#C9C06A', cap='#8E9A4A') + stand(390, 412, 140, shape='port', liquid='#6E2E2A', cap='#3B2F28') + grapes(910, 350, 1.05, '#A9B95E'))


# ── 그 밖의 술 ──────────────────────────────────────────
@scene('sul', '#F6E7DB', '#FFF9F0')
def _():
    g = [('mug', '#E3A93C', 330, 130), ('wine', '#93304A', 420, 150), ('tulip', '#C9822F', 510, 124), ('ochoko', '#F2EFE2', 592, 96), ('shot', '#EAF0EC', 664, 100), ('snifter', '#B5651D', 748, 126), ('martini', '#E9EDD8', 846, 132)]
    return (rect(0, 366, '#E6CDB1') + rect(0, 366, '#D9BA98', W, 7) + ''.join(cup_at(x, 366, h * b(1.35, 1.14), k, c) for k, c, x, h in g) + field(b(120, 170), b(270, 290), 366, b(170, 130), '#D9B25A', b(10, 9)) + grapes(985, 300, 1.5)
            + f'<path d="M0,0H1200V10H0z" fill="none"/>')


@scene('nihonshu', '#E5ECE6', '#FFF6EE')
def _():
    kura = lambda x, b, w, h: (f'<rect x="{x}" y="{b - h}" width="{w}" height="{h}" fill="#FCFAF4"/><rect x="{x}" y="{b - h * .4:.0f}" width="{w}" height="{h * .4:.0f}" fill="#6E7C86"/>' + ''.join(f'<path d="M{x + i * w / 9:.0f},{b - h * .4:.0f}l{w / 9:.0f},{h * .4:.0f}M{x + (i + 1) * w / 9:.0f},{b - h * .4:.0f}l{-w / 9:.0f},{h * .4:.0f}" stroke="#FCFAF4" stroke-width="2"/>' for i in range(9))
                               + f'<path d="M{x - 14},{b - h}L{x + w * .12:.0f},{b - h * 1.5:.0f}H{x + w * .88:.0f}L{x + w + 14},{b - h}Z" fill="#59666E"/><path d="M{x + w * .1:.0f},{b - h * 1.52:.0f}h{w * .8:.0f}" stroke="#48545B" stroke-width="7" stroke-linecap="round"/><path d="M{x + w * .42:.0f},{b}v{-h * .56:.0f}h{w * .16:.0f}v{h * .56:.0f}z" fill="#A9835A"/>')
    return (sun(800, 122, 42, '#F2A790') + ridge([270, 236, 256, 222, 248, 232, 262], '#CBDAD0') + ridge([302, 288, 296, 278, 290, 284, 298], '#A9C4B0') + kura(470, 346, 260, 78)
            + f'<path d="M600,292v-20" stroke="#8A6B4C" stroke-width="2"/><circle cx="600" cy="306" r="16" fill="#8E9A5E"/><circle cx="595" cy="301" r="9" fill="#A9B478"/>' + ridge([348, 346, 346, 348, 350], '#CFCB92')
            + field(180, 400, 412, 96, '#DDBB5E', 20, awn=False) + field(800, 1000, 412, 96, '#DDBB5E', 18, awn=False) + stand(430, 408, 170, shape='sake', liquid='#8FB29A', cap='#C9A54A') + stand(770, 408, 118, shape='tokkuri', liquid='#F3EEE2', label=None, glass='#F3EEE2') + cup_at(706, 408, 62, 'ochoko', '#FFFDF4') + cup_at(660, 410, 56, 'ochoko', '#FFFDF4'))


@scene('baijiu', '#F9E3DA', '#FFF7EC')
def _():
    steam = ''.join(f'<path d="M{x},{196 - i * 4}q-14,-22 0,-42t0,-40" fill="none" stroke="#fff" stroke-width="10" stroke-linecap="round" opacity=".8"/>' for i, x in enumerate((566, 600, 636)))
    return (sun(840, 116, 40, '#F5B08C') + peaks([(300, 150, 150), (420, 110, 170), (560, 150, 170), (760, 120, 180), (900, 158, 150)], '#EACBBD', '#F2DACD', None, 330) + sea(306, '#F0DDC6', n=3, to=350) + rect(0, 346, '#E3C6A0')
            + b(steam, '') + f'<path d="M520,352V262Q600,238 680,262V352Z" fill="#B98455"/><path d="M640,252Q662,256 680,262V352H648Z" fill="#96653C"/>' + ''.join(f'<path d="M520,{y}Q600,{y - 22} 680,{y}" fill="none" stroke="#8A5A34" stroke-width="5"/>' for y in (282, 324)) + f'<path d="M510,264Q600,196 690,264Q600,240 510,264Z" fill="#D9B98E"/><rect x="500" y="350" width="200" height="16" rx="5" fill="#8E7468"/>'
            + jar(410, 400, 150, '#A86446') + jar(300, 404, 116, '#B9775A') + jar(790, 402, 140, '#9C5A40') + jar(890, 404, 104, '#B9775A', False) + field(150, 260, 408, 150, '#C46A4A', 9, False) + field(950, 1060, 408, 150, '#C46A4A', 9, False) + cup_at(704, 408, 56, 'shot', '#F6F6F0'))


@scene('rum', '#D9EFEE', '#FFF4DC')
def _():
    return (sun(600, 148, 52, '#FBCF85') + cloud(250, 100, .9) + cloud(850, 90, 1) + sea(268, '#AEDCDD', n=5, to=350) + f'<path d="M640,300q62,18 128,0l-14,22q-50,8 -98,0z" fill="#A9694A"/><path d="M700,296v-86q44,30 50,80z" fill="#fff"/><path d="M694,296v-70q-34,26 -40,66z" fill="#F7EBD5"/>'
            + ridge([346, 338, 336, 342, 350, 346, 338], '#F0DBAA') + ''.join(cane(x, 410, 168 + (x * 3) % 40) for x in range(170, 380, 26)) + agave(850, 392, 1.0) + agave(960, 398, .8, '#8DB5A8') + agave(760, 402, .66, '#8DB5A8') + palm(1050, 400, 220, '#6FA98A', -.1)
            + stand(500, 408, 150, shape='bourbon', liquid='#B5651D', cap='#6A4A34') + stand(560, 408, 148, shape='taper', liquid='#EDE3B8', cap='#8DB5A8') + cup_at(626, 410, 96, 'tall', '#DDE8B4'))


@scene('jeontongju', '#E7ECDD', '#FFF7EA')
def _():
    return (sun(330, 118, 38, '#F7C7A2') + ridge([256, 212, 240, 188, 232, 204, 246], '#CFDAC4') + ridge([290, 262, 280, 246, 272, 256, 284], '#B2C5A2') + giwa(430, 344, 340, 70) + ridge([348, 344, 344, 346, 350], '#D6CC9A')
            + pine(310, 374, 176, '#7C9C74') + pine(900, 372, 150, '#7C9C74') + jar(420, 400, 92, '#8E5A42') + jar(500, 402, 76, '#A06A4E') + jar(570, 402, 60, '#8E5A42') + jar(790, 402, 86, '#A06A4E') + jar(862, 404, 62, '#8E5A42') + cup_at(690, 408, 82, 'bowl', '#F7F2E2') + stand(640, 406, 104, shape='tokkuri', liquid='#CFE0D2', label=None, glass='#CFE0D2') + field(960, 1120, 410, 110, '#DDBB5E', 13, False))


@scene('vodka', '#DDE8F2', '#F9FBFC')
def _():
    birch = lambda x, b, h: (f'<rect x="{x}" y="{b - h}" width="{h * .07:.0f}" height="{h}" fill="#FDFDFB"/><rect x="{x + h * .048:.0f}" y="{b - h}" width="{h * .022:.0f}" height="{h}" fill="#D9DEE0"/>' + ''.join(f'<rect x="{x}" y="{b - h * k:.0f}" width="{h * .04:.0f}" height="3" fill="#6B7278"/>' for k in (.15, .3, .42, .6, .74, .88)))
    return (sun(340, 130, 34, '#FBE6C4') + ridge([276, 256, 268, 246, 262, 254, 272], '#CBD9E6') + ''.join(pine(x, 330, 70 + (x * 7) % 40, '#8FAcB0'.upper(), '#fff') for x in range(150, 480, 40)) + ''.join(pine(x, 330, 70 + (x * 5) % 40, '#8FACB0', '#fff') for x in range(760, 1100, 40)) + house(520, 338, 170, 52, wall='#D9B08A', roof='#8A9AA8', win=4, door='#8A5A3C') + house(690, 338, 74, 40, wall='#D9B08A', roof='#8A9AA8', win=2) + '<path d="M512,286L530,262H680L698,286Z" fill="#fff"/><path d="M654,262v-26h16v26z" fill="#B98F70"/>'
            + ridge([336, 330, 326, 328, 334, 338], '#FFFFFF') + ridge([372, 362, 358, 362, 372], '#EDF3F7') + birch(330, 396, 250) + birch(376, 402, 210) + birch(880, 398, 240) + birch(934, 404, 200) + stand(500, 408, 160, shape='square', liquid='#E3EDF3', cap='#7C9FC4', glass='#F4F8FA') + cup_at(566, 410, 78, 'shot', '#F3F7F9') + cup_at(720, 410, 130, 'martini', '#F2F4E4')
            + ''.join(f'<circle cx="{(i * 191) % 1200}" cy="{30 + (i * 83) % 250}" r="{2 + i % 3}" fill="#fff"/>' for i in range(40)))


@scene('brandy', '#F6E4D6', '#FFF7EC')
def _():
    return (sun(820, 118, 40, '#F8C690') + ridge([276, 254, 266, 240, 260, 248, 270], '#EBD2BE') + ridge([304, 292, 298, 282, 294, 288, 300], '#CDCB96') + chateau(330, 326, .7, roof='#8A7468') + vineyard([332, 328, 328, 332, 336], '#C3C888', '#93A45E', 2, 13, 1.1, 5) + rect(0, 366, '#DDBB92')
            + still(520, 370, 1.0, neck=.42) + f'<ellipse cx="640" cy="258" rx="0" ry="0"/>' + casks(700, 368, 32, (4, 3, 1)) + cup_at(420, 408, 128, 'snifter', '#B5651D') + stand(980, 404, 150, shape='decanter', liquid='#B5651D', cap='#6A4A34'))


@scene('gin', '#E2ECE6', '#FFF9EE')
def _():
    def sprig(x, y, s, flip=1):
        o = [f'<path d="M0,0Q{30 * flip},-50 {24 * flip},-130" fill="none" stroke="#8A6B4C" stroke-width="4" stroke-linecap="round"/>']
        for i in range(9):
            yy, xx = -16 - i * 13, flip * (10 + 18 * math.sin(i / 9 * 2.4))
            for sg in (-1, 1):
                o.append(f'<path d="M{xx:.0f},{yy}l{sg * 30},{-16 - i}l{-sg * 24},{22}z" fill="{"#7FA287" if sg < 0 else "#6B9076"}"/>')
        for bx, by in ((14, -38), (34, -62), (6, -78), (40, -92), (20, -112)):
            o.append(f'<circle cx="{bx * flip}" cy="{by}" r="9" fill="#5E6F9C"/><circle cx="{bx * flip - 3}" cy="{by - 3}" r="2.600" fill="#fff" opacity=".6"/>')
        return at(x, y, s, ''.join(o))
    lemon = '<circle r="26" fill="#F3CF5A"/><circle r="22" fill="#FDF4CF"/>' + ''.join(f'<path d="M0,0L{19 * math.cos(math.radians(a)):.0f},{19 * math.sin(math.radians(a)):.0f}A19,19 0 0 1 {19 * math.cos(math.radians(a + 48)):.0f},{19 * math.sin(math.radians(a + 48)):.0f}Z" fill="#F3CF5A"/>' for a in range(0, 360, 60))
    return (sun(330, 120, 36, '#F9DDB2') + ridge([280, 256, 270, 244, 264, 252, 274], '#CDDDD2') + ridge([312, 296, 304, 286, 298, 292, 306], '#B1CAB9') + rect(0, 360, '#DCC9A6') + still(560, 366, .92, neck=.9)
            + sprig(300, 390, 1.5) + sprig(960, 392, 1.4, -1) + stand(412, 406, 176, shape='round', liquid='#DCE9E2', cap='#6B9076', glass='#F2F7F4') + stand(770, 406, 164, shape='square', liquid='#5E7A54', cap='#3F5A40') + cup_at(850, 408, 128, 'tall', '#E6EFD9') + at(480, 392, .8, lemon) + at(706, 396, .62, lemon))


@scene('beer', '#FBEBCB', '#FFF9EA')
def _():
    tank = lambda x, b, s: at(x, b, s, '<rect x="-34" y="-150" width="68" height="112" fill="#D9B07A"/><rect x="14" y="-150" width="20" height="112" fill="#B98C55"/><path d="M-34,-150Q0,-186 34,-150Z" fill="#E3C08E"/><path d="M-34,-38L-8,-10H8L34,-38Z" fill="#C99C64"/><path d="M-28,-38V0M28,-38V0" stroke="#A9835A" stroke-width="6"/><rect x="-24" y="-138" width="7" height="88" rx="3" fill="#fff" opacity=".45"/><circle cx="6" cy="-84" r="10" fill="#B98C55"/><circle cx="6" cy="-84" r="6" fill="#F3DDB6"/>')
    return (sun(800, 118, 40, '#F9CB7C') + ridge([282, 264, 274, 250, 268, 258, 276], '#F0DDB0') + ridge([314, 304, 308, 296, 304, 300, 310], '#DCCB86') + rect(0, 360, '#E3C493') + tank(b(480, 505), 366, b(1.18, .94)) + tank(b(580, 590), 366, b(1.18, .94)) + tank(b(680, 675), 366, b(1.18, .94))
            + field(b(120, 190), b(330, 350), 412, b(190, 140), '#D9AE48', b(20, 15)) + field(b(900, 890), b(1090, 1050), 412, b(190, 140), '#D9AE48', b(18, 15)) + cup_at(b(390, 420), 408, b(150, 128), 'mug', '#E8AE3A') + cup_at(b(780, 755), 408, b(150, 128), 'mug', '#B8662C') + cask_side(820, 406, 80, 56))


# 첫 화면의 얇은 띠: 병과 잔 한 줄
STRIP = [('malt', '#C9822F', '#3B2F28'), 'tulip:#C9822F', ('bordeaux', '#5C2233', '#4A1826'), 'wine:#93304A', ('champ', '#4F6B4A', '#D8B45A'), 'champ:#EBCB72', ('square', '#E3EDF3', '#7C9FC4'), 'martini:#EEF1DC',
         ('sake', '#7FA68C', '#C9A54A'), 'ochoko:#FFFDF4', ('round', '#B5651D', '#3B2F28'), 'mug:#E8A93A', ('burgundy', '#8C9A54', '#C9A54A'), 'wine:#E9D88E', ('decanter', '#C27A2C', '#6A4A34'), 'snifter:#B5651D',
         ('taper', '#EFE6C4', '#6E9A8C'), 'shot:#F3F7F9', ('wax', '#B25A1C', '#A9283C'), 'rocks:#C9822F', ('flute', '#A9B05A', '#7E8A44'), 'bowl:#F7F2E2', ('bourbon', '#A8602A', '#2F3E52'), 'tall:#DDE8B4']


@scene('home', '#F7EADC', '#FFFAF2')
def _():
    o, base = [], 142
    n = len(STRIP)
    for i, it in enumerate(STRIP):
        x = 1200 * (i + .5) / n
        if isinstance(it, str):
            k, c = it.split(':')
            h = {'champ': 82, 'wine': 80, 'mug': 76, 'martini': 78}.get(k, 72)
            r, body = 13 * h / 78, cup_at(x, base, h, k, c)
        else:
            sh, c, k = it
            r, body = SHAPES[sh][5] * 122 / 146, stand(x, base, 122, shape=sh, liquid=c, cap=k, glass='#F2F7F6')
        o.append(f'<ellipse cx="{f(x + 3)}" cy="{base}" rx="{f(r * 1.25)}" ry="2.600" fill="#7A5A3C" opacity=".16"/><ellipse cx="{f(x + 1)}" cy="{base}" rx="{f(r)}" ry="1.500" fill="#5A3E28" opacity=".22"/>{body}')
    return ''.join(o) + f'<rect x="0" y="{base + .5}" width="1200" height="3" fill="#D8BF9E"/><rect x="0" y="{base + 3.5}" width="1200" height="1.500" fill="#B99B76" opacity=".5"/>'


NAMES = {'whisky': '구리 증류기와 쌓아 둔 오크통', 'scotland': '바닷가 언덕의 증류소', 'speyside': '굽이치는 강가의 증류소와 보리', 'ireland': '푸른 들판과 돌담의 증류소', 'w-usa': '옥수수밭과 버번 숙성 창고', 'w-japan': '눈 덮인 산 아래 증류소', 'taiwan': '아열대 산 아래 증류소',
         'india': '설산과 벌판의 증류소', 'w-korea': '산자락의 기와집과 증류기', 'w-others': '단풍과 호숫가 증류소', 'wine': '포도밭 언덕과 와인', 'france': '포도밭과 성', 'italy': '사이프러스 언덕', 'spain': '풍차 언덕과 저장고',
         'usa': '포도밭과 붉은 헛간', 'chile': '안데스 아래 포도밭', 'argentina': '높은 산 아래 포도밭', 'oceania': '붉은 땅과 바다 건너 산', 'others': '강가의 가파른 포도밭', 'sul': '여러 술의 잔', 'nihonshu': '삼나무 구슬을 건 양조장과 벼',
         'baijiu': '김이 오르는 시루와 항아리', 'rum': '사탕수수와 용설란, 바다', 'jeontongju': '기와집과 장독', 'vodka': '눈 내린 자작나무 숲의 나무집', 'brandy': '증류기와 오크통', 'gin': '노간주 가지와 증류기', 'beer': '양조 탱크와 보리', 'home': '병과 잔을 올린 선반'}
