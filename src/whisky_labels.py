"""위스키의 풍미 「라벨 읽기」 구역: 캐스크 스트렝스, 싱글 캐스크처럼 한 병을 특정하는 말.

앞은 스카치로 뜻을 풀고, 뒤의 「버번은 이렇게 부름」은 같은 뜻의 버번 말만 짧게 짝지음(같은 설명을 되풀이하지 않음).
 1) 스카치 라벨 한 장: 낱말마다 어떤 물음의 답인지
 2) 통의 수와 물, 두 물음이 만나는 네 자리. 스카치 병만
 3) 버번: 이름의 짝 세 줄과 버번에서 자주 만나는 말 둘
이 쪽에만 쓰는 모양은 build.py가 finish()로 머리에 넣음. 다른 모듈에서 고치는 곳은 whisky.py의 네 곳과 skin_pages.py의 OPEN 한 줄."""
from art import at, bottle, casks
from lib import INK3, box, chart, sec

AMBER, ROSE, GRAY, GREEN = '#C98A3A', '#B4553F', '#8C8377', '#4E8A6A'

CSS = """/* 라벨 읽기: 스카치 라벨 한 장과 풀이 */
.lbq{display:grid;grid-template-columns:minmax(0,.82fr) minmax(0,1fr);grid-template-rows:auto repeat(5,minmax(62px,1fr)) 14px;max-width:600px;margin:0 auto;word-break:keep-all}
.lbq .gl{grid-column:1;grid-row:1/-1;border-radius:26px 26px 14px 14px;margin-top:44px;background:linear-gradient(90deg,#E9C48E,#F1D6A8 45%,#E3B97E);position:relative}
.lbq .gl::before{content:"";position:absolute;left:50%;top:-44px;width:46px;height:50px;margin-left:-23px;border-radius:5px 5px 0 0;background:linear-gradient(#8A6242 0 18px,#EFD2A2 18px)}
.lbq .hd{grid-column:1;grid-row:1;position:relative;padding:54px 4px 10px;text-align:center;font-size:var(--t2);font-weight:600;color:var(--ink)}
.lbq .c{grid-column:1;display:flex;flex-direction:column;align-items:center;justify-content:center;position:relative;margin:0 9px;padding:7px 3px;background:#FFFBF2;border-top:1px solid #E8DAC0;text-align:center}
.lbq .c.f{border-top:0;border-radius:6px 6px 0 0}.lbq .c.l{border-radius:0 0 6px 6px}
.lbq .c b{font-size:var(--t1);line-height:1.3;letter-spacing:.02em;color:var(--ink)}
.lbq .c span{margin-top:2px;font-size:var(--t1);line-height:1.35;color:var(--ink2)}
.lbq .q{grid-column:2;display:flex;flex-direction:column;justify-content:center;position:relative;padding:6px 0 6px 30px}
.lbq .q::before{content:"";position:absolute;left:-9px;width:32px;top:50%;border-top:1.5px dotted #CDB48C}
.lbq .q b{font-size:var(--t2);line-height:1.4;color:var(--c)}.lbq .q span{font-size:var(--t1);line-height:1.5;color:var(--ink2)}
/* 통의 수와 물이 만나는 네 자리 */
.lb4{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));grid-template-rows:auto auto 1fr auto 1fr;gap:0 8px}
.lb4 .ax{text-align:center;font-size:var(--t2);font-weight:600;color:var(--ink)}
.lb4 p{grid-column:1/-1;margin:10px 0 6px;font-size:var(--t2);font-weight:600;line-height:1.5;color:var(--ink)}
.lb4 .b{padding:12px 10px 14px;border-radius:12px;background:var(--b);word-break:keep-all;text-align:center}
.lb4 .b svg{display:block;width:100%;max-width:190px;margin:0 auto 8px}
.lb4 .b>b{display:block;font-size:var(--t2);line-height:1.4;color:var(--ink)}
.lb4 .b span{display:block;margin-top:4px;font-size:var(--t1);line-height:1.5;color:var(--ink2)}.lb4 .b i{font-style:normal;white-space:nowrap}
/* 버번의 이름: 짝 세 줄 */
.lbm{display:grid;gap:8px;grid-auto-rows:1fr}
.lbm li{display:grid;grid-template-columns:minmax(0,.8fr) 26px minmax(0,1fr);align-items:center;padding:11px 14px;border-radius:12px;background:color-mix(in srgb,var(--c) 13%,#fff);word-break:keep-all}
.lbm small{display:block;line-height:1.4;color:var(--ink2)}.lbm b{display:block;font-size:var(--t2);line-height:1.45;color:var(--ink)}
.lbm .to{width:9px;height:9px;margin-left:4px;border:solid var(--ink3);border-width:2px 2px 0 0;transform:rotate(45deg)}
.lb2{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));grid-auto-rows:1fr;gap:8px}
.lb2 li{padding:13px 14px 15px;border-radius:12px;background:color-mix(in srgb,var(--c) 12%,#fff);word-break:keep-all}
.lb2 small{display:block;color:var(--ink2)}.lb2 li>b{display:block;margin-top:2px;font-size:var(--t2);line-height:1.45;color:var(--ink)}
.lb2 span{display:block;margin-top:5px;font-size:var(--t1);line-height:1.6;color:var(--ink2)}
@media(max-width:380px){.lbq .c{margin:0 6px}.lbq .c b{letter-spacing:-.01em}.lbq .q{padding-left:24px}.lbq .q::before{left:-6px;width:24px}.lb2 li,.lbm li{padding-left:11px;padding-right:11px}}"""

ROWS = [  # 라벨의 말, 한글, 물음, 답, 색
    ('SINGLE MALT', '싱글 몰트', '어떤 술?', '한 증류소가 맥아로만 빚은 술', INK3),
    ('SINGLE CASK', '싱글 캐스크', '통은 몇 개?', '하나. 다른 통과 섞지 않음', AMBER),
    ('CASK STRENGTH', '캐스크 스트렝스', '물을 탔나?', '타지 않음. 통에서 나온 도수 그대로', ROSE),
    ('NON CHILL-FILTERED', '논칠필터드', '차게 걸렀나?', '거르지 않음. 차가우면 흐려지기도 함', INK3),
    ('58.3% VOL', '58.3도', '도수는?', '물로 맞추지 않아 끝자리까지 제각각', INK3),
]


def label():
    o = ['<div class="cells-n lbq"><i class="gl"></i><div class="hd">스카치</div>']
    for i, (en, ko, q, a, c) in enumerate(ROWS):
        e = ' f' if i == 0 else ' l' if i == len(ROWS) - 1 else ''
        o.append(f'<div class="c{e}" style="grid-row:{i + 2}"><b lang="en">{en}</b><span>{ko}</span></div><div class="q" style="grid-row:{i + 2};--c:{c if c != INK3 else "var(--ink)"}"><b>{q}</b><span>{a}</span></div>')
    return ''.join(o) + '</div>'


def _pic(many, water):
    """통에서 병으로. 물을 타면 가는 길에 물방울."""
    c = casks(6, 74, 15.5, (2, 1)) if many else casks(21.5, 74, 15.5, (1,))
    drop = '<path d="M94 14c5 7 8 11 8 15a8 8 0 0 1-16 0c0-4 3-8 8-15z" fill="#8FBAD6"/><path d="M90 29a4 4 0 0 0 4 4" fill="none" stroke="#fff" stroke-width="1.6" stroke-linecap="round"/>' if water else ''
    return (f'<svg viewBox="0 0 170 80" aria-hidden="true">{c}<path d="M78 52H106M101 46.500L107.500 52L101 57.500" fill="none" stroke="#8C7B66" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>{drop}'
            f'{at(122, 2, .5, bottle(liquid="#D9A35A" if water else "#B8692A"))}</svg>')


def four():
    b = lambda bg, many, water, name, ex, v: f'<div class="b" style="--b:{bg}">{_pic(many, water)}<b>{name}</b><span>{ex} <i>{v}</i></span></div>'
    am, ro = '#FBF0DE', '#F9E7E1'
    return ('<div class="cells-n lb4"><span class="ax">통 여럿</span><span class="ax">통 하나</span>'
            '<p>물을 타서 도수를 맞춤</p>' + b('#F4F1EB', 1, 1, '보통의 병', '글렌피딕 12년', '40%') + b(am, 0, 1, '싱글 캐스크', '올드 몰트 캐스크', '50%')
            + '<p>물을 타지 않음</p>' + b(ro, 1, 0, '캐스크 스트렝스', '아벨라워 아부나흐', '59~61%쯤')
            + b(f'linear-gradient(135deg,{am} 35%,{ro} 65%)', 0, 0, '둘 다인 병', '글렌파클라스 패밀리 캐스크', '46~65%') + '</div>')


def names():
    li = lambda c, a, b, d: f'<li style="--c:{c}"><div><small>스카치</small><b>{a}</b></div><i class="to"></i><div><small>버번</small><b>{b}</b><small>{d}</small></div></li>'
    return ('<ul class="cells-n lbm">' + li(AMBER, '싱글 캐스크', '싱글 배럴', '블랑톤, 포 로제스 싱글 배럴') + li(ROSE, '캐스크 스트렝스', '배럴 프루프', '부커스, 일라이저 크레이그 배럴 프루프')
            + li(GRAY, '60%', '120프루프', '도수의 두 배로 적는 숫자') + '</ul>')


def bourbon_only():
    li = lambda c, s, b, t: f'<li style="--c:{c}"><small>{s}</small><b>{b}</b><span>{t}</span></li>'
    return ('<ul class="cells-n lb2">' + li(GREEN, '법이 정한 말', '보틀드 인 본드', '한 증류소가 한 철에 증류해 4년 이상 익히고, 물만 타서 꼭 50도로 담은 술')
            + li(GRAY, '정한 법이 없는 말', '스몰 배치', '적은 통만 모았다는 뜻. 몇 통까지인지 정한 수가 없어, 일라이저 크레이그는 많으면 200통(2016년 기준)') + '</ul>')


def section():
    o = [sec('라벨', 'label', '라벨 읽기: 한 병을 특정하는 말',
             '스카치 라벨의 낱말은 저마다 <b>물음 하나의 답</b>. 차례로 읽으면 어떤 병인지 좁혀짐. 캐스크(cask)는 술을 익히는 나무통.')]
    o.append('<p class="wk-one">싱글 캐스크는 <em>통</em>, 캐스크 스트렝스는 <em>물</em> 이야기. 묻는 것이 달라 <em>한 병에 둘&nbsp;다</em> 붙을 수 있음.</p>')
    o.append(chart('스카치 라벨 한 장 읽기', label(), '설명하려고 지어낸 라벨. 실제로 파는 술이 아님'))
    o.append('<div class="maker"><h3>「싱글」이 세는 것: 증류소와 통</h3><p>같은 「싱글」이라도 세는 것이 다름. 싱글 몰트는 한 증류소의 술이면 되고, 통은 몇 개를 모아도 됨. '
             '싱글 캐스크는 그 가운데 <b>통 하나만</b> 담은 병. 한 통에서 많아야 수백 병이고 통마다 맛이 달라, 라벨에 통 번호와 병의 수를 적는 일이 많음.</p></div>')
    o.append(chart('통과 물, 두 물음이 만나는 네 자리', four(), '옆으로는 통의 수, 위아래로는 물. 스카치 병을 하나씩',
                   '올드 몰트 캐스크는 여러 증류소의 통을 하나씩 골라 담는 헌터 랭의 연작. 통이 달라도 물로 50%에 맞춤. 48.6%로 나온 병처럼 예외도 있음. 패밀리 캐스크의 도수는 첫 마흔세 병의 범위.'))
    o.append('<div class="maker"><h3>규정이 있는 말과 없는 말</h3><p>영국 정부의 스카치 기술 문서는 다 익은 뒤 <b>도수를 고친 술</b>에 캐스크 스트렝스라 적지 못하게 함. 싱글 캐스크는 규정이 없는 업계의 말. '
             '여러 통의 술을 마지막에 한 통으로 옮겨 담고 그렇게 적은 병이 있어 다툼이 일기도 함.</p></div>')
    o.append('<div class="g2">' + box('차게 거르는 까닭', '위스키를 어는점 아래로 식히면 지방산 같은 성분이 엉겨 뿌옇게 됨. 이것을 미리 걸러 내면 얼음을 넣어도 맑음. 건강에 해로워서가 아니라 겉모습을 위한 일. '
                                       '46%쯤보다 낮은 술에서 잘 흐려져서, 거르지 않았다는 「논칠필터드」는 46% 이상인 병에 많음. 거르면 맛과 질감이 준다고 보는 사람도 있음.')
             + box('도수가 늘 같은 캐스크 스트렝스', '물을 타지 않으면 통마다, 배치마다 도수가 달라지는 것이 보통. 그런데 글렌파클라스 105는 늘 60%. 도수가 높은 통과 낮은 통을 섞어 맞추는 방법. '
                                                '물을 타지 않았으니 캐스크 스트렝스이고, 여러 통이니 싱글 캐스크는 아님.') + '</div>')
    o.append('<div class="maker" id="label-bourbon"><h3>버번은 이렇게 부름</h3><p>뜻은 스카치와 같고 말만 다름. 캐스크를 <b>배럴</b>(barrel), 도수를 <b>프루프</b>(proof)라 부름. 둘 다인 버번은 블랑톤 스트레이트 프롬 더 배럴.</p></div>')
    o.append(chart('같은 뜻, 버번의 말', names(), '',
                   '이름은 습관이라 거꾸로 쓴 병도 있음. 스코틀랜드의 발베니는 「싱글 배럴」, 켄터키의 메이커스 마크는 「캐스크 스트렝스」. 미국 법은 두 말을 똑같이 다루어, 통에서 꺼낸 도수보다 1도 넘게 낮춘 술에는 쓰지 못함.'))
    o.append(chart('버번에서 자주 만나는 두 말', bourbon_only()))
    o.append('</section>')
    return ''.join(o)


def finish(html):
    return html.replace('</head>', f'<style>{CSS}</style>\n</head>', 1)


SOURCES = [
    ('영국 환경식품농무부, 스카치 위스키 기술 문서(2019.6): 캐스크 스트렝스, 냉각 여과', 'https://assets.publishing.service.gov.uk/media/5fd36667e90e07662ed92c85/Scotch_Whisky_Technical_File_-_June_2019.pdf'),
    ('27 CFR 5.87(코넬 로스쿨): 배럴 프루프, 캐스크 스트렝스와 비슷한 말', 'https://www.law.cornell.edu/cfr/text/27/5.87'),
    ('27 CFR 5.88(코넬 로스쿨): 보틀드 인 본드', 'https://www.law.cornell.edu/cfr/text/27/5.88'),
    ('미국 주류담배세무무역국(TTB), ATF Ruling 79-9: 배럴 프루프와 엔트리 프루프', 'https://www.ttb.gov/laws-regulations-and-public-guidance/rulings/79-9/'),
    ('에든버러 위스키 아카데미: 싱글 캐스크의 뜻과 한 통의 병 수', 'https://www.edinburghwhiskyacademy.com/blogs/explainer/explainer-single-cask-scotch-whisky'),
    ('K&L 와인 머천츠(2018): 미국 규정이 뜻을 정하지 않은 말, 싱글 배럴과 스몰 배치', 'https://onthetrail.klwines.com/on-the-trail-blog/2018/12/17/ttb-proposal-leaves-some-terms-undefined'),
    ('위스키 애드버킷(2019): 스코틀랜드와 미국의 캐스크 스트렝스', 'https://whiskyadvocate.com/cask-strength-single-malt-scotch-feature-spring-2019'),
    ('워즈 오브 위스키: 글렌파클라스 105의 도수를 맞추는 법', 'https://wordsofwhisky.com/does-cask-strength-really-mean-cask-strength/'),
    ('위스키 애드버킷: 냉각 여과와 46%', 'https://whiskyadvocate.com/chill-filtered-whisky-101'),
    ('위키백과: 싱글 배럴 위스키, 싱글 캐스크 표기의 다툼', 'https://en.wikipedia.org/wiki/Single_barrel_whiskey'),
    ('위키백과: 일라이저 크레이그, 스몰 배치의 통 수와 배럴 프루프의 배치', 'https://en.wikipedia.org/wiki/Elijah_Craig_(bourbon)'),
    ('일라이저 크레이그: 배럴 프루프', 'https://elijahcraig.com/barrel-proof'),
    ('버팔로 트레이스: 블랑톤 스트레이트 프롬 더 배럴', 'https://www.buffalotracedistillery.com/our-brands/blanton-s-single-barrel/blanton-straight-from-the-barrel.html'),
    ('위스키 뉴스, 프레드 랭 인터뷰: 올드 몰트 캐스크를 50%로 낮추어 담는 까닭', 'http://www.whisky-news.com/En/reports/Douglas_Laing.html'),
    ('위스키 DK: 올드 몰트 캐스크, 통 하나와 50%', 'https://eng.whisky.dk/shop/old-malt-cask-228c1.html'),
    ('더 위스키 익스체인지: 발베니 12년 싱글 배럴', 'https://www.thewhiskyexchange.com/p/19374/balvenie-12-year-old-single-barrel-first-fill'),
    ('더 드링크스 비즈니스: 글렌파클라스 패밀리 캐스크', 'https://thedrinksbusiness.com/?p=7833'),
    ('메이커스 마크: 캐스크 스트렝스', 'https://www.makersmark.com/bourbons/makers-mark-cask-strength'),
]
