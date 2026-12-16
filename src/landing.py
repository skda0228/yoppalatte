"""요빠라떼 — 첫 화면. 맥주저장창고와 와인의 세계로 들어가는 문 두 개.
그림은 모두 여기서 직접 그린 SVG다. 맥주잔 14개의 모양은 맥주 사이트 첫 화면의 잔 그림을 그대로 옮겨 둔 beer_glasses.json에서 읽는다."""
import json, os
from lib import FONTS, GEO, INK, COUNTRIES, CINFO, glass, RED, WHITE, ROSE, SPARK, FORT, SWEET

HERE = os.path.dirname(os.path.abspath(__file__))
STAMP = '2026.12.16'
AMBER, AMBER_SOFT, AMBER_LINE, AMBER_INK = '#E9A320', '#FFF6DC', '#F0DFA8', '#7A5200'
WINE, WINE_SOFT, WINE_LINE = '#7B1E3A', '#FBEEF0', '#EFD2D8'
LAGER, ALE, WILD = '#2B5C9E', '#B4531F', '#8A3B78'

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
    o = [f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="선반 위에 밝은 금빛부터 검은색까지 맥주잔 14개가 놓여 있고, '
         f'아래 선반에는 라거, 에일, 자연발효를 뜻하는 나무통 3개가 누워 있다." xmlns="http://www.w3.org/2000/svg">']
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


# ── 와인: 잔 10개 + 병 7개 ────────────────────────────────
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
    o = [f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="선반 위에 스파클링부터 주정강화까지 와인잔 10개가 놓여 있고, '
         f'아래 선반에는 프랑스, 이탈리아, 스페인, 미국, 칠레, 아르헨티나, 그 외 나라를 뜻하는 병 7개가 서 있다." '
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
.sb-nav{display:flex;gap:2px}
.sb-nav a{font-size:.88rem;font-weight:600;text-decoration:none;color:var(--ink-2);padding:7px 11px;border-radius:999px;white-space:nowrap}
.sb-nav a:hover,.sb-nav a:focus-visible{background:#fff;color:var(--ink);outline:none;box-shadow:inset 0 0 0 1px var(--rule)}
.yhero{display:grid;grid-template-columns:minmax(0,7fr) minmax(0,5fr);gap:16px 48px;align-items:end;padding:34px 0 30px}
.y-kicker{font-family:var(--mono);font-size:.8rem;font-weight:700;letter-spacing:.18em;color:var(--ink-3);margin:18px 0 10px}
.yhero h1{margin:0;font-family:var(--serif);font-weight:900;font-size:clamp(3.4rem,9.5vw,6.6rem);letter-spacing:-.045em;line-height:1.08;white-space:nowrap}
.yhero h1 em{font-style:normal;background:linear-gradient(transparent 64%,var(--m) 64%,var(--m) 92%,transparent 92%)}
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
.d-go span{display:inline-block;padding:10px 20px;border-radius:999px;background:var(--ink);color:#fff;font-size:.95rem;font-weight:700}
.door:hover .d-go span,.door:focus-visible .d-go span{background:var(--dc)}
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
}
@media (max-width:640px){
  .wrap,.sitebar-in{padding-left:16px;padding-right:16px}
  .sb-nav{display:none}
  .door .art{padding:10px 4px 2px}
  .door-b{padding:18px 18px 22px}
  .d-facts div{padding:10px 10px 11px}
  .d-facts dt{font-size:1.45rem}
  .d-facts dd{font-size:.78rem}
}
'''


def build(beer_href='https://skda0228.github.io/beer/', wine_href='wine/index.html'):
    key_beer = ''.join(f'<span><i style="--c:{c}"></i>{n}</span>' for n, c in (('라거', LAGER), ('에일', ALE), ('자연발효', WILD)))
    key_wine = ''.join(f'<span><i style="--c:{CINFO[k]["c"]}"></i>{CINFO[k]["ko"]}</span>' for k, *_r in COUNTRIES)
    search = ('요빠라떼(SK YOPPARATTE LAB)의 첫 화면이다. 맥주저장창고와 와인의 세계, 두 곳으로 들어가는 문이 나란히 있다. '
              '선반 위의 잔과 나무통, 병 그림으로 각 사이트가 무엇을 담고 있는지 보여 준다. 술 지식 사이트의 대문, 시작 페이지.')
    return f'''<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="utf-8">
<title>요빠라떼 — 맥주저장창고와 와인의 세계</title>
<meta name="claude:search" content="{search}">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="description" content="{search}">
{FONTS}
<style>{CSS}</style>
</head>
<body>
<!-- 이 파일은 src/build.py가 만든다. 내용은 src/landing.py에서 고친다. -->
<div class="sitebar"><div class="sitebar-in">
<a class="sb-home" href="index.html"><i></i>SK YOPPARATTE LAB</a>
<nav class="sb-nav" aria-label="바로가기"><a href="{beer_href}">맥주저장창고</a><a href="{wine_href}">와인의 세계</a></nav>
</div></div>
<div class="wrap">
<header class="yhero">
<div><p class="y-kicker">SK YOPPARATTE LAB · 주류학개론</p><h1><em style="--m:#F3C552">요빠</em><em style="--m:#E8AEBB">라떼</em></h1></div>
<p class="sub">맥주와 와인을 <b>잔과 지도, 도표</b>로 정리해 둔 곳이다. 아래 두 문 가운데 하나로 들어간다.</p>
</header>
<main class="doors">
<a class="door" href="{beer_href}" style="--dc:{AMBER_INK};--ds:{AMBER_SOFT};--dl:{AMBER_LINE}">
<div class="art">{beer_art()}</div>
<div class="door-b">
<p class="d-no">01 · BEER</p>
<h2>맥주저장창고</h2>
<p class="d-desc"><b>맥주의 세계</b>에서 시작한다. 라거·에일·자연발효 세 갈래 아래 14개 스타일과 세계의 브랜드를 잔 그림으로 정리했고, 한일 맥주 계보도와 수입맥주 원산지로 이어진다.</p>
<dl class="d-facts"><div><dt>3<small>갈래</small></dt><dd>효모가 가른 줄기</dd></div><div><dt>14<small>스타일</small></dt><dd>색·쓴맛·도수 비교</dd></div><div><dt>41<small>곳</small></dt><dd>세계 주요 브랜드</dd></div></dl>
<p class="d-key"><b>그림 읽기</b>잔 14개는 스타일, 통 3개는 갈래다.&ensp; {key_beer}</p>
<p class="d-go"><span>맥주저장창고로 →</span></p>
</div>
</a>
<a class="door" href="{wine_href}" style="--dc:{WINE};--ds:{WINE_SOFT};--dl:{WINE_LINE}">
<div class="art">{wine_art()}</div>
<div class="door-b">
<p class="d-no">02 · WINE</p>
<h2>와인의 세계</h2>
<p class="d-desc"><b>와인의 세계</b>에서 시작한다. 큰 갈래와 품종, 세계 지도, 등급과 라벨 읽는 법을 그림으로 정리했고, 프랑스부터 그 외 나라까지 일곱 나라 페이지로 이어진다.</p>
<dl class="d-facts"><div><dt>7<small>나라</small></dt><dd>나라마다 한 쪽씩</dd></div><div><dt>10<small>스타일</small></dt><dd>색과 무게로 비교</dd></div><div><dt>15<small>장</small></dt><dd>직접 그린 지도</dd></div></dl>
<p class="d-key"><b>그림 읽기</b>잔 10개는 스타일, 병 7개는 나라다.&ensp; {key_wine}</p>
<p class="d-go"><span>와인의 세계로 →</span></p>
</div>
</a>
</main>
<footer class="sitefoot"><span><b>SK YOPPARATTE LAB</b> 제작 · {STAMP} 작성</span>
<span>잔·나무통·병 그림은 직접 그린 그래픽이며, 어느 회사의 로고도 쓰지 않았다.</span></footer>
</div>
</body>
</html>
'''
