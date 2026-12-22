"""욧빠라테 — 첫 화면. 첫 카드 「술이란 무엇인가」 아래에 맥주저장창고, 와인의 세계, 위스키의 풍미, 니혼슈와 본격소주로 들어가는 문.
그림은 모두 여기서 직접 그린 SVG다. 맥주잔 14개의 모양은 맥주 사이트 첫 화면의 잔 그림을 그대로 옮겨 둔 beer_glasses.json에서 읽는다."""
import json, os
from lib import FONTS, GEO, INK, COUNTRIES, CINFO, glass, RED, WHITE, ROSE, SPARK, FORT, SWEET
import sul, whisky, nihonshu, baijiu

HERE = os.path.dirname(os.path.abspath(__file__))
STAMP = '2026.12.17'
AMBER, AMBER_SOFT, AMBER_LINE, AMBER_INK = '#E9A320', '#FFF6DC', '#F0DFA8', '#7A5200'
WINE, WINE_SOFT, WINE_LINE = '#7B1E3A', '#FBEEF0', '#EFD2D8'
LAGER, ALE, WILD = '#2B5C9E', '#B4531F', '#8A3B78'
SUL, SUL_SOFT, SUL_LINE = sul.PC, sul.PS, sul.PL

W, H = 640, 300          # 그림 크기
S1, S2 = 96, 268         # 윗선반, 아랫선반의 윗면 y


def shelf(y):
    """선반 널과 받침."""
    o = [f'<rect x="22" y="{y}" width="{W - 44}" height="5.5" rx="2" fill="{INK}"/>']
    for x in (74, W - 74):
        o.append(f'<path d="M{x - 9},{y + 5.5} h18 l-9,11 z" fill="{INK}"/>')
    return ''.join(o)


# ── 맥주: 잔 14개 + 통 3개 ────────────────────────────────
def beer_art():
    gl = json.load(open(os.path.join(HERE, 'beer_glasses.json'), encoding='utf-8'))
    k = 1.15
    slot = 42
    x0 = (W - slot * len(gl)) / 2
    o = [f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="선반 위에 밝은 금빛부터 검은색까지 맥주잔 14개, '
         f'아래 선반에는 라거, 에일, 자연발효를 뜻하는 나무통 3개." xmlns="http://www.w3.org/2000/svg">']
    o.append(shelf(S1))
    for i, g in enumerate(gl):
        x = x0 + i * slot + (slot - 40 * k) / 2
        y = S1 - 58.6 * k
        o.append(f'<g transform="translate({x:.1f},{y:.1f}) scale({k})">{g["svg"]}</g>')
    o.append(shelf(S2))
    R = 60
    for n, (cx, col) in enumerate(((150, LAGER), (320, ALE), (490, WILD))):
        cy = S2 - R - 1
        cid = f'bh{n}'
        # 굄목
        for sx in (-1, 1):
            o.append(f'<path d="M{cx + sx * 58},{S2} L{cx + sx * 30},{S2} L{cx + sx * 54},{S2 - 17} Z" fill="#8A6238" stroke="{INK}" '
                     f'stroke-width="1.5" stroke-linejoin="round"/>')
        o.append(f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="#B98449" stroke="{INK}" stroke-width="2"/>')
        o.append(f'<circle cx="{cx}" cy="{cy}" r="{R - 9}" fill="{col}" stroke="{INK}" stroke-width="1.5"/>')
        o.append(f'<circle cx="{cx}" cy="{cy}" r="{R - 18}" fill="#EDCB94" stroke="{INK}" stroke-width="1.5"/>')
        o.append(f'<defs><clipPath id="{cid}"><circle cx="{cx}" cy="{cy}" r="{R - 18.8}"/></clipPath></defs>')
        seams = ''.join(f'<line x1="{cx - R}" x2="{cx + R}" y1="{cy + d}" y2="{cy + d}"/>' for d in (-26, -9, 9, 26))
        o.append(f'<g clip-path="url(#{cid})" stroke="#B98449" stroke-width="1.6">{seams}</g>')
        # 꼭지
        o.append(f'<rect x="{cx - 4.5}" y="{cy + 16}" width="9" height="15" rx="2" fill="{INK}"/>'
                 f'<rect x="{cx - 11}" y="{cy + 13}" width="22" height="5.5" rx="2.5" fill="{INK}"/>')
    o.append('</svg>')
    return ''.join(o)


# ── 와인: 잔 10개 + 병 8개 ────────────────────────────────
STRIP = [('flute', '#F0E2A2', '스파클링'), ('white', '#F2EBB6', '가벼운 화이트'), ('white', '#E4C55C', '묵직한 화이트'),
         ('rose', '#F2A4AE', '로제'), ('red', '#B83A52', '가벼운 레드'), ('red', '#8C2340', '중간 레드'), ('red', '#56122A', '묵직한 레드'),
         ('sweet', '#E2A31C', '스위트'), ('small', '#D9A54A', '주정강화 드라이'), ('small', '#6A1630', '주정강화 스위트')]


def bottle(cx, col, key):
    """보르도형 병 하나. 라벨과 캡슐은 나라 색, 라벨 안에는 나라 윤곽."""
    bw, bh = 42, 132
    x, y = cx - bw / 2, S2 - bh
    body = (f'M{x + 15.5},{y + 3} V{y + 38} C{x + 15.5},{y + 49} {x + 2},{y + 50} {x + 2},{y + 64} V{y + bh - 5} '
            f'Q{x + 2},{y + bh} {x + 7},{y + bh} H{x + bw - 7} Q{x + bw - 2},{y + bh} {x + bw - 2},{y + bh - 5} V{y + 64} '
            f'C{x + bw - 2},{y + 50} {x + bw - 15.5},{y + 49} {x + bw - 15.5},{y + 38} V{y + 3} Z')
    o = [f'<path d="{body}" fill="#2E3D33" stroke="{INK}" stroke-width="1.6" stroke-linejoin="round"/>']
    # 캡슐
    o.append(f'<rect x="{x + 14.2}" y="{y}" width="{bw - 28.4}" height="27" rx="2.5" fill="{col}" stroke="{INK}" stroke-width="1.5"/>')
    # 라벨
    lx, ly, lw, lh = x + 5.5, y + 72, bw - 11, 42
    o.append(f'<rect x="{lx}" y="{ly}" width="{lw}" height="{lh}" rx="2.5" fill="{col}" stroke="{INK}" stroke-width="1.3"/>')
    if key in GEO and GEO[key].get('sil'):
        m = GEO[key]
        w, h = m['proj']['w'], m['proj']['h']
        s = min((lw - 9) / w, (lh - 10) / h)
        tx, ty = lx + (lw - w * s) / 2, ly + (lh - h * s) / 2
        o.append(f'<path d="{m["sil"]}" transform="translate({tx:.2f},{ty:.2f}) scale({s:.4f})" fill="#fff"/>')
    else:  # 그 외: 지구본
        gx, gy = lx + lw / 2, ly + lh / 2
        o.append(f'<g fill="none" stroke="#fff" stroke-width="1.5"><circle cx="{gx}" cy="{gy}" r="10"/>'
                 f'<ellipse cx="{gx}" cy="{gy}" rx="4.4" ry="10"/><line x1="{gx - 10}" x2="{gx + 10}" y1="{gy}" y2="{gy}"/></g>')
    # 빛
    o.append(f'<line x1="{x + 7.5}" y1="{y + 60}" x2="{x + 7.5}" y2="{y + 68}" stroke="#fff" stroke-opacity=".5" stroke-width="1.6" '
             f'stroke-linecap="round"/>')
    return ''.join(o)


def wine_art():
    k = 1.3
    slot = 58
    x0 = (W - slot * len(STRIP)) / 2
    o = [f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="선반 위에 스파클링부터 주정강화까지 와인잔 10개, '
         f'아래 선반에는 프랑스, 이탈리아, 스페인, 미국, 칠레, 아르헨티나, 호주·뉴질랜드, 그 외 나라를 뜻하는 병 8개." '
         f'xmlns="http://www.w3.org/2000/svg">']
    o.append(shelf(S1))
    for i, (kind, col, name) in enumerate(STRIP):
        x = x0 + i * slot + (slot - 40 * k) / 2
        y = S1 - 60.2 * k
        g = glass(kind, col, title=name).replace('<svg class="glass"', f'<svg x="{x:.1f}" y="{y:.1f}" width="{40 * k:.1f}" height="{64 * k:.1f}"', 1)
        g = g.replace(f' role="img" aria-label="{name}"', '', 1)
        o.append(g)
    o.append(shelf(S2))
    slot = 78
    x0 = (W - slot * len(COUNTRIES)) / 2
    for i, (key, *_r) in enumerate(COUNTRIES):
        o.append(bottle(x0 + slot * i + slot / 2, CINFO[key]['c'], key))
    o.append('</svg>')
    return ''.join(o)


CSS = r'''
:root{color-scheme:light;--ground:#F7F6F1;--ink:#17191B;--ink-2:#474E54;--ink-3:#868C93;--rule:#E2DFD6;
  --serif:"Noto Serif KR",serif;--sans:"IBM Plex Sans KR","Apple SD Gothic Neo","Malgun Gothic",system-ui,sans-serif;
  --mono:"IBM Plex Mono",ui-monospace,Menlo,monospace}
*{box-sizing:border-box}
body{margin:0;background:var(--ground);color:var(--ink);font-family:var(--sans);line-height:1.65;-webkit-font-smoothing:antialiased;word-break:keep-all}
a{color:inherit}
.wrap{max-width:1240px;margin:0 auto;padding:0 28px}
.sitebar{position:sticky;top:0;z-index:30;background:rgba(247,246,241,.92);backdrop-filter:blur(10px);border-bottom:1px solid var(--rule)}
.sitebar-in{max-width:1240px;margin:0 auto;padding:0 28px;height:56px;display:flex;align-items:center;justify-content:space-between;gap:20px}
.sb-home{font-family:var(--mono);font-weight:700;font-size:.84rem;letter-spacing:.2em;text-decoration:none;color:var(--ink);white-space:nowrap}
.sb-home i{display:inline-block;width:9px;height:9px;border-radius:50%;background:linear-gradient(90deg,#E9A320 50%,#7B1E3A 50%);margin-right:10px}
.sb-nav{display:flex;gap:2px;overflow-x:auto;min-width:0}
.sb-nav a{font-size:.88rem;font-weight:600;text-decoration:none;color:var(--ink-2);padding:7px 11px;border-radius:999px;white-space:nowrap}
.sb-nav a:hover,.sb-nav a:focus-visible{background:#fff;color:var(--ink);outline:none;box-shadow:inset 0 0 0 1px var(--rule)}
.yhero{display:grid;grid-template-columns:minmax(0,7fr) minmax(0,5fr);gap:16px 48px;align-items:end;padding:34px 0 30px}
.y-kicker{font-family:var(--mono);font-size:.8rem;font-weight:700;letter-spacing:.18em;color:var(--ink-3);margin:18px 0 10px}
.yhero h1{margin:0;font-family:var(--serif);font-weight:900;font-size:clamp(3.4rem,9.5vw,6.6rem);letter-spacing:-.045em;line-height:1.08;white-space:nowrap}
.yhero h1 em.yo{color:#C2452D}
.yhero h1 em{font-style:normal;background:linear-gradient(transparent 64%,var(--m) 64%,var(--m) 92%,transparent 92%)}
.y-ja{margin:10px 0 0;font-size:.86rem;line-height:1.6;color:var(--ink-3)}
.y-ja b{font-family:var(--serif);font-weight:700;font-size:1rem;color:var(--ink-2);margin-right:6px}
.y-ja span[lang]{margin-right:8px}
.door h2 .d-aside{display:inline-block;margin-left:10px;font-family:var(--sans);font-size:.95rem;font-weight:600;letter-spacing:0;color:var(--ink-3);vertical-align:middle}
.yhero .sub{margin:0 0 14px;font-size:1.08rem;color:var(--ink-2);max-width:30em}
.yhero .sub b{color:var(--ink)}
.doors{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:22px}
.door{--dc:#17191B;--ds:#fff;--dl:var(--rule);display:block;min-width:0;background:#fff;border:1px solid var(--rule);
  border-radius:20px;overflow:hidden;text-decoration:none;color:var(--ink)}
.door:hover,.door:focus-visible{border-color:var(--dc);box-shadow:0 14px 34px rgba(23,25,27,.10);outline:none}
.door:focus-visible{box-shadow:0 0 0 3px var(--dl),0 14px 34px rgba(23,25,27,.10)}
.door .art{background:var(--ds);border-bottom:1px solid var(--dl);padding:14px 10px 6px}
.door .art svg{display:block;width:100%;height:auto}
.door-b{padding:22px 26px 26px}
.door.first{display:flex;align-items:stretch;margin-bottom:22px}
.door.first .art{flex:11 1 0;min-width:0;border-bottom:0;border-right:1px solid var(--dl);padding:22px 18px 16px;display:flex;align-items:center}
.door.first .art svg{width:100%}
.door.first .door-b{flex:9 1 0;min-width:0}
.door.first .d-key{min-height:0}
.door.first.last{margin:22px 0 0}
.door.first.mid{margin:22px 0 0}
.d-no{margin:0;font-family:var(--mono);font-size:.78rem;font-weight:700;letter-spacing:.18em;color:var(--dc)}
.door h2{margin:6px 0 0;font-family:var(--serif);font-weight:900;font-size:clamp(1.9rem,3.5vw,2.75rem);letter-spacing:-.035em;line-height:1.15}
.d-desc{margin:12px 0 0;font-size:1rem;color:var(--ink-2)}
.d-desc b{color:var(--ink)}
.d-facts{margin:18px 0 0;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));background:var(--ds);border:1px solid var(--dl);border-radius:12px;overflow:hidden}
.d-facts div{padding:12px 14px 13px;border-left:1px solid var(--dl);min-width:0}
.d-facts div:first-child{border-left:0}
.d-facts dt{font-family:var(--serif);font-weight:900;font-size:1.75rem;line-height:1;letter-spacing:-.03em;white-space:nowrap}
.d-facts dt small{font-family:var(--sans);font-size:.82rem;font-weight:700;color:var(--dc);margin-left:4px;letter-spacing:0}
.d-facts dd{margin:6px 0 0;font-size:.83rem;line-height:1.45;color:var(--ink-2)}
.d-key{margin:16px 0 0;min-height:3.6em;font-size:.86rem;line-height:1.8;color:var(--ink-2)}
.d-key b{font-weight:700;color:var(--ink);margin-right:10px}
.d-key span{display:inline-block;white-space:nowrap;margin-right:12px}
.d-key i{display:inline-block;width:10px;height:10px;border-radius:50%;background:var(--c);margin-right:6px}
.d-go{margin:22px 0 0}
.d-go span{display:inline-block;padding:10px 20px;border-radius:999px;background:#fff;color:var(--ink);box-shadow:inset 0 0 0 1.5px var(--ink);font-size:.95rem;font-weight:700}
.door:hover .d-go span,.door:focus-visible .d-go span{background:#F3F1EC;background:color-mix(in srgb,var(--dc) 16%,#fff);box-shadow:inset 0 0 0 1.5px var(--dc)}
.sitefoot{margin-top:56px;border-top:2px solid var(--ink);padding:24px 0 56px;display:flex;justify-content:space-between;gap:12px 40px;flex-wrap:wrap;font-size:.86rem;color:var(--ink-3)}
.sitefoot b{font-family:var(--mono);font-size:.84rem;letter-spacing:.2em;color:var(--ink)}
@media (prefers-reduced-motion:no-preference){
  .door{transition:transform .18s ease,box-shadow .18s ease,border-color .18s ease}
  .door:hover,.door:focus-visible{transform:translateY(-3px)}
  .d-go span{transition:background .18s ease}
}
@media (max-width:860px){
  .yhero{grid-template-columns:minmax(0,1fr);padding:22px 0 24px}
  .yhero .sub{margin:0}
  .doors{grid-template-columns:minmax(0,1fr)}
  .door.first{display:block}
  .door.first .art{display:block;border-right:0;border-bottom:1px solid var(--dl);padding:14px 10px 6px}
}
@media (max-width:640px){
  .wrap,.sitebar-in{padding-left:16px;padding-right:16px}
  .sb-nav{display:none}
  .door .art,.door.first .art{padding:10px 4px 2px}
  .door-b{padding:18px 18px 22px}
  .d-facts div{padding:10px 10px 11px}
  .d-facts dt{font-size:1.45rem}
  .d-facts dd{font-size:.78rem}
}
/* 술별 카드(02~06): 작게, 한 줄에 4개. 01 대문 카드는 그대로 */
.doors{grid-template-columns:repeat(4,minmax(0,1fr));gap:16px}
.doors .door{border-radius:14px}
.doors .door .art{padding:8px 6px 2px}
.doors .door-b{padding:14px 15px 16px}
.doors .d-no{font-size:.66rem;letter-spacing:.14em}
.doors .door h2{font-size:1.32rem;margin-top:4px}
.doors .d-desc{margin-top:8px;font-size:.8rem;line-height:1.6}
.doors .d-facts{margin-top:12px;border-radius:9px}
.doors .d-facts div{padding:7px 7px 8px}
.doors .d-facts dt{font-size:1.18rem}
.doors .d-facts dt small{font-size:.66rem;margin-left:2px}
.doors .d-facts dd{margin-top:4px;font-size:.66rem;line-height:1.35}
.doors .d-key{margin-top:10px;min-height:0;font-size:.7rem;line-height:1.7}
.doors .d-key b{margin-right:6px}
.doors .d-key span{margin-right:8px}
.doors .d-key i{width:8px;height:8px;margin-right:4px}
.doors .d-go{margin-top:12px}
.doors .d-go span{padding:6px 13px;font-size:.78rem}
@media (max-width:1080px){.doors{grid-template-columns:repeat(3,minmax(0,1fr))}}
@media (max-width:820px){.doors{grid-template-columns:repeat(2,minmax(0,1fr));gap:12px}}
@media (max-width:520px){
  .doors .door-b{padding:11px 11px 13px}
  .doors .door h2{font-size:1.12rem}
  .doors .d-desc{font-size:.74rem}
  .doors .d-facts{grid-template-columns:minmax(0,1fr)}
  .doors .d-facts div{border-left:0;border-top:1px solid var(--dl);display:flex;align-items:baseline;gap:6px;padding:5px 8px}
  .doors .d-facts div:first-child{border-top:0}
  .doors .d-facts dt{font-size:1rem}
  .doors .d-facts dd{margin:0}
  .doors .d-key{display:none}
  .doors .d-go span{padding:5px 10px;font-size:.72rem}
}
'''


def build(beer_href='https://skda0228.github.io/beer/', wine_href='wine/index.html', sul_href='sul/index.html', whisky_href='whisky/index.html', nihonshu_href='nihonshu/index.html', baijiu_href='baijiu/index.html', more=()):
    """more: 07번부터의 문 (이름, 주소, 문 HTML, 그림 낱말). sul_href를 None으로 주면 첫 카드 없이 문 두 개만 있는 화면."""
    key_beer = ''.join(f'<span><i style="--c:{c}"></i>{n}</span>' for n, c in (('라거', LAGER), ('에일', ALE), ('자연발효', WILD)))
    key_wine = ''.join(f'<span><i style="--c:{CINFO[k]["c"]}"></i>{CINFO[k]["ko"]}</span>' for k, *_r in COUNTRIES)
    key_sul = ''.join(f'<span><i style="--c:{b["color"]}"></i>{b["name"]}</span>' for b in sul.BOUGHS)
    if sul_href:
        search = ('욧빠라테(SK YOPPALATTE LAB)의 첫 화면. 첫 번째 주제 술이란 무엇인가, 그 아래 맥주저장창고와 와인의 세계로 들어가는 문이 배치. '
                  '거꾸로 선 나무와 선반 위의 잔, 나무통, 병 그림으로 각 페이지가 무엇을 담고 있는지 소개. 술 지식 사이트의 대문, 시작 페이지.')
        title = '욧빠라테 — 술이란 무엇인가, 맥주저장창고, 와인의 세계'
        sub = '술을 <b>잔과 지도, 도표</b>로 정리해 둔 곳. 첫 주제 「술이란 무엇인가」에서 출발해 맥주와 와인으로 연결.'
        nav_sul = f'<a href="{sul_href}">술이란 무엇인가</a>'
        n_beer, n_wine = '02', '03'
        foot = '나무·잔·나무통·병 그림은 직접 그린 그래픽. 어느 회사의 로고도 사용하지 않음.'
        door_sul = f'''<a class="door first" href="{sul_href}" style="--dc:{SUL};--ds:{SUL_SOFT};--dl:{SUL_LINE}">
<div class="art">{sul.tree_mini()}</div>
<div class="door-b">
<p class="d-no">01 · 첫 번째 주제</p>
<h2>술이란 무엇인가<small class="d-aside">(정말 떨리고 즐겁지아니한가)</small></h2>
<p class="d-desc"><b>당을 효모가 알코올로</b> 바꾸는 데서 출발. 재료의 향과 맛, 증류, 숙성, 병과 잔까지 다섯 단계로 뼈대를 정리, 곡식·과일·풀 세 줄기 아래 발효주와 증류주를 거꾸로 선 나무로 배치.</p>
<dl class="d-facts"><div><dt>3<small>줄기</small></dt><dd>곡식·과일·풀</dd></div><div><dt>5<small>단계</small></dt><dd>당에서 한 잔까지</dd></div><div><dt>{sul.N_FERM + sul.N_DIST + sul.N_MIX}<small>가지</small></dt><dd>나무에 단 술 이름</dd></div></dl>
<p class="d-key"><b>그림 읽기</b>위가 뿌리, 아래가 잎. 옅은 잎은 발효주, 짙은 잎은 증류주.&ensp; {key_sul}</p>
<p class="d-go"><span>술이란 무엇인가로 →</span></p>
</div>
</a>
'''
    else:
        search = ('욧빠라테(SK YOPPALATTE LAB)의 첫 화면. 맥주저장창고와 와인의 세계, 두 곳으로 들어가는 문이 나란히 배치. '
                  '선반 위의 잔과 나무통, 병 그림으로 각 사이트가 무엇을 담고 있는지 소개. 술 지식 사이트의 대문, 시작 페이지.')
        title = '욧빠라테 — 맥주저장창고와 와인의 세계'
        sub = '맥주와 와인을 <b>잔과 지도, 도표</b>로 정리해 둔 곳. 아래 두 문 가운데 하나로 입장.'
        nav_sul = door_sul = ''
        whisky_href = None
        nihonshu_href = None
        baijiu_href = None
        n_beer, n_wine = '01', '02'
        foot = '잔·나무통·병 그림은 직접 그린 그래픽. 어느 회사의 로고도 사용하지 않음.'
    nav_whisky = door_whisky = ''
    if whisky_href:
        key_wk = ''.join(f'<span><i style="--c:{c}"></i>{n}</span>' for sid, no, n, c, *_r in whisky.STAGES)
        title = '욧빠라테 — 술이란 무엇인가, 맥주저장창고, 와인의 세계, 위스키의 풍미'
        search = search.replace('맥주저장창고와 와인의 세계로 들어가는 문이 배치.', '맥주저장창고, 와인의 세계, 위스키의 풍미로 들어가는 문이 배치.')
        sub = '술을 <b>잔과 지도, 도표</b>로 정리해 둔 곳. 첫 주제 「술이란 무엇인가」에서 출발해 맥주, 와인, 위스키로 연결.'
        foot = '나무·잔·나무통·병·증류기 그림은 직접 그린 그래픽. 어느 회사의 로고도 사용하지 않음.'
        nav_whisky = f'<a href="{whisky_href}">위스키의 풍미</a>'
        door_whisky = f'''<a class="door" href="{whisky_href}" style="--dc:{whisky.PC};--ds:{whisky.PS};--dl:{whisky.PL}">
<div class="art">{whisky.whisky_art()}</div>
<div class="door-b">
<p class="d-no">04 · WHISKY</p>
<h2>위스키의 풍미</h2>
<p class="d-desc">연기, 바닐라, 과일, 셰리의 향이 <b>어느 단계에서 오는지</b>를 따라가는 페이지. 곡물, 피트, 발효, 증류, 통, 기후와 시간, 병의 일곱 단계와 스코틀랜드 산지 지도, 나라별 규칙, 플레이버 휠로 정리.</p>
<dl class="d-facts"><div><dt>7<small>단계</small></dt><dd>곡물에서 병까지</dd></div><div><dt>5<small>산지</small></dt><dd>스코틀랜드 법의 지명</dd></div><div><dt>6<small>나라</small></dt><dd>나라별 규칙 비교</dd></div></dl>
<p class="d-key"><b>그림 읽기</b>구리 증류기 둘, 쌓아 둔 통, 한 잔.&ensp; {key_wk}</p>
<p class="d-go"><span>위스키의 풍미로 →</span></p>
</div>
</a>
'''
    nav_nh = door_nh = ''
    if whisky_href and nihonshu_href:
        title = '욧빠라테 — 술이란 무엇인가, 맥주저장창고, 와인의 세계, 위스키의 풍미, 니혼슈와 본격소주'
        search = search.replace('위스키의 풍미로 들어가는 문이 배치.', '위스키의 풍미, 니혼슈와 본격소주로 들어가는 문이 배치. 욧빠라테는 일본어 酔っ払って(술에 취해서)에서 온 이름.')
        sub = '술을 <b>잔과 지도, 도표</b>로 정리해 둔 곳. 첫 주제 「술이란 무엇인가」에서 출발해 맥주, 와인, 위스키, 니혼슈와 본격소주로 연결.'
        foot = '나무·잔·나무통·병·증류기·도쿠리 그림은 직접 그린 그래픽. 어느 회사의 로고도 사용하지 않음.'
        nav_nh = f'<a href="{nihonshu_href}">니혼슈·본격소주</a>'
        key_nh = ''.join(f'<span><i style="--c:{c}"></i>{n}</span>' for n, c in (('황국', nihonshu.KI), ('흑국', nihonshu.KURO), ('백국', nihonshu.SHIRO)))
        door_nh = f'''<a class="door" href="{nihonshu_href}" style="--dc:{nihonshu.PC};--ds:{nihonshu.PS};--dl:{nihonshu.PL}">
<div class="art">{nihonshu.nihonshu_art()}</div>
<div class="door-b">
<p class="d-no">05 · SAKE · SHOCHU</p>
<h2>니혼슈와 본격소주</h2>
<p class="d-desc">같은 <b>코지</b>에서 출발해 한쪽은 걸러 마시고 한쪽은 한 번 내려 마시는 일본의 두 술. 세 가지 곰팡이, 빚는 여덟 단계, 정미비율과 여덟 가지 이름, 산지 지도, 아와모리, 숫자와 마시는 법까지 정리.</p>
<dl class="d-facts"><div><dt>22<small>%</small></dt><dd>청주의 상한(미만)</dd></div><div><dt>8<small>가지</small></dt><dd>특정명칭</dd></div><div><dt>28<small>건</small></dt><dd>지리적 표시</dd></div></dl>
<p class="d-key"><b>그림 읽기</b>술병, 도쿠리와 잔, 검은 질그릇 주전자, 볏단.&ensp; {key_nh}</p>
<p class="d-go"><span>니혼슈와 본격소주로 →</span></p>
</div>
</a>
'''
    nav_bj = door_bj = ''
    if whisky_href and nihonshu_href and baijiu_href:
        title += ', 바이주?백주?빼갈?'
        search = search.replace('니혼슈와 본격소주로 들어가는 문이 배치.', '니혼슈와 본격소주, 바이주?백주?빼갈?로 들어가는 문이 배치.')
        sub = '술을 <b>잔과 지도, 도표</b>로 정리해 둔 곳. 첫 주제 「술이란 무엇인가」에서 출발해 맥주, 와인, 위스키, 니혼슈와 본격소주, 바이주로 연결.'
        foot = '나무·잔·나무통·병·증류기·도쿠리·시루·항아리 그림은 직접 그린 그래픽. 어느 회사의 로고도 사용하지 않음.'
        nav_bj = f'<a href="{baijiu_href}">바이주?백주?빼갈?</a>'
        key_bj = ''.join(f'<span><i style="--c:{baijiu.AR[k][2]}"></i>{baijiu.AR[k][0]}</span>' for k in ('jiang', 'nong', 'qing'))
        door_bj = f'''<a class="door" href="{baijiu_href}" style="--dc:{baijiu.PC};--ds:{baijiu.PS};--dl:{baijiu.PL}">
<div class="art">{baijiu.baijiu_art()}</div>
<div class="door-b">
<p class="d-no">06 · BAIJIU</p>
<h2>바이주?백주?빼갈?</h2>
<p class="d-desc">곡물을 <b>곡(曲)으로 띄워 물에 풀지 않고</b> 발효해 시루로 내리는 중국의 증류주. 수수와 곡, 구덩이와 항아리, 시루 증류, 저장과 블렌딩, 열두 향형, 산지 지도, 규칙과 마시는 법까지 정리.</p>
<dl class="d-facts"><div><dt>12<small>향형</small></dt><dd>모두 국가 표준 보유</dd></div><div><dt>7<small>번</small></dt><dd>장향의 한 해 술 받기</dd></div><div><dt>20<small>곳</small></dt><dd>지도에 찍은 술 회사</dd></div></dl>
<p class="d-key"><b>그림 읽기</b>김이 오르는 시루, 도기 항아리 셋, 작은 잔.&ensp; {key_bj}</p>
<p class="d-go"><span>바이주로 →</span></p>
</div>
</a>
'''
    nav_more = door_more = ''
    if more and baijiu_href:
        names = [m[0] for m in more]
        title += ', ' + ', '.join(names)
        search = search.replace('바이주?백주?빼갈?로 들어가는 문이 배치.', '바이주?백주?빼갈?, ' + ', '.join(names) + '로 들어가는 문이 배치.')
        sub = sub.replace('니혼슈와 본격소주, 바이주로 연결.', '니혼슈와 본격소주, 바이주, ' + ', '.join(names) + '로 연결.')
        extra = [w for m in more for w in m[3] if w not in foot]
        if extra:
            foot = foot.replace(' 그림은 직접', '·' + '·'.join(extra) + ' 그림은 직접', 1)
        nav_more = ''.join(f'<a href="{m[1]}">{m[0]}</a>' for m in more)
        door_more = ''.join(m[2] for m in more)
    sub = 'SK님과 함께하는 알콜여행~!'   # 2026-12-17 폐하 요청 문구 그대로
    return f'''<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="utf-8">
<title>{title}</title>
<meta name="claude:search" content="{search}">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="description" content="{search}">
{FONTS}
<style>{CSS}</style>
</head>
<body>
<!-- 이 파일은 src/build.py가 생성. 내용은 src/landing.py에서 수정. -->
<div class="sitebar"><div class="sitebar-in">
<a class="sb-home" href="index.html"><i></i>SK YOPPALATTE LAB</a>
<nav class="sb-nav" aria-label="바로가기">{nav_sul}<a href="{beer_href}">맥주저장창고</a><a href="{wine_href}">와인의 세계</a>{nav_whisky}{nav_nh}{nav_bj}{nav_more}</nav>
</div></div>
<div class="wrap">
<header class="yhero">
<div><p class="y-kicker">SK YOPPALATTE LAB · 주류학개론</p><h1><em class="yo" style="--m:#F3C552">욧</em><em style="--m:#E8AEBB">빠라테</em></h1>
<p class="y-ja"><b lang="ja">酔っ払って</b><span lang="ja">よっぱらって</span>일본어로 ‘술에 취해서’. 酔っ払う(술에 취하다)의 연결형</p></div>
<p class="sub">{sub}</p>
</header>
<main>
{door_sul}<div class="doors">
<a class="door" href="{beer_href}" style="--dc:{AMBER_INK};--ds:{AMBER_SOFT};--dl:{AMBER_LINE}">
<div class="art">{beer_art()}</div>
<div class="door-b">
<p class="d-no">{n_beer} · BEER</p>
<h2>맥주저장창고</h2>
<p class="d-desc"><b>맥주의 세계</b>에서 시작. 라거·에일·자연발효 세 갈래 아래 14개 스타일과 세계의 브랜드를 잔 그림으로 정리, 한일 맥주 계보도와 수입맥주 원산지로 연결.</p>
<dl class="d-facts"><div><dt>3<small>갈래</small></dt><dd>효모가 가른 줄기</dd></div><div><dt>14<small>스타일</small></dt><dd>색·쓴맛·도수 비교</dd></div><div><dt>44<small>곳</small></dt><dd>세계 주요 브랜드</dd></div></dl>
<p class="d-key"><b>그림 읽기</b>잔 14개는 스타일, 통 3개는 갈래.&ensp; {key_beer}</p>
<p class="d-go"><span>맥주저장창고로 →</span></p>
</div>
</a>
<a class="door" href="{wine_href}" style="--dc:{WINE};--ds:{WINE_SOFT};--dl:{WINE_LINE}">
<div class="art">{wine_art()}</div>
<div class="door-b">
<p class="d-no">{n_wine} · WINE</p>
<h2>와인의 세계</h2>
<p class="d-desc"><b>와인의 세계</b>에서 시작. 큰 갈래와 품종, 세계 지도, 등급과 라벨 읽는 법을 그림으로 정리, 프랑스부터 그 외 나라까지 여덟 쪽의 나라별 페이지로 연결.</p>
<dl class="d-facts"><div><dt>8<small>쪽</small></dt><dd>나라별 산지와 병</dd></div><div><dt>10<small>스타일</small></dt><dd>색과 무게로 비교</dd></div><div><dt>15<small>장</small></dt><dd>직접 그린 지도</dd></div></dl>
<p class="d-key"><b>그림 읽기</b>잔 10개는 스타일, 병 8개는 나라별 페이지.&ensp; {key_wine}</p>
<p class="d-go"><span>와인의 세계로 →</span></p>
</div>
</a>
{door_whisky}{door_nh}{door_bj}{door_more}</div>
</main>
<footer class="sitefoot"><span><b>SK YOPPALATTE LAB</b> 제작 · {STAMP} 작성</span>
<span>{foot}</span></footer>
</div>
</body>
</html>
'''
