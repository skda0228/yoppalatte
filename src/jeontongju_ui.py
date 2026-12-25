"""한국 전통주 쪽의 낮고 고른 부품. 나란한 칸은 모두 같은 크기, 흐름과 연표는 한 줄, 정도는 가는 가로 눈금 하나, 긴 글은 창 안에.
바깥은 모두 <div class="flow jt">로 싸서 skin.py가 그대로 지나가게 함. 이 쪽에서만 쓰는 모양이라 스타일도 본문에 한 번 싣는다."""
import art
from art import lt
from nihonshu_meishu import pop

STYLE = '''<style>
.jt{margin-top:26px}.jt h4,.sec .jt h4{margin:0 0 11px;font-size:var(--t3);line-height:1.4}.jt h4 small{display:block;font-weight:400;line-height:1.5}
.jt>*+h4,.sec .jt>*+h4{margin-top:30px}.lead+.jt{margin-top:20px}
.jt .memo{margin-top:9px}
.jt-g{display:grid;grid-template-columns:repeat(var(--m),minmax(0,1fr));grid-auto-rows:1fr;gap:7px}
.jt-c{display:flex;flex-direction:column;align-items:center;justify-content:center;width:100%;height:100%;padding:10px 4px;border-radius:12px;background:var(--b,var(--tint));text-align:center}
button.jt-c:hover{box-shadow:inset 0 0 0 1.5px var(--ink3)}
.jt-c svg{flex:none;width:clamp(34px,9vw,54px);height:clamp(34px,9vw,54px);margin-bottom:5px}
.jt-c b{font-size:var(--t2);line-height:1.35;letter-spacing:-.03em}
.jt-c small{margin-top:1px;line-height:1.38;letter-spacing:-.03em;color:var(--ink2)}
.jt-c u{display:inline-block;margin-bottom:4px;padding:0 8px;border-radius:99px;background:#fff;font-size:var(--t1);line-height:1.6;text-decoration:none;color:var(--k,var(--ink2));font-weight:600}
.jt-g .jt-c,.jt-f .jt-c{justify-content:flex-start}.jt-n .jt-c b{font-size:var(--t1)}.jt-n .jt-c{padding:7px 2px}
.jt-f{display:grid;grid-template-columns:repeat(var(--m),minmax(0,1fr));gap:clamp(9px,1.6vw,18px)}
.jt-f>*{position:relative;display:grid;align-items:stretch}.jt-f .jt-c{height:auto}.jt-f>*+*::before{content:"";position:absolute;top:50%;left:calc(clamp(9px,1.6vw,18px)/-2 - 1px);width:5px;height:5px;margin:-3px 0 0 -2px;border:solid var(--ink3);border-width:1.5px 1.5px 0 0;transform:rotate(45deg)}
.jt-f .jt-c{padding:9px 1px;background:var(--b,var(--tint))}.jt-fl+.jt-fl{margin-top:13px}.jt-fl>p{margin-bottom:5px;font-size:var(--t2);line-height:1.45}.jt-fl>p small{margin-left:6px}
.jt-s{display:grid;grid-template-columns:repeat(var(--m),minmax(0,1fr))}
.jt-s button{position:relative;padding:12px 5px 3px 0;border-top:2px solid var(--tint2);text-align:left;height:100%;width:100%;display:flex;flex-direction:column;justify-content:flex-start;align-items:flex-start}
.jt-s button::before{content:"";position:absolute;left:0;top:-6px;width:10px;height:10px;border-radius:50%;background:var(--pc)}
.jt-s b{display:block;font-size:var(--t1);line-height:1.4;color:var(--pc);white-space:nowrap}.jt-s span{display:block;font-size:var(--t1);line-height:1.4;letter-spacing:-.04em}
.jt-s button:hover span{text-decoration:underline;text-underline-offset:.2em}
.jt-x{position:relative;margin:0 14px 0 6px}.jt-x .tr{position:relative;height:12px;border-radius:6px;background:var(--tint2)}
.jt-x .tr i{position:absolute;top:0;height:100%;border-radius:6px}
.jt-x .lb{position:relative;height:var(--h)}.jt-x .lb button,.jt-x .lb span{position:absolute;transform:translateX(-50%);white-space:nowrap;font-size:var(--t1);line-height:18px;letter-spacing:-.03em;text-align:center}
.jt-x .lb b{display:block}.jt-x .lb small{display:block;line-height:16px;letter-spacing:-.03em}
.jt-x .lb em{position:absolute;left:50%;width:0;border-left:1px solid var(--ink3);opacity:.5}
.jt-x .lb button:hover b{text-decoration:underline;text-underline-offset:.2em}
.jt-x .ax{position:relative;height:18px;margin-top:4px;font-size:var(--t1);line-height:18px;color:var(--ink3)}.jt-x .ax span{position:absolute;transform:translateX(-50%);white-space:nowrap}
.jt-b{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));grid-auto-rows:1fr;gap:7px;margin-top:20px}
.jt-b button{display:flex;align-items:center;justify-content:space-between;gap:8px;min-height:44px;padding:6px 13px;border-radius:12px;box-shadow:inset 0 0 0 1px var(--tint2);font-size:var(--t2);line-height:1.35;letter-spacing:-.02em}
.jt-b button::after{content:"";flex:none;width:6px;height:6px;border:solid var(--ink3);border-width:1.5px 1.5px 0 0;transform:rotate(45deg)}.jt-b button:hover{background:var(--tint)}
.jt-v{display:grid;gap:4px}.jt-v button,.jt-v>div{display:grid;grid-template-columns:minmax(0,1fr) 62px minmax(0,1fr);align-items:center;width:100%;min-height:40px;text-align:center;font-size:var(--t2);line-height:1.35;letter-spacing:-.03em}
.jt-v button>span{display:grid;align-content:center;height:100%;padding:5px 6px;background:var(--l)}.jt-v button>span:last-child{background:var(--r)}.jt-v button>span:first-child{border-radius:10px 0 0 10px}.jt-v button>span:last-child{border-radius:0 10px 10px 0}
.jt-v button>small{align-self:stretch;display:grid;align-content:center;background:var(--tint);color:var(--ink2)}.jt-v>div{min-height:0;font-weight:600}.jt-v>div svg{width:40px;height:40px;margin:0 auto 2px}.jt-v button:hover{filter:brightness(.97)}
.jt-m{display:grid;gap:18px}.jt-m>*{min-width:0}.jt-m .gmap{max-width:460px;margin:0 auto}
.jt-cal{position:relative;border-radius:12px;background:repeating-linear-gradient(90deg,var(--tint) 0 calc(100%/12),#fff calc(100%/12) calc(100%/6));padding:3px 0}
.jt-cal>div{position:relative;height:30px}.jt-cal button{position:absolute;top:3px;height:24px;padding:0 5px;border-radius:7px;background:var(--b);font-size:var(--t1);line-height:24px;letter-spacing:-.04em;white-space:nowrap;text-align:center}
.jt-cal button.dt{padding:0;background:none}.jt-cal button.dt i{display:inline-block;width:10px;height:10px;margin-right:3px;border-radius:50%;background:var(--b);vertical-align:-1px}.jt-cal button:hover{text-decoration:underline;text-underline-offset:.2em}
.jt-mo{display:grid;grid-template-columns:repeat(12,minmax(0,1fr));margin-bottom:5px;font-size:var(--t1);line-height:1.4;text-align:center;color:var(--ink2);letter-spacing:-.05em}
.jt-3{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:7px}.jt-3>p{padding:0 0 1px;font-size:var(--t2);font-weight:600;line-height:1.35;text-align:center;color:var(--k)}.jt-3>p small{display:block;font-weight:400;letter-spacing:-.03em}
.jt .say{max-width:43em}.jt .say p+p{margin-top:9px}.jt .say+*{margin-top:16px}.jt .say+h4,.sec .jt .say+h4{margin-top:30px}.jt *+.say{margin-top:14px}.jt h4+.say{margin-top:-5px}.jt h4 .pn,.jt .say .pn,.jt .memo .pn,.jt-l .pn{display:inline;text-align:left}
.jt-c span{display:block}.jt-c span>*{display:block}
.jt-w .jt-c{padding:7px 2px 6px}.jt-w .jt-c svg{width:25px;height:25px;margin-bottom:2px}.jt-w .jt-c b{font-size:var(--t1);line-height:1.4}.jt-w .jt-c small{margin-top:0}
.jt-l{border-top:1px solid var(--tint2)}.jt-l>div{display:grid;grid-template-columns:var(--kw,5.6em) minmax(0,1fr);gap:0 12px;padding:8px 0;border-bottom:1px solid var(--tint2);font-size:var(--t2);line-height:1.55}.jt-l dt{font-weight:600}.jt-l dd{margin:0;color:var(--ink2)}
.pics:empty{display:none}#sources .src{max-height:380px;overflow:auto;padding-right:8px}
@media (min-width:700px){.jt-w .jt-c{flex-direction:row;justify-content:center;gap:8px;padding:8px 6px}.jt-w .jt-c svg{width:30px;height:30px;margin:0}.jt-w .jt-c b{font-size:var(--t2)}.jt-g{grid-template-columns:repeat(var(--w),minmax(0,1fr));gap:10px}.jt-b{grid-template-columns:repeat(var(--w,4),minmax(0,1fr))}
.jt-v button,.jt-v>div{grid-template-columns:minmax(0,1fr) 110px minmax(0,1fr)}.jt-s span{font-size:var(--t2)}.jt-cal button{font-size:var(--t2);padding:0 10px}
.jt-m{grid-template-columns:minmax(0,1.15fr) minmax(0,1fr);gap:30px;align-items:center}.jt-m .gmap{margin-left:0}.jt-m .jt-g{grid-template-columns:repeat(var(--ms,3),minmax(0,1fr))}.jt-m .jt-b{grid-template-columns:repeat(2,minmax(0,1fr))}}
</style>'''

POPS, SEEN = [], set()


def reset():
    POPS.clear(), SEEN.clear()


def P(i, k, h3, dl, src='', en='', pic=''):
    """창 하나를 등록하고 이름을 돌려줌. dl: [(항목, 글)]. pic: svg 여러 개를 이어 붙인 글."""
    assert i not in SEEN, i
    SEEN.add(i)
    POPS.append(pop('jt-' + i, k, h3, en, pic, dl, src))
    return i


def pops():
    return ''.join(POPS)


def pic(w, c):
    return w if w.startswith('<svg') else art.picto(w, c, 'drop')


def _btn(i, g, cls, inner, style='', label=''):
    if not i:
        return f'<div class="{cls}"{f" style={chr(34)}{style}{chr(34)}" if style else ""}>{inner}</div>'
    return (f'<button type="button"{f" class={chr(34)}{cls}{chr(34)}" if cls else ""} data-pop="jt-{i}" data-g="jt-{g}"{f" style={chr(34)}{style}{chr(34)}" if style else ""}'
            f'{f" aria-label={chr(34)}{label} 설명 열기{chr(34)}" if label else ""}>{inner}</button>')


def wrap(*x):
    return '<div class="flow jt">' + ''.join(x) + '</div>'


def h(t, sub=''):
    return f'<h4>{t}{f"<small>{sub}</small>" if sub else ""}</h4>'


def memo(t):
    return f'<p class="memo">{t}</p>'


def a(i, t):
    """글 속에서 창을 여는 낱말."""
    return f'<button type="button" class="pn" data-pop="jt-{i}">{t}</button>'


def say(*ps):
    """바깥에 그대로 보이는 이야기. 문단마다 짧은 문장 두셋."""
    return '<div class="say">' + ''.join(f'<p>{p}</p>' for p in ps) + '</div>'


def lines(rows, kw='5.6em'):
    """낮은 줄 목록. rows: (이름, 글)"""
    return f'<dl class="jt-l" style="--kw:{kw}">' + ''.join(f'<div><dt>{k}</dt><dd>{v}</dd></div>' for k, v in rows) + '</dl>'


def cell(x, g):
    s = f'--b:{x["b"]}' if x.get('b') else ''
    s += f';--k:{x["k"]}' if x.get('k') else ''
    return _btn(x.get('id'), g, 'jt-c', (f'<u>{x["u"]}</u>' if x.get('u') else '') + (pic(x['p'], x.get('c', '#8C5A24')) if x.get('p') else '')
                + f'<span><b>{x["n"]}</b>' + (f'<small>{x["s"]}</small>' if x.get('s') else '') + '</span>', s.strip(';'))


def grid(items, g, m, w=None, small=False, ms=None, low=False):
    """같은 크기의 칸. m: 폰에서 한 줄에, w: 넓은 화면에서 한 줄에."""
    return f'<div class="jt-g{" jt-n" if small else ""}{" jt-w" if low else ""}" style="--m:{m};--w:{w or m}{f";--ms:{ms}" if ms else ""}">' + ''.join(cell(x, g) for x in items) + '</div>'


def flow(items, g, title='', sub=''):
    """한 줄 흐름."""
    return (f'<div class="jt-fl">{f"<p><b>{title}</b>{f'<small>{sub}</small>' if sub else ''}</p>" if title else ""}'
            f'<div class="jt-f jt-w" style="--m:{len(items)}">' + ''.join(f'<div>{cell(x, g)}</div>' for x in items) + '</div></div>')


def strip(items, g):
    """한 줄 연표. items: (id, 해, 짧은 말)"""
    return f'<div class="jt-s" style="--m:{len(items)}">' + ''.join(_btn(i, g, '', f'<b>{y}</b><span>{t}</span>') for i, y, t in items) + '</div>'


def scale(lo, hi, ticks, bars=(), up=(), down=(), g='', unit='', H=42, HD=0, aria='', lv=36):
    """가는 가로 눈금 하나. bars: (a, b, 색). up/down: (값, 이름, 덧말, id, 단[, 밀기%]) — 띠 위와 아래의 이름표."""
    X = lambda v: (v - lo) / (hi - lo) * 100

    def lab(v, n, s, i, row, dx, top):
        inner = f'<b>{n}</b>' + (f'<small>{s}</small>' if s else '')
        h_ = 18 + (16 if s else 0)
        if top:
            pos = f'left:{X(v) + dx:.1f}%;bottom:{6 + row * lv}px'
            stem = f'<em style="top:{h_}px;height:{6 + row * lv}px;margin-left:{0}px"></em>' if not dx else ''
        else:
            pos = f'left:{X(v) + dx:.1f}%;top:{6 + row * lv}px'
            stem = f'<em style="top:-{6 + row * lv}px;height:{6 + row * lv}px"></em>' if not dx else ''
        return (_btn(i, g, '', inner + stem, pos) if i else f'<span style="{pos}">{inner}{stem}</span>')
    o = f'<div class="jt-x" role="group" aria-label="{aria}">'
    if up:
        o += f'<div class="lb" style="--h:{H}px">' + ''.join(lab(*(list(x) + [0] * (6 - len(x))), True) for x in up) + '</div>'
    o += '<div class="tr">' + ''.join(f'<i style="left:{X(a):.1f}%;width:{max(X(b) - X(a), 1.4):.1f}%;background:{c}"></i>' for a, b, c in bars) + '</div>'
    if down:
        o += f'<div class="lb" style="--h:{HD}px">' + ''.join(lab(*(list(x) + [0] * (6 - len(x))), False) for x in down) + '</div>'
    if ticks:
        o += '<div class="ax" aria-hidden="true">' + ''.join(f'<span style="left:{X(t):.1f}%">{t}{unit}</span>' for t in ticks) + '</div>'
    return o + '</div>'


def more(items, g, w=4):
    """긴 설명으로 가는 단추. items: (id, 이름)"""
    return f'<div class="jt-b" style="--w:{w}">' + ''.join(_btn(i, g, '', n) for i, n in items) + '</div>'


def versus(left, right, rows, g, cl, cr):
    """두 술을 좌우로 견줌. left/right: (그림, 이름). rows: (id, 항목, 왼쪽, 오른쪽)"""
    o = f'<div class="jt-v" style="--l:{lt(cl, .82)};--r:{lt(cr, .82)}"><div><span>{left[0]}{left[1]}</span><small></small><span>{right[0]}{right[1]}</span></div>'
    return o + ''.join(_btn(i, g, '', f'<span>{a}</span><small>{k}</small><span>{b}</span>') for i, k, a, b in rows) + '</div>'


def fsvg(steps, c):
    """창 안의 한 줄 흐름 그림. steps: (때, 이름, 덧말)"""
    n, W = len(steps), 336
    gap = 10
    w = (W - gap * (n - 1)) / n
    o = f'<svg viewBox="0 0 {W} 74" role="img" aria-label="{" → ".join(a + " " + b for a, b, _c in steps)}">'
    for i, (a, b, d) in enumerate(steps):
        x = i * (w + gap)
        o += (f'<rect x="{x:.1f}" y="1" width="{w:.1f}" height="72" rx="10" fill="{lt(c, .8)}"/><text x="{x + w / 2:.1f}" y="19" font-size="11" text-anchor="middle" fill="#7B736C">{a}</text>'
              f'<text x="{x + w / 2:.1f}" y="40" font-size="13" font-weight="700" text-anchor="middle" fill="#2B2623">{b}</text><text x="{x + w / 2:.1f}" y="59" font-size="11" text-anchor="middle" fill="#5C5550">{d}</text>')
        if i:
            o += f'<path d="M{x - gap / 2 - 2:.1f},33l4,4l-4,4" fill="none" stroke="#7B736C" stroke-width="1.5"/>'
    return o + '</svg>'


def gap_check(html):
    import re
    return [i for i in set(re.findall(r'data-pop="jt-([^"]+)"', html)) if i not in SEEN], [i for i in SEEN if f'data-pop="jt-{i}"' not in html]
