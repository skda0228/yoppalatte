"""한 줄 순서 그림에 쓰는 작은 아이콘(80 × 80). 폰에서 28px로 줄어도 한눈에 구별되도록 덩어리 하나로 크게."""
import art

GRN, GRN_D, GOLD, GOLD_D, STEEL, STEEL_D, CORK, GRAPE = '#5E8A66', '#466C50', '#EBC35A', '#D3A53A', '#C3CDD2', '#93A1A8', '#C79A63', '#7B3350'


def _bottle(fill=GRN, dark=GRN_D, cap=CORK):
    """샴페인 병. 가운데 40, 바닥 74, 어깨가 넓은 모양."""
    return (f'<path d="M34,10h12v16q0,8 7,15q5,6 5,13v14q0,6 -6,6h-24q-6,0 -6,-6v-14q0,-7 5,-13q7,-7 7,-15z" fill="{fill}"/>'
            f'<path d="M42,10h4v16q0,8 7,15q5,6 5,13v14q0,6 -6,6h-7q4,-3 4,-10v-12q0,-8 -4,-14q-3,-6 -3,-18z" fill="{dark}"/>'
            f'<rect x="32" y="5" width="16" height="9" rx="2.500" fill="{cap}"/>')


def _press():
    dots = ''.join(f'<circle cx="{x}" cy="{y}" r="5.500" fill="{GRAPE if (x + y) % 3 else "#93475F"}"/>' for y, xs in ((46, (24, 35, 46, 57)), (55, (29, 40, 51))) for x in xs)
    return (f'<rect x="36" y="4" width="8" height="28" rx="2" fill="{STEEL_D}"/><rect x="22" y="4" width="36" height="7" rx="3.500" fill="#8A6B4C"/><rect x="14" y="30" width="52" height="9" rx="3" fill="#A87F4F"/>'
            f'<path d="M15,40H65L62,62H18Z" fill="#F0E2CC"/>{dots}<path d="M12,62H68V68H12Z" fill="#8A6B4C"/><path d="M40,69q5,6 0,10q-5,-4 0,-10z" fill="{GRAPE}"/>')


def _mix():
    return ('<circle cx="40" cy="26" r="20" fill="#EBC35A" opacity=".9"/><circle cx="27" cy="50" r="20" fill="#D98BA0" opacity=".82"/><circle cx="53" cy="50" r="20" fill="#9DBE7C" opacity=".82"/>'
            '<circle cx="40" cy="42" r="8" fill="#fff" opacity=".75"/>')


def _fill():
    return ('<g transform="translate(14,20) scale(.66)" opacity="1">' + _bottle(cap=GRN) + '</g>'
            f'<path d="M20,4H61L46,22H35Z" fill="{STEEL}"/><path d="M42,4H61L46,22H41Z" fill="{STEEL_D}" opacity=".6"/><path d="M26,8H55L52,12H29Z" fill="{GOLD}"/>')


def _bubbles():
    b = ((28, 56, 16), (54, 60, 11), (50, 34, 14), (28, 24, 9), (62, 14, 7), (42, 9, 5))
    return ''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#F7E3A1" stroke="{GOLD_D}" stroke-width="3.500"/><path d="M{x - r * .5:.1f},{y - r * .1:.1f}q{r * .1:.1f},{-r * .4:.1f} {r * .45:.1f},{-r * .45:.1f}" fill="none" stroke="#fff" stroke-width="3" stroke-linecap="round"/>' for x, y, r in b)


def _turn(c):
    """거꾸로 기울인 병과 돌리는 화살표."""
    return ('<g transform="rotate(150 40 40) translate(6,2) scale(.86)">' + _bottle() + '</g>'
            f'<path d="M9,46A32,32 0 0 1 24,13" fill="none" stroke="{c}" stroke-width="6" stroke-linecap="round"/><path d="M16,6L35,8L24,23Z" fill="{c}"/>')


def _pop():
    """병목에서 마개와 찌꺼기가 튀어나감."""
    return (f'<path d="M28,38H52V52Q52,62 62,70V80H18V70Q28,62 28,52Z" fill="{GRN}"/><path d="M44,38H52V52Q52,62 62,70V80H50V68Q44,60 44,50Z" fill="{GRN_D}"/><rect x="25" y="34" width="30" height="8" rx="3" fill="#7FA287"/>'
            f'<rect x="28" y="2" width="24" height="13" rx="4" fill="{CORK}"/><rect x="28" y="9" width="24" height="6" rx="3" fill="#A87C48"/>'
            f'<path d="M40,19V29M26,20L30,29M54,20L50,29" stroke="{GOLD_D}" stroke-width="5" stroke-linecap="round"/>')


def _sugar():
    c = lambda x, y: f'<path d="M{x},{y}l15,-7l15,7v17l-15,7l-15,-7z" fill="#F4EEE4"/><path d="M{x + 15},{y + 7}l15,-7v17l-15,7z" fill="#D8CDBC"/><path d="M{x},{y}l15,7l15,-7M{x + 15},{y + 7}v17" fill="none" stroke="#B9AB95" stroke-width="2.200"/><path d="M{x},{y}l15,-7l15,7v17l-15,7l-15,-7z" fill="none" stroke="#B9AB95" stroke-width="2.600" stroke-linejoin="round"/>'
    return c(8, 49) + c(42, 49) + c(25, 22) + f'<path d="M62,6q9,12 0,17q-9,-5 0,-17z" fill="{GOLD}"/>'


def _mist():
    return (f'<circle cx="50" cy="27" r="19" fill="{GOLD}"/><path d="M14,50q-8,-1 -8,-9t10,-9q3,-11 14,-10t13,11q11,-1 12,8t-9,9z" fill="#DCE6EA"/>'
            '<path d="M8,60H60M20,72H72" stroke="#9DB4BF" stroke-width="7" stroke-linecap="round"/>')


def _rot():
    """곰팡이가 앉아 쪼그라든 포도."""
    pts = [(20, 26), (36, 24), (52, 26), (28, 40), (45, 40), (36, 55)]
    return ('<path d="M37,20Q37,8 48,5" fill="none" stroke="#8A6B4C" stroke-width="5" stroke-linecap="round"/>'
            + ''.join(f'<circle cx="{x + 2}" cy="{y + 4}" r="10.500" fill="{"#8C6377" if i % 2 else "#A27A6A"}"/><path d="M{x - 4},{y + 1}q6,4 12,0M{x - 3},{y + 7}q5,3 10,0" fill="none" stroke="#5F3F4E" stroke-width="1.800"/>' for i, (x, y) in enumerate(pts))
            + ''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#E9EDE6"/>' for x, y, r in ((16, 24, 5), (56, 36, 6), (34, 47, 5), (30, 27, 4), (44, 60, 5))))


def _cut():
    """송이를 자르는 가위."""
    return ('<g transform="translate(-14,10) scale(.86)">' + art.grapes(38, 46, .82, '#C9A24A') + '</g>'
            f'<path d="M34,22L64,44M34,40L66,20" stroke="{STEEL_D}" stroke-width="6.500" stroke-linecap="round"/><circle cx="69" cy="50" r="8" fill="none" stroke="#C2503E" stroke-width="5"/><circle cx="70" cy="15" r="8" fill="none" stroke="#C2503E" stroke-width="5"/>')


def _pick():
    return ('<g transform="translate(-10,0)">' + _bottle('#E3B24E', '#C4912F') + '</g>'
            '<circle cx="58" cy="56" r="18" fill="#fff"/><circle cx="58" cy="56" r="15.500" fill="#4F8F63"/><path d="M50,56l6,7l11,-13" fill="none" stroke="#fff" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>')


D = {'press': _press, 'mix': _mix, 'fill': _fill, 'bubbles': _bubbles, 'pop': _pop, 'sugar': _sugar, 'mist': _mist, 'rot': _rot, 'cut': _cut, 'pick': _pick}


def icon(k, c):
    """k: 이 파일의 이름이거나 art.picto의 낱말."""
    g = _turn(c) if k == 'turn' else D[k]() if k in D else None
    return f'<svg class="pic" viewBox="0 0 80 80" aria-hidden="true">{g}</svg>' if g else art.picto(k, c, 'drop')
