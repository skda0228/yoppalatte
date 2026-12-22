"""미들컷 견주기: 증류소마다 알려진 컷. 재는 것이 다른 세 가지(몫, 도수의 창, 시간)를 섞지 않고 따로 그린다.
수치마다 누가 한 말인지 색으로 나눔: 메이커, 책임자 인터뷰와 전문지, 2006년 책, 방문기."""
from lib import tint, INK, INK2, INK3, SANS, MONO, chart, box, hbar

MK, PR, UD, VI = '#B4622D', '#35679A', '#6E7F3A', '#7A5A92'
WHO = {'mk': ('메이커의 말', MK), 'pr': ('전문지, 책임자 인터뷰', PR), 'ud': ('2006년 책의 표(블로그가 옮김)', UD), 'vi': ('방문기 블로그', VI)}

# (이름, 덧말, 시작 도수, 끝 도수, 글자, 누구)
WINDOW = [
    ('글렌 기어리', '하일랜드', 75, 69, '75 → 69', 'pr'), ('코츠월즈', '잉글랜드', 75.5, 69, '약 75.5 → 69', 'pr'), ('아드나머칸', '하일랜드 · 짐 스완의 조리법', 77, 69, '77 → 69', 'vi'),
    ('워터퍼드', '아일랜드 · 2024년 문 닫음', 75, 66, '약 75 → 66', 'mk'), ('탈리스커', '스카이 섬', 74, 65, '74 → 65', 'pr'), ('쿨 일라', '아일라', 75, 65, '75 → 65', 'ud'),
    ('브룩라디', '아일라', 76, 64, '76 → 64', 'ud'), ('분나하벤', '아일라', 72, 64, '72 → 64', 'ud'), ('아란', '아란 섬', 75, 63.5, '75 → 63.5', 'mk'),
    ('크레이겔라키', '스페이사이드', 72, 63, '72 → 63', 'pr'), ('글렌 스코시아', '캠벨타운', 72.5, 63, '72~73 → 63', 'pr'), ('아드벡', '아일라', 73, 62.5, '73 → 62.5', 'ud'),
    ('보모어', '아일라', 74, 61.5, '74 → 61.5', 'ud'), ('벤로막', '스페이사이드', 74, 60.8, '74 → 60.8', 'vi'), ('라프로익', '아일라', 72, 60.5, '72 → 60.5', 'ud'),
    ('스프링뱅크', '캠벨타운', 76, 60, '76 → 60', 'pr'), ('글렌모렌지', '하일랜드', 74.5, 60, '74~75 → 60', 'pr'), ('로열 로크나가', '하일랜드', 75, 60, '75 → 약 60', 'pr'),
    ('라가불린', '아일라', 72, 59, '72 → 59', 'ud'), ('장크트 킬리안', '독일', 72, 59, '약 72 → 59', 'mk'), ('롱로우', '캠벨타운 · 스프링뱅크의 피트 술', 69, 58, '69 → 58', 'pr'),
]
TRIPLE = [('오켄토션', '로랜드', 82.6, 80, '82.6 → 80', 'pr'), ('헤이즐번', '캠벨타운 · 스프링뱅크', 79, 63, '79 → 63', 'pr')]


def _t(x, y, s, size=12, weight=600, fill=INK, anchor='start', font=SANS):
    return f'<text x="{x:.1f}" y="{y:.1f}" font-family="{font}" font-size="{size}" font-weight="{weight}" fill="{fill}" text-anchor="{anchor}">{s}</text>'


def window_svg():
    W, LW, RH, TOP = 760, 176, 27, 52
    X = lambda v: LW + (84 - v) / (84 - 56) * (W - LW - 118)
    n = len(WINDOW) + len(TRIPLE)
    H = TOP + RH * n + 44
    o = [f'<svg class="wk-svg" viewBox="0 0 {W} {H}" role="img" aria-label="증류소마다 미들컷을 시작하고 끝내는 도수. '
         + ', '.join(f'{a} {e}' for a, b, c, d, e, w in WINDOW + TRIPLE) + '.">']
    bot = TOP + RH * n + 26
    for v in (80, 75, 70, 65, 60):
        o.append(f'<line x1="{X(v):.1f}" y1="{TOP - 8}" x2="{X(v):.1f}" y2="{bot}" stroke="#E7E3D8"/>')
        o.append(_t(X(v), TOP - 14, f'{v}%', 10.5, 600, INK3, 'middle', MONO))
    o.append(_t(X(84), 14, '증류의 앞쪽 · 높은 도수', 11, 700, INK3))
    o.append(_t(X(56), 14, '뒤쪽 · 낮은 도수 →', 11, 700, INK3, 'end'))

    def row(y, r):
        a, b, hi, lo, lab, who = r
        c = WHO[who][1]
        o.append(f'<line x1="{LW}" y1="{y + 13}" x2="{X(56):.1f}" y2="{y + 13}" stroke="#F0EDE4"/>')
        o.append(_t(LW - 10, y + 13, a, 12.5, 700, INK, 'end'))
        o.append(_t(LW - 10, y + 24, b, 9, 500, INK3, 'end'))
        o.append(f'<rect x="{X(hi):.1f}" y="{y + 5}" width="{X(lo) - X(hi):.1f}" height="15" rx="5" fill="{tint(c, .3)}" stroke="{c}" stroke-width="1.5"/>')
        o.append(_t(X(56) + 6, y + 17, lab, 11, 700, c, 'start', MONO))
    y = TOP
    for r in WINDOW:
        row(y, r)
        y += RH
    o.append(_t(LW, y + 16, '아래 둘은 세 번 증류. 두 번 증류와 바로 견주기 어려움', 10.5, 700, INK2))
    y += 24
    for r in TRIPLE:
        row(y, r)
        y += RH
    o.append('</svg>')
    return ''.join(o)


def share_svg():
    W, x0, x1 = 760, 210, 700
    rows = [('맥캘란', '맥캘란 측 설명', 16, 16, '약 16%', MK), ('맥캘란', '디퍼즈 가이드', 15, 15, '15%', PR), ('글렌피딕', '디퍼즈 가이드', 15, 15, '약 15%', PR),
            ('기원(한국)', '기원 공식 사이트', 10, 15, '10~15%', MK), ('다른 증류소, 많게는', '디퍼즈 가이드', 24, 24, '24%', '#8C7A66')]
    H = 34 + 40 * len(rows) + 22
    o = [f'<svg class="wk-svg" viewBox="0 0 {W} {H}" role="img" aria-label="증류한 술 가운데 통에 담는 몫. ' + ', '.join(f'{a} {e}({b})' for a, b, c, d, e, f in rows) + '.">']
    X = lambda v: x0 + (x1 - x0) * v / 100
    for t in (0, 25, 50, 75, 100):
        o.append(f'<line x1="{X(t):.0f}" y1="24" x2="{X(t):.0f}" y2="{H - 24}" stroke="#EEEAE0"/>')
        o.append(_t(X(t), H - 8, f'{t}%', 10.5, 600, INK3, 'middle', MONO))
    for i, (a, s, lo, hi, lab, c) in enumerate(rows):
        y = 32 + i * 40
        o.append(f'<rect x="{x0}" y="{y}" width="{x1 - x0}" height="24" rx="6" fill="#F4F1EA" stroke="#DDD6C6"/>')
        if hi > lo:
            o.append(f'<rect x="{x0}" y="{y}" width="{X(hi) - x0:.0f}" height="24" rx="6" fill="{tint(c, .2)}" stroke="{c}" stroke-dasharray="4 3" stroke-width="1.4"/>')
        o.append(f'<rect x="{x0}" y="{y}" width="{X(lo) - x0:.0f}" height="24" rx="6" fill="{tint(c, .45)}" stroke="{c}" stroke-width="1.6"/>')
        o.append(_t(X(hi) + 8, y + 17, lab, 13, 800, INK))
        o.append(_t(x0 - 12, y + 11, a, 12.5, 800, INK, 'end'))
        o.append(_t(x0 - 12, y + 24, s, 10, 600, INK2, 'end'))
    o.append(_t(x1, 16, '회색 막대 = 한 번에 나온 술 전체', 10.5, 700, INK3, 'end'))
    o.append('</svg>')
    return ''.join(o)


def _soft(rows):
    return [(r[0], r[1], tint(r[2], .5)) + tuple(r[3:]) for r in rows]


def block(pn):
    key = '<div class="legend">' + ''.join(f'<span><i style="background:{tint(c, .3)};box-shadow:inset 0 0 0 1.5px {c}"></i>{t}</span>' for t, c in WHO.values()) + '</div>'
    return ''.join([
        chart('통에 담는 몫', share_svg(), '증류한 술 가운데 미들컷의 비율',
              f'{pn("macallan")}의 약 16%와 "업계에서 가장 적은 편"이라는 말은 판매처(마스터 오브 몰트, 더 위스키 숍)가 옮긴 맥캘란 측 설명. 지금의 공식 사이트에는 수치가 없음. '
              '<b>비슷하거나 더 낮은 수치를 내놓은 곳도 있고</b>, 맥캘란이 가장 좁다고 뒷받침하는 독립 출처는 찾지 못함. 무엇을 전체로 잡은 비율인지는 어느 곳도 자세히 밝히지 않음. '
              '위스키 매거진은 하트가 전체의 20%가 안 되는 곳도 있다고 설명.'),
        chart('어느 도수에서 시작해 어디서 끊나', window_svg() + key, '두 번 증류하는 증류소 21가지 술, 늦게 끊는 술일수록 아래',
              '숫자는 스피릿 스틸에서 흘러나오는 술의 도수. 초류가 끝나고 담기 시작하는 도수에서 후류로 넘기는 도수까지. '
              '디퍼즈 가이드의 설명으로 초류는 약 74~75%에서 나오기 시작하고, 담기 시작하는 컷은 보통 71~72%, 후류로 넘기는 컷은 65~62%인데 증류소마다 크게 다름. 2006년 책(미사코 우도, The Scottish Whisky Distilleries)의 수치는 20년 전 값이라 지금과 다를 수 있음. '
              '스프링뱅크는 같은 책에서 68 → 63으로 달리 적힘. 끝만 알려진 곳은 토라베이그 64%, 로열 브라클라 62%, 올트모어 60~61%.'),
        '<div class="g2">' + chart('흘려보내는 초류의 시간', hbar(_soft([('라프로익', 45, MK, '메이커: 업계에서 가장 늦음'), ('크레이겔라키', 30, PR), ('로열 브라클라', 30, PR), ('벤로막', 20, VI, '약'), ('로열 로크나가', 20, PR, '약'), ('아드벡', 10, VI, '약, 2016년 무렵 방문기'), ('코츠월즈', 7, PR, '향의 에스터를 살리려 짧게')]), unit='분', lw='10.5em'),
                                   '통에 담기 전에 버티는 시간')
        + chart('하트를 받는 시간', hbar(_soft([('크레이겔라키', 5, VI, '12시간 가운데'), ('로열 브라클라', 4.5, PR, '4~4시간 반'), ('올트모어', 4, PR, '약'), ('풀트니', 3, VI, '7시간 가운데'), ('하일랜드 파크', 2.67, UD, '70%에서 시작해 시계로 끊음'), ('아란', 2, MK, '약'), ('로열 로크나가', 1.17, PR, '약 70분')]), lw='10.5em',
                                       fmt=lambda v: {4.5: '4시간 30분', 2.67: '2시간 40분', 1.17: '1시간 10분'}.get(v, f'{v}시간')),
                '미들컷이 흘러나오는 동안') + '</div>',
        '<div class="g3">' + box('앞쪽은 과일, 뒤쪽은 연기', '과일 향의 에스터는 앞쪽(72~68%쯤)에 많고, 피트의 페놀은 끓는점이 높아 <b>뒤늦게</b> 넘어옴(위스키 매거진, 데이브 브룸).')
        + box('쿨 일라와 라가불린', '같은 회사가 비슷한 피트 맥아를 쓰는 두 증류소. 65%에서 일찍 끊는 쿨 일라는 가볍고 맑은 연기, 59%까지 받는 라가불린은 무거운 연기(스카치위스키닷컴).')
        + box('한 집의 세 가지 컷', '스프링뱅크 증류소는 술마다 컷을 바꿈. 피트가 센 롱로우는 69 → 58로 늦게, 세 번 증류하는 헤이즐번은 79 → 63으로 높게.') + '</div>',
        '<p class="note">수치를 찾지 못한 곳: 글렌리벳, 글렌 그란트, 글렌파클라스, 발베니, 아벨라워, 달모어, 오반, 글렌킨치, 글렌드로낙, 킬호만, 옥토모어, 야마자키와 요이치 등 일본 증류소, 카발란, 폴 존, 김창수위스키.</p>'])


D = 'https://www.diffordsguide.com/'
SOURCES = [
    ('Whisky Science, Peat: 미사코 우도의 책(2006)에서 옮긴 아일라와 섬 증류소의 컷', 'http://whiskyscience.blogspot.com/2011/02/peat.html'),
    ('Brewer & Distiller International (2014.5): 스프링뱅크, 롱로우, 헤이즐번의 컷', 'https://www.cibd.org.uk/media/5e2hin4o/5-campbeltown.pdf'),
    ('SMWS Unfiltered (2024.6): 글렌 스코시아 매니저와 토라베이그의 컷', 'https://smws.com/unfiltered/flavour-focus-distillation-two'),
    ('The Spirits Business (2017.8): 글렌모렌지 빌 럼스덴의 컷', 'https://www.thespiritsbusiness.com/2017/08/tour-glenmorangie-distillery-in-pictures-with-dr-bill-lumsden/4'),
    ('Arran, Distillation at Lochranza: 75%에서 63.5%, 하트 약 2시간', 'https://www.arranwhisky.com/news/346-distillation-at-lochranza'),
    ('Waterford, The middle cut', 'https://waterfordwhisky.com/element/the-middle-cut'), ('St. Kilian, Cut points (2023)', 'https://www.stkiliandistillers.com/en/blogs/wissen/c-wie-cut-points'),
    ('기원 위스키 증류소, 만드는 법: 본류 10~15%', 'https://www.kione.co.kr/distillery-process-ko.php'),
    ("Difford's Guide, 글렌피딕: 미들컷은 전체의 약 15%", D + 'producers/590/glenfiddich-distillery/history'), ("Difford's Guide, 탈리스커", D + 'producers/72/talisker-distillery'),
    ("Difford's Guide, 크레이겔라키", D + 'en-au/producers/1071/craigellachie-distillery/production'), ("Difford's Guide, 오켄토션", D + 'producers/18/auchentoshan-distillery'),
    ("Difford's Guide, 글렌 기어리", D + 'producers/387/glen-garioch-distillery/production'), ("Difford's Guide, 로열 로크나가", D + 'producers/825/royal-lochnagar-distillery'),
    ("Difford's Guide, 올트모어", D + 'producers/1034/aultmore-distillery'), ("Difford's Guide, 로열 브라클라", D + 'producers/1495/royal-brackla-distillery'),
    ("Difford's Guide, 코츠월즈", D + 'producers/1320/cotswolds-distillery/whisky-production'),
    ('Whisky and Wisdom, 라가불린과 쿨 일라의 컷', 'https://www.whiskyandwisdom.com/?p=64'), ('Whisky and Wisdom, 크레이겔라키 방문', 'https://www.whiskyandwisdom.com/craigellachie-the-whisky-and-the-distillery/'),
    ('Whisky and Wisdom, 벤로막 방문', 'https://www.whiskyandwisdom.com/benromach-distillery-speysides-little-jewel/'), ('Whisky and Wisdom, 풀트니 방문', 'https://www.whiskyandwisdom.com/pulteney/'), ('Whisky and Wisdom, 아드나머칸 방문', 'https://whiskyandwisdom.com/?p=1874'),
    ('ASW Distillery, 아드벡의 초류 약 10분(방문기)', 'https://www.aswdistillery.com/crafted-with-characters/an-americans-notes-on-islay-and-its-peaty-scotch'),
    ('scotchwhisky.com (2017.10.18), 피트와 컷: 쿨 일라와 라가불린', 'https://scotchwhisky.com/magazine/ask-the-professor/16459/the-truth-about-peated-whisky-and-phenols/'),
    ('Master of Malt, 데이브 브룸의 설명: 페놀은 늦게 넘어옴', 'https://www.masterofmalt.com/blog/post/why-ppm-can-be-misleading/'), ('Whisky Magazine (2006), Foreshots and feints: 앞쪽의 에스터', 'https://www.whiskymag.com/articles/foreshots-and-feints/'),
]
