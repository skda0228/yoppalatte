"""스페이사이드 한 쪽. 지도는 speyside_maps.py, 증류소의 사실은 speyside_data.py, 위치는 speyside_places.py.
새 틀을 직접 사용(beer.py와 같은 방식). 병 열한 가지는 whisky_scot.py의 SPEY를 그대로 가져와 씀."""
import art, parts, skin
import whisky_more as wm
import speyside_maps as mp
from beer import sec, folds, fig, facts, srcs
from dom import parse
from speyside_data import F, SOURCES, WPS, EXTRA
from speyside_maps import AREA, PL, COL
from whisky_lands import w, bottles, srcs_of
from whisky_scot import SPEY

PATH = 'whisky/speyside.html'
PC = '#9A6418'
MOM, TWE = 'https://www.masterofmalt.com/', 'https://www.thewhiskyexchange.com/'
NAME = {k: n for k, n, _c in AREA}
MEM = {k: [q for q in PL if PL[q]['area'] == k] for k, _n, _c in AREA}
ST = {'on': '', 'ask': '가동 여부 미확인', 'off': '증류 멈춤', 'hi': '라벨은 하일랜드'}
LINE = {     # 지역마다 한 줄
    'dufftown': '증류소 여섯 곳이 마을을 둘러싼 곳. 피딕 강과 덜란 강이 만나는 골짜기, 남쪽 언덕 너머에 카브락. 일곱 증류소가 있던 때의 자랑이 「로마는 일곱 언덕 위에, 더프타운은 일곱 증류기 위에」.',
    'aberlour': '스페이 강이 크게 굽는 자리. 강 건너 맥캘란, 라워 강가의 아벨라워, 벤 리네스 산비탈의 두 곳.',
    'knockando': '강과 옛 철길을 따라 늘어선 다섯 곳. 언덕 위의 카듀만 조금 떨어진 자리.',
    'rothes': '반경 2 km 안에 네 곳. 증류기를 만드는 포사이스의 공방도 이 마을.',
    'elgin': '옛 도시 엘긴의 둘레. 1890년대 증류소 붐 때 남쪽 길가에 롱몬, 벤리악, 글렌 엘긴이 나란히 들어섬.',
    'forres': '서쪽 끝, 핀드혼 강 언저리. 옅은 연기의 벤로막, 새로 연 던페일, 박물관이 된 달라스 듀.',
    'keith': '아일라 강가의 옛 방앗간 마을에서 북쪽 바다 버키까지. 블렌디드에 들어가는 술이 많은 곳.',
    'livet': '밀주로 이름난 골짜기. 리벳 강과 에이번 강이 스페이 강으로 내려오는 길목.',
    'upper': '그랜타운에서 남쪽 산지까지, 강을 거슬러 오르는 넓은 땅. 증류소 사이가 수십 km.',
}


def btn(k, g='', cls='pn', at=False):
    return f'<button type="button" class="{cls}" data-pop="{k}"{f" data-g={chr(34)}{g}{chr(34)}" if g else ""}{f" data-at={chr(34)}{k}{chr(34)}" if at else ""}>{PL[k]["ko"]}</button>'


def flat_still():
    """크래건모어: 지붕이 납작하고 관이 옆구리에서 나오는 증류기."""
    cu, cop, ink = wm.CU, wm.COP, wm.INK2
    return (f'<svg class="pop-still" viewBox="0 0 240 160" role="img" aria-label="직접 그린 증류기 그림. 납작한 지붕"><ellipse cx="72" cy="104" rx="38" ry="28" fill="{cu}"/><path d="M54,84V44q0,-5 5,-5h26q5,0 5,5v40z" fill="{cu}"/>'
            f'<path d="M50,96q2,-10 12,-14" fill="none" stroke="#F0C4A0" stroke-width="4" stroke-linecap="round"/><path d="M88,54H176" stroke="{cu}" stroke-width="7" stroke-linecap="round"/><rect x="38" y="131" width="68" height="5" rx="2.5" fill="{wm.CUD}"/>'
            f'<rect x="176" y="48" width="52" height="86" rx="6" fill="#CFE2EA"/><path d="M182,54Q222,60 202,68Q182,76 202,76Q222,76 202,84Q182,92 202,92Q222,92 202,100Q182,108 202,108Q222,108 202,116" fill="none" stroke="{cop}" stroke-width="2"/>'
            f'<text x="202" y="148" font-size="11" fill="{ink}" text-anchor="middle">웜 텁</text><text x="8" y="16" font-size="11" font-weight="600" fill="{cop}">납작한 지붕, 옆구리의 관</text></svg>')


def still(kw):
    if not kw:
        return ''
    return flat_still() if kw == 'flat' else skin.svg_skin(wm.still_svg(**kw))


def pops(p):
    """증류소 쉰다섯 곳의 설명 창."""
    for k, d in PL.items():
        one, yr, own, n, cap, rows, src, kw = F[k]
        a = d['area']
        pic = f'<div class="pics">{still(kw)}{mp.locator(k)}</div>' if kw else ''
        body = (f'<div class="dlg-h" style="grid-template-columns:1fr{"" if kw else " 116px"}"><div><p class="pl">{NAME[a]}{" · " + ST[d["st"]] if d["st"] != "on" else ""}</p><h3>{d["ko"]}</h3><p class="en" lang="en">{d["en"]}</p><p class="ln">{one}</p></div>{"" if kw else mp.locator(k)}</div>{pic}'
                '<dl class="kv">' + ''.join(f'<div><dt>{x}</dt><dd>{y}</dd></div>' for x, y in rows) + '</dl>'
                f'<p class="src-n">{f"생산 능력은 한 해 {float(cap) * 100:,.0f}만 L(순수 알코올). " if cap.replace(".", "").isdigit() and not any("만 L" in y for _x, y in rows) else ""}출처: {src}.{" 그림은 직접 그린 것으로 실제 설비와 다를 수 있음." if kw else ""}</p>'
                f'<p><a class="go" href="#a-{a}">{NAME[a]} 확대 지도로</a></p>')
        assert p.pop(body, k) == k, k


# ── 1. 전체 지도 ─────────────────────────────────────────
def overview():
    li = ''.join(f'<li><i style="background:{c};width:13px;height:13px;margin:5px 5px 0"></i><span><a href="#a-{k}">{n}</a> <small style="display:inline">{len(MEM[k])}곳</small></span></li>' for k, n, c in AREA)
    return (f'<div class="mapwrap side" style="margin-top:26px"><div>{mp.overview().svg()}</div><div><ol class="nl solo ar-l">{li}</ol>{KEY}</div></div>'
            '<p class="memo">강과 해안은 단순화. 북쪽 바다는 모레이&nbsp;만.</p>')


KEY = ('<p class="key" style="margin-top:18px"><span><svg width="13" height="13" viewBox="0 0 14 14" aria-hidden="true"><circle cx="7" cy="7" r="6" fill="#7B736C"/></svg>협회 지도에 있는 50곳</span>'
       '<span><svg width="13" height="13" viewBox="0 0 14 14" aria-hidden="true"><circle cx="7" cy="7" r="5.5" fill="#fff" stroke="#7B736C" stroke-width="1.6"/><path d="M7,1.5a5.5,5.5 0 0 1 0,11z" fill="#7B736C"/></svg>협회 지도에 없는 3곳</span>'
       '<span><svg width="13" height="13" viewBox="0 0 14 14" aria-hidden="true"><circle cx="7" cy="7" r="5.5" fill="#fff" stroke="#7B736C" stroke-width="1.6"/></svg>증류를 멈춘 2곳</span></p>')


# ── 2. 지역별 확대 지도 ───────────────────────────────────
def areas():
    o = ''
    for i, (k, n, c) in enumerate(AREA):
        li = ''.join(f'<li><button type="button" class="dl" data-pop="{q}" data-g="{k}" data-at="{q}"><b>{PL[q]["ko"]}</b><small>{F[q][0]}{" (" + ST[PL[q]["st"]] + ")" if PL[q]["st"] != "on" else ""}</small></button></li>' for q in MEM[k])
        o += (f'<details class="fold area" id="a-{k}" style="--ac:{c}"{" open" if i == 0 else ""}><summary><b>{n} <small>{len(MEM[k])}곳</small></b><span>{", ".join(PL[q]["ko"] for q in MEM[k])}</span></summary>'
              f'<div class="in"><p>{LINE[k]}</p><div class="mapwrap side"><div>{mp.area_map(k).svg()}</div><ul class="dls">{li}</ul></div></div></details>')
    return folds(o)


# ── 3. 경계 ──────────────────────────────────────────────
def law():
    t = facts([('법이 정한 범위', '아홉 구역', '모레이 지방정부의 여덟 구역과 스페이 강 상류'),
               ('하일랜드와의 관계', '하일랜드 안의 스페이사이드', '법의 하일랜드 안에 든 땅이라 라벨에 어느 쪽이든 골라 쓸 수 있음'),
               ('하일랜드를 고른 술', '녹듀, 달위니, 글렌파클라스', '법의 경계 안쪽이지만 라벨이나 회사 소개에는 하일랜드'),
               ('이름의 조건', '증류한 곳', '이곳에서 증류해야 쓸 수 있는 이름. 맛의 기준은 없음')])
    return (f'<div class="mapwrap side" style="margin-top:26px"><div>{mp.region().svg()}<p class="memo">점은 증류소 55곳. 색은 위 지도와 같음</p></div><div class="f1">{t}</div></div>')


# ── 4. 까닭 ──────────────────────────────────────────────
def why(p):
    B = lambda *ks: '<div class="chips">' + ''.join(btn(k, cls='chip') for k in ks) + '</div>'
    its = [
        ('물', '샘', '#7FA9C4', '강과 샘이 촘촘한 산기슭', '당을 뽑고 증기를 식히는 데 많은 물이 드는 일. 스페이 강과 그 지류가 흐르고 샘이 많은 이곳에서는 증류소마다 제 물을 하나씩 가질 수 있었음.',
         [('제 샘', '글렌리벳의 조시스 웰, 글렌피딕의 로비 두, 토민톨의 밸런트루언'), ('물의 성질', '녹은 광물질이 스코틀랜드에서 가장 적은 편이라는 설명')], ('glenlivet', 'glenfiddich', 'tomintoul', 'miltonduff'), '각 증류소의 창에 적은 자료, 위키백과'),
        ('보리', '몰트', '#D9B25A', '보리밭 곁의 마른 바닷가', '모레이 만을 낀 낮은 땅은 스코틀랜드치고 따뜻하고 마른 곳. 보리밭이 바로 곁이라 증류소에 알맞은 땅.',
         [('지금', '대부분은 몰팅 회사에서 맥아를 사 옴'), ('제 손으로', '발린달록은 영지에서 기른 보리만, 던페일은 이웃 영지의 보리를 씀. 바닥에서 직접 싹 틔우는 곳은 발베니, 벤리악, 던페일')], ('ballindalloch', 'dunphail', 'balvenie', 'benriach'), '모레이 스페이사이드 관광청, 위스키 매거진, 위키백과가 옮긴 BBC'),
        ('밀주', '밀주', '#8E7B62', '세관의 눈을 피한 골짜기', '물과 보리가 있고 길은 험해 숨어서 빚기 좋은 곳. 19세기 초 글렌리벳에는 많게는 200대, 카브락에는 100대가 넘는 밀주 증류기.',
         [('신호', '카듀의 헬렌 커밍은 세무 관리가 오면 농장에 붉은 깃발을 올림. 카브락에서는 돌을 두드려 알림'), ('임금의 술', '이름이 널리 퍼져 1822년 에든버러에 온 조지 4세가 아직 불법이던 글렌리벳을 찾음')], ('glenlivet', 'cabrach', 'cardhu', 'balmenach'), '글렌리벳 영지, 스카치위스키닷컴, 디아지오, 내셔널 트러스트 포 스코틀랜드'),
        ('1823년 법', '법률', '#A8741A', '밀주에서 면허로', '1823년 소비세법이 면허료를 10파운드로 낮추고, 세금을 물기 전에 술을 창고에 재워 둘 수 있게 함. 숨어서 빚는 것보다 면허를 받는 편이 나아짐.',
         [('이듬해', '더 글렌리벳, 맥캘란, 카듀, 밀튼더프, 발메나크까지 한 해에 다섯 곳이 면허를 받음'), ('위협', '먼저 돌아선 글렌리벳의 조지 스미스는 밀주꾼들의 위협에 권총 두 자루를 차고 다님')], ('glenlivet', 'macallan', 'cardhu', 'miltonduff', 'balmenach'), 'SMWS, 모레이 스페이사이드 관광청, 더 글렌리벳, 위스키피디아'),
        ('철도', '철도', '#7A8C93', '1863년, 강을 따라 놓인 철길', '그때까지 산골의 술은 언덕을 넘어 날라야 했음. 1863년 7월 스페이 강을 따라 철길이 놓이자 석탄과 보리가 들어오고 술통이 도시로 나감.',
         [('첫 선로', '1869년 크래건모어가 전용 선로를 두고 지은 첫 증류소. 1887년에는 300통을 실은 위스키 특별 열차가 애버딘으로'), ('그 뒤', '1971년 화물까지 끝나고, 지금은 강을 따라 걷는 길 스페이사이드 웨이')], ('cragganmore', 'tamdhu', 'dalmunach'), '위키백과(스트래스스페이 철도), 캔모어, 디아지오 말츠닷컴'),
        ('블렌더', '블렌딩', '#B07A45', '섞을 몰트를 찾던 회사들', '그레인과 섞은 블렌디드가 세계에 팔리자 회사들이 섬세한 이곳의 몰트를 찾음. 1890년대 십 년에만 이 지도의 55곳 가운데 18곳이 들어섬.',
         [('사들인 집', '존 워커 앤드 선즈가 1893년 카듀를, 1923년 몰트락을'), ('무너짐', '1898년 블렌딩 회사 패티슨이 파산하자 붐도 끝. 그해에 세운 벤리악은 두 해 만에 멈춤'), ('지금도', '링크우드의 90%, 달유인의 98%는 블렌디드로')], ('cardhu', 'mortlach', 'benriach', 'glenelgin', 'glenfarclas'), '위스키피디아, SMWS, 벤리악, 스피리츠 비즈니스, 위스키닷컴'),
    ]
    o = ''
    for n, pic, c, h, t, rows, ks, src in its:
        g = art.picto(pic, c) if pic not in PICS else PICS[pic]
        pid = p.pop(f'<div class="dlg-h">{skin.COPY}<div><h3>{n}</h3><p class="ln">{h}</p></div></div><p>{t}</p><dl class="kv">' + ''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a, b in rows) + f'</dl>{B(*ks)}<p class="src-n">출처: {src}.</p>', 'why-' + {'물': 'water', '보리': 'barley', '밀주': 'smuggling', '1823년 법': 'act', '철도': 'railway', '블렌더': 'blenders'}[n])
        o += f'<button type="button" class="card" data-pop="{pid}" data-at="{pid}">{g}<div><h3>{n}</h3><p>{h}</p></div></button>'
    tl = [('1822', '조지 4세가 에든버러에서 아직 밀주이던 글렌리벳을 찾음'), ('1824', '법이 바뀐 이듬해, 조지 스미스가 글렌리벳 골짜기의 첫 면허'), ('1863', '스트래스스페이 철도 개통. 더프타운에서 애버네시까지'), ('1884', '「더 글렌리벳」이라는 이름을 한 집만 쓰기로 합의'),
          ('1889', '달유인의 새 굴뚝. 건축가 찰스 도이그가 그린 파고다 지붕의 시작'), ('1898', '블렌딩 회사 패티슨의 파산으로 증류소 붐이 끝남'), ('1963', '글렌피딕이 싱글 몰트를 세계에 팔기 시작'), ('2018', '맥캘란이 물결 지붕의 새 증류소로 옮김')]
    li = ''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a, b in tl)
    return f'<div class="cards k3">{o}</div>' + folds(p.fold('연표', '밀주의 골짜기에서 싱글 몰트의 고장까지', f'<dl class="kv">{li}</dl>'))


PICS = {
    '밀주': '<svg class="pic" viewBox="0 0 80 80" aria-hidden="true"><rect width="80" height="80" fill="#E4E8E6"/><circle cx="60" cy="18" r="8" fill="#F8EFD2"/><path d="M0,46Q20,26 40,42T80,38V80H0z" fill="#B9C4B2"/><path d="M0,60Q24,48 46,58T80,56V80H0z" fill="#94A58B"/><path d="M22,64V48l12,-9l12,9v16z" fill="#CDBFA8"/><path d="M19,49l15,-12l15,12z" fill="#8E7B62"/><rect x="30" y="53" width="8" height="11" fill="#6B5B4A"/><path d="M40,36q-3,-7 3,-11t0,-11" fill="none" stroke="#fff" stroke-width="3.4" stroke-linecap="round"/></svg>',
    '철도': '<svg class="pic" viewBox="0 0 80 80" aria-hidden="true"><rect width="80" height="80" fill="#E3EBEC"/><path d="M0,44Q26,30 52,42T80,40V80H0z" fill="#C5D1C0"/><path d="M0,66h80" stroke="#8A7B68" stroke-width="3"/><path d="M6,70h6m8,0h6m8,0h6m8,0h6m8,0h6" stroke="#8A7B68" stroke-width="3"/><rect x="10" y="42" width="28" height="18" rx="4" fill="#6E8793"/><rect x="29" y="33" width="13" height="27" rx="2" fill="#587080"/><rect x="32" y="37" width="7" height="8" fill="#EAF2F4"/><rect x="14" y="33" width="6" height="10" fill="#587080"/><path d="M17,30q-3,-8 6,-10q8,-2 8,-9" fill="none" stroke="#fff" stroke-width="4" stroke-linecap="round"/><rect x="46" y="54" width="28" height="6" rx="1" fill="#A58C6C"/><circle cx="53" cy="48" r="6" fill="#C08F58"/><circle cx="66" cy="48" r="6" fill="#C08F58"/><g fill="#4C5B63"><circle cx="17" cy="62" r="4"/><circle cx="29" cy="62" r="4"/><circle cx="39" cy="62" r="4"/><circle cx="52" cy="62" r="4"/><circle cx="68" cy="62" r="4"/></g></svg>',
}

# ── 5. 장치 ──────────────────────────────────────────────
WORM = ['mortlach', 'cabrach', 'craigellachie', 'benrinnes', 'speyburn', 'glenelgin', 'knockdhu', 'ballindalloch', 'cragganmore', 'balmenach', 'dalwhinnie']
PURI = ['glengrant', 'glenspey', 'glenlossie', 'strathmill', 'tormore']
FIRE = ['glenfarclas', 'glenfiddich', 'dunphail', 'cabrach']
FLOOR = ['balvenie', 'benriach', 'dunphail']


def floor_svg():
    g = ''.join(f'<ellipse cx="{30 + (i * 37 + j * 13) % 180}" cy="{104 + j * 9}" rx="3.6" ry="2" fill="#B98A3A" opacity=".7"/>' for i in range(9) for j in range(4))
    return (f'<svg class="pop-still" viewBox="0 0 240 160" role="img" aria-label="직접 그린 플로어 몰팅 그림"><path d="M14,96L52,84H200L228,96V136H14z" fill="#E6C985"/>{g}<path d="M20,28h200v56H20z" fill="#F5EFE4"/><g fill="#CFE2EA"><rect x="44" y="40" width="26" height="26" rx="3"/><rect x="107" y="40" width="26" height="26" rx="3"/><rect x="170" y="40" width="26" height="26" rx="3"/></g>'
            '<path d="M150,62L122,116" stroke="#8E6B45" stroke-width="4.5" stroke-linecap="round"/><path d="M126,108l12,8l-14,14l-14,-8z" fill="#B98A5E"/></svg>')


def gear(p):
    its = [('worm', '웜 텁', WORM, still(dict(neck='mid', worm=True)), '구리에 덜 닿아 묵직한 술', '찬물을 채운 큰 통에 뱀처럼 감은 구리관(웜)을 담가 증기를 식히는 옛 방식. 구리는 황 냄새를 붙잡아 줄이는데, 이 관에서는 구리에 닿는 시간이 짧아 황과 고기 같은 결이 남음.', '요즘은 대부분 가는 관 다발로 구리에 많이 닿게 해 깨끗한 술을 냄. 그래도 열한 곳은 웜 텁을 지킴. 글렌 엘긴처럼 긴 발효로 과일 향을 함께 얻는 곳도 있음.'),
           ('purifier', '정류기', PURI, still(dict(neck='tall', purifier=True)), '무거운 증기를 되돌려 가벼운 술', '증류기에서 나오는 관 중간에 붙인 작은 냉각 장치(퓨리파이어). 무거운 증기가 먼저 물방울이 되어 솥으로 되돌아가고, 가볍고 맑은 술만 넘어감.', '글렌 그란트는 물로 식히는 정류기, 스트라스밀은 스피릿 스틸에만.'),
           ('direct', '직화', FIRE, still(dict(neck='mid', big=True, fire=True)), '솥 바닥을 불로 데워 힘 있는 술', '증기관 대신 불꽃으로 솥 바닥을 달구는 옛 방식. 글렌파클라스는 1980년대 초 한 대를 간접 가열로 바꿔 보았지만 술의 힘이 빠져 곧 되돌림.', '글렌피딕은 옛 증류동의 스피릿 스틸, 카브락은 세 대 가운데 한 대만.'),
           ('floor', '플로어 몰팅', FLOOR, floor_svg(), '사람 손으로 보리에 싹 틔움', '물에 불린 보리를 돌바닥에 펴고 사람이 뒤집으며 싹을 틔우는 옛 방식. 손이 많이 들어 지금은 대부분 몰팅 회사의 큰 기계로.', '던페일은 맥아 전부, 발베니는 일부, 벤리악은 한 해 여덟 주쯤.')]
    o = ''
    for i, n, ks, pic, line, t, m in its:
        pid = p.pop(f'<div class="dlg-h" style="grid-template-columns:1fr"><div><h3>{n}</h3><p class="ln">{line}</p></div></div><div class="pics">{pic}</div><p>{t}</p><p>{m}</p><div class="chips">' + ''.join(btn(k, cls='chip') for k in ks) + f'</div><p class="src-n">증류소 이름을 누르면 그곳의 설명과 출처.</p>', 'gear-' + i)
        o += f'<li><button type="button" class="gr" data-pop="{pid}" data-at="{pid}" data-g="gear">{pic}<b>{n} <small>{len(ks)}곳</small></b><span>{line}</span></button></li>'
    # 2.81번
    c1, c2, c3 = '#C98A5B', '#B4552F', '#7F8E5A'
    m281 = (parts.fork(('워시 스틸 1, 2', '증류기', c1, '여기서 나온 술을 앞과 뒤로 나눔'), [('스피릿 스틸 2', '증류기', c1, '앞의 80%', '보통의 두 번 증류'), ('스피릿 스틸 1, 위 위치', '증류기', c2, '뒤의 약한 20%', '세 번 되풀이해 끓여 마지막 가운데만')])
            + parts.stages([('워시 스틸 3', '증류기', c3, '나머지 한 대', ''), ('스피릿 스틸 3', '증류기', c3, '둘이 한 짝', '보통의 두 번 증류')]).replace('class="stages"', 'class="stages duo"')
            + '<p class="memo">세 줄기를 합쳐 회사가 셈한 숫자가 2.81번. 술 한 방울이 2.81번을 지난다는 뜻은 아님. 자료: 디아지오 바 아카데미, 위스키피디아, 마스터 오브 몰트.</p>')
    cut = parts.spanbars([('크레이겔라키', '', 63, 72, '#B4552F', '72% → 약 63%'), ('벤로막', '', 60.8, 74, '#4C6FA8', '74% → 60.8%'), ('탐나불린', '', 60, 75, '#3F8A62', '75% → 60%'), ('카브락', '', 65, 75, '#B4552F', '75% → 65%')], 55, 80, (55, 60, 65, 70, 75), '%', aria='증류소마다 통에 담는 술의 도수 구간')
    cut += '<p class="memo">나오는 술의 도수가 점점 내려가므로 오른쪽에서 왼쪽으로 진행. 원리는 <a href="index.html#cuts">위스키의 미들컷</a>.</p>'
    v = sorted(((float(f[4]), k) for k, f in F.items() if f[4].replace('.', '').isdigit()), key=lambda x: -x[0])
    show = v[:10] + v[-3:]
    li = ''.join(f'<li><span class="hb-l">{PL[k]["ko"]}</span><span class="hb-t"><i style="width:{100 * x / v[0][0]:.1f}%;background:{art.soften(COL[PL[k]["area"]])}"></i></span><span class="hb-v">{x:g}</span></li>' for x, k in show)
    cap = f'<ul class="hb" style="--lw:7em">{li}</ul><p class="memo">한 해에 만들 수 있는 순수 알코올, 단위 백만 L. 가장 큰 열 곳과 가장 작은 세 곳. 순서는 대략.</p>'
    return (f'<ul class="mk" style="margin-top:26px">{o}</ul>' + folds(p.fold('몰트락의 2.81번', '세 줄기로 나누어 끓이는 술', m281, 'm281'), p.fold('통에 담는 구간, 미들컷', '어디서 시작해 어디서 끊나', cut), p.fold('증류소의 크기', '2,100만 L부터 10만 L까지', cap)))


# ── 6. 병 ────────────────────────────────────────────────
WPU = 'https://scotchwhisky.com/whiskypedia/'
NEW = {
    'tamdhu': w('탐듀 12년', 'Tamdhu 12', '노칸두 · 싱글 몰트', ('이야기', '버번 통을 섞지 않고 셰리 통만 쓰니 과일과 꿀 맛이 앞에 섬'), ('맛', '향기로운 과일에 꿀과 사과'), ('통', '<b>올로로소 셰리</b>로 길들인 오크통만'), ('도수', '12년, 43%'), src=[TWE + 'p/51196/tamdhu-12-year-old', 'https://whiskymag.com/articles/tamdhu-releases-new-15-year-old-single-malt/']),
    'glenrothes': w('글렌로시스 15년', 'The Glenrothes 15', '로시스 · 싱글 몰트', ('이야기', '블렌디드 커티 삭의 바탕이던 몰트. 섬세한 술에 셰리 통이 오렌지와 향신료를 입힘'), ('맛', '설탕에 절인 오렌지, 굽는 향신료'), ('통', '셰리로 길들인 유럽 오크'), ('도수', '15년, 43%'), src=['https://whiskymag.com/articles/the-glenrothes-adds-15-year-old-single-malt-to-core-collection/']),
    'glenallachie': w('글렌알라키 12년', 'The GlenAllachie 12', '아벨라워 · 싱글 몰트', ('이야기', '보통의 두 배가 넘는 약 160시간의 발효가 과일 향을 키움'), ('맛', '마지팬, 과수원 과일'), ('도수', '12년, 46%'), src=['https://theglenallachie.com/our-whisky/core-collection/', MOM + 'blog/post/how-glenallachie-makes-whisky/']),
    'benriach': w('벤리악 오리지널 텐', 'Benriach The Original Ten', '엘긴 남쪽 · 싱글 몰트', ('이야기', '세 가지 통을 섞어 과일 향을 겹겹이. 연기 나는 짝은 스모키 트웰브'), ('통', '버번 통, 셰리 통, 새 오크'), ('도수', '10년, 43%'), src=['https://www.thespiritsbusiness.com/2020/09/benriach-unveils-new-core-whisky-range-and-redesign/']),
    'longmorn': w('롱몬 18년', 'Longmorn 18', '엘긴 남쪽 · 싱글 몰트', ('이야기', '시바스 리갈에 들어가던 몰트. 1993년 15년으로 처음 제 이름을 달았고, 이 18년은 2024년 물을 타지 않고 낸 새 병. 크림 같은 토피 맛'), ('통', '미국 오크 버번 통'), ('도수', '18년, <b>57.6%</b>'), src=['https://whiskyadvocate.com/Longmorn-Releases-Two-Bottlings-With-a-Hint-of-More-to-Come', 'https://whiskymag.com/articles/longmorn-unveils-two-new-single-malts/']),
    'tamnavulin': w('탐나불린 더블 캐스크', 'Tamnavulin Double Cask', '리벳 골짜기 · 싱글 몰트', ('이야기', '가볍고 맑은 술을 셰리 통에서 마무리한 단맛. 2022년 260만 병, 스웨덴에서 가장 많이 팔리는 싱글 몰트'), ('통', '미국 오크에서 익힌 뒤 셰리 통에서 마무리'), ('도수', '연수 없음, 40%'), src=[MOM + 'blog/post/tamnavulin-at-60-the-single-malt-people-actually-drink/']),
    'tormore': w('토모어 12년', 'Tormore 12', '크롬데일 · 싱글 몰트', ('이야기', '오래 블렌디드에 들어가던 술. 새 주인 엘릭서가 2026년에 낸 첫 정규 병. 정류기의 가벼운 술로 복숭아 타르트 같은 맛을 노림'), ('도수', '12년, 46%'), src=['https://whiskymag.com/articles/tormore-the-pearl-of-speyside-shines-with-core-range-launch/']),
    'cardhu': w('카듀 12년', 'Cardhu 12', '노칸두 · 싱글 몰트', ('이야기', '날씬하고 키 큰 증류기로 천천히 끓인 부드러운 술. 조니 워커의 몰트'), ('맛', '꿀'), ('도수', '12년, 40%'), src=['https://www.diffordsguide.com/beer-wine-spirits/355/cardhu-12-year-old', 'https://www.malts.com/en/cardhu']),
    'dufftown': w('싱글톤 오브 더프타운 12년', 'The Singleton of Dufftown 12', '더프타운 · 싱글 몰트', ('이야기', '영국과 유럽에서 파는 「싱글톤」. 같은 이름이라도 미국의 싱글톤은 글렌둘란'), ('맛', '구운 헤이즐넛, 구운 사과, 흑설탕'), ('도수', '12년, 40%'), src=['https://www.malts.com/en/products/the-singleton-of-dufftown-12-year-old-single-malt-scotch-whisky-70cl']),
    'aultmore': w('올트모어 12년', 'Aultmore 12', '키스 · 싱글 몰트', ('이야기', '통의 맛에 가려지지 않게 이미 쓴 통에 담아 풀 내음을 살림'), ('맛', '아삭한 사과, 싱싱한 허브'), ('통', '다시 채운 통'), ('도수', '12년, 46%'), src=['https://shop.dewars.com/products/aultmore-12-70cl']),
    'speyburn': w('스페이번 10년', 'Speyburn 10', '로시스 · 싱글 몰트', ('이야기', '구리에 덜 닿는 웜 텁이 몸집을 더하지만 가볍고 매끄러운 편'), ('통', '버번 통과 셰리 통'), ('도수', '10년, 40%'), src=['https://www.speyburn.com/our-whisky', MOM + 'blog/?p=52588']),
    'ancnoc': w('아녹 12년', 'anCnoc 12', '녹 · 싱글 몰트', ('이야기', '녹듀 증류소의 술. 노칸두와 헷갈리지 않게 이름을 바꾸고, 라벨에는 하일랜드라 적음'), ('맛', '가볍고 과일 향'), ('도수', '12년, 40%'), src=['https://www.ancnoc.com/our-distillery/the-ancnoc-way', TWE + 'b/40/ancnoc-single-malt-scotch-whisky']),
    'mortlach': w('몰트락 16년 디스틸러스 드램', "Mortlach 16 Distiller's Dram", '더프타운 · 싱글 몰트', ('이야기', '별명은 「더프타운의 야수」. <b>2.81번</b> 증류하고 구리에 덜 닿는 웜 텁으로 식혀 고기 같은 결'), ('도수', '16년, 43.4%'), src=['https://www.diageobaracademy.com/en-zz/home/our-brands/mortlach', 'https://www.pastemagazine.com/drink/whiskey/mortlach-scotch-review-tasting-12-16-20-year-flavors-price']),
    'craigellachie': w('크레이겔라키 13년', 'Craigellachie 13', '크레이겔라키 · 싱글 몰트', ('이야기', '다른 집이 지우려는 황 냄새를 자랑으로 삼는 술. 구리에 덜 닿는 웜 텁이 황을 남김'), ('맛', '진한 파인애플과 황'), ('통', '대부분 버번 통'), ('도수', '13년, 46%'), src=['https://www.craigellachie.com/faq/', 'https://www.diffordsguide.com/producers/1071/craigellachie-distillery']),
    'cragganmore': w('크래건모어 12년', 'Cragganmore 12', '발린달록 · 싱글 몰트', ('이야기', '납작한 지붕의 증류기가 증기를 되돌리고 웜 텁이 무게를 남겨, 꽃 같은 단맛 아래 진한 결'), ('맛', '꽃 같은 단맛, 백단향, 옅은 연기'), ('도수', '12년, 40%'), src=['https://www.malts.com/en/products/cragganmore-12-year-old-single-malt-scotch-whisky-70cl']),
    'benromach': w('벤로막 10년', 'Benromach 10', '포레스 · 싱글 몰트', ('이야기', '옅은 피트를 쓰던 옛 스페이사이드의 맛을 10~12 ppm의 맥아로 되살림'), ('맛', '옅은 연기가 스민 과일'), ('통', '처음 채우는 셰리 통과 버번 통만'), ('도수', '10년, 43%'), src=['https://www.benromach.com/whisky/aged-10-years']),
}
OLD = dict(zip(('mac-sherry', 'mac-double', 'mac-triple', 'fid12', 'fid15', 'bal12', 'bal14', 'livet12', 'grant12', 'farclas', 'abunadh'), SPEY))
SHELF = [('셰리 통이 앞서는 병', ['mac-sherry', 'mac-double', 'abunadh', 'farclas', 'tamdhu', 'glenrothes']),
         ('버번 통과 여러 통을 섞은 병', ['fid12', 'fid15', 'bal12', 'bal14', 'mac-triple', 'livet12', 'benriach', 'longmorn', 'tamnavulin', 'glenallachie']),
         ('가볍고 섬세한 병', ['grant12', 'cardhu', 'dufftown', 'aultmore', 'tormore', 'speyburn', 'ancnoc']),
         ('묵직하거나 연기가 스민 병', ['mortlach', 'craigellachie', 'cragganmore', 'benromach'])]
ALLB = {**OLD, **NEW}
assert sorted(k for _t, ks in SHELF for k in ks) == sorted(ALLB)


def shelves(p):
    import re
    o = ''
    for t, ks in SHELF:
        items = []
        for k in ks:
            it = dict(ALLB[k])
            it['name'] = re.sub(r'</?button[^>]*>', '', it['name'])
            it['kind'] = it['kind'] or PC
            items.append(it)
        node = parse(bottles(items)).find('.wis')
        o += p.shelf(node).replace('<span>병을 누르면 설명</span>', f'<h3 class="sub">{t}</h3>')
    return o


# ── 7. 표 ────────────────────────────────────────────────
def table(p):
    tr = ''
    for k, n, c in AREA:
        for q in MEM[k]:
            f = F[q]
            tr += f'<tr><th scope="row">{btn(q, "all")}</th><td class="n"><span class="sw" style="background:{c}"></span>{n}</td><td class="n">{f[1]}</td><td>{f[2]}</td><td class="n">{f[3]}</td><td class="n">{f[4]}</td><td>{ST[PL[q]["st"]]}</td></tr>'
    t = ('<div class="tbl wide55"><table><thead><tr><th>증류소</th><th>지역</th><th>세운 해</th><th>주인</th><th>증류기</th><th>백만 L</th><th>비고</th></tr></thead><tbody>' + tr + '</tbody></table></div>')
    own = {}
    for k in PL:
        if PL[k]['st'] != 'off':
            own[F[k][2]] = own.get(F[k][2], 0) + 1
    top = sorted(own.items(), key=lambda x: -x[1])[:4]
    own_t = ', '.join(f'{a} {b}곳' for a, b in top)
    return folds(p.fold('55곳을 한 표로', '세운 해, 주인, 증류기, 생산 능력. 이름을 누르면 설명', t + f'<p class="memo">주인별로는 {own_t}. 백만 L는 한 해 순수 알코올 생산 능력. 자료마다 크게 다르면 엇갈림. 글렌 스페이와 스트라스밀은 협회의 2026년 4월 지도에서 빠져 가동 여부 미확인.</p>'))


CSS = '''
.dlg-h>svg.pop-loc{width:116px;height:auto}
.spm{user-select:none}.spm .h{paint-order:stroke;stroke:#FBF6EA;stroke-opacity:.9;stroke-width:3.2px;stroke-linejoin:round}
.spm [role=button],.spm a{cursor:pointer;text-decoration:none}
.spm [role=button]:hover .lb,.spm a:hover .lb{stroke-width:2.2}
.spm [role=button]:focus-visible,.spm a:focus-visible{outline:none}
.spm [role=button]:focus-visible .lb,.spm a:focus-visible .lb{stroke:var(--ink);stroke-width:2.6}
.area>summary b::before{content:"";display:inline-block;width:12px;height:12px;margin-right:9px;border-radius:50%;background:var(--ac)}
.area .mapwrap{margin-top:16px}
.dls{display:grid;align-content:start}
.dl{display:block;width:100%;min-height:52px;padding:8px 2px;border-top:1px solid var(--line)}
.dls li:first-child .dl{border-top:0}
.dl b{display:block;font-size:var(--t2);line-height:1.45}
.dl small{display:block;line-height:1.45;color:var(--ink2)}
.dl:hover b{color:var(--pc)}
.f1 .facts{grid-template-columns:1fr;margin-top:0;gap:18px}
.gr{display:block;width:100%;text-align:left;border-radius:12px}
.gr b{display:block;font-size:var(--t3);line-height:1.45}
.gr span{display:block;margin-top:3px;font-size:var(--t1);line-height:1.6;color:var(--ink2)}
.gr svg{max-width:210px!important}
.gr:hover b{color:var(--pc)}
.chip{cursor:pointer}.chip:hover{background:var(--tint2)}
.shelf-h .sub{font-size:var(--t3)!important;color:var(--ink)}
@media (max-width:899px){.ar-l{display:none}.ar-l+.key{margin-top:0!important}}
.ukw{min-width:0}.ukw .ukm{display:block;width:100%;max-width:460px;margin:8px auto 0}
.ukm a:hover path,.ukm a:focus-visible path{filter:brightness(.97)}
.wide55 table{min-width:720px}
.fork .pic,.stages .pic{background:none}
@media (max-width:640px){.f1 .facts{grid-template-columns:1fr 1fr}.f1 .facts p{font-size:var(--t1)}}
'''


def build():
    p = skin.Page(PATH, '<html></html>')
    p.pc = PC
    pops(p)
    on = sum(d['st'] == 'on' for d in PL.values())
    assert (len(PL), on) == (55, 50) and sum(1889 < int(f[1]) < 1900 for f in F.values() if f[1].isdigit()) == 18, 'speyside 수'
    nb = len(ALLB)
    body = mp.base()
    body += f'<section class="sec ukw" id="uk"><h2>영국 지도에서 찾기</h2><p class="lead">스코틀랜드 북동쪽, 스페이 강이 흐르는 땅.</p>{mp.uk()}</section>'
    body += sec('map', '한눈에 보는 지도', overview(), '산에서 북쪽 바다로 흐르는 스페이 강과 지류를 따라 증류소가 모인 자리가 아홉 군데.')
    body += sec('areas', '지역별 확대 지도', areas(), '지역을 누르면 지도와 증류소마다의 이야기.')
    body += sec('law', '어디까지가 스페이사이드인가', law(), '강의 이름을 땄지만 법이 정한 경계는 강보다 넓음. 스페이 강가가 아닌 포레스와 엘긴, 바닷가의 버키까지 스페이사이드. 그 전에는 골짜기 이름이 그랬음. 1884년 합의로 열 증류소가 이름 뒤에 글렌리벳을 붙일 권리를 얻고 1980년대에는 스물여덟 곳까지 늘어, 글렌리벳은 스코틀랜드에서 <b>가장 긴 골짜기</b>라는 농담이 생김.')
    body += sec('why', '왜 이곳에 모였나', why(p), '한 가지 까닭이 아니라 물, 보리, 밀주, 법, 철도, 블렌더가 차례로 겹친 결과. 카드를 누르면 자세히.')
    body += sec('gear', '증류소마다 다른 장치', gear(p), '「부드럽고 과일 향 많은 스페이사이드」는 절반의 이야기. 식히고 데우는 장치에 따라 가벼운 술부터 고기 같은 술까지.')
    body += sec('bottles', f'대표 병 {nb}가지', shelves(p), '앞의 장치와 통이 맛으로 나타난 결과. 맛의 결에 따라 네 줄.')
    body += sec('all', '증류소 전체 표', table(p))
    seen, src = set(), []
    for t, u in SOURCES + [(f'위스키피디아, {PL[k]["ko"]}', u) for k, u in WPS.items()] + EXTRA + srcs_of(list(ALLB.values())):
        if u not in seen:
            seen.add(u)
            src.append((t, u))
    body += srcs(p, src, '<p>협회와 법령, 메이커의 자료를 우선. 그 밖은 전문지와 데이터베이스. 맛 표현은 대부분 만든 회사의 말. 열어 읽은 날은 2026년 12월 22일.</p>'
                 '<p>지도 자료: Contains OS data © Crown copyright and database right 2026. Contains National Statistics data © Crown copyright and database right. Open Government Licence v3.0으로 이용. 강, 호수, 마을, 해안은 단순화해 새로 그림. 첫머리의 영국 지도는 Natural Earth(퍼블릭 도메인). 두 도시까지의 거리는 좌표로 셈한 직선거리.</p>')
    toc = [('#uk', '영국 지도'), ('#map', '전체 지도'), ('#areas', '지역별 지도'), ('#law', '법의 경계'), ('#why', '모인 까닭'), ('#gear', '장치'), ('#bottles', '대표 병'), ('#all', '전체 표'), ('#sources', '출처')]
    fc = [('50<small>곳</small>', '스카치 위스키 협회 지도의 스페이사이드 증류소(2026.4)'), ('32<small>%</small>', '그 지도의 스코틀랜드 증류소 가운데 몫'), ('1824<small>년</small>', '글렌리벳 골짜기의 첫 면허'), (f'{len(WORM)}<small>곳</small>', '옛 방식 웜 텁으로 식히는 증류소')]
    return skin.page(p, title='스페이사이드, 지도로 보는 증류소 55곳 | 위스키의 풍미', h1='<small>강 하나에 증류소 쉰 곳</small> 스페이사이드',
                     search='스페이사이드 위스키 지도. 스페이 강을 따라 더프타운, 크레이겔라키, 로시스, 엘긴, 포레스, 키스, 글렌리벳, 스페이 상류의 아홉 지역 확대 지도와 증류소 55곳의 세운 해, 주인, 증류기, 웜 텁, 정류기, 직화, 대표 병 ' + f'{nb}가지. 맥캘란, 글렌피딕, 발베니, 글렌리벳, 몰트락, 글렌파클라스, 아벨라워, 크레이겔라키, 벤로막.',
                     sub='스코틀랜드 북동쪽. 더프타운까지 직선으로 에든버러에서 약 165&nbsp;km, 런던에서 약 690&nbsp;km', facts=fc, toc=toc, body=body,
                     foot='지도와 증류기, 병 그림은 직접 그린 그래픽. 어느 회사의 로고도, 실제 병의 모양도 옮기지 않음. 지도 자료: Contains OS data © Crown copyright and database right 2026(OGL v3.0).', pops=''.join(p.pops), extra_css=CSS)
