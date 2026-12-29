"""욧빠라테 주제 07 — 열대의 술: 럼과 테킬라.
'열대'라는 말이 두 술에 맞는지(위도와 기후)부터 확인하고, 사탕수수와 용설란, 럼과 테킬라·메스칼의 규칙과 만드는 법,
산지 지도, 역사, 숫자, 마시는 법으로 정리. 그림은 모두 여기서 직접 그린 SVG.
지도 좌표는 make_more_geo.py가 만든 more_geo.json(Natural Earth, 퍼블릭 도메인). rum/index.html 자리에 놓인다."""
import art, parts
from lib import blend
from lib import INK, INK2, INK3, RULE, SANS, MONO, SERIF, sec, chart, box, table, cards, numlist, mapbox, timeline, hbar, tint
import math
import chap
from chap import tx, halo, ot, one, steps, rules, key, nextcards, recipes, spans, P, basemap, dot

PC, PS, PL, MARK = '#17806D', '#E6F4F0', '#BFE3D9', '#C9EBE0'      # 이 페이지의 색: 열대의 청록
RUM, RUM_S = '#A8551E', '#FBEEE3'          # 사탕수수·럼: 당밀의 호박색
AGV, AGV_S = '#3D7FA3', '#E5F0F6'          # 푸른 용설란·테킬라
MEZ, MEZ_S = '#7A6A3A', '#F3EFE2'          # 메스칼: 연기
CANE = '#6E9A3A'
BAND = '#FFF6D6'

TROPIC = 23.43611   # 북회귀선(WorldAtlas)


# ── 01 열대 지도 ──────────────────────────────────────
RUM_PLACES = [  # 번호, 이름, 경도, 위도(그림 위치), 덧말, 글자 위치(dx, dy, 정렬)
    (1, '쿠바', -79.4, 21.9, '연속식 탑으로 내린 가벼운 럼', (12, 2, 'start')),
    (2, '자메이카', -77.3, 18.1, '구리 솥으로 내린 향 짙은 럼', (-14, 18, 'end')),
    (3, '푸에르토리코', -66.4, 18.2, '피냐 콜라다가 태어난 섬', (0, -14, 'middle')),
    (4, '바베이도스', -59.55, 13.15, '럼의 첫 기록이 나온 섬', (14, 4, 'start')),
    (5, '마르티니크', -61.0, 14.65, '당밀 대신 막 짜낸 즙의 럼', (14, -2, 'start')),
    (6, '가이아나', -58.6, 6.0, '옛 나무 증류기의 데메라라 럼', (14, 4, 'start')),
    (7, '베네수엘라', -66.0, 8.0, '통에서 2년 이상 익힌 럼', (0, 22, 'middle')),
    (8, '브라질', -47.5, -12.0, '럼이라 부르지 않는 카샤사', (0, 22, 'middle')),
]
TEQ_STATES = ['MEX:Jalisco', 'MEX:Michoacán', 'MEX:Guanajuato', 'MEX:Nayarit', 'MEX:Tamaulipas']


def tropics_map():
    W, H, base = basemap('tropics', admin_fills={**{k: tint(AGV, .55) for k in TEQ_STATES}, 'MEX:Oaxaca': tint(MEZ, .5)},
                         admin_base=None, base='#F1EEE4', stroke='#CDC6B5')
    o = [f'<svg class="ch-map" viewBox="0 0 {W} {H}" role="img" aria-label="북회귀선과 남회귀선 사이 열대에 놓인 카리브해의 럼 산지와 멕시코의 테킬라 원산지 다섯 주, 메스칼의 오악사카 지도">']
    _, yN = P('tropics', 0, TROPIC)
    _, yS = P('tropics', 0, -TROPIC)
    _, yE = P('tropics', 0, 0)
    o.append(base)
    o.append(f'<rect x="0" y="{yN:.1f}" width="{W}" height="{yS - yN:.1f}" fill="#F2C94C" opacity=".12"/>')
    for y, lab in ((yN, '북회귀선 23°26′N'), (yS, '남회귀선'), (yE, '적도')):
        o.append(f'<line x1="0" y1="{y:.1f}" x2="{W}" y2="{y:.1f}" stroke="#C7962B" stroke-width="{1.6 if y != yE else 1}" stroke-dasharray="{"7 5" if y != yE else "2 4"}"/>')
        o.append(halo(W - 10, y - 6, lab, 17.4, 700, '#9A6F12', 'end'))
    o.append(halo(W - 10, (yN + yE) / 2 + 4, '열대: 두 회귀선 사이', 18.8, 800, '#9A6F12', 'end'))
    # 테킬라
    for nm, lon, lat, dx, dy in (('테킬라 마을 1,193 m', -103.84, 20.88, 14, -18), ('아란다스 2,064 m', -102.35, 20.70, 14, 34)):
        x, y = P('tropics', lon, lat)
        o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="7" fill="#fff" stroke="{AGV}" stroke-width="3.4"/>')
        o.append(halo(x + dx, y + dy, nm, 16.7, 700, AGV, 'start'))
    x, y = P('tropics', -110.5, 27.4)
    o.append(halo(x, y, '테킬라 원산지', 20.3, 800, AGV, 'middle'))
    o.append(halo(x, y + 23, '다섯 주의 181개 시·군', 16.7, 600, INK2, 'middle'))
    x, y = P('tropics', -96.6, 16.0)
    o.append(halo(x + 4, y + 42, '오악사카: 메스칼의 90%', 16.7, 700, MEZ, 'middle'))
    for n, nm, lon, lat, _d, (dx, dy, an) in RUM_PLACES:
        x, y = P('tropics', lon, lat)
        o.append(dot(x, y, n, RUM, 13))
        o.append(halo(x + dx * 1.45, y + dy * 1.45 + (4 if dy < 0 else 6), nm, 17.4, 800, RUM, an))
    o.append('</svg>')
    return ''.join(o)


def alt_svg():
    """해발 높이로 본 사탕수수와 용설란의 자리."""
    W, H, L, R, T, B = 760, 330, 70, 300, 24, 40
    mx = 2600
    Y = lambda m: T + (1 - m / mx) * (H - T - B)
    o = [f'<svg class="ch-svg" viewBox="0 0 {W} {H}" role="img" aria-label="해발 높이. 사탕수수는 보통 해발 0에서 1,600 m, 푸른 용설란은 1,000에서 2,200~2,400 m가 알맞음. 테킬라 마을 1,193 m, 아토토닐코 엘 알토 1,604 m, 아란다스 2,064 m.">']
    for m in range(0, 2601, 500):
        o.append(f'<line x1="{L}" y1="{Y(m):.1f}" x2="{W - R + 160}" y2="{Y(m):.1f}" stroke="{RULE}"/>')
        o.append(tx(L - 8, Y(m) + 4, f'{m:,} m', 10.5, 500, INK3, 'end', MONO))
    # 두 띠
    bx1, bx2 = L + 20, L + 150
    o.append(f'<rect x="{bx1}" y="{Y(1600):.1f}" width="110" height="{Y(0) - Y(1600):.1f}" rx="8" fill="{tint(CANE, .4)}" stroke="{CANE}" stroke-width="1.5"/>')
    o.append(tx(bx1 + 55, Y(1600) - 22, '사탕수수', 13, 800, '#4E7426', 'middle'))
    o.append(tx(bx1 + 55, Y(1600) - 8, '보통 0~1,600 m', 10.5, 600, INK2, 'middle'))
    o.append(f'<rect x="{bx2}" y="{Y(2400):.1f}" width="110" height="{Y(1000) - Y(2400):.1f}" rx="8" fill="{tint(AGV, .35)}" stroke="{AGV}" stroke-width="1.5"/>')
    o.append(f'<rect x="{bx2}" y="{Y(2400):.1f}" width="110" height="{Y(2200) - Y(2400):.1f}" rx="8" fill="{tint(AGV, .18)}"/>')
    o.append(tx(bx2 + 55, Y(2400) - 22, '푸른 용설란', 13, 800, AGV, 'middle'))
    o.append(tx(bx2 + 55, Y(2400) - 8, '1,000~2,200(2,400) m', 10.5, 600, INK2, 'middle'))
    # 마을
    towns = [('테킬라 마을', 1193, '연평균 20.5℃ · 793 mm', '1월 평균 최저 6.4℃'),
             ('아토토닐코 엘 알토', 1604, '연평균 19.2℃ · 709 mm', ''),
             ('아란다스', 2064, '연평균 17.7℃ · 694 mm', '1월 평균 최저 3.6℃')]
    x0 = W - R + 10
    for nm, m, a, b in towns:
        y = Y(m)
        o.append(f'<line x1="{bx2 + 110}" y1="{y:.1f}" x2="{x0 - 6}" y2="{y:.1f}" stroke="{AGV}" stroke-dasharray="3 3"/>')
        o.append(f'<circle cx="{x0}" cy="{y:.1f}" r="5.5" fill="#fff" stroke="{AGV}" stroke-width="2.6"/>')
        o.append(tx(x0 + 12, y - 2, f'{nm} {m:,} m', 12.5, 800, INK))
        o.append(tx(x0 + 12, y + 13, a + (f' · {b}' if b else ''), 10.5, 500, INK2))
    o.append(tx(L, H - 12, '해수면', 10.5, 600, INK3))
    o.append('</svg>')
    return ''.join(o)


# ── 럼 만드는 법 ────────────────────────────────────────
def rum_flow_svg():
    return parts.stages([('사탕수수', '사탕수수', CANE, '베어 즙을 짬', '설탕을 건져 냄'),
                         ('당밀·즙', '항아리', RUM, '대부분 당밀', '설탕을 건지고 남은 시럽. 마르티니크와 카샤사는 즙을 그대로'),
                         ('발효', '발효', '#C08A1E', '하루~2주', '길수록 묵직한 럼'),
                         ('증류', '증류기', '#8A5A44', '구리 솥 또는 탑', '솥은 짙게, 탑은 가볍게'),
                         ('숙성·병', '오크', '#6B4A2F', '나무통', '더워서 한 해 10% 넘게 날아감. 스코틀랜드는 약 2%')])


# 05 구역의 그림: 윗줄은 설탕이 되는 네 걸음, 아랫줄은 그 걸음에서 갈라져 나와 럼이 되는 것. 폰에서도 네 칸 그대로이고, 칸은 모두 같은 크기
WAY_CSS = ('.fig:has(.sgw)+.mx{margin-top:26px}.sgw{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:26px 16px;text-align:center}'
           '.sgw>*{position:relative;padding:12px 8px 14px;border-radius:12px;background:var(--b,var(--tint))}'
           '.sgw svg{width:64px;height:64px;margin:0 auto 6px}'
           '.sgw b{display:block;font-size:var(--t2);line-height:1.4}'
           '.sgw span,.sgw em{display:block;font-style:normal;font-size:var(--t1);line-height:1.45;color:var(--ink2)}'
           '.sgw .dn{padding-top:0;border:2px solid var(--l)}'
           '.sgw .dn em{margin:0 -8px 10px;padding:5px 0;border-radius:10px 10px 0 0;background:var(--h);font-size:var(--t2);font-weight:600;color:var(--k)}'
           '.sgw .dn span+span{margin-top:4px;color:var(--k)}'
           '.sgw .now,.ky-n{--k:#B3261E;--l:#D9574E;--b:#FEF4F3;--h:#FADBD8}.sgw .old,.ky-o{--k:#1F56B0;--l:#5A8AD6;--b:#F3F7FE;--h:#D8E5FA}'
           '.ky-n,.ky-o{font-style:normal;font-weight:600;color:var(--k)}'
           '.fig:has(.sgw)+.mx thead th{height:34px;font-size:var(--t2);font-weight:600}'
           '.fig:has(.sgw)+.mx thead th:nth-child(2){color:#1F56B0;border-bottom:2px solid #5A8AD6}.fig:has(.sgw)+.mx thead th:nth-child(3){color:#B3261E;border-bottom:2px solid #D9574E}'
           '.sgw .to::before,.sgw .dn::before{content:"";position:absolute;width:8px;height:8px;border:solid var(--ink3);border-width:2px 2px 0 0}'
           '.sgw .to::before{left:-14px;top:50%;margin-top:-4px;transform:rotate(45deg)}'
           '.sgw .dn::before{left:50%;top:-21px;margin-left:-4px;transform:rotate(135deg)}'
           '@media(max-width:560px){.sgw{gap:22px 8px}.sgw>*{padding:8px 2px 10px;border-radius:10px}.sgw svg{width:46px;height:46px;margin-bottom:4px}'
           '.sgw b{font-size:var(--t1);letter-spacing:-.04em}.sgw span,.sgw em{letter-spacing:-.05em}'
           '.sgw .to::before{left:-8px;width:6px;height:6px;margin-top:-3px}.sgw .dn::before{top:-18px;width:7px;height:7px}'
           '.sgw .dn{padding-top:0}.sgw .dn em{margin:0 -2px 7px;padding:3px 0;border-radius:8px 8px 0 0;font-size:var(--t1)}}')


def _way_pics():
    foam = lambda x, y, k=1: ''.join(f'<circle cx="{x + a * k:.1f}" cy="{y + b * k:.1f}" r="{r * k:.1f}" fill="{c}"/>' for a, b, r, c in
                                     ((-17, 1, 6, '#EADBB8'), (-8, -3, 7.5, '#F3E8CC'), (2, -1, 6.5, '#E6D4AB'), (11, -4, 7, '#F3E8CC'), (19, 1, 5.5, '#EADBB8')))
    syrup = '#7A4526'
    return dict(
        cane=art._leafcane(CANE),
        boil='<path d="M27,76q-5,-9 3,-15q1,6 5,7q-1,-9 6,-14q0,8 6,11q3,-3 3,-7q7,9 0,18z" fill="#E9A24A"/><path d="M12,34H68Q67,62 52,64H28Q13,62 12,34Z" fill="#C98255"/><path d="M52,34H68Q67,62 52,64H46Q56,52 52,34Z" fill="#A9623A" opacity=".5"/>'
             + foam(40, 32) + '<path d="M9,35H71" stroke="#A9623A" stroke-width="4" stroke-linecap="round"/><path d="M28,18q-4,-4 0,-8M40,16q-4,-4 0,-8M52,18q-4,-4 0,-8" fill="none" stroke="#C9BFB2" stroke-width="2.6" stroke-linecap="round"/>',
        mold=f'<path d="M18,10H62L43,48H37Z" fill="#D39A72"/><path d="M50,10H62L43,48H40Z" fill="#A9623A" opacity=".45"/><path d="M22,10H58L56,15H24Z" fill="#FBF6EA"/><path d="M40,49q3.500,5 0,8q-3.500,-3 0,-8z" fill="{syrup}"/><path d="M24,60H56V70Q56,76 50,76H30Q24,76 24,70Z" fill="#EFE6D8"/><path d="M24,66H56V70Q56,76 50,76H30Q24,76 24,70Z" fill="{syrup}"/>',
        sugar='<path d="M8,72Q22,46 40,30Q58,46 72,72Z" fill="#F7F1E4" stroke="#DCCFB6" stroke-width="2" stroke-linejoin="round"/><path d="M40,30Q58,46 72,72H48Q50,48 40,30Z" fill="#E9DEC8"/>'
              + ''.join(f'<rect x="{x}" y="{y}" width="7" height="7" rx="1.2" transform="rotate({r} {x + 3} {y + 3})" fill="#fff" stroke="#D2C3A5" stroke-width="1.4"/>' for x, y, r in ((36, 40, 20), (26, 54, -12), (44, 55, 30), (33, 63, 8), (54, 64, -18), (17, 64, 24))),
        juice='<path d="M22,16H58L54,72H26Z" fill="#F4F8F0" stroke="#C5D2B4" stroke-width="2.2" stroke-linejoin="round"/><path d="M24.500,32H55.500L53,70H27Z" fill="#C9D77E"/><path d="M46,32H55.500L53,70H46Z" fill="#A9BC5A" opacity=".55"/>',
        foam='<path d="M50,40L74,12" stroke="#A98B63" stroke-width="5" stroke-linecap="round"/><path d="M8,42H56Q54,62 32,62T8,42Z" fill="#B9A387"/><path d="M42,42H56Q54,62 32,62Q46,56 42,42Z" fill="#8F7A60" opacity=".45"/>' + foam(32, 38, 1.05)
             + '<path d="M22,66v5M32,68v6M42,66v5" stroke="#D9C79C" stroke-width="3" stroke-linecap="round"/>',
        syrup=f'<path d="M24,8H56V16H24Z" fill="#CDB08A"/><path d="M26,16H54Q64,22 64,34V66Q64,74 56,74H24Q16,74 16,66V34Q16,22 26,16Z" fill="#F5EEE2" stroke="#DCCFB6" stroke-width="2"/><path d="M18,34H62V65Q62,72 55,72H25Q18,72 18,65Z" fill="{syrup}"/><path d="M50,34H62V65Q62,72 55,72H48Q52,54 50,34Z" fill="#54301A" opacity=".5"/><path d="M24,42V60" stroke="#fff" stroke-width="3" stroke-linecap="round" opacity=".4"/>')


def sugar_way():
    p = {k: f'<svg viewBox="0 0 80 80" aria-hidden="true">{v}</svg>' for k, v in _way_pics().items()}
    top = [('cane', '사탕수수 즙', '줄기를 짠 단물'), ('boil', '끓이기', '물을 날려 졸임'), ('mold', '굳히기', '식혀서 알갱이로'), ('sugar', '설탕', '다 굳은 알갱이')]
    low = [('juice', 'now', '지금 원료', '즙 그대로', '설탕을 빼지 않음', '지금 일부'), ('foam', 'old', '옛 원료', '거품 찌꺼기', '떠올라 걷어 낸 것', '럼의 첫 원료'),
           ('syrup', 'now', '지금 원료', '당밀', '굳지 않은 검은 시럽', '17세기 말부터 지금까지')]          # 빨강 = 지금, 파랑 = 과거. 아래 표의 머리와 같은 색
    return ('<div class="sgw" role="group" aria-label="사탕수수 즙을 끓이고 굳히면 설탕. 끓일 때 걷어 낸 것이 거품 찌꺼기, 굳힐 때 남은 시럽이 당밀">'
            + ''.join(f'<div{" class=to" if i else ""}>{p[k]}<b>{a}</b><span>{b}</span></div>' for i, (k, a, b) in enumerate(top))
            + ''.join(f'<div class="dn {w}"><em>{m}</em>{p[k]}<b>{a}</b><span>{b}</span><span>{t}</span></div>' for k, w, m, a, b, t in low) + '</div>')


def teq_flow_svg():
    return parts.stages([('재배', '용설란', CANE, '6~8년', ''),
                         ('지마', '피냐', '#5E8C4E', '잎을 쳐내고 심만', '100% 용설란 1 L에 피냐 약 7 kg'),
                         ('굽기', '가마', '#B4622D', '가마 1~2일, 압력솥 7시간', '이눌린이 당으로 풀림'),
                         ('짜기·발효', '발효', '#C08A1E', '돌바퀴 또는 롤러', '하루에서 나흘'),
                         ('두 번 증류', '증류기', '#8A5A44', '20~25% → 55~75%', '적어도 두 번'),
                         ('숙성', '오크', AGV, '오크통', '블랑코는 거의 거치지 않음')])


def rum_art(W=640, H=300):
    """사탕수수, 푸른 용설란, 럼 병과 작은 잔. 직접 그린 그림."""
    o = [f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="사탕수수 줄기와 푸른 용설란, 럼 병과 카바이토 잔 그림">']
    o.append(f'<rect x="0" y="0" width="{W}" height="120" fill="{BAND}" opacity=".7"/>')
    o.append(f'<line x1="0" y1="120" x2="{W}" y2="120" stroke="#C7962B" stroke-width="1.6" stroke-dasharray="7 5"/>')
    o.append(f'<line x1="10" y1="262" x2="{W - 10}" y2="262" stroke="#4A3A28" stroke-width="2"/>')
    # 사탕수수
    for i, (x, h) in enumerate(((60, 210), (84, 236), (108, 196))):
        top = 262 - h
        o.append(f'<rect x="{x - 5}" y="{top}" width="10" height="{h}" rx="4" fill="#A8C46A" stroke="#5E7E2E" stroke-width="1.4"/>')
        for k in range(1, h // 34 + 1):
            o.append(f'<line x1="{x - 5}" y1="{262 - k * 34}" x2="{x + 5}" y2="{262 - k * 34}" stroke="#5E7E2E" stroke-width="2"/>')
        o.append(f'<path d="M{x},{top + 6} q-34,-10 -52,18 M{x},{top + 4} q30,-18 56,6 M{x},{top + 30} q-30,4 -44,34" fill="none" stroke="#6E9A3A" stroke-width="5" stroke-linecap="round"/>')
    # 용설란
    cx, cy = 250, 258
    for ang, ln in ((-80, 120), (-62, 118), (-98, 118), (-45, 104), (-115, 104), (-28, 84), (-132, 84), (-12, 60), (-148, 60)):
        a = math.radians(ang)
        ex, ey = cx + math.cos(a) * ln, cy + math.sin(a) * ln
        nx, ny = math.cos(a + math.pi / 2) * 9, math.sin(a + math.pi / 2) * 9
        o.append(f'<path d="M{cx + nx:.1f},{cy + ny:.1f} Q{(cx + ex) / 2 + nx:.1f},{(cy + ey) / 2 + ny:.1f} {ex:.1f},{ey:.1f} '
                 f'Q{(cx + ex) / 2 - nx:.1f},{(cy + ey) / 2 - ny:.1f} {cx - nx:.1f},{cy - ny:.1f} Z" fill="#8FB7C9" stroke="{AGV}" stroke-width="1.4"/>')
    o.append(f'<ellipse cx="{cx}" cy="{cy - 2}" rx="30" ry="14" fill="#D9C27A" stroke="#8A7330" stroke-width="1.4"/>')
    # 럼 병
    bx = 420
    o.append(f'<path d="M{bx - 10},110 h20 v34 q22,12 22,40 v68 q0,10 -10,10 h-44 q-10,0 -10,-10 v-68 q0,-28 22,-40 z" fill="#C98A4B" stroke="#6E3E22" stroke-width="1.8"/>')
    o.append(f'<rect x="{bx - 11}" y="100" width="22" height="12" rx="3" fill="#6E3E22"/>')
    o.append(f'<rect x="{bx - 24}" y="196" width="48" height="36" rx="4" fill="#FBF6EC" stroke="#6E3E22" stroke-width="1"/>')
    o.append(f'<path d="M{bx - 30},170 q30,-10 60,0" fill="none" stroke="#FBE3C4" stroke-width="3" opacity=".7"/>')
    # 잔(카바이토)
    gx = 540
    o.append(f'<path d="M{gx - 16},196 h32 l-4,62 q-.5,4 -5,4 h-14 q-4.5,0 -5,-4 z" fill="#fff" stroke="{INK}" stroke-width="1.6"/>')
    o.append(f'<path d="M{gx - 14},212 h28 l-3.2,44 q-.5,4 -5,4 h-12 q-4.5,0 -5,-4 z" fill="#F3E7C4"/>')
    o.append(f'<path d="M{gx - 16},196 h32 l-4,62 q-.5,4 -5,4 h-14 q-4.5,0 -5,-4 z" fill="none" stroke="{INK}" stroke-width="1.6"/>')
    o.append(f'<path d="M{gx + 22},244 a14,14 0 1,0 28,0 z" fill="#B9D47A" stroke="#5E7E2E" stroke-width="1.4"/>')
    o.append('</svg>')
    return ''.join(o)


CSS = r'''
.rm-two{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:16px}
@media (max-width:760px){.rm-two{grid-template-columns:minmax(0,1fr)}}
'''


def body_html(sul_href, baijiu_href, wine_href):
    o = []
    # 01 열대라는 말이 맞나
    o.append(sec('01', 'tropics', '「열대의 술」이라는 말이 맞나', ''))
    o.append(one('럼 = <em>사탕수수</em>의 즙, 또는 그 즙에서 설탕을 빼고 남은 시럽인 당밀을 발효해 증류한 술.<br>'
                 '테킬라 = 멕시코의 <em>푸른 용설란</em>을 구워 짠 즙을 발효해 두 번 증류한 술.'))
    o.append(chart('두 회귀선 사이의 두 술', mapbox(tropics_map(), side=numlist(
        [(n, RUM, nm, d) for n, nm, _x, _y, d, _p in RUM_PLACES] + [('T', AGV, '테킬라 원산지', '할리스코 등 다섯 주'), ('M', MEZ, '메스칼', '오악사카에서 약 90%')])),
        '노란 띠가 열대. 번호는 럼의 산지, 파란 주는 테킬라, 갈색 주는 메스칼',
        '북회귀선 위도는 WorldAtlas, 마을의 좌표와 해발은 할리스코 주 통계지리정보원(IIEG) 2026년 자료. '
        '원산지 다섯 주와 181개 시·군은 테킬라 규제위원회(CRT). 섬과 나라의 점은 그림용.'))
    o.append(chart('해발로 보면 다른 땅', alt_svg(), '막대는 각 작물이 보통 자라는 높이',
                   '사탕수수는 FAO 작물 정보(Ecocrop), 용설란은 멕시코 국립농림축산연구소(INIFAP) 학술지 2023년 논문. '
                   '마을 기온과 강수는 IIEG의 1995~2025년 평년값.'))
    o.append(chart('기후로 놓고 보면', table(
        ['', '사탕수수(럼)', '푸른 용설란(테킬라)'],
        [['식물', '여러 해를 사는 큰 열대 풀', '밤에 숨을 쉬어 물을 아끼는 다육식물, 추위에 약함'],
         ['알맞은 기온', '하루 평균 22~30℃', '온대에서 조금 더운 곳까지'],
         ['물', '자라는 동안 비 1,500~2,500 mm', '500 mm 넘게. 1,000 mm를 넘으면 물이 잘 빠져야 함'],
         ['상업 재배 띠', '북위 35°~남위 35°', '테킬라는 법으로 정한 멕시코 다섯 주 안'],
         ['통 속 숙성', '더위 때문에 해마다 많이 날아감', '밤이 선선함. 1월 평균 최저 3~6℃']], minw=560),
        '같은 위도라도 해발과 비가 다름',
        '사탕수수는 FAO, 용설란은 INIFAP와 UC Davis, 고원의 기온은 IIEG.'))
    o.append('</section>')

    # 02 두 식물
    o.append(sec('02', 'plants', '사탕수수와 용설란', ''))
    o.append(cards([
        dict(no='SUGARCANE', name='사탕수수 ' + ot('Saccharum officinarum', 'la'), color='#5E7E2E', soft='#EEF4E2', line='설탕을 뽑고 남은 시럽이 럼의 원료',
             desc='줄기에 당을 모으는 풀. 줄기를 베어 짠 즙을 졸여 설탕을 건지면, 더는 굳지 않는 끈적한 시럽이 남음. 이것이 <b>당밀</b>.<br><br>'
                  '럼의 첫 원료는 즙을 끓일 때 걷어 낸 거품 찌꺼기. 17세기 말부터 당밀이 더해졌고, 지금은 열에 아홉이 당밀로 빚은 럼. 일부는 즙을 그대로 사용.'),
        dict(no='BLUE AGAVE', name='푸른 용설란 ' + ot('Agave tequilana Weber var. azul', 'la'), color=AGV, soft=AGV_S, line='구워야 술이 되는 다육식물',
             desc='잎 가운데의 심, <b>피냐</b>에 이눌린을 모음. 이눌린은 구워야 효모가 먹을 수 있는 당으로 바뀌니, 테킬라는 굽는 일부터 시작.<br><br>'
                  '심이 다 자라는 데 6~8년, 무게는 평균 32 kg. 꽃을 피우려고 당을 모으는 풀이라, 꽃대가 오르기 전에 칼로 잎을 쳐내고 심만 캠. 그래서 씨 대신 새끼 포기로만 늘려 온 복제품이라 병 하나에 밭이 무너질 수 있음. 요즘은 일부를 꽃피게 두어 박쥐가 꽃가루를 옮기게 하는 농가도 나옴. 테킬라에 쓰는 것은 이 한 종뿐이고, 메스칼은 어느 용설란이든 가능.'),
    ], cols=2))
    o.append(chart('사탕수수를 많이 기르는 나라', hbar([
        ('브라질', 38, '#5E7E2E'), ('인도', 23, '#7E9E4E'), ('중국', 5, '#9DB873'), ('파키스탄', 5, '#9DB873'), ('태국', 5, '#9DB873'), ('그 밖', 24, '#C9D6AE')],
        unit='%'), '2022년 세계 생산의 몫. 즙으로 카샤사를 빚는 브라질이 으뜸', 'FAO 농업 생산 통계 2000~2022. 전체 19억 t 남짓.'))
    o.append('</section>')

    # 03 역사
    o.append(sec('03', 'rum-history', '럼의 역사: 설탕 섬과 바다', ''))
    o.append(timeline([
        ('1493', '사탕수수의 도착', '아시아의 풀이던 사탕수수를 콜럼버스가 데려온 정착민이 카리브해의 히스파니올라섬에 심음. 섬마다 설탕 농장이 번지는 시작.'),
        ('1647', '「악마도 잡는 술」', '설탕 섬 바베이도스를 다녀간 영국인 리건이 「킬데빌(kill-devil)」이라 적은, 목을 태우는 독한 술. 몇 해 뒤에는 「럼불리온」이라 불리다 짧게 줄어 럼.'),
        ('1655 무렵', '해군의 술', '영국이 자메이카를 차지한 뒤, 카리브해의 배에서 쉽게 상하는 맥주 대신 럼을 나누어 주기 시작. 온 함대의 날마다 배급은 18세기 중반부터이고, 1805년에도 사들인 술은 브랜디가 럼의 두 배 넘음. 보통 하루 1파인트(약 0.57 L).'),
        ('1703', '마운트 게이', '바베이도스에 지금도 있는 증류소. 1703년은 회사가 가진 가장 오래된 땅 문서의 해.'),
        ('1740', '물을 탄 그로그', '독한 럼을 그대로 마신 선원들의 사고가 잦자, 버넌 제독이 물을 네 배로 타고 두 번에 나누어 주라고 명령. 이 술이 「그로그」. 제독의 별명 「올드 그로그램」에서 온 이름.'),
        ('1862', '바카디', '쿠바 산티아고데쿠바에서 창업. 사들인 증류소 들보에 과일박쥐가 살고 있어 박쥐를 상표로 삼았다고 전함. 1960년 혁명 정부에 쿠바의 재산을 몰수당함.'),
        ('1900 무렵', '쿠바의 칵테일', '럼에 라임과 설탕을 넣은 다이키리(1898), 라임과 콜라를 넣은 쿠바 리브레(1900). 연도는 바카디의 설명.'),
        ('1970', '마지막 배급', '7월 31일 영국 해군의 하루 럼 배급이 끝남. 「블랙 토트 데이」라 부르는 날.'),
        ('1996~2024', '이름을 지키는 시대', '마르티니크를 시작으로 베네수엘라, 쿠바, 자메이카, 데메라라가 차례로 제 럼의 규칙을 세움.'),
    ], RUM))
    o.append('</section>')

    # 04 럼 만드는 법
    o.append(sec('04', 'rum-make', '럼 만드는 법', '당밀이나 즙을 발효해 증류하고, 대개 나무통에 재움. 맛을 가장 크게 가르는 것은 <b>증류기</b>.'))
    o.append(chart('사탕수수에서 한 병까지', rum_flow_svg(), '설탕 공장에서 나무통으로',
                   '과정과 도수는 Difford’s Guide. 증발량은 VinePair(2019). Difford’s는 더운 곳 6%, 스코틀랜드 3%로 적어 자료마다 다르지만, 더운 곳이 훨씬 많다는 점은 같음.'))
    o.append(cards([
        dict(no='POT STILL', name='단식 증류기', color='#8A5A44', soft='#F4EBE6', line='향이 짙고 무거운 럼',
             desc='구리 솥에서 한 솥씩 끓이니 발효에서 생긴 향 성분이 많이 남음. 한 번 끓이면 20%대, 다시 끓이면 70% 남짓.<br><br>자메이카가 이 방식. 「자메이카 럼」의 규칙은 단식 증류기를 구리로 못 박음.'),
        dict(no='COLUMN STILL', name='연속식 증류기', color='#5B6B7A', soft='#ECEFF2', line='가볍고 깨끗한 럼',
             desc='탑 안에서 증류가 쉬지 않고 되풀이되어 도수가 높고 향 성분은 적음. 1831년 코페이가 특허를 낸 증류기가 1889년 쿠바에 들어오면서, 쿠바 럼은 가벼운 술의 길을 걸음.<br><br>'
                  '마르티니크도 연속식이지만, 65~75%의 낮은 도수로 받아 사탕수수의 향을 남김.'),
        dict(no='CASK', name='나무통 숙성', color='#6B4A2F', soft='#F1EAE2', line='색이 곧 나이는 아님',
             desc='흔히 버번을 담았던 미국 오크통을 사용. 색은 통에서 얻지만, 캐러멜로 진하게 맞추는 일도 흔함. 반대로 3년 묵힌 럼을 숯으로 걸러 투명하게 내기도 함.<br><br>그래서 럼은 색으로 나이를 짐작하기 어려운 술.'),
    ], cols=3))
    o.append('</section>')

    # 과거와 현재
    o.append(sec('05', 'rum-now', '럼의 과거와 현재', '럼은 <b>설탕을 만들다 남는 것</b>으로 시작한 술이고, 지금도 열에 아홉은 그대로. 남는 것은 둘. 즙을 끓일 때 떠오르는 <b>거품 찌꺼기</b>와, 설탕이 굳은 뒤에 남는 검은 시럽인 <b>당밀</b>. '
                 '럼의 원료는 거품 찌꺼기에서 당밀로 옮겨 왔고, 이제는 그 당밀도 <b>사 오는 곳</b>이 많음.'))
    o.append(chart('설탕이 되는 길, 럼의 원료가 나오는 자리', sugar_way(), '위는 설탕을 만드는 순서, 아래는 그 자리에서 나오는 럼의 원료'))
    pad = 'style="padding-left:14px;width:20%"'
    o.append('<div class="tbl-wrap"><table class="cmp show" style="table-layout:fixed;width:100%"><thead><tr>' + f'<th {pad}>무엇이</th><th style="width:40%">17~18세기</th><th style="width:40%">지금</th></tr></thead><tbody>'
             + ''.join(f'<tr><th scope="row" {pad}>{x}</th><td>{y}</td><td>{z}</td></tr>' for x, y, z in [
                 ('원료', '처음엔 <i class="ky-o">거품 찌꺼기</i>, 17세기 말부터 <i class="ky-n">당밀</i>도 함께', '열에 아홉은 <i class="ky-n">당밀</i>, 나머지는 설탕을 빼지 않은 <i class="ky-n">즙</i>과 시럽'),
                 ('당밀이 오는 곳', '섬마다 제 설탕 농장에서 남은 것', '사 오는 곳이 많음. 바베이도스와 자메이카도 수입'),
                 ('증류', '단식으로 두 번', '단식 두 번 또는 연속식 탑'),
                 ('처음과 끝의 술', '따로 뺐다는 말이 옛 책에 없음', '빼고 가운데만 사용'),
                 ('증류기', '납 관을 쓴 곳도 있어 납 중독', '구리 솥과 탑')]) + '</tbody></table></div>')
    o.append(box('처음부터 럼을 위한 사탕수수', '설탕 산업이 줄어들면서 당밀 값이 오름. 그래서 사탕수수를 처음부터 럼에 쓰는 곳이 늘어남.<br><br>'
                 '마르티니크와 아이티의 바르방쿠르는 막 짜낸 즙만 사용. 바베이도스의 세인트 니컬러스 애비는 직접 기른 사탕수수의 즙을 졸인 시럽으로 빚고, 마운트 게이는 설탕을 덜 뽑는 제당소를 지어 럼에 알맞은 당밀을 스스로 만들 채비(2021년 보도).'))
    o.append(box('옛 럼은 머리가 아팠을까', '증류할 때 맨 처음과 끝에 나오는 술에는 숙취를 부르는 성분이 몰림. 1657년 리건의 책과 1707년 슬론의 책은 럼을 두 번 증류한다고 적었지만, 이 부분을 따로 뺀다는 말은 없음. 덜 잘라 낸 술이 더 괴로웠으리라 짐작하는 까닭.<br><br>'
                 '향 성분이 많은 버번이 보드카보다 숙취가 심했다는 실험(2010)도 이를 거듦. 다만 옛 기록에 남은 것은 두통이 아니라 배앓이와 <b>납 중독</b>. 프랭클린은 1768년 편지에서, 납으로 만든 증류 관의 피해가 커 뉴잉글랜드가 법으로 막았다고 적음.<br><br>'
                 '맛도 거칠었던 듯. 슬론은 럼에서 탄내가 나, 로즈메리를 넣거나 항아리째 땅에 묻어 냄새를 뺐다고 적음.'))
    o.append('</section>')

    # 06 럼의 규칙
    o.append(sec('06', 'rum-law', '럼의 규칙: 어디서 무엇으로',
                 'EU와 미국의 법은 럼을 <b>원료와 도수</b>로만 정하고 산지는 묻지 않음. 그래서 이름난 산지들은 저마다 규칙을 세워 제 이름을 지킴. 마르티니크는 즙만, 쿠바는 당밀과 연속식 증류만, 베네수엘라는 통에서 2년 이상.'))
    o.append(chart('법이 정한 럼', table(
        ['', '원료', '증류 도수', '병 도수', '그 밖'],
        [['EU', '당밀·시럽 또는 사탕수수 즙', ('96% 미만', 'n'), ('37.5% 이상', 'n'), '향료 금지, 색은 캐러멜만, 단맛은 1 L에 20 g까지'],
         ['미국', '즙, 시럽, 당밀 등 사탕수수에서 나온 것', ('95% 미만', 'n'), ('40% 이상', 'n'), '카샤사도 럼의 한 종류로 봄'],
         ['마르티니크', '사탕수수 즙만. 당밀 금지', ('65~75%', 'n'), ('40% 이상', 'n'), '발효는 120시간 안에, 연속식 증류'],
         ['쿠바', '쿠바산 사탕수수의 당밀만', '연속식 증류', ('37.5~41%', 'n'), '두 번 이상 나누어 숙성'],
         ['베네수엘라', '당밀', '', '', '150 L 이상 오크통에서 2년 이상'],
         ['카샤사(브라질)', '사탕수수 즙', '', ('38~48%', 'n'), '브라질에서 만든 것만의 이름']], minw=720),
        '원료와 도수, 산지의 조건',
        'EU 규정 2019/787 부속서 I(채택본), 미국 27 CFR 5.147, 마르티니크는 INAO 규정(2020년 개정안), 쿠바는 EU에 낸 규정서, 베네수엘라는 지식재산청(SAPI) 2019년 목록, 카샤사는 브라질 농업부. '
        '흰 럼, 골드, 다크 같은 색 이름은 EU와 미국 법에 없음.'))
    o.append(chart('통에서 보내야 하는 최소 기간', spans([
        ('마르티니크 블랑', '탱크에서 쉬게', 0, 1.5, tint(CANE, .9), '6주 이상', False),
        ('마르티니크 나무통', 'élevé sous bois', 12, 12, '#B98A55', '12개월 이상', True),
        ('마르티니크 VO', '', 36, 36, RUM, '3년 이상', True),
        ('마르티니크 VSOP', '', 48, 48, RUM, '4년 이상', True),
        ('마르티니크 XO', '', 72, 72, '#7A3A14', '6년 이상', True),
        ('베네수엘라', '', 24, 24, '#8A5A44', '2년 이상', True),
        ('데메라라', '올드 / 캐스크 에이지드', 24, 36, '#6B4A2F', '2년 / 3년 이상', False),
    ], 0, 84, (0, 12, 24, 36, 48, 60, 72, 84), W=760, LW=190, RW=170, tickfmt=lambda t: f'{t // 12}년' if t else '0',
        aria='럼 숙성 이름별 최소 기간. 마르티니크 블랑 6주, 나무통 12개월, VO 3년, VSOP 4년, XO 6년, 베네수엘라 2년, 데메라라 올드 2년과 캐스크 에이지드 3년.'),
        '같은 럼이라도 산지마다 기준이 다름', '데메라라에는 스페셜 리저브 12년, 그랜드 스페셜 리저브 25년도 있음.'))
    o.append(blend([
        ('EU 럼', '라벨에 나이를 적으려면 섞은 술 가운데 가장 어린 것의 나이',
         '알코올과 향료는 넣을 수 없음. 캐러멜은 색을 맞추는 데만. 단맛은 1 L에 20 g까지'),
    ], 'EU 규정 2019/787 부속서 I 1번과 13조 6항.'))
    o.append('</section>')

    # 07 산지
    o.append(sec('07', 'rum-place', '럼의 산지와 이름', '같은 럼이라도 산지마다 <b>원료와 증류기</b>가 달라 맛이 갈림. 지도의 번호 순서.'))
    o.append(cards([
        dict(no='01 · CUBA', name='쿠바 ' + ot('Ron Cubano', 'es'), color=RUM, soft=RUM_S, line='연속식 탑의 가벼운 럼',
             desc='쿠바산 당밀을 연속식 탑으로 증류해 가볍고 깨끗함. 그 술을 참나무통에서 두 번 이상 나누어 익힘.<br><br>한 해의 90%가 20~35℃인 덥고 고른 날씨도 쿠바 럼의 조건으로 규정서에 적혀 있음. 도수는 37.5~41%.'),
        dict(no='02 · JAMAICA', name='자메이카 ' + ot('Jamaica Rum', 'en'), color='#7A3A14', soft='#F6E7DC', line='구리 솥의 향 짙은 럼',
             desc='구리 단식 증류기를 많이 써서 향이 짙고 무거움. 증류한 뒤에는 물과 색소 말고 아무것도 넣지 못함.<br><br>유럽의 회사들이 갓 내린 술을 사 가 밖에서 익히고도 「자메이카 럼」이라 팔려 하자, 2024년 숙성도 자메이카 안에서만 하도록 규칙을 바꿈. 다만 이에 맞선 소송으로 2025년 9월부터 시행이 멈춘 상태.'),
        dict(no='05 · MARTINIQUE', name='마르티니크 ' + ot('Rhum agricole', 'fr'), color=CANE, soft='#EEF4E2', line='당밀 대신 막 짜낸 즙',
             desc='설탕을 거치지 않고 사탕수수 즙을 바로 발효해, 흙과 풀 냄새가 살아 있는 럼. 당밀로 만든 「공업(industriel) 럼」과 구분해 「농업(agricole) 럼」이라 부름.<br><br>'
                  '1996년 프랑스 와인처럼 원산지 통제 명칭(AOC)을 받음. 나이 이름도 코냑을 닮은 VO, VSOP, XO.'),
        dict(no='06 · GUYANA', name='데메라라 ' + ot('Demerara Rum', 'en'), color='#6B4A2F', soft='#F1EAE2', line='나무 증류기가 살아 있는 곳',
             desc='남아메리카 가이아나의 바닷가 평야에서 만드는 럼. 당밀은 다른 나라 것을 써도 되지만 발효와 증류는 이곳에서.<br><br>'
                  '1732년 포트 모란트 농장에서 쓰던 나무 단식 증류기가 지금도 술을 내림. 다른 곳에서는 사라진 옛 증류기가 저마다 다른 맛을 만드는 것이 이 럼의 개성.'),
        dict(no='07 · VENEZUELA', name='베네수엘라 ' + ot('Ron de Venezuela', 'es'), color='#8A5A44', soft='#F4EBE6', line='통에서 2년은 지내야 하는 럼',
             desc='숙성을 앞세운 산지. 150 L 이상의 오크통에서 2년 이상 익혀야 「론 데 베네수엘라」라는 이름을 얻음. 2003년 원산지 명칭으로 등록.'),
        dict(no='08 · BRAZIL', name='카샤사 ' + ot('Cachaça', 'pt'), color='#5E7E2E', soft='#EEF4E2', line='럼이라 부르지 않는 즙의 술',
             desc='사탕수수 즙으로 빚으니 원료로는 마르티니크 럼의 이웃. 그런데 브라질 법은 럼이라 부르지 않고 따로 이름을 둠. 미국 법에서는 럼의 한 종류.<br><br>'
                  '도수는 38~48%. 등록한 회사만 951곳(2018년)인 나라의 술로, 카이피리냐의 바탕.'),
    ], cols=3))
    o.append('<p class="note">영국식(rum), 스페인식(ron), 프랑스식(rhum)으로 나누는 말도 흔하지만 법이 정한 갈래는 아님.</p>')
    o.append('</section>')

    # 08 테킬라 만드는 법
    o.append(sec('08', 'teq-make', '테킬라 만드는 법', '용설란의 당은 구워야 풀림. 그래서 밭에서 캔 심 <b>피냐</b>를 먼저 굽고, 짜서 발효한 뒤, 두 번 증류. 굽고 짜는 방법은 법이 정하지 않아, 벽돌 가마로 이틀을 굽는 집도 압력솥으로 일곱 시간에 마치는 집도 있음.'))
    o.append(chart('용설란 밭에서 한 병까지', teq_flow_svg(), '굽는 일이 먼저인 술',
                   '재배 기간은 멕시코 농림수산정보청(SIAP) 2023, 나머지 숫자는 Difford’s Guide.'))
    o.append(chart('계곡과 고원', table(
        ['', '계곡(바예스)', '고원(로스 알토스)'],
        [['대표 마을', '테킬라, 아마티탄', '아란다스'],
         ['해발', '1,193 m(테킬라)', '2,064 m(아란다스)'],
         ['평년 기온 · 비', '20.5℃ · 793 mm', '17.7℃ · 694 mm'],
         ['맛의 평', '광물과 풀 향, 후추 같은 맛', '당이 높고 감귤과 과일 향']], minw=520),
        '같은 용설란, 다른 해발',
        '기온과 강수는 IIEG, 맛은 여행 매체 Matador Network(2025)의 평.'))
    o.append('<div class="g2">' + box('유네스코 세계유산', '테킬라 화산 기슭의 푸른 용설란 밭과 옛 증류소들이 2006년 함께 세계유산이 됨. 용설란은 2,000년 넘게 발효 음료와 천의 재료였고, 16세기부터 증류한 술이 됨.')
             + box('라벨의 NOM 번호', '테킬라 라벨에는 공식 인증 표시와 함께 <b>허가 생산자의 등록 번호</b>를 적어야 함. '
                   '어느 생산자가 만들었는지 보여 주는 번호.') + '</div>')
    o.append('</section>')

    # 09 테킬라의 규칙
    o.append(sec('09', 'teq-law', '테킬라의 규칙', '멕시코의 정해진 다섯 주에서 만든 것만 쓸 수 있는 이름(1974년 원산지 명칭). 공식 규격은 테킬라를 <b>용설란을 얼마나 썼는가</b>로 둘, <b>통에서 얼마나 지냈는가</b>로 다섯으로 나눔.'))
    o.append(cards([
        dict(no='100% DE AGAVE', name='100% 용설란', color=AGV, soft=AGV_S, line='푸른 용설란의 당만으로',
             desc='다른 당을 섞지 않은 테킬라. 라벨에 「100% de agave」라고 적음. 큰 통으로 실어 내 다른 나라에서 병에 담을 수 없고, 원산지 안에서 병입까지 마쳐야 함.'),
        dict(no='TEQUILA', name='테킬라(믹스토)', color='#7FA3B8', soft='#EEF3F6', line='다른 당을 49%까지 섞은 것',
             desc='용설란의 당이 51% 이상이면 되는 테킬라. 규격의 이름은 그냥 「테킬라」라 라벨만 보고는 섞었는지 알기 어려우니, 「100%」라는 말이 없으면 이쪽. 흔히 믹스토(섞은 것)라 부름. 2025년 수출의 약 3분의 1.'),
    ], cols=2))
    o.append(chart('숙성으로 나눈 다섯 이름', parts.band([dict(n=n, s=s, c=c, t=t, e=e, d=f'<p>{d}</p>') for (n, s, t, e, d), c in zip([
        ('블랑코', '블랑코', '블랑코, 플라타', 'Blanco, Plata', '<b>2개월 미만</b>까지 나무에 둘 수 있음'), ('레포사도', '레포사도', '레포사도', 'Reposado', '<b>2개월 이상</b>'),
        ('아녜호', '아녜호', '아녜호', 'Añejo', '<b>1년 이상</b>, 600 L 이하 통'), ('엑스트라 아녜호', '엑스트라', '엑스트라 아녜호', 'Extra añejo', '<b>3년 이상</b>, 600 L 이하 통')],
        parts.ramp('#EFF3F1', '#DDBB97', 4, '#F3E9D2'))], '← 짧게', '길게 →', ((1, '2개월'), (2, '1년'), (3, '3년')), aria='테킬라의 숙성 등급')
        + '<p class="memo">다섯째 이름 <b>호벤(오로)</b>은 블랑코에 숙성 테킬라나 캐러멜 같은 첨가물을 섞은 것이라 띠 밖</p>',
        '통에 둔 기간. 도수는 모두 35~55%',
        'NOM-006-SCFI-2012(2012년 10월 29일 서명). 엑스트라 아녜호는 2005년 규격에 처음 들어간 등급. 숯으로 색을 뺀 「크리스탈리노」는 규격의 등급이 아님.'))
    o.append(chart('원산지 181개 시·군, 주별', hbar([
        ('할리스코', 125, AGV), ('미초아칸', 30, '#6E9BB8'), ('타마울리파스', 11, '#8FB3C9'), ('나야리트', 8, '#8FB3C9'), ('과나후아토', 7, '#8FB3C9')], unit='곳'),
        '셋 가운데 둘은 테킬라 마을이 있는 할리스코',
        '테킬라 규제위원회(CRT)의 2011년 발표 자료와 누리집.'))
    o.append(blend([
        ('테킬라', '레포사도에 아녜호나 엑스트라 아녜호를 섞으면 레포사도, 아녜호에 엑스트라 아녜호를 섞으면 아녜호. 섞으면 <b>더 어린 등급</b>의 이름. 호벤은 블랑코에 숙성 테킬라나 첨가물을 섞은 것',
         '맛을 부드럽게 하려고 캐러멜, 참나무 추출물, 글리세린, 설탕 시럽을 모두 합쳐 무게의 1%까지. 블랑코에는 물만'),
        ('100% 용설란', '', '「100%」는 발효한 당이 모두 용설란이라는 뜻. 위의 첨가를 따로 막는 말은 규격에 없음'),
    ], 'NOM-006-SCFI-2012(멕시코 관보 DOF) 4.1, 4.36, 6.1.1.1.'))
    o.append('</section>')

    # 10 메스칼
    o.append(sec('10', 'mezcal', '메스칼: 용설란 증류주의 큰 집',
                 '메스칼은 <b>어느 용설란이든</b> 쓸 수 있는 멕시코 증류주. 땅에 판 화덕에서 구워 연기 향이 나는 것이 많음.'))
    o.append(chart('메스칼의 세 갈래', table(
        ['', '굽기', '짜기', '증류'],
        [['메스칼', '땅 화덕, 벽돌 가마, 압력솥', '기계도 가능', '연속식도 가능'],
         ['메스칼 아르테사날', '땅 화덕 또는 벽돌 가마', '나무망치, 돌바퀴(타호나), 롤러 등', '직화, 구리 솥 또는 흙 항아리'],
         ['메스칼 안세스트랄', '땅 화덕만', '나무망치, 돌바퀴 등', '직화, 흙 항아리만']], minw=560),
        '아래로 갈수록 옛 방식',
        '병 속에 든 벌레(구사노)는 메스칼 규격이 넣어도 된다고 적은 재료. 테킬라에는 이런 갈래가 없음.'))
    o.append('<div class="rm-two">' + chart('메스칼 생산(2023)', hbar([
        ('오악사카', 90.51, MEZ), ('그 밖의 주', 9.49, tint(MEZ, .5))], unit='%', d=2), '한 해 1,224만 L. 열에 아홉이 한 주에서',
        '메스칼 규제위원회(COMERCAM) 2024년 통계 보고서.')
             + chart('메스칼에 쓴 용설란(2023)', hbar([('에스파딘', 86.31, MEZ), ('그 밖의 용설란', 13.69, tint(MEZ, .5))], unit='%', d=2),
                     '어느 용설란이든 되지만, 대개는 「에스파딘」', '같은 보고서. 2025년 생산은 690만 L로 줄었다는 보고(Mezcalistas).') + '</div>')
    o.append('</section>')

    # 10 숫자
    o.append(sec('11', 'numbers', '숫자로 보는 흐름', '테킬라는 30년 사이 생산이 다섯 배 넘게 늘었다가, 2022년을 꼭대기로 한풀 꺾임. 럼은 뜻밖에 카리브해가 아니라 <b>필리핀의 탄두아이</b>가 세계 1위.'))
    o.append(chart('테킬라 생산량', hbar([
        ('1994', 104, tint(AGV, .6)), ('2022(최고)', 651.5, AGV), ('2025', 583, AGV),
        ('2026년 1~6월', 302.1, tint(AGV, .6))], unit='백만 L', d=1, fmt=lambda v: f'{v:,.1f}'.rstrip('0').rstrip('.')),
        '단위 백만 L. 2025년 수출의 약 82%는 미국으로',
        '테킬라 규제위원회(CRT)의 값. Líder Empresarial(2026-08-20), EFE, Vinetur가 옮김. 2025년은 업계 단체(CNIT)의 값으로는 496.'))
    o.append(chart('세계에서 가장 많이 팔린 럼 브랜드', hbar([
        ('탄두아이', 23.2, RUM, '필리핀'), ('바카디', 19.3, RUM), ('캡틴 모건', 11.0, RUM), ('맥도웰스 럼', 5.7, RUM, '인도'), ('아바나 클럽', 3.1, RUM), ('론 바르셀로', 2.3, RUM)],
        unit='', d=1), '2025년, 단위 100만 상자(한 상자는 9 L)',
        'The Spirits Business, Brand Champions 2026.'))
    o.append('</section>')

    # 11 마시는 법
    o.append(sec('12', 'drink', '마시는 법과 칵테일', '럼도 테킬라도 짝은 <b>라임</b>. 여기에 설탕을 더하면 다이키리와 모히토, 오렌지 리큐르를 더하면 마르가리타. 재료는 국제바텐더협회(IBA)의 공식 목록.'))
    o.append(recipes([
        ('모히토', 'Mojito', '흰 쿠바 럼 45 ml, 라임 즙 20 ml, 민트 6줄기, 흰 설탕 2작은술, 탄산수', '다이키리에 민트와 탄산수를 더한 셈'),
        ('다이키리', 'Daiquiri', '흰 쿠바 럼 60 ml, 라임 즙 20 ml, 고운 설탕 2바스푼. 흔들어 차게 한 잔에', '럼과 라임과 설탕, 럼 칵테일의 뼈대'),
        ('피냐 콜라다', 'Piña Colada', '흰 럼 50 ml, 코코넛 크림 30 ml, 파인애플 즙 50 ml. 얼음과 갈아서', '1954년 푸에르토리코의 호텔 바에서 태어나, 1978년 섬의 공식 음료가 됨'),
        ('쿠바 리브레', 'Cuba Libre', '흰 럼 50 ml, 콜라 120 ml, 라임 즙 10 ml', '「자유로운 쿠바」라는 뜻'),
        ('카이피리냐', 'Caipirinha', '카샤사 60 ml, 라임 1개, 흰 설탕 4작은술. 잔에서 으깸', '카샤사를 럼으로 바꾸면 카이피리시마'),
        ('다크 앤 스토미', 'Dark ’n’ Stormy', '고슬링스 럼 60 ml, 진저비어 100 ml. 럼을 위에 띄움', '진저비어 위에 뜬 검은 럼이 먹구름 같은 술'),
        ('마르가리타', 'Margarita', '100% 용설란 테킬라 50 ml, 트리플 섹 20 ml, 라임 즙 15 ml. 잔 가장자리 반만 소금(선택)', '테킬라에 오렌지 리큐르와 라임'),
        ('팔로마', 'Paloma', '100% 용설란 테킬라 50 ml, 라임 즙 5 ml, 소금 한 꼬집, 핑크 자몽 소다 100 ml', '자몽 소다로 길게 마시는 테킬라'),
        ('테킬라 선라이즈', 'Tequila Sunrise', '테킬라 45 ml, 오렌지 즙 90 ml, 그레나딘 15 ml. 젓지 않음', '가라앉은 붉은 시럽이 해돋이 빛깔'),
    ]))
    o.append(rules([
        ('상온, 소금과 라임 없이', '가장 전통적인 방법은 약 60 ml짜리 좁은 잔 「카바이토」에 상온 그대로.'),
        ('상그리타', '새콤하고 매운 과일즙 상그리타를 같은 크기의 잔에 따라, 테킬라와 번갈아 홀짝이는 고장도 있음.'),
    ]))
    o.append('</section>')

    # 12 이어지는 이야기
    o.append(sec('13', 'next', '이어지는 이야기', f'{chap.YO}의 다른 주제와 이어지는 곳.'))
    o.append(nextcards([
        (sul_href, '01 · 술이란 무엇인가', '풀 줄기의 술', '거꾸로 선 나무의 「풀」 줄기 아래 사탕수수의 럼과 용설란의 테킬라·메스칼.', '#9A4A22'),
        (wine_href, '03 · 와인의 세계', '과일 줄기의 발효주', '당이 처음부터 들어 있는 포도. 사탕수수 즙처럼 짜서 바로 발효하는 술.', '#7B1E3A'),
        (baijiu_href, '06 · 바이주?백주?빼갈?', '곡물 증류주의 다른 길', '곡으로 당을 만들어 고체로 발효하는 중국의 증류주. 원료에서 당을 얻는 방법을 비교하기 좋은 짝.', '#A3352B'),
    ]))
    o.append('</section>')
    return ''.join(o)


SOURCES = [
    ('WorldAtlas, Tropic of Cancer', 'https://www.worldatlas.com/geography/tropic-of-cancer.html'),
    ('IIEG 할리스코, 시·군 자료 2026: 테킬라', 'https://iieg.jalisco.gob.mx/acervo/portal/cuadernillos/2026/94_tequila_cuadernillo_municipal_2026.pdf'),
    ('IIEG 할리스코, 시·군 자료 2026: 아란다스', 'https://iieg.jalisco.gob.mx/acervo/portal/cuadernillos/2026/8_arandas_cuadernillo_municipal_2026.pdf'),
    ('IIEG 할리스코, 시·군 자료 2026: 아토토닐코 엘 알토', 'https://iieg.jalisco.gob.mx/acervo/portal/cuadernillos/2026/13_atotonilco_el_alto_cuadernillo_municipal_2026.pdf'),
    ('CRT 테킬라 규제위원회, 원산지 명칭', 'https://www.crt.org.mx/?p=4721'),
    ('CRT, 「Tequila, el único arte que se puede beber」', 'https://www.crt.org.mx/descargas/Libro/TequilaElUnicoArteQueSePuedeBeber-EBOOK.pdf'),
    ('CRT, WIPO 지리적 표시 심포지엄 발표(리마 2011)', 'https://www.wipo.int/edocs/mdocs/geoind/es/wipo_geo_lim_11/wipo_geo_lim_11_16.pdf'),
    ('Tena-Meza 등 2023, Revista Mexicana de Ciencias Agrícolas 14(3) (INIFAP)', 'https://cienciasagricolas.inifap.gob.mx/index.php/agricolas/article/download/3085/5846?inline=1'),
    ('SIAP, 테킬라 용설란 개요 2023', 'https://www.gob.mx/cms/uploads/attachment/file/838414/agave_tequilero_monografi_a_2023.pdf'),
    ('UC Davis, 캘리포니아 용설란 선택과 재배 지침(2023)', 'https://watermanagement.ucdavis.edu/application/files/5616/9263/8368/Guidelines_for_selection_and_production_of_Agave_in_California_V5.pdf'),
    ('FAO Ecocrop, Saccharum officinarum', 'https://ecocrop.apps.fao.org/ecocrop/srv/en/cropView?id=1884'),
    ('FAO Land & Water, 사탕수수 작물 정보', 'https://www.fao.org/land-water/databases-software/crop-information/sugarcane/en/'),
    ('FAO, 농업 생산 통계 2000~2022(분석 보고서 79)', 'https://www.fao.org/3/cc9205en/cc9205en.pdf'),
    ('EU 규정 2019/787 부속서(채택 당시 본)', 'https://legislation.gov.uk/eur/2019/787/annexes/adopted'),
    ('EU 규정 2019/787 관보 원문(부속서 I 1번, 13조 6항)', 'https://eur-lex.europa.eu/eli/reg/2019/787/oj/eng'),
    ('EU 규정 2019/787 (EUR-Lex)', 'https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:32019R0787'),
    ('미국 27 CFR 5.147 럼', 'https://www.ecfr.gov/current/title-27/chapter-I/subchapter-A/part-5/subpart-I/section-5.147'),
    ('미국 27 CFR 5.148 용설란 증류주', 'https://www.ecfr.gov/current/title-27/chapter-I/subchapter-A/part-5/subpart-I/section-5.148'),
    ('INAO, AOC 「Rhum de la Martinique」 규정(2020 개정안)', 'https://extranet.inao.gouv.fr/fichier/CDCaoc-RhumdelaMartinique-cn200903.pdf'),
    ('쿠바 원산지 규정서(PGI-CU-2768, INAO 사본)', 'https://extranet.inao.gouv.fr/fichier/COMNAT-EDV-20230607-Pliego-de-condiciones-Cuba-PGI-CU-2768.pdf'),
    ('자메이카 지식재산청, WIPO 발표(2023)', 'https://www.wipo.int/edocs/mdocs/sct/en/wipo_geo_tbs_23/wipo_geo_tbs_23_panel_4_2.pdf'),
    ('Cocktail Wonk 2018, 자메이카 럼 지리적 표시', 'https://cocktailwonk.com/2018/08/unabridged-jamaican-rum-geographical-indication.html'),
    ('Jamaica Gleaner 2024-10-09, 숙성은 자메이카 안에서만', 'http://past.jamaica-gleaner.com/article/business/20241009/new-gi-rum-rules-bar-ageing-outside-jamaica'),
    ('가이아나 공보처 2021, 데메라라 럼 EU 등록', 'https://dpi.gov.gy/eu-registers-demerara-rum-registered-as-geographical-indication/'),
    ('Cocktail Wonk 2021, 데메라라 럼 지리적 표시', 'https://cocktailwonk.com/?p=8030'),
    ('베네수엘라 지식재산청(SAPI), 원산지 명칭 목록 2019', 'https://sapi.gob.ve/wp-content/uploads/2020/09/CatalogoDOC_SAPI_2019.pdf'),
    ('마데이라 지역 법령 18/2021/M(IVBAM)', 'https://ivbam.madeira.gov.pt/assets/front/ivbam/legislation/spiritsDrinks/Decreto-Legislativo-Regional-no-18-de-2021-M.pdf'),
    ('브라질 농업부, 카샤사 등록 자료(2019)', 'https://www.gov.br/agricultura/pt-br/assuntos/inspecao/produtos-vegetal/arquivos/anuario-cachaca-web.pdf/@@download/file'),
    ('브라질 농업부, 고시 539/2022 질의응답', 'https://www.gov.br/agricultura/pt-br/assuntos/inspecao/produtos-vegetal/dipov-1/duvidas-da-inspecao-vegetal/faq-portaria-mapa-539_2022-aguardente-de-cana-e-cachaca.pdf'),
    ('WIRSPA(M. Pietrek), 카리브 럼 지리적 표시 개관', 'https://internationalipcooperation.eu/sites/default/files/caripi-docs/2021-07/Presentation_Caribbean%20Rum%20GI%20Overview_M.P.pdf'),
    ('NOM-006-SCFI-2012 테킬라 규격(관보)', 'https://dof.gob.mx/nota_detalle_popup.php?codigo=5282165'),
    ('NOM-006-SCFI-2005 테킬라 규격(관보)', 'https://dof.gob.mx/nota_detalle_popup.php?codigo=2105899'),
    ('NOM-070-SCFI-2016 메스칼 규격(관보)', 'https://dof.gob.mx/nota_detalle_popup.php?codigo=5472787'),
    ('WIPO Lex MX083, 메스칼 원산지 명칭 결정', 'https://www.wipo.int/wipolex/en/legislation/details/9317'),
    ('유네스코 세계유산, 용설란 경관과 테킬라의 옛 산업 시설', 'https://whc.unesco.org/en/list/1209/'),
    ('COMERCAM, 2024년 통계 보고서(distilnews.fr 사본)', 'https://distilnews.fr/content/files/2024/07/publico_informe_2024.pdf'),
    ('Mezcalistas 2026, 2025년 메스칼 보고서', 'https://www.mezcalistas.com/?p=90698'),
    ('Líder Empresarial 2026-08-20, 테킬라 104에서 583백만 L', 'https://www.liderempresarial.com/tequila-de-104-a-583-millones-de-litros-asi-crecio-la-industria-mexicana/'),
    ('Líder Empresarial 2026-02-20, 2025년 테킬라 생산(CNIT)', 'https://www.liderempresarial.com/cuanto-tequila-se-produjo-en-2025-cnit/'),
    ('과달라하라 대학 CUCEA, 테킬라의 날 자료(2025)', 'https://economiajalisco.cucea.udg.mx/wp-content/uploads/2025/07/Mercado-laboral-y-dia-del-tequila-24-de-julio.pdf'),
    ('EFE(ABC Color) 2026-07-27, 2026년 상반기 테킬라', 'https://www.abc.com.py/internacionales/2026/07/27/mexico-produce-302-millones-de-litros-de-tequila-y-busca-nuevos-mercados-en-otros-paises/'),
    ('The Spirits Business 2025, 럼 브랜드 순위', 'https://www.thespiritsbusiness.com/2025/07/top-10-best-selling-rum-brand-champions-2025/'),
    ('Drinks International 2026, 럼 밀리어네어 클럽', 'https://drinksint.com/news/fullstory.php/aid/12337/The_Millionaires_92_Club_2026:_the_world_92s_bestselling_rum_brands.html'),
    ('Difford’s Guide, 럼 만드는 법', 'https://www.diffordsguide.com/bws/1257/rum/production'),
    ('Difford’s Guide, 럼의 역사', 'https://www.diffordsguide.com/bws/1257/rum/history'),
    ('Difford’s Guide, 럼의 스타일', 'https://www.diffordsguide.com/bws/1257/rum/styles'),
    ('Difford’s Guide, 해군 럼', 'https://www.diffordsguide.com/encyclopedia/191/bws/navy-rum-the-rum-that-fuelled-the-british-navy'),
    ('Difford’s Guide, 테킬라 만드는 법', 'https://www.diffordsguide.com/g/1084/tequila/how-is-tequila-made'),
    ('Difford’s Guide, 테킬라 등급', 'https://www.diffordsguide.com/g/1084/tequila/classifications'),
    ('VinePair 2019, 럼 라벨과 숙성 규칙', 'https://vinepair.com/articles/rum-labels-age-regulations/'),
    ('The Glenlivet, 천사의 몫', 'https://www.theglenlivet.com/en/our-community/articles/angels-share-meaning/'),
    ('내셔널 지오그래픽 2015, 럼', 'https://www.nationalgeographic.com/culture/article/rum-the-spirit-that-fueled-a-revolution'),
    ('OUPblog 2010, 럼이라는 말의 역사', 'https://blog.oup.com/?p=11546'),
    ('옥스퍼드 컴패니언(Spirits & Cocktails), rum 항목', 'https://www.spiritsanddistilling.com/dictionary/acref-9780199311132-e-1170'),
    ('왕립 그리니치 박물관, 넬슨의 피', 'https://www.rmg.co.uk/stories/maritime-history/curatorial/rum-deal-origins-nelsons-blood'),
    ('레미 쿠앵트로, 마운트 게이', 'https://www.remy-cointreau.com/en/brands/mount-gay/'),
    ('바카디, 우리의 역사', 'https://bacardilimited.com/our-heritage'),
    ('ABC 뉴스 2021, 피냐 콜라다', 'https://abcnews.com/food/story/easy-recipe-recreate-original-pina-colada-official-drink-78757998'),
    ('Matador Network 2025, 테킬라의 지역', 'https://matadornetwork.com/read/tequila-states/'),
    ('디캔터, 테킬라 알아보기', 'https://www.decanter.com/spirits/learn-about-tequila-403851/'),
    ('GQ 코리아 2024, 데킬라', 'https://www.gqkorea.co.kr/?p=272850'),
    ('IBA 모히토', 'https://iba-world.com/iba-cocktail/mojito'),
    ('IBA 다이키리', 'https://iba-world.com/daiquiri/'),
    ('IBA 피냐 콜라다', 'https://iba-world.com/iba-cocktail/pina-colada'),
    ('IBA 쿠바 리브레', 'https://iba-world.com/iba-cocktail/cuba-libre/'),
    ('IBA 카이피리냐', 'https://iba-world.com/iba-cocktail/caipirinha/'),
    ('IBA 다크 앤 스토미', 'https://iba-world.com/iba-cocktail/dark-n-stormy/'),
    ('IBA 마르가리타', 'https://iba-world.com/iba-cocktail/margarita/'),
    ('IBA 팔로마', 'https://iba-world.com/?p=282'),
    ('IBA 테킬라 선라이즈', 'https://iba-world.com/iba-cocktail/tequila-sunrise/'),
    ('Rumporter, 당밀의 모든 것', 'https://rumporter.com/en/molasses-in-all-its-states/'),
    ('Punch, 사탕수수 즙의 럼 1%', 'https://punchdrink.com/articles/meet-rhums-one-percent/'),
    ('Rum Wonk, 럼 원료의 공급', 'https://www.rumwonk.com/p/rum-trends-strengthening-the-source-supply-chain'),
    ('Jamaica Gleaner 2022-05-29, 자메이카의 당밀 수입', 'https://past.jamaica-gleaner.com/article/business/20220529/jamaica-molasses-imports-climb-rum-demand-recovers'),
    ('Nation News 2010-10-12, 바베이도스의 당밀 수입', 'https://nationnews.com/2010/10/12/focus-more-on-local-molasses/'),
    ('Got Rum?, 리건의 책에 적힌 바베이도스의 증류', 'https://gotrum.com/the-rum-university/rum-in-history/a-tale-of-rum-4-barbados'),
    ('The Pirate Surgeon’s Journal, 슬론(1707)과 올드믹슨(1708)의 럼', 'https://piratesurgeon.com/pages/surgeon_pages/booze10.html'),
    ('미국 국립문서보관소, 프랭클린의 1768년 편지', 'https://founders.archives.gov/documents/Franklin/01-15-02-0029'),
    ('PubMed, 버번과 보드카의 숙취 실험(2010)', 'https://pubmed.ncbi.nlm.nih.gov/20028364/'),
    ('Everglow Spirits, 럼의 초류와 후류', 'https://everglowspirits.com/the-spirit-of-the-tropics-an-introduction-to-the-art-of-rum-distillation/'),
    ('Natural Earth (지도 경계, 퍼블릭 도메인)', 'https://www.naturalearthdata.com/'),
]

TOC = [('tropics', '열대인가', PC), ('plants', '두 식물', CANE), ('rum-history', '럼의 역사', '#6B4A2F'), ('rum-make', '럼 만들기', RUM), ('rum-now', '과거와 현재', '#A8551E'),
       ('rum-law', '럼의 규칙', '#8A5A44'), ('rum-place', '럼 산지', '#7A3A14'), ('teq-make', '테킬라 만들기', '#5E8C4E'), ('teq-law', '테킬라 규칙', AGV),
       ('mezcal', '메스칼', MEZ), ('numbers', '숫자', '#5B6B7A'), ('drink', '마시는 법', '#C2577A'), ('next', '이어서', INK2), ('sources', '출처', INK3)]

SEARCH = ('욧빠라테(SK YOPPALATTE LAB)의 일곱 번째 주제 열대의 술, 럼과 테킬라(데킬라). 열대라는 말이 맞는지 위도와 기후로 확인, 북회귀선, '
          '사탕수수와 푸른 용설란, 당밀과 사탕수수 즙, 단식·연속식 증류, 럼의 법(EU·미국), 마르티니크 농업 럼 AOC, 자메이카, 쿠바, 데메라라, 베네수엘라, 카샤사, '
          '영국 해군 럼과 그로그, 테킬라 규격 NOM-006 100% 용설란과 믹스토, 블랑코·레포사도·아녜호·엑스트라 아녜호, 원산지 181개 시·군, 메스칼, 생산량, 럼 브랜드, 모히토·다이키리·마르가리타.')


def build(home='../index.html', sul_href='../sul/index.html', baijiu_href='../baijiu/index.html', wine_href='../wine/index.html'):
    facts = [('23°26′', 'N', '북회귀선, 두 술의 산지는 그 남쪽'), ('1,193', 'm', '테킬라 마을의 해발'), ('51', '%', '테킬라의 최소 용설란 당'), ('181', '곳', '테킬라 원산지 시·군')]
    return chap.page(key='rum', no='07', title='열대의 술: 럼과 테킬라', h1='<em>열대</em>의 술',
                     sub='사탕수수의 <b>럼</b>과 용설란의 <b>테킬라</b>. 둘 다 북회귀선 남쪽의 술이지만 하나는 덥고 습한 해안, 하나는 마르고 선선한 고원의 술. '
                         '「열대」라는 말이 어디까지 맞는지부터 확인하고, 식물과 역사, 만드는 법과 법, 산지, 숫자, 마시는 법으로 정리.',
                     facts=facts, toc=TOC, body=body_html(sul_href, baijiu_href, wine_href), sources=SOURCES,
                     src_lead='모두 직접 열어 본 자료. 법령·규제기관 자료를 먼저, 회사와 전문 매체의 설명은 그렇다고 밝혀 적음. 자료끼리 엇갈리는 값은 둘 다 적거나 싣지 않음.',
                     search=SEARCH, colors=(PC, PS, PL, MARK), css=CSS)


if __name__ == '__main__':
    import os, sys
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(chap.HERE, '..', 'rum', 'index.html')
    html = build()
    with open(out, 'w', encoding='utf-8') as f:
        f.write(html)
    print(out, f'{len(html.encode()) / 1024:.0f} KB')


def door(href):
    return chap.door(href, no='07', tag='RUM · TEQUILA', title='열대의 술',
                     desc='사탕수수의 <b>럼</b>과 용설란의 <b>테킬라</b>. 북회귀선 남쪽 두 술의 식물, 만드는 법, 법이 정한 이름, 산지 지도, 해군의 럼 역사, 메스칼, 숫자와 칵테일까지 정리. 「열대」라는 말이 어디까지 맞는지부터 확인.',
                     facts=[('23°26′', 'N', '북회귀선'), ('51', '%', '테킬라의 최소 용설란 당'), ('181', '곳', '테킬라 원산지 시·군')],
                     keyline='사탕수수, 푸른 용설란, 럼 병과 카바이토 잔.', keys=[('럼', RUM), ('테킬라', AGV), ('메스칼', MEZ)],
                     go='열대의 술로', art=rum_art(), colors=(PC, PS, PL))


ART_WORDS = ('사탕수수', '용설란')   # 첫 화면 바닥글의 그림 목록에 더할 낱말

# 술이란 무엇인가 08 구역의 카드: (색, 작은 머리, 제목, 설명)
NEXT = (PC, '풀 줄기 · 사탕수수와 용설란의 증류주', '열대의 술', '사탕수수의 럼과 용설란의 테킬라·메스칼. 열대라는 말이 맞는지, 법이 정한 이름, 산지와 역사.')
