"""진과 리큐르의 고장: 도시와 그곳의 대표 술. 지도(이름표에 도시와 술 이름), 지도 옆 목록, 누르면 열리는 창을 한 자료에서 만듦.
이름표는 두 벌: 넓은 화면(.tree-w)과 휴대폰(.tree-t). 자리는 PLACES의 w, t에 적고, clash()로 겹침을 확인.
지도의 밑그림은 more_geo.json(Natural Earth)."""
import art
from chap import P, basemap

GIN, HERB, BIT, ORA, ANI, NUT, FRU = '#2F7A6B', '#5E8A2E', '#B8322E', '#C9701E', '#5E6FA6', '#8C5A2B', '#B0457A'
KINDS = [('진', GIN), ('약초', HERB), ('쓴맛', BIT), ('오렌지', ORA), ('아니스', ANI), ('견과와\u00a0크림', NUT), ('과일', FRU)]

# id, 도시, 원어, 경도, 위도, 술, 색, 갈래, 넓은 화면 이름표(dx, dy, 맞춤), 휴대폰 이름표, 병 모양과 술 색, 창의 글, 출처
# dy는 점에서 이름표 첫 줄까지. 멀리 놓인 이름표는 점과 선으로 이음
PLACES = [
    ('baileys', '더블린', 'Dublin', -6.26, 53.35, '베일리스', NUT, '크림 리큐르', (13, 0, 'start'), (16, 2, 'start'), ('square', '#CDB08A'),
     [('시작', '1974년. 회사는 “세계 첫 크림 리큐르”라 함'), ('지금', '모두 아일랜드섬에서. 더블린과 벨파스트의 공장'), ('재료', '아이리시 위스키, 크림, 코코아와 바닐라 향'), ('도수', '17%')], '디아지오, 디퍼즈 가이드'),
    ('dry', '런던', 'London', -0.13, 51.51, '드라이 진', GIN, '진', (0, -31, 'middle'), (-6, -42, 'middle'), ('round', '#DCE9E2'),
     [('이름', '런던은 땅이 아니라 방법의 이름. 어디서 만들어도 됨'), ('이야기', '18세기 진 광풍의 무대'), ('상표', '비피터(1876년부터의 이름), 시프스미스(2009)')], '규정 (EU) 2019/787, 디퍼즈 가이드, 시프스미스'),
    ('plymouth', '플리머스', 'Plymouth', -4.14, 50.37, '플리머스 진', GIN, '진', (0, 27, 'middle'), (-12, 40, 'middle'), ('round', '#DCE9E2'),
     [('특징', '한때 지리적 표시였던 진'), ('도수', '표준 44%')], '옥스퍼드 증류주·칵테일 사전, 스피리츠 비즈니스'),
    ('jenever', '스히담', 'Schiedam', 4.40, 51.92, '예네버르', GIN, '진의 조상', (-2, -31, 'middle'), (15, 0, 'start'), ('flute', '#EADFB8'),
     [('맛', '맥아로 만든 원액이 들어가 곡물 향이 남'), ('이야기', '19세기 말 증류소가 400곳 가까이')], '옥스퍼드 증류주·칵테일 사전'),
    ('jager', '볼펜뷔텔', 'Wolfenbüttel', 10.53, 52.16, '예거마이스터', HERB, '약초 리큐르', (13, 0, 'start'), (15, 0, 'start'), ('square', '#6B4A22'),
     [('시작', '1935년 출시'), ('지금', '볼펜뷔텔의 마스트예거마이스터'), ('재료', '약초, 꽃, 뿌리, 과일 56가지'), ('도수', '35%')], 'Mast-Jägermeister'),
    ('benedictine', '페캉', 'Fécamp', 0.37, 49.76, '베네딕틴', HERB, '약초 리큐르', (13, 0, 'start'), (15, 0, 'start'), ('decanter', '#D9A441'),
     [('시작', '1864년 알렉상드르 르 그랑이 출시. 1510년 수도사의 비법이라는 이야기는 회사의 주장'), ('지금', '페캉의 베네딕틴 궁전 안 증류소'), ('재료', '식물 27가지'), ('도수', '40%')], 'Bénédictine, 고미요, 옥스퍼드 증류주·칵테일 사전'),
    ('cointreau', '앙제', 'Angers', -0.55, 47.47, '쿠앵트로', ORA, '오렌지 리큐르', (-13, 0, 'end'), (-15, 0, 'end'), ('square', '#F3E3C4'),
     [('시작', '1849년 앙제, 레시피는 1875년'), ('지금', '앙제 바로 옆 생바르텔레미당주. 전 세계의 쿠앵트로를 모두 만드는 단 한 곳(회사)'), ('도수', '40%')], 'Cointreau, Rémy Cointreau'),
    ('grandmarnier', '부르샤랑트', 'Bourg-Charente', -0.23, 45.67, '그랑 마르니에', ORA, '오렌지 리큐르', (-13, 0, 'end'), (-15, 0, 'end'), ('decanter', '#C9822F'),
     [('시작', '1827년 파리 근처 네오플르샤토의 증류소. 리큐르는 1880년'), ('지금', '코냑 지방 부르샤랑트에서 코냑과 오렌지 증류액을 섞어 익히고, 병입은 노르망디'), ('재료', '코냑과 비터 오렌지 껍질')], '디퍼즈 가이드, Campari Academy'),
    ('cassis', '디종', 'Dijon', 5.04, 47.32, '크렘 드 카시스', FRU, '과일 리큐르', (0, -31, 'middle'), (-40, -42, 'middle'), ('bordeaux', '#6B2338'),
     [('시작', '1841년 디종의 드니 라구트'), ('이름', '「카시스 드 디종」은 디종 시 안에서 만든 것만'), ('재료', '검은 까치밥나무 열매, 당분 1 L에 400 g 넘게'), ('마시는 법', '알리고테 와인에 섞으면 키르')], 'INAO, 디퍼즈 가이드, 옥스퍼드 증류주·칵테일 사전'),
    ('chartreuse', '부아롱', 'Voiron', 5.59, 45.36, '샤르트뢰즈', HERB, '약초 리큐르', (-13, 2, 'end'), (-15, 4, 'end'), ('bordeaux', '#A9B85A'),
     [('시작', '부아롱 가까운 산속의 그랑드 샤르트뢰즈 수도원'), ('지금', '1935년부터 부아롱, 2018년부터는 가까운 에귀누아르의 증류소'), ('재료', '식물 130가지(회사)'), ('도수', '녹색 55%, 노란색 43%')], 'Chartreuse, 디퍼즈 가이드'),
    ('pastis', '마르세유', 'Marseille', 5.37, 43.30, '파스티스', ANI, '아니스 술', (-13, 4, 'end'), (-15, 8, 'end'), ('bordeaux', '#E0B75A'),
     [('시작', '1932년 폴 리카르가 마르세유에서 「리카르」를 팔기 시작'), ('지금', '리카르는 남프랑스 베상에서 생산, 보르도와 릴에서 병입'), ('갈래', '유럽 법으로는 리큐르가 아님. 당분 1 L에 100 g 미만'), ('도수', '40% 이상, 리카르 45%')], '디퍼즈 가이드, 규정 (EU) 2019/787'),
    ('galliano', '키에리', 'Chieri', 7.82, 45.01, '갈리아노', HERB, '약초 리큐르', (-20, 50, 'middle'), (-8, 62, 'middle'), ('flute', '#E3C24A'),
     [('시작', '1896년 아르투로 바카리. 회사는 토리노 옆 키에리에서, 옥스퍼드 사전은 리보르노에서라 함'), ('지금', '키에리의 마라스키 에 퀴리치'), ('맛', '바닐라와 아니스')], 'Galliano, Lucas Bols, 옥스퍼드 증류주·칵테일 사전'),
    ('campari', '밀라노', 'Milano', 9.19, 45.46, '캄파리', BIT, '쓴맛 리큐르', (44, -84, 'start'), (64, -122, 'start'), ('square', '#C2322E'),
     [('시작', '1860년 가스파레 캄파리, 1867년 밀라노의 카페 캄파리'), ('지금', '피에몬테의 노비 리구레 공장. 1904년부터의 옛 공장은 밀라노 옆 세스토 산 조반니'), ('맛', '쓴맛의 붉은 식전주')], 'Campari Group(2024), Campari'),
    ('fernet', '밀라노', 'Milano', 9.19, 45.46, '페르네트 브랑카', BIT, '쓴맛 리큐르(아마로)', None, None, ('malt', '#4A3322'),
     [('시작', '1845년 밀라노'), ('지금', '밀라노 레세고네 거리의 공장(회사)'), ('마시는 곳', '아르헨티나에서 콜라와')], 'Fratelli Branca, 옥스퍼드 증류주·칵테일 사전'),
    ('disaronno', '사론노', 'Saronno', 9.03, 45.63, '디사론노', NUT, '아몬드 향 리큐르', (-16, -64, 'middle'), (-14, -96, 'middle'), ('square', '#B5651D'),
     [('시작', '회사의 이야기로는 1525년 화가 루이니의 모델이던 여관 주인. 가게에서 판 것은 1900년 무렵부터'), ('지금', '밀라노 북서쪽 사론노의 일바 사론노'), ('향', '아몬드가 아니라 살구씨 기름'), ('도수', '28%')], 'Disaronno, 디퍼즈 가이드'),
    ('aperol', '파도바', 'Padova', 11.88, 45.41, '아페롤', BIT, '쓴맛 리큐르', (13, -16, 'start'), (12, -30, 'start'), ('bordeaux', '#E8742E'),
     [('시작', '1919년 파도바의 바르비에리 형제'), ('지금', '피에몬테의 노비 리구레 공장'), ('도수', '11%'), ('이웃', '마라스키노의 룩사르도가 파도바 옆 토렐리아에')], 'Campari Group(2024), Campari Academy, Luxardo'),
    ('maraschino', '자다르', 'Zadar', 15.23, 44.12, '마라스키노', FRU, '과일 리큐르', (20, -31, 'middle'), (18, -42, 'middle'), ('flute', '#EEF0EC'),
     [('시작', '자다르에서 18세기부터. 룩사르도는 1821년'), ('지금', '자다르에는 마라스카, 룩사르도는 전쟁 뒤 이탈리아 토렐리아로'), ('재료', '마라스카 체리'), ('도수', '24% 이상')], '옥스퍼드 증류주·칵테일 사전, Luxardo, 규정 (EU) 2019/787'),
    ('negroni', '피렌체', 'Firenze', 11.25, 43.77, '네그로니', BIT, '리큐르로 만든 칵테일', (13, 0, 'start'), (15, 4, 'start'), None,
     [('이야기', '1919년 피렌체의 카페 카소니에서 네그로니 백작에게 만들어 준 칵테일(캄파리의 이야기)'), ('재료', '진, 캄파리, 스위트 베르무트를 같은 양으로'), ('이 고장의 재료', '진에 넣는 붓꽃 뿌리(오리스)')], 'Campari, IBA'),
    ('sambuca', '치비타베키아', 'Civitavecchia', 11.80, 42.09, '삼부카', ANI, '아니스 리큐르', (-13, 2, 'end'), (-15, 6, 'end'), ('flute', '#EEF0EC'),
     [('상표', '1945년 안젤로 몰리나리가 시작한 몰리나리'), ('공장', '치비타베키아에 이어 1970년대에 프로시노네의 콜페리체'), ('도수', '38% 이상, 당분 1 L에 350 g 이상')], 'Molinari, 감베로 로소, 규정 (EU) 2019/787'),
    ('limoncello', '소렌토', 'Sorrento', 14.38, 40.63, '리몬첼로', FRU, '과일 리큐르', (-13, 2, 'end'), (-15, 4, 'end'), ('bordeaux', '#F0DC6A'),
     [('고장', '소렌토 반도. 1990년대까지 이 지역의 술'), ('재료', '레몬 껍질')], '옥스퍼드 증류주·칵테일 사전'),
]
W = 800
_x0, _y0 = P('europe', -7.9, 54.6)
_x1, _y1 = P('europe', 18.1, 39.6)
S = W / (_x1 - _x0)
H = round((_y1 - _y0) * S)
FS = {'w': 19, 't': 25}                    # 글자 크기. 지도 폭 800을 넓은 화면은 640쯤, 휴대폰은 350쯤으로 그림


def xy(lon, lat):
    x, y = P('europe', lon, lat)
    return (x - _x0) * S, (y - _y0) * S


def width(t, fs):
    return fs * (.9 * sum(c != ' ' for c in t) + .26 * t.count(' '))


def labels(k):
    """이름표 한 벌. k: 'w' 넓은 화면, 't' 휴대폰. (선, 글자, 확인용 상자)"""
    fs, lh = FS[k], FS[k] * 1.12
    lines, names, boxes = '', '', []
    for i, city, _o, lon, lat, drink, c, _kd, w, t, *_r in PLACES:
        lab = w if k == 'w' else t
        if not lab:
            continue
        dx, dy, an = lab
        x, y = xy(lon, lat)
        ink = art.dk(c, .12)
        rows = [(i, city, '#3B4148', 400), (i, drink, ink, 600)] + [(j, d, ink, 600) for j, ct, _o2, _a, _b, d, *_q in PLACES if ct == city and j != i]
        n = len(rows)
        tx, ty = x + dx, y + dy + fs * .36 - lh * .5 * (1 if n == 2 else 1)       # 첫 줄의 밑선
        wmax = max(width(r[1], fs) for r in rows)
        x0 = tx - (wmax / 2 if an == 'middle' else wmax if an == 'end' else 0)
        top, bot = ty - fs * .82, ty + lh * (n - 1) + fs * .2
        if abs(dy) > 45:                                   # 멀리 둔 이름표
            ax = min(max(x, x0 + 6), x0 + wmax - 6)
            if an == 'start':
                ax = x0 + fs * .7
            ay = bot + 2 if dy < 0 else top - 1
            lines += f'<path d="M{x:.1f},{y:.1f}L{ax:.1f},{ay:.1f}" stroke="{ink}" stroke-width="{1.4 if k == "w" else 2}"/>'
        seen = set()
        for r, (j, s, f, wt) in enumerate(rows):
            if j not in seen:
                seen.add(j)
                rr = [q for q in rows if q[0] == j]
                y_ = ty + lh * r
                nm = f'{city} {rr[-1][1]}'
                names += (f'<g class="tap" role="button" tabindex="0" data-pop="gl-{j}" data-g="gl" aria-label="{nm} 설명 열기">'
                          f'<rect x="{x0 - 3:.1f}" y="{y_ - fs * .9:.1f}" width="{wmax + 6:.1f}" height="{lh * len(rr) + 2:.1f}" fill="#fff" fill-opacity="0"/>')
                for q, (_j, s2, f2, wt2) in enumerate(rr):
                    a = f'x="{tx:.1f}" y="{y_ + lh * q:.1f}" font-size="{fs}" font-weight="{wt2 + 50 if wt2 > 400 else 400}" text-anchor="{an}" letter-spacing="-.3"'
                    names += (f'<text {a} fill="#fff" stroke="#fff" stroke-width="{fs * .26:.1f}" stroke-linejoin="round" aria-hidden="true">{s2}</text><text {a} fill="{f2}">{s2}</text>')
                names += '</g>'
        boxes.append((city, x0, top, x0 + wmax, bot, x, y))
    return lines, names, boxes


def clash():
    """겹치는 이름표, 점을 가리는 이름표, 지도 밖으로 나간 이름표(만들 때 확인용)."""
    out = []
    for k in FS:
        b, r = labels(k)[2], 6 if k == 'w' else 9
        for i, p in enumerate(b):
            if p[1] < 3 or p[3] > W - 3 or p[2] < 3 or p[4] > H - 3:
                out.append((k, p[0], '밖'))
            for j, q in enumerate(b):
                if i < j and p[1] < q[3] + 2 and q[1] < p[3] + 2 and p[2] < q[4] and q[2] < p[4]:
                    out.append((k, p[0], q[0]))
                if p[1] - r < q[5] < p[3] + r and p[2] - r + 3 < q[6] < p[4] + r - 3:
                    out.append((k, p[0], '점 ' + q[0]))
    return out


def gin_map():
    on = '#F3EAD6'
    _w, _h, base = basemap('europe', fills={c: on for c in ('NLD', 'GBR', 'IRL', 'ITA', 'FRA', 'DEU', 'HRV')}, base='#F6F4EE', stroke='#D5CEBF')
    o = [f'<svg class="gmap fit" viewBox="0 0 {W} {H}" role="group" aria-label="진과 리큐르의 고장 지도. 도시마다 대표 술의 이름. 이름을 누르면 설명.">',
         f'<g transform="scale({S:.4f}) translate({-_x0:.2f},{-_y0:.2f})">{base}</g>']
    for lon, lat, t in [(-1.9, 53.35, '영국'), (2.3, 46.35, '프랑스'), (9.4, 50.6, '독일'), (12.75, 42.95, '이탈리아')]:
        x, y = xy(lon, lat)
        o.append(f'<text class="tree-w" x="{x:.1f}" y="{y:.1f}" font-size="15" text-anchor="middle" fill="#A79F8D" pointer-events="none">{t}</text>')
    for k in FS:
        ln, nm, _b = labels(k)
        r = 5.6 if k == 'w' else 8
        dots, seen = '', set()
        for i, city, _o, lon, lat, _d, c, *_r in PLACES:
            if city not in seen:
                seen.add(city)
                x, y = xy(lon, lat)
                dots += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r if city not in ("밀라노", "사론노") else r * .72:.1f}" fill="{art.dk(c, .12)}" stroke="#fff" stroke-width="{r * .28:.1f}"/>'
        o.append(f'<g class="tree-{k}">{ln}{dots}{nm}</g>')
    return ''.join(o) + '</svg>'


def place_list():
    """지도 옆 목록: 같은 크기의 칸에 도시와 술 이름."""
    li = ''.join(f'<button type="button" data-pop="gl-{i}" data-g="gl" style="line-height:1.4">{city}<span class="ch-ot" style="display:block;margin-left:0;color:{art.dk(c, .12)}">{d}</span></button>'
                 for i, city, _o, _x, _y, d, c, *_r in PLACES)
    return f'<div class="gl" style="display:grid;grid-template-columns:repeat(auto-fit,minmax(94px,1fr));gap:11px 8px;margin-top:16px;line-height:1.4">{li}</div><p class="note">이름을 누르면 설명</p>'


def kinds():
    return '<p class="ch-key">' + ''.join(f'<span><i style="--c:{c}"></i>{n}</span>' for n, c in KINDS) + '</p>'


def pops():
    """누르면 열리는 창. skin.py의 oldpop이 읽는 꼴."""
    o = ''
    for i, city, orig, _x, _y, d, c, kd, _w2, _t2, bt, dl, src in PLACES:
        pic = art.bottle_svg(shape=bt[0], liquid=bt[1], cap=art.dk(c, .25), label='#FBF6EA') if bt else f'<svg viewBox="0 0 80 80" aria-hidden="true">{art.cup_at(40, 74, 62, "rocks", "#C9432F")}</svg>'
        o += (f'<template id="pop-gl-{i}"><div class="pop-pics">{pic}</div><p class="pop-k">{kd}</p><h3>{d}</h3><p class="pop-en">{city} {orig}</p>'
              f'<dl class="pop-dl">{"".join(f"<div><dt>{a}</dt><dd>{b}</dd></div>" for a, b in dl)}</dl><p class="pop-src">{src}</p></template>')
    return o


if __name__ == '__main__':
    print(H, clash())
