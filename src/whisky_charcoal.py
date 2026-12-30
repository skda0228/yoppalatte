"""미국 위스키 「다 쓴 숯의 두 번째 불」 구역: 잭 다니엘스가 술을 거르고 난 숯이 바비큐의 불이 되는 길.

줄거리: 거르는 힘이 빠져 해마다 갈아야 함 → 헌 숯이 네 곳으로 감 → 단맛은 숯에 남지 않음 → 그래도 이름이 팔림.
앞 구역 「테네시」에 있는 숯 거름의 뜻과 법, 디켈과의 차이는 되풀이하지 않음.
식당이 줄을 서서 사 간다는 이야기는 확인하지 못해 쪽에도 그렇게 적음. 근거가 새로 나오면 QUEUE 한 줄만 고침.
이 쪽에만 쓰는 모양은 build.py가 finish()로 머리에 넣음."""
from lib import chart, sec

CSS = """/* 다 쓴 숯의 두 번째 불: 숯 하나의 길(네 칸), 헌 숯이 가는 네 곳(네 칸) */
.chw{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:0 12px;word-break:keep-all;text-align:center}
.chw div{position:relative;padding:10px 6px 14px;border-radius:12px;background:var(--b,#F6EFE4)}
.chw div.z{--b:#FBE9D6}
.chw svg{width:100%;max-width:92px;margin:0 auto 4px}
.chw b{display:block;font-size:var(--t2);line-height:1.4;color:var(--ink)}
.chw span{display:block;margin-top:3px;font-size:var(--t1);line-height:1.5;color:var(--ink2)}
.chw .s:not(:first-child)::before{content:"";position:absolute;left:-11px;top:44px;width:8px;height:8px;border:solid var(--ink3);border-width:2px 2px 0 0;transform:rotate(45deg)}
.chw p{grid-column:1/-1;margin:16px 0 8px;font-size:var(--t2);font-weight:600;line-height:1.5;color:var(--ink);text-align:center}
.ch2{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:26px 34px;margin-top:26px}.ch2 h3{margin:0 0 6px}
@media(max-width:760px){.ch2{grid-template-columns:minmax(0,1fr)}}
@media(max-width:480px){.chw{gap:0 7px}.chw div{padding:8px 3px 11px}.chw span{letter-spacing:-.03em}.chw .s:not(:first-child)::before{left:-8px;top:34px;width:6px;height:6px}}
@media(max-width:350px){.chw{gap:0 5px}.chw div{padding-left:1px;padding-right:1px}.chw span{letter-spacing:-.06em}.chw b{letter-spacing:-.04em}}"""

FIRE = '<path d="M{x} {y}c7 7 9 12 7 18a8 8 0 0 1-15-1c-1-5 1-8 3-10 1 3 2 4 3 4 2-4 3-7 2-11z" fill="#EE9A4D"/><path d="M{x1} {y1}c3 3 4 6 3 9a4 4 0 0 1-7-1c0-3 2-5 4-8z" fill="#F9D98C"/>'
fire = lambda x, y: FIRE.format(x=x, y=y, x1=x - 1, y1=y + 11)
K = ('#544D49', '#6A625D', '#7C736D')
S = 'stroke-linecap="round" stroke-linejoin="round"'


def lumps(x0, x1, ys, w=9, h=6):
    """쌓인 숯 조각."""
    o, n = [], 0
    for r, y in enumerate(ys):
        x = x0 + (r % 2) * w * .5
        while x + w <= x1:
            o.append(f'<rect x="{x:.1f}" y="{y}" width="{w - 1.6:.1f}" height="{h}" rx="1.6" fill="{K[n % 3]}"/>')
            x, n = x + w, n + 1
    return ''.join(o)


def svg(inner):
    return f'<svg viewBox="0 0 80 80" aria-hidden="true">{inner}</svg>'


def rick():
    """가로세로로 엇갈려 쌓은 단풍나무 장작에 붙은 불."""
    o = [fire(29, 13), fire(52, 13), fire(40, 4)]
    for i, y in enumerate((38, 46, 54, 62)):
        o.append(f'<rect x="12" y="{y}" width="56" height="6" rx="2" fill="#C99A63"/>' if i % 2 == 0 else ''.join(f'<rect x="{x}" y="{y}" width="8" height="6" rx="1.5" fill="#A9773F"/>' for x in (14, 28, 44, 58)))
    return svg(''.join(o) + '<path d="M6 71H74" stroke="#D9C9B0" stroke-width="3" stroke-linecap="round"/>')


def vat():
    drops = ''.join(f'<path d="M{x} {y}c2 3 3 4 3 6a3 3 0 0 1-6 0c0-2 1-3 3-6z" fill="#D99A45"/>' for x, y in ((28, 3), (40, 7), (52, 3), (40, 70)))
    return svg(f'<path d="M16 18H64L61 68H19Z" fill="#E8D0AB" stroke="#A9773F" stroke-width="2"/>{lumps(21, 61, (26, 34, 42, 50, 58))}{drops}')


def swap():
    """헌 숯은 나가고 새 숯이 들어옴."""
    return svg(f'<path d="M22 34H58L56 72H24Z" fill="#E8D0AB" stroke="#A9773F" stroke-width="2"/>{lumps(27, 55, (58, 64), 9, 5)}'
               f'<path d="M8 30C8 14 20 8 32 14M32 14l-7-4M32 14l-6 5" fill="none" stroke="#A9773F" stroke-width="2.6" {S}/><path d="M48 14C60 8 72 14 72 30M72 30l-5-6M72 30l4-7" fill="none" stroke="#8C8377" stroke-width="2.6" {S}/>'
               '<rect x="33" y="20" width="8" height="6" rx="1.6" fill="#544D49"/><rect x="41" y="25" width="8" height="6" rx="1.6" fill="#6A625D"/>')


def grill():
    return svg('<path d="M26 14q-4-5 0-10M40 12q-4-5 0-10M54 14q-4-5 0-10" fill="none" stroke="#C9BBAA" stroke-width="2.4" stroke-linecap="round"/>'
               '<path d="M20 30c0-9 10-12 21-11s19 5 18 12-9 7-19 6-20 0-20-7z" fill="#B5583F"/><path d="M27 29c1-4 7-5 13-5s12 2 12 6-6 3-12 3-13 0-13-4z" fill="#D98A6C"/><path d="M30 22l-3 13M41 20l-3 16M52 22l-3 14" stroke="#7A3524" stroke-width="2" stroke-linecap="round"/>'
               f'<path d="M10 40H70" stroke="#8C8377" stroke-width="3" stroke-linecap="round"/><path d="M12 43H68C67 57 56 63 40 63S13 57 12 43Z" fill="#D8D2C8"/>{lumps(22, 60, (47,), 9, 6)}{fire(32, 40).replace("#EE9A4D", "#F0A255")}{fire(50, 40)}<path d="M28 62l-7 14M52 62l7 14" stroke="#8C8377" stroke-width="3" stroke-linecap="round"/>')


def briquet():
    p = lambda x, y, c: f'<rect x="{x}" y="{y}" width="22" height="15" rx="6" fill="{c}"/><path d="M{x + 6} {y + 5}h10" stroke="#A79D96" stroke-width="1.8" stroke-linecap="round"/>'
    return svg(p(8, 54, K[0]) + p(30, 54, K[1]) + p(52, 54, K[0]) + p(19, 38, K[2]) + p(41, 38, K[0]) + p(30, 22, K[1]))


def pellet():
    o = [f'<rect x="{x}" y="{y}" width="17" height="7" rx="3.5" fill="{c}" transform="rotate({a} {x + 8} {y + 3})"/>' for x, y, c, a in
         ((10, 60, K[1], 0), (30, 62, '#B9804F', -8), (50, 60, K[0], 6), (18, 50, '#C99A63', 18), (40, 50, K[2], -14), (54, 48, '#B9804F', 24), (28, 39, K[0], -22), (44, 37, '#C99A63', 12), (35, 27, K[1], 4))]
    return svg(''.join(o))


def bag():
    return svg(f'<path d="M30 20C30 8 50 8 50 20" fill="none" stroke="#A9773F" stroke-width="2.6"/><path d="M18 20H62L65 72H15Z" fill="#E3C79C"/><path d="M18 20H62L62.500 28H17.500Z" fill="#CFA873"/><rect x="26" y="38" width="28" height="22" rx="4" fill="#FFFBF2"/>{lumps(29, 53, (43, 50), 8, 5)}')


def boiler():
    return svg('<path d="M52 6q-5 5 0 10M62 4q-5 6 0 12" fill="none" stroke="#C9BBAA" stroke-width="2.6" stroke-linecap="round"/><rect x="52" y="18" width="10" height="20" fill="#B9AFA2"/><rect x="10" y="32" width="60" height="38" rx="9" fill="#CFC6BA"/>'
               f'<path d="M10 42H70" stroke="#B0A597" stroke-width="2"/><rect x="26" y="46" width="28" height="20" rx="5" fill="#5F4638"/>{fire(41, 45)}<path d="M18 70v5M62 70v5" stroke="#8C8377" stroke-width="4" stroke-linecap="round"/>')


def road():
    s = lambda pic, a, t: f'<div class="s">{pic}<b>{a}</b><span>{t}</span></div>'
    z = lambda pic, a, t: f'<div class="z">{pic}<b>{a}</b><span>{t}</span></div>'
    return ('<div class="cells-n chw">' + s(rick(), '굽기', '단풍나무를 태워 숯으로') + s(vat(), '거르기', '새 술이 약 3 m를 한 방울씩') + s(swap(), '갈기', '해마다 새 숯으로') + s(grill(), '다시 불로', '헌 숯이 바비큐로')
            + '<p>헌 숯이 가는 네 곳</p>'
            + z(briquet(), '뭉친 숯', '바비큐용 덩이로') + z(pellet(), '훈연 펠릿', '한 해 약 160톤') + z(bag(), '선물 가게', '봉지에 담아 방문객에게') + z(boiler(), '보일러', '태워서 증류소의 증기로') + '</div>')


QUEUE = '다만 식당들이 줄을 서서 사 간다는 이야기는 <b>확인하지 못함</b>(2026년 12월 기준).'


def section(no):
    o = [sec(no, 'charcoal', '다 쓴 숯의 두 번째 불',
             '술을 거를수록 숯의 힘이 빠짐. 그래서 잭 다니엘스는 <b>열 달에서 열두 달</b>마다 통의 숯을 새로 채움. 헌 숯은 쓰레기가 되지 않고, 많은 몫이 <b>바비큐의 불</b>로 다시 팔려 나감.')]
    o.append(chart('잭 다니엘스 숯의 일생', road(), '위는 숯이 걷는 길, 아래는 그다음',
                   '뭉친 숯과 선물 가게, 숯을 가는 때는 2025년 취재 기사. 펠릿과 보일러는 2020년 잭 다니엘스 환경 담당의 말이라 지금의 양은 다를 수 있음. 가게에서 보이는 「위스키 배럴」 숯은 다른 물건으로, 거름 숯이 아니라 술을 익힌 통의 나무를 섞은 것.'))
    o.append('<div class="ch2"><div class="maker"><h3>숯에 단맛이 남을까</h3><p>파는 쪽은 달콤한 연기를 내세우지만 <b>뒷받침은 찾지 못함</b>. 잭 다니엘스에서 숯을 굽는 사람의 말로는, 나무가 숯이 되면 맛도 냄새도 없음. 숯을 갈 때는 물로 헹궈 남은 위스키까지 거둠. '
             '펠릿을 만드는 회사가 참나무를 섞는 까닭도 같음. 다 탄 숯에는 연기 향을 낼 성분이 남지 않아서. 숯불 고기의 맛은 대개 고기에서 떨어진 기름과 육즙이 타며 올라오는 연기에서.</p></div>')
    o.append('<div class="maker"><h3>그래도 이야기는 맛있음</h3><p>「달콤한 잭 다니엘스가 흐르던 숯으로 구운 고기」. 이 한 줄이면 굽기도 전에 입안이 달아짐. 고기를 익히는 것은 숯이고, <b>입맛을 당기는 것은 이름</b>. '
             '식당이라면 탐낼 만한 문구이고, 증류소에는 버릴 것이 광고가 되는 셈. ' + QUEUE + '</p></div></div>')
    o.append('</section>')
    return ''.join(o)


def finish(html):
    return html.replace('</head>', f'<style>{CSS}</style>\n</head>', 1)


SOURCES = [
    ('온밀워키(2025.2), 잭 다니엘스 숯 거름 취재: 10~12개월마다 교체, 선물 가게와 뭉친 숯, 숯에는 맛도 냄새도 없다는 말', 'https://onmilwaukee.com/articles/jack-daniels-charcoal-mellowing'),
    ('인바이런먼트+에너지 리더(2020.10), 잭 다니엘스 환경 담당 인터뷰: 펠릿 업체로 한 해 평균 160톤, 나머지는 보일러', 'https://www.environmentenergyleader.com/articles/10643-jack-daniels-and-sustainability-q-and-a-with-suzette-carty'),
    ('잭 다니엘스, 지속 가능성: 거름 숯을 바비큐용 훈연 펠릿으로', 'https://www.jackdaniels.com/en-us/sustainability'),
    ('앨커데믹스, 잭 다니엘스 생산 이야기: 숯을 가는 때의 변화, 물로 헹궈 거두는 위스키', 'https://alcademics.com/deeply-nerdy-stuff-about-jack-daniels-production-charcoal-souring-fermentation/'),
    ('쉴스, 잭 다니엘스 펠릿: 거름 숯에 참나무 톱밥을 섞음', 'https://www.scheels.com/p/jack-daniels-bbq-charcoal-hardwood-pellets-all-natural-whiskey-20-lbs/66571-00368'),
    ('어메이징립스 게시판(2018), 펠릿 회사 비비큐어스 딜라이트의 설명: 참나무를 섞는 까닭', 'https://pitmaster.amazingribs.com/forum/pellet-cookers/other-pellet-cookers/477408-anybody-tried-the-charcoal-pellets'),
    ('어메이징립스, 숯의 과학: 잘 구운 숯은 중성에 가깝고 맛은 떨어진 기름과 육즙에서', 'https://amazingribs.com/more-technique-and-science/grill-and-smoker-setup-and-firing/science-charcoal-how-charcoal-made-and'),
    ('에이스 하드웨어, 「위스키 배럴」 숯: 익힌 통의 나무를 섞은 제품', 'https://www.acehardware.com/p/8105842'),
]
