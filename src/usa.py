"""미국 — 주별 생산, 캘리포니아, AVA와 라벨 규정, 오리건·워싱턴·뉴욕."""
from lib import *
import paris
import jeontongju_ui as U

C = CINFO['usa']['c']
CS_ = CINFO['usa']['soft']
NC, SF, CV, CC, SC = '#7B1E3A', '#9A5B2A', '#B9942A', '#1F7A8C', '#6B5B95'


def us_map():
    m = GEO['usa']
    fills = {k: '#F1F0EA' for k in m['admin']}
    fills.update({k: tint(c, .5) for k, c in {'California': '#145A68', 'Washington': '#3F97A8', 'New York': '#6FB3C1', 'Oregon': '#9CCBD5'}.items()})
    ex = []
    for k, ko, v, dx, dy, col in (('California', '캘리포니아', '79.7%', 0, 2, INK), ('Washington', '워싱턴', '5.6%', 6, 0, INK),
                                  ('Oregon', '오리건', '2.4%', 4, 0, INK), ('New York', '뉴욕', '4.3%', -2, 2, INK)):
        x, y = m['admin'][k]['c']
        ex.append(T(x + dx, y + dy, ko, 12 if k == 'California' else 14.5, 700, col, 'middle', col != '#fff'))
        ex.append(T(x + dx, y + dy + 16, v, 13, 700, col, 'middle', col != '#fff', MONO))
    svg = gmap('usa', admin=fills, admin_stroke='#fff', extra=''.join(ex), rivers=False,
               aria='미국 주별 와인 생산 비중. 캘리포니아가 79.7%를 만들고 워싱턴, 뉴욕, 오리건이 뒤를 이음.')
    side = (chart('주별 생산 비중', share([('캘리포니아', 79.7, '#145A68'), ('워싱턴', 5.6, '#3F97A8'), ('뉴욕', 4.3, '#6FB3C1'), ('오리건', 2.4, '#9CCBD5'),
                                       ('그 밖', 8.0, '#B9BEC4')], d=1), '2022 · %',
                  '50개 주 모두에 와이너리가 있지만 생산은 네 주에 몰림.'))
    return mapbox(svg, side)


def ca_map():
    R = [(1, 'mendocino', '멘도시노', NC, '피노 누아, 스파클링'), (2, 'lake', '레이크 카운티', NC, '소비뇽 블랑, 카베르네'),
         (3, 'sonoma', '소노마', NC, '피노 누아, 샤르도네, 진판델'), (4, 'napa', '나파 밸리', NC, '카베르네 소비뇽'),
         (5, 'sierra', '시에라 풋힐스', SF, '오래된 진판델'), (6, 'lodi', '로다이', CV, '진판델, 대량 생산'),
         (7, 'valley', '샌와킨 밸리', CV, '대량 생산의 중심'), (8, 'bay', '샌프란시스코 베이 · 산타크루즈', CC, '카베르네, 피노 누아'),
         (9, 'monterey', '몬터레이', CC, '샤르도네, 피노 누아'), (10, 'paso', '파소 로블스', CC, '카베르네, 시라, 진판델'),
         (11, 'santabarbara', '산타바버라', CC, '피노 누아, 샤르도네'), (12, 'south', '사우스 코스트', SC, '로스앤젤레스 남쪽')]
    off = {'lake': (12, -10), 'napa': (14, 4), 'sonoma': (-14, 6), 'mendocino': (-12, -6), 'lodi': (0, 15), 'sierra': (13, -8), 'bay': (-13, 4)}
    svg = gmap('california', admin={k: '#FBFAF6' for k in GEO['california']['admin']}, regions=[(i, c) for _, i, _, c, _ in R],
               marks=[(n, INK, i, *off.get(i, (0, 0))) for n, i, *_ in R],
               labels=[(-122.42, 37.77, '샌프란시스코', dict(size=10.5, weight=500, fill=INK2, anchor='end')),
                       (-118.24, 34.05, '로스앤젤레스', dict(size=10.5, weight=500, fill=INK2, anchor='start')),
                       (-124.3, 35.2, '태평양', dict(size=11, weight=500, fill='#7FA3B5', halo=False)),
                       (-117.3, 39.6, '네바다', dict(size=11, weight=500, fill=INK3, anchor='middle', halo=False))],
               extra=''.join('<circle cx="%.1f" cy="%.1f" r="2.4" fill="%s"/>' % (*pt('california', lo, la), INK2)
                             for lo, la in ((-122.3, 37.77), (-118.36, 34.05))),
               aria='캘리포니아 와인 산지 지도. 북쪽 해안, 중부 해안, 내륙 센트럴 밸리, 시에라 기슭, 남쪽 해안으로 구분.')
    side = (legend([('노스 코스트', NC), ('시에라 풋힐스', SF), ('센트럴 밸리', CV), ('센트럴 코스트', CC), ('사우스 코스트', SC)])
            + numlist([(n, c, name, sub) for n, _, name, c, sub in R]))
    return mapbox(svg, side, below='<p class="note">산지 모양과 위치는 대략의 표시.</p>')


def napa():
    """낮은 개략도. 폰에서도 옆으로 밀지 않고 한눈에."""
    w, h, rh, y0 = 360, 236, 27, 8
    cool, warm = (91, 141, 184), (158, 42, 43)
    segs = ['칼리스토가', '세인트 헬레나', '러더퍼드', '오크빌', '욘트빌', '오크 놀 디스트릭트', '로스 카르네로스']
    x = (24, 126, 236, 356)
    o = [f'<svg viewBox="0 0 {w} {h}" role="img" aria-label="나파 밸리 개략도. 남쪽은 바다 안개로 서늘하고 북쪽으로 갈수록 더움. 양쪽 산에도 산지 분포.">']
    for xa, xb, nm in ((x[0], x[1] - 4, '마야카마스산맥'), (x[2] + 4, x[3], '바카산맥')):
        o.append(f'<rect x="{xa}" y="{y0}" width="{xb - xa}" height="{rh * 6 - 2}" rx="8" fill="#F1ECDF"/>')
        o.append(T((xa + xb) / 2, y0 + 15, nm, 10.5, 400, INK3, 'middle', False))
    for i, nm in enumerate(segs):
        t = i / (len(segs) - 1)
        col = '#%02X%02X%02X' % tuple(round(warm[k] + (cool[k] - warm[k]) * t) for k in range(3))
        xa, xb = (x[1], x[2]) if i < 6 else (x[0], x[3])
        o.append(f'<rect x="{xa}" y="{y0 + i * rh}" width="{xb - xa}" height="{rh - 2}" rx="5" fill="{tint(col, .3)}"/>')
        o.append(T((xa + xb) / 2, y0 + i * rh + rh / 2 + 3.5, nm, 12.5, 600, INK, 'middle', False))
    for nm, side, yi in (('다이아몬드 마운틴', 0, .8), ('스프링 마운틴', 0, 1.8), ('마운트 비더', 0, 4.4),
                         ('하월 마운틴', 1, 1), ('스택스 립 디스트릭트', 1, 3.9), ('애틀러스 피크', 1, 5)):
        o.append(T(73 if side == 0 else 298, y0 + yi * rh + rh / 2 + 4, nm, 11.5, 600, INK2, 'middle', False))
    yb = y0 + 7 * rh + 3
    o.append(f'<path d="M24,{yb + 4} ' + 'q10.4,-6 20.75,0 t20.75,0 ' + 't20.75,0 t20.75,0 ' * 7 + f'V{h} H24 Z" fill="#E1ECF2"/>')
    o.append(T(190, yb + 24, '샌파블로만 · 찬 안개 유입', 12, 600, '#4F7F96', 'middle', False))
    o.append(f'<path d="M14,{y0 + rh * 7 - 6} V{y0 + 5} m-4,6 l4,-7 l4,7" stroke="{INK3}" stroke-width="1.4" fill="none"/>')
    ym = y0 + rh * 3.4
    o.append(T(9, ym, '북쪽으로 갈수록 더움', 10.5, 400, INK2, 'middle', False, SANS, f'transform="rotate(-90 9 {ym})"'))
    o.append('</svg>')
    return ''.join(o)


def latitude():
    w, h = 660, 236
    x0, x1, la0, la1 = 60, 630, 33, 51
    X = lambda v: x0 + (v - la0) / (la1 - la0) * (x1 - x0)
    o = [f'<svg class="scroll" viewBox="0 0 {w} {h}" role="img" aria-label="미국과 유럽 산지의 위도 비교">']
    for t in range(34, 51, 2):
        o.append(f'<line x1="{X(t):.1f}" y1="26" x2="{X(t):.1f}" y2="{h - 10}" stroke="{RULE}" stroke-width="1"/>')
        o.append(T(X(t), 18, f'북위 {t}°' if t == 34 else f'{t}°', 10.5, 500, INK3, 'middle', False, MONO))
    for y, title, col, pts in (
            (84, '미국', C, [('산타바버라', 34.6, 1), ('파소 로블스', 35.6, -1), ('나파', 38.4, 1), ('핑거 레이크스', 42.6, 1), ('윌래밋 밸리', 45.2, -1), ('왈라왈라', 46.1, 1)]),
            (172, '유럽', CINFO['france']['c'], [('헤레스', 36.7, 1), ('에트나', 37.7, -1), ('리오하', 42.5, 1), ('토스카나', 43.5, -1), ('보르도', 44.8, 1),
                                               ('부르고뉴', 47.0, -1), ('샹파뉴', 49.1, 1), ('모젤', 49.9, -1)])):
        o.append(f'<line x1="{x0}" y1="{y}" x2="{x1}" y2="{y}" stroke="{col}" stroke-width="2" opacity=".35"/>')
        o.append(T(14, y + 4.5, title, 13, 700, col, 'start', False))
        for nm, la, s in pts:
            o.append(f'<circle cx="{X(la):.1f}" cy="{y}" r="6" fill="{col}" stroke="#fff" stroke-width="1.5"/>')
            o.append(T(X(la), y + (26 if s < 0 else -15), nm, 11.5, 700, INK, 'middle'))
    o.append('</svg>')
    return ''.join(o)



def inside():
    """대표 와인의 병 속: 무슨 포도로 어떻게."""
    CS, ME, CF, PV, MB = '카베르네 소비뇽', '메를로', '카베르네 프랑', '프티 베르도', '말벡'
    o = [sec('08', 'inside', '대표 와인의 병 속: 무슨 포도로, 어떻게',
             '같은 카베르네 소비뇽이라도 밭과 통이 다르면 다른 와인. 나파는 대개 프랑스 오크통에, 릿지와 실버 오크는 미국 오크통에 익힘. '
             '막대는 병 속에 섞인 품종의 비율. 해마다 달라, 기준이 된 해를 함께 적음.')]
    o.append(subh('나파 밸리', '카베르네 소비뇽과 프랑스 오크통'))
    o.append(bottles([
        dict(name='오퍼스 원', en='Opus One', place='나파 밸리 · 오크빌',
             grapes=[(CS, 93), (CF, 4), (PV, 2), ('메를로 · 말벡', 1, '#B0566D')], basis='2021년산에 섞은 비율',
             facts=[('이야기', '보르도 1등급 샤토 무통 로칠드의 남작과 로버트 몬다비가 함께 세운 와이너리. 그래서 포도는 나파, 섞는 법은 보르도식. 카베르네에 네 품종을 조금씩 더함'),
                    ('밭', '오크빌 서쪽의 약 69 ha. 절반 넘게는 이름난 밭 토 칼론'),
                    ('통', '껍질째 19일을 두고, 새 프랑스 오크통에서 19.5개월. 병에서 15개월을 더 재운 뒤 해마다 10월 1일에 출시')]),
        dict(name='스택스 립 와인 셀라 S.L.V.', en="Stag's Leap Wine Cellars S.L.V.", place='나파 밸리 · 스택스 립 디스트릭트',
             grapes=[(CS, 95), (CF, 5)], basis='2023년산에 섞은 비율. 2021년산은 카베르네 소비뇽 100%',
             facts=[('이야기', '1973년산이 1976년 파리 시음회의 레드 1위. 이 밭에서 겨우 세 번째로 거둔 포도'),
                    ('맛', '낮에는 덥지만, 뒤의 바위 절벽이 샌파블로만의 바람을 모아 밤에는 서늘한 동네. 그래서 타닌은 매끄럽고 신맛은 산뜻함'),
                    ('통', '새 프랑스 오크통에서 21개월. 같은 집의 CASK 23은 이 밭과 페이(FAY) 밭에서 고른 와인')]),
        dict(name='로버트 몬다비 토 칼론 리저브', en='Robert Mondavi Winery To Kalon Reserve', place='나파 밸리 · 오크빌',
             grapes=[(CS, 94), (CF, 3), (PV, 3)], basis='2021년산에 섞은 비율',
             facts=[('이야기', '1868년에 땅을 산 해밀턴 크래브가 일군 밭 토 칼론. 지금은 여섯 주인이 나눠 갖고, 가장 큰 몫이 로버트 몬다비 와이너리'),
                    ('밭', '물이 잘 빠지는 자갈땅. 포도나무가 물을 찾아 뿌리를 깊이 내리며 고생하는 만큼 포도가 잘 익음'),
                    ('통', '다섯 구획의 포도만 골라 새 프랑스 오크통에서 20개월')]),
        dict(name='도미누스', en='Dominus Estate', place='나파 밸리 · 욘트빌',
             grapes=[(CS, 95), (CF, 5)], basis='2021년산에 섞은 비율',
             facts=[('이야기', '보르도에서 페트뤼스를 가진 무엑스 집안의 크리스티앙 무엑스가 1983년에 세운 와이너리'),
                    ('밭', '1838년 조지 욘트가 처음 포도를 심은 나파눅. 물을 대지 않아 뿌리가 땅속 깊이 내려감'),
                    ('통', '프랑스 오크통에서 18개월, 새 통은 40%뿐. 나무 향을 덜 입힌, 오래 둘수록 좋아지는 와인')]),
        dict(name='조르주 드 라투르 프라이빗 리저브', en='Beaulieu Vineyard Georges de Latour Private Reserve', place='나파 밸리 · 러더퍼드',
             grapes=[(CS, 94), (PV, 6)], basis='2021년산에 섞은 비율(생산자 표기)',
             facts=[('이야기', '금주법 때도 미사주를 대며 문을 닫지 않은 집. 도둑을 막으려 통에 「밀가루」라고 적어 보냄. 와이너리 주인 집안이 저희끼리 마시던 1936년산이 시작. 1938년에 온 양조가 앙드레 첼리스트체프가 이 술을 맛봄. 1940년 창업자의 이름을 붙여 내놓자 나파 카베르네의 본보기가 됨'),
                    ('통', '일부는 새 프랑스 오크통 안에서 발효까지 하고, 나머지는 스테인리스와 콘크리트 탱크에서 발효한 뒤 통으로 옮김')]),
        dict(name='잉글눅 루비콘', en='Inglenook Rubicon', place='나파 밸리 · 러더퍼드',
             grapes=[(CS, 78), (ME, 11), (CF, 6.5), (PV, 4.5)], basis='2023년산에 섞은 비율',
             facts=[('이야기', '1879년에 시작한 와이너리가 1964년에 팔리며 이름과 땅이 흩어짐. 「대부」의 감독 프랜시스 포드 코폴라가 1975년부터 땅을 사 모아 1978년산 루비콘을 내고, 2011년에는 「잉글눅」이라는 이름까지 되찾음'),
                    ('맛', '코폴라가 바란 것은 힘과 함께 신선함과 우아함이 있는 와인'),
                    ('통', '프랑스 오크통에서 20개월. 26%는 향이 빠진 묵은 통')]),
        dict(name='할란 에스테이트', en='Harlan Estate', place='나파 밸리 · 오크빌 서쪽 언덕',
             grapes=[(CS, 70), (ME, 20), (CF, 8), (PV, 2)], basis='병 속이 아니라 밭에 심은 비율. 섞은 비율은 공개하지 않음',
             facts=[('이야기', '「캘리포니아의 1등급 샤토」를 목표로 세워, 첫 세 해의 와인은 팔지도 않음. 1990년산부터 내놓자 평론가 로버트 파커의 100점을 거듭 받음. 한 해 약 2,000상자뿐이라 늘 모자라는 「컬트 와인」의 대표'),
                    ('맛', '좋은 밭은 비탈에 있다는 생각으로 해발 68~374 m의 산비탈에만 심음. 그 비탈의 힘을 담은 진하고 묵직한 와인')]),
        dict(name='스크리밍 이글', en='Screaming Eagle Cabernet Sauvignon', place='나파 밸리 · 오크빌',
             facts=[('이야기', '첫 빈티지인 1992년산이 평론가 로버트 파커의 99점을 받으며 단숨에 이름남. 한 해 500~850상자뿐이라 2000년 경매에서는 6 L 한 병이 50만 달러. 지금도 명단에 올라 몇 해를 기다려야 살 수 있는 와인'),
                    ('섞기', '밭 19.4 ha를 구획마다 따로 빚어 100가지가 넘는 원액에서 고름. 카베르네 소비뇽이 중심, 비율은 공개하지 않음')]),
        dict(name='케이머스 스페셜 셀렉션', en='Caymus Vineyards Special Selection', place='나파 밸리 · 러더퍼드',
             grapes=[(CS, 100)], basis='2007년 기사의 표기',
             facts=[('이야기', '잡지 와인 스펙테이터의 「올해의 와인」을 두 번(1989, 1994) 받은 유일한 와이너리. 스페셜 셀렉션은 1975년부터 좋은 해에만 빚음'),
                    ('맛', '포도를 늦게까지 익혀서 따 타닌은 부드럽고 신맛은 낮음. 어릴 때부터 마시기 편한 달콤한 과일 맛이 미국 사람의 입맛에 맞음'),
                    ('통', '1997년부터 길게 4년이던 숙성을 18개월쯤으로 줄여 신선함을 살림'),
                    ('함께', '더 널리 파는 「케이머스 나파 밸리」는 여러 마을의 포도를 섞은 기본 와인')]),
        dict(name='샤토 몬텔레나 샤르도네', en='Chateau Montelena Chardonnay', place='나파 밸리', kind=WHITE,
             grapes=[('샤르도네', 100)], basis='2023년산',
             facts=[('이야기', '1973년산이 1976년 파리 시음회의 화이트 1위. 그때는 대부분 소노마에서 사 온 포도, 지금은 나파 남쪽의 서늘한 오크 놀 지구의 포도'),
                    ('맛', '1973년산은 신맛을 누그러뜨리는 둘째 발효(젖산 발효)를 막아 신맛을 살린 와인. 지금도 진한 오크와 버터 향을 피하려고 새 프랑스 통은 25%만 쓰고 10개월만 익힘')]),
    ], cols=3))
    o.append(subh('미국 오크통을 쓰는 두 곳', '릿지와 실버 오크'))
    o.append(bottles([
        dict(name='릿지 몬테 벨로', en='Ridge Monte Bello', place='산타크루즈 마운틴스',
             grapes=[(CS, 86), (ME, 10), (PV, 2), (CF, 2)], basis='2022년산에 섞은 비율',
             facts=[('이야기', '1971년산이 1976년 파리에서 5위, 같은 해의 술로 30년 뒤 다시 겨룬 2006년에는 1위. 오래 묵을수록 좋아지는 와인임을 보여 줌'),
                    ('맛', '해발 400~840 m의 서늘한 산 위, 석회암 땅에서 자라 타닌이 단단한 카베르네'),
                    ('통', '보르도를 흉내 내지 않으려고 95%를 미국 오크로 씀. 잘 말린 미국 오크의 단맛이 높은 타닌을 감싸 줌. 새 통에서 21개월'),
                    ('섞기', '31가지 원액을 라벨 없이 맛보고 18가지만 골라 섞음')]),
        dict(name='릿지 리턴 스프링스', en='Ridge Lytton Springs', place='소노마 · 드라이 크리크 밸리',
             grapes=[('진판델', 76), ('프티트 시라', 14), ('카리냥', 7), ('그 밖', 3, '#B9BEC4')], basis='2023년산에 섞은 비율',
             facts=[('이야기', '1901년과 1910년에 진판델과 다른 품종을 한 밭에 섞어 심은 늙은 밭. 품종보다 밭이 주인공이라 라벨에도 밭 이름을 앞세움'),
                    ('맛', '함께 심은 품종이 저마다 색과 뼈대, 향, 신맛을 보탬. 그래서 나중에 심은 구획도 섞어 심음'),
                    ('통', '미국 오크통에서 16개월, 새 통은 19%뿐이라 나무 향이 옅음')]),
        dict(name='실버 오크 알렉산더 밸리', en='Silver Oak Alexander Valley', place='소노마 · 알렉산더 밸리',
             grapes=[(CS, 95), (CF, 2), (PV, 2), (ME, 1)], basis='2022년산에 섞은 비율',
             facts=[('이야기', '사는 날 바로 마시기 좋은 카베르네가 1972년부터의 목표. 그래서 통과 병에서 네 해쯤 재운 뒤에야 내놓음'),
                    ('통', '와인에 천천히 어우러지는 미국 오크통만 24개월. 미주리에 있던 통 공장까지 2015년에 사들여 직접 짬')]),
        dict(name='실버 오크 나파 밸리', en='Silver Oak Napa Valley', place='나파 밸리',
             grapes=[(CS, 77), (ME, 14), (PV, 4), (CF, 3), (MB, 2)], basis='2021년산에 섞은 비율',
             facts=[('이야기', '알렉산더 밸리와 같은 통을 쓰지만 포도가 다른 와인. 카베르네를 77%로 낮추고 네 품종을 더함'),
                    ('맛', '더 진하고 묵직해, 병에서 한 해쯤 더 재운 뒤 출시. 새 통도 80%로 더 많음')]),
    ], cols=2))
    o.append(paris.silver())
    o.append(paris.oak())
    o.append('</section>')
    return ''.join(o)

def build():
    U.reset()
    b = []
    b.append(sec('01', 'map', '네 주가 92% 생산', '미국은 세계에서 와인을 가장 많이 마시고, 네 번째로 많이 생산. 생산은 서부 해안에 집중.'))
    b.append(us_map())
    b.append('</section>')

    # 02 캘리포니아
    b.append(sec('02', 'california', '캘리포니아',
                 '시칠리아와 비슷한 위도인데도 해안은 서늘함. 더운 내륙이 찬 태평양의 바람과 안개를 산 틈으로 끌어들이기 때문. '
                 '그래서 맛을 가르는 것은 남북이 아니라 <b>바다와의 거리</b>. 서늘한 곳은 피노 누아와 샤르도네, 따뜻한 곳은 카베르네와 진판델.'))
    b.append(ca_map())
    ac = lambda a: a * 0.404686 / 10000
    gr = [('카베르네 소비뇽', ac(94906), RED), ('샤르도네', ac(85840), WHITE), ('피노 누아', ac(46899), RED), ('진판델', ac(35906), RED), ('메를로', ac(31924), RED),
          ('소비뇽 블랑', ac(17663), WHITE), ('피노 그리', ac(16034), WHITE), ('프렌치 콜롬바드', ac(15290), WHITE, '값싼 와인용'), ('시라', ac(14290), RED),
          ('프티트 시라', ac(11757), RED)]
    b.append('<div class="g2">'
             + chart('가장 넓게 심은 포도', hbar(gr, d=2, lw='9em'), '캘리포니아 재배 면적, 만 ha · 2024', '포도값이 주 평균의 두 배가 넘는 카베르네 소비뇽이 첫째. 빨강은 적포도, 금색은 청포도. 미국 농무부 통계의 에이커를 헥타르로 환산.')
             + '<div>'
             + chart('가장 많이 거두는 곳', share([('샌와킨 밸리', 44.2, CV), ('로다이 일대', 19.3, '#D0B458'), ('그 밖(해안 산지 포함)', 36.5, '#B9BEC4')], d=1),
                     '캘리포니아 수확량의 % · 2025', '포도의 3분의 2 가까이가 더운 내륙, 센트럴 밸리에서 나옴. 값싼 대량 생산 와인의 중심. 이름난 해안 산지는 나머지를 나누고, 나파 밸리는 4% 안팎.')
             + '</div></div>')
    b.append('</section>')

    # 03 나파 밸리 — 따로 다루는 산지
    b.append(sec('03', 'napa', '나파 밸리',
                 '길이 약 50 km의 좁은 골짜기. 따뜻한 낮과 안개 낀 서늘한 밤이 되풀이되어 <b>카베르네 소비뇽</b>이 천천히, 신맛을 지키며 익음. '
                 '수확량은 캘리포니아의 4%뿐인데 포도값은 주 평균의 약 6.8배.'))
    GREY = '#B9BEC4'
    price = chart('적은 포도, 비싼 값',
                  hbar([('나파 카운티', 6636, NC, '모든 품종'), ('캘리포니아', 2122, '#DADDE0', '카베르네만'), ('캘리포니아', 978, GREY, '모든 품종')],
                       fmt=lambda v: f'${v:,.0f}', lw='7em'),
                  '포도 1톤의 평균값 · 2025',
                  '포도값은 캘리포니아 식품농업부와 미국 농무부의 Grape Crush Report 2025년 확정치. 날씨와 품종 비중, 수확량 비중은 생산자 단체 나파 밸리 빈트너스 자료.')
    b.append(cards([
        dict(no='', name='나파가 이름난 까닭', color=NC, soft=SOFT[RED], line='날씨, 땅, 파리의 1위',
             desc='<b>날씨.</b> 여름에 비가 거의 없고 포도가 자라는 철이 긺. 두꺼운 껍질까지 천천히 익어야 하는 카베르네 소비뇽에 맞아, 재배 면적의 54%가 이 품종.<br><br>'
                  '<b>지켜 낸 땅.</b> 샌프란시스코만 남쪽의 샌타클래라 밸리(지금의 실리콘 밸리)는 집과 상가로 덮임. 나파는 1968년 골짜기를 농업 보전 지구로 묶어 포도밭을 지킴.<br><br>'
                  '<b>파리의 1위.</b> 1976년 라벨을 가린 시음회에서 나파의 와인이 프랑스 와인을 누르고 레드와 화이트 모두 1위. 이름이 세계에 알려짐.<br><br>'
                  '찾는 사람은 많아졌는데 나파에서 나는 포도는 캘리포니아의 4%뿐. 그래서 캘리포니아에서 가장 비싼 포도. 비싼 품종인 카베르네의 주 평균과 견주어도 세 배가 넘음.',
             body=price, chips=[('파리의 심판', '#paris'), ('오퍼스 원과 로버트 몬다비', '#opus')]),
    ], cols=1))
    places = ('<ul class="terms">'
              '<li><b>남쪽 끝 카르네로스</b>샌파블로만의 찬 안개를 가장 먼저 맞는 곳. 카베르네가 익기에는 서늘해 피노 누아와 샤르도네.</li>'
              '<li><b>골짜기 바닥</b>오크빌, 러더퍼드, 세인트 헬레나. 산에서 쓸려 내려온 자갈땅이고 북쪽으로 갈수록 따뜻해, 잘 익은 과일 맛에 부드러운 타닌.</li>'
              '<li><b>스택스 립</b>바위 절벽이 바닷바람을 모아 밤이 서늘한 곳. 매끄러운 타닌과 산뜻한 신맛.</li>'
              '<li><b>산비탈</b>흙이 얇아 포도알이 작고 진하게 여묾. 서늘한 서쪽의 마운트 비더는 붉은 과일과 허브, 따뜻한 동쪽의 하월 마운틴은 검은 과일. 둘 다 타닌이 단단함.</li></ul>')
    b.append('<div class="g2">'
             + chart('나파 밸리 개략도', napa(), '안개가 드는 남쪽이 서늘',
                     '안개는 남쪽의 샌파블로만에서 들어와 북쪽으로 갈수록 옅어짐. 산비탈은 안개 위에 있어 해를 오래 받음. 위치는 단순하게 그린 것.')
             + chart('마을마다 다른 맛', places, '안개, 자갈, 산비탈')
             + '</div>')
    b.append(paris.opus())
    b.append('</section>')

    # 04 파리의 심판과 오퍼스 원(napa 구역 끝)은 paris.py
    b.append(paris.section('04'))

    # 05 캘리포니아의 다른 산지
    b.append(sec('05', 'regions', '캘리포니아의 다른 산지',
                 '여기서도 갈림길은 바다. 안개가 드는 곳은 피노 누아와 샤르도네, 산맥이 바다를 막은 곳은 카베르네와 진판델.'))
    b.append(cards([
        dict(no='', name='소노마', color=NC, soft=SOFT[RED], line='안개 낀 바다 쪽은 피노 누아, 따뜻한 내륙은 카베르네',
             desc='나파의 서쪽 이웃. 태평양에 닿아 있어 해안 산맥의 틈과 강줄기를 따라 안개가 들어옴. 러시안 리버 밸리는 저녁마다 안개에 덮여 한낮보다 20°C쯤 떨어지는 곳. 그래서 피노 누아와 샤르도네의 땅.<br><br>'
                  '안개가 덜 닿는 내륙은 따뜻함. 드라이 크리크 밸리는 진판델, 알렉산더 밸리는 카베르네 소비뇽으로 이름남.'),
        dict(no='', name='산타바버라 · 몬터레이', color=CC, soft=CS_, line='남쪽인데도 서늘해 피노 누아와 샤르도네',
             desc='골짜기가 바다 쪽으로 열려 있어 찬 바람과 안개가 깊이 들어옴. 나파보다 훨씬 남쪽인데도 서늘한 까닭. 그래서 서늘한 곳을 좋아하는 피노 누아와 샤르도네가 주인공.<br><br>'
                  '이름난 밭은 산타바버라의 산타 리타 힐스와 몬터레이의 산타 루시아 하일랜즈.'),
        dict(no='', name='파소 로블스', color=CC, soft=CS_, line='산맥이 바다를 막은 더운 낮, 뚝 떨어지는 밤',
             desc='바다에서 30 km쯤이지만 산타 루시아산맥이 찬 공기를 막아 낮이 더움. 그래서 카베르네와 진판델, 프랑스 남쪽 론 지방의 시라와 그르나슈가 잘 익음.<br><br>'
                  '밤에는 산맥의 틈으로 바닷바람이 들어와 기온이 뚝 떨어짐. 낮과 밤의 차이가 캘리포니아 산지 가운데 가장 커서, 진하게 익어도 신맛과 향이 남음.'),
        dict(no='', name='로다이 · 시에라 풋힐스', color=CV, soft=SOFT[WHITE], line='늙은 진판델이 살아남은 내륙',
             desc='뿌리를 먹는 벌레 필록세라가 캘리포니아 포도밭을 거의 다 망쳤지만, 로다이의 깊은 모래땅에서는 살지 못함. 덕분에 접붙이거나 갈아엎지 않은 늙은 나무가 남음. 금주법 때는 뜻밖에 밭이 더 늚. 집에서 담그는 것은 허용되어, 먼 길을 버티는 껍질 두꺼운 진판델이 기차에 실려 동부로 감.<br><br>'
                  '시에라 산기슭에는 1869년에 심었다고 전하는 진판델밭이 지금도 포도를 냄.'),
    ], cols=2))
    b.append(box('진판델의 정체', '오랫동안 미국 고유 품종으로 여겼지만, 1990년대 유전자 분석으로 이탈리아의 프리미티보와, 2001년에는 크로아티아의 옛 포도와도 같은 품종으로 확인. 분홍빛의 달콤한 화이트 진판델도 이 적포도로 빚은 술. 1975년 발효가 도중에 멎은 즙을 그대로 판 것이 큰 인기를 얻어, 갈아엎일 뻔한 늙은 진판델밭이 살아남음.'))
    b.append('</section>')

    # 06 다른 주
    b.append(sec('06', 'states', '오리건 · 워싱턴 · 뉴욕', ''))
    b.append(cards([
        dict(no='', name='오리건', color=C, soft=CS_, line='서늘한 골짜기의 피노 누아',
             desc='중심은 북미에서 손꼽히게 서늘한 윌래밋 밸리. 비는 겨울에 오고 여름은 따뜻하고 말라, 부르고뉴의 피노 누아가 천천히 익음. 그래서 오리건 밭의 59%가 피노 누아.<br><br>'
                  '이름 없는 새 산지였기에 믿음부터 얻어야 했던 재배자들은 1977년 라벨 규칙을 나라 법보다 엄하게 정함. 피노 누아라고 적으려면 90%. 그때 연방 기준은 51%, 지금도 75%.'),
        dict(no='', name='워싱턴', color=C, soft=CS_, line='산맥이 비를 막은 마른 땅의 카베르네',
             desc='캐스케이드산맥이 비구름을 막아, 포도밭이 모인 동쪽의 컬럼비아 밸리는 사막처럼 마름. 물을 끌어 대야 하지만, 덕분에 물의 양을 재배자가 정함.<br><br>'
                  '여름에는 하루 17시간까지 해가 들어 카베르네와 메를로가 잘 익고, 밤과 수확철은 서늘해 신맛이 남음. 잘 익은 과일 맛과 산뜻함을 함께 지닌 와인.'),
        dict(no='', name='뉴욕', color=C, soft=CS_, line='깊은 호수가 추위를 막아 주는 리슬링',
             desc='겨울이 몹시 추워 포도나무가 얼어 죽기도 하는 곳. 그런데 핑거 레이크스의 세네카호는 깊어서 겨울에도 얼지 않고, 그 온기가 호숫가의 밭을 몇 도 따뜻하게 지킴.<br><br>'
                  '서늘해서 신맛이 높게 남으니 리슬링이 얼굴. 신맛이 받쳐 주어 단맛을 조금 남겨도 무겁지 않음.'),
    ]))
    b.append(chart('같은 위도, 다른 기후', '<div class="narrow">' + latitude() + '</div>', '주요 산지의 위도',
                   '위도는 나파가 시칠리아의 에트나, 윌래밋 밸리가 보르도와 비슷. 그래도 기후는 다름. 찬 바다와 안개, 비를 막는 산맥, 깊은 호수가 위도보다 큰 몫을 함.'))
    b.append('</section>')

    # 07 라벨
    b.append(sec('07', 'labels', '라벨 읽기', '유럽 라벨이 산지를 앞세운다면 미국 라벨은 품종을 앞세움. 그래서 법이 따지는 것도 <b>적은 이름이 병 속의 몇 %인가</b>. '
                 '카베르네라고 적혀 있어도 4분의 1까지는 다른 품종일 수 있음.'))
    lab = hbar([('품종 이름', 75, '#6FB3C1'), ('주 · 카운티 이름', 75, '#6FB3C1'), ('AVA 이름', 85, '#3F97A8', '법이 경계를 그은 산지'), ('빈티지', 95, '#1F7A8C', 'AVA를 적은 와인'),
                ('Estate Bottled', 100, '#145A68', '제 밭 포도로 제 집에서')], unit='%', maxv=100, lw='11em')
    b.append(chart('라벨에 적으려면 최소 몇 %', lab, '연방 규정',
                   '주마다 더 엄하게 정할 수 있어, 캘리포니아라고 적으려면 포도 100%가 캘리포니아산. 오리건은 품종 90%(카베르네와 메를로 등은 75%)와 산지 95%, 워싱턴은 산지 95%.'))
    b.append('<div class="g2">'
             + box('AVA는 경계만 규정', '유럽의 원산지 명칭은 품종과 수확량, 만드는 법까지 정하지만 AVA는 땅의 경계만 그음. 그래서 포도가 난 곳만 알려 주고, 맛은 생산자의 몫. 281곳 가운데 154곳이 캘리포니아.')
             + box('법에 없는 말', '리저브(Reserve)와 올드 바인(Old Vine)은 법에 뜻이 없어 생산자가 붙이기 나름. 메리티지(Meritage)도 법이 아닌 협회의 상표. 보르도 품종을 섞어 어느 것도 75%가 안 되면 품종 이름을 적을 수 없어, 1988년에 만든 이름.')
             + '</div></section>')

    # 08 병 속
    b.append(inside())

    html = page(
        key='usa', title='미국 와인 — 와인의 세계',
        search='미국 주별 와인 생산 비중 지도, 캘리포니아 산지 지도와 품종, 나파 밸리가 이름난 까닭과 개략도, 1976년과 2006년 파리의 심판에 나온 와인 스무 종과 순위, 샤토 몬텔레나, 오퍼스 원(오푸스 원)과 로버트 몬다비의 관계, AVA와 라벨 표기 규정, 오퍼스 원·S.L.V.·도미누스·릿지 몬테 벨로 등 대표 와인의 품종 비율과 오크통, 오리건·워싱턴·뉴욕, 유럽 산지와의 위도 비교를 그림으로 정리.',
        kicker=kicker('usa'), h1='품종 이름을 앞세우는<br><em>미국</em>',
        sub='세계에서 와인을 가장 많이 마시는 나라. 산지 이름을 외워야 하는 유럽과 달리 <b>라벨에 품종을 크게 표기</b>. '
            '생산의 80%가 캘리포니아산.',
        facts=[('3,190', '만 hl', '2025년 소비량, 약 43억 병. <b>세계 1위</b>.'), ('2,000', '만 hl', '2025년 생산량, 약 27억 병. 세계 4위.'),
               ('280', '곳', '법이 경계를 그은 산지(AVA)의 수.'), ('79.7', '%', '캘리포니아의 생산 비중(2022).')],
        toc=[('map', '주별 지도', C), ('california', '캘리포니아', CV), ('napa', '나파 밸리', NC), ('paris', '파리의 심판', '#8C2F4A'), ('regions', '캘리포니아의 다른 산지', SF), ('states', '다른 세 주', '#3F97A8'),
             ('labels', '라벨 읽기', INK3), ('inside', '대표 와인의 병 속', '#93344D')],
        body=''.join(b),
        sources=[
            ('OIV, State of the World Wine Sector in 2025: 생산·소비', 'https://www.oiv.int/sites/default/files/2026-05/OIV-State_of_the_World_Wine_Sector_in_2025.pdf'),
            ('TTB(미국 주류담배세금무역국): AVA 목록과 개수, 주별 생산 통계', 'https://www.ttb.gov/'),
            ('미국 연방규정집 27 CFR Part 4: 라벨 표기 최소 비율', 'https://www.ecfr.gov/'),
            ('USDA NASS California: Grape Acreage Report 2024, Grape Crush Report 2025', 'https://www.nass.usda.gov/'),
            ('Napa Valley Vintners: 나파 밸리 AVA, 수확량 비중, 품종 비중', 'https://napavintners.com/'),
            ('Oregon Wine Board · Washington State Wine Commission: 면적, AVA 수, 라벨 규정', 'https://www.oregonwine.org/'),
            ('Napa Valley Vintners: 나파 밸리 AVA 지정 연도와 안쪽 AVA 17곳', 'https://napavintners.com/napa_valley/appellations.asp'),
            ('Napa Valley Vintners Fast Facts: 재배 면적, 수확량 비중, 와이너리 수, 농업 보전 지구, 품종 비중', 'https://napavintners.com/press/docs/napa_valley_fast_facts.pdf'),
            ('CDFA · USDA NASS, Grape Crush Report 2025 확정치: 구역별·주 평균 톤당 포도값', 'https://www.nass.usda.gov/Statistics_by_State/California/Publications/Specialty_and_Other_Releases/Grapes/Crush/Final/2025/Grape_Crush_2025_Final.pdf'),
            ('Smithsonian Magazine: 1976년 5월 24일 파리 시음회', 'https://www.smithsonianmag.com/smithsonian-institution/that-revolutionary-may-day-1976-when-california-wines-bested-france-finest-180958971/'),
            ('스미스소니언 국립미국사박물관: 1976년 파리 시음회 1위 와인 두 병', 'https://americanhistory.si.edu/pt/node/33073'),
            ("스미스소니언 소장품 기록: 1973 Stag's Leap Wine Cellars Cabernet Sauvignon", 'https://si.edu/object/nmah_1297104'),
            ('스미스소니언 소장품 기록: 1973 Chateau Montelena Chardonnay', 'https://si.edu/es/object/1973-chateau-montelena-chardonnay:nmah_1297105'),
            ('캘리포니아 주법 Business and Professions Code 25240조: Napa Valley 함께 표기', 'https://california.public.law/codes/business_and_professions_code_section_25240'),
            ("Stag's Leap Wine Cellars: S.L.V. 1973년산과 1976년 시음회", 'https://www.stagsleapwinecellars.com/our-story/'),
            ("Stag's Leap Wine Cellars 소개 자료: 설립 연도, CASK 23", 'https://www.stagsleapwinecellars.com/wp-content/uploads/2024/09/SLWC_BrandOverview.pdf'),
            ('Beaulieu Vineyard: Georges de Latour Private Reserve 첫 빈티지', 'https://www.bvwines.com/en/blog/history-of-georges-de-latour.html'),
            ('Inglenook: Rubicon 소개 자료', 'https://inglenook.com/wp-content/uploads/2024/02/23_Rubicon_FS.pdf'),
            ('Wine Spectator: Caymus Special Selection, 올해의 와인 두 번', 'https://www.winespectator.com/articles/the-story-of-caymus-past-present-and-future-111523'),
            ('Robert Mondavi Winery: 1966년 개장, To Kalon Vineyard', 'https://robertmondaviwinery.com/about-mondavi'),
            ('Opus One: 합작과 첫 빈티지', 'https://www.opusonewinery.com/estate/'),
            ('Joseph Phelps Vineyards: Insignia 첫 빈티지', 'https://www.josephphelps.com/?p=33'),
            ('Dominus Estate: 1983년 첫 빈티지 자료', 'https://www.dominusestate.com/wp-content/uploads/2021/09/DOM_1983.pdf'),
            ('Schramsberg: 1972년 건배에 쓰인 1969 Blanc de Blancs', 'https://www.schramsberg.com/50th-anniversary-of-the-toast-to-peace/'),
            ('Buena Vista Winery: 설립 연도와 위치', 'https://buenavistawinery.com/about-us'),
            ('Ridge Vineyards: Lytton Springs 포도밭', 'https://www.ridgewine.com/visit/lytton-springs/'),
            ('Ridge Vineyards: 연혁(Lytton Springs 1991년)', 'https://www.ridgewine.com/about/history/'),
            ('Ridge Vineyards: Monte Bello 1971', 'https://www.ridgewine.com/wines/1971-monte-bello/'),
            ('Ridge Vineyards: 1976년 파리 시음회와 2006년 재시음 결과', 'https://ridgewine.com/about/explore/judgment-of-paris/'),
            ('Opus One: 2021 빈티지(품종 비율, 껍질 접촉 19일, 새 프랑스 오크 19.5개월)', 'https://www.opusonewinery.com/?p=14444'),
            ('Opus One: 양조(네 구획, 통 18개월과 병 15개월, 10월 1일 출시)', 'https://www.opusonewinery.com/estate/winemaking'),
            ("Stag's Leap Wine Cellars: S.L.V. 2023 자료(95·5, 새 프랑스 오크 21개월)", 'https://www.stagsleapwinecellars.com/wp-content/uploads/2023/11/2023-S.L.V.-Cabernet-Sauvignon-Fact-Sheet.pdf'),
            ("Stag's Leap Wine Cellars: S.L.V. 2021 자료(카베르네 소비뇽 100%, 4구획 1972년 식재)", 'https://www.stagsleapwinecellars.com/wp-content/uploads/2023/11/2021_SLV_Stags_Leap_Fact_Sheets.pdf'),
            ("Stag's Leap Wine Cellars: CASK 23 2020 자료", 'https://www.stagsleapwinecellars.com/wp-content/uploads/2023/11/CASK23_2020_Cabernet_Sauvignon_Fact_Sheet_SWC.pdf'),
            ('Robert Mondavi Winery: 토 칼론 리저브 2021(94·3·3, 새 프랑스 오크 20개월)', 'https://robertmondaviwinery.com/products/2021-to-kalon-reserve-cabernet-sauvignon'),
            ('Decanter: 퓌메 블랑이란', 'https://www.decanter.com/learn/advice/what-is-fume-blanc-ask-decanter-387348'),
            ('Dominus Estate: 2021 자료(95·5, 새 통 40%, 3,700상자)', 'https://dominusestate.com/content/wp-content/uploads/2024/05/DOM_2021.pdf'),
            ('Établissements Jean-Pierre Moueix: 도미누스 자료(42 ha, 무관개, 18개월)', 'https://moueix.com/sites/default/files/2025-03/ft_dominus_nv_ang.pdf'),
            ('Beaulieu Vineyard: 조르주 드 라투르 2021(94·6)', 'https://www.bvwines.com/products/2021-georges-de-latour-private-reserve-cabernet-sauvignon'),
            ('Beaulieu Vineyard: 조르주 드 라투르 2021 소개(밭, 발효 방식)', 'https://bvwines.com/en/2021-georges-de-latour-private-reserve-cabernet-sauvignon/8087745.html'),
            ('Harlan Estate: 땅(식재 비율, 17 ha, 해발)', 'https://harlanestate.com/place'),
            ('Decanter: 할란 에스테이트 생산자 소개(토착 효모, 24개월 이상, 2,000상자)', 'https://www.decanter.com/wine/producer-profiles/producer-profile-harlan-estate-245825/'),
            ('Decanter: 스크리밍 이글의 블렌딩(19.4 ha, 100가지 넘는 원액, 더 플라이트)', 'https://www.decanter.com/premium/screaming-eagle-blend-406982/'),
            ('Decanter: 스크리밍 이글 1997(카베르네 소비뇽 100%)', 'https://www.decanter.com/learn/wine-legend-screaming-eagle-cabernet-sauvignon-1997-453600'),
            ('Chateau Montelena: 샤르도네 2023 자료(100%, 프랑스 오크 10개월, 새 통 25%)', 'https://images.salsify.com/images/kxdm5lgzqlrmfmximbss/ChtMontelena_2023_Chardonnay_NV_FactSheet.pdf'),
            ('Chateau Montelena: 샤르도네 2018 자료(오크 놀 지구, 양조 방식)', 'https://images.salsify.com/images/tpth9sin8kefn3wmm0jd/ChtMontelena_2018_Chardonnay_NV_FactSheet.pdf'),
            ('Decanter: 샤토 몬텔레나 1973(젖산 발효 차단, 한 번 쓴 통 8개월)', 'https://www.decanter.com/learn/wine-legend-chateau-montelena-1973-305096/'),
            ('Ridge Vineyards: 몬테 벨로 2022 자료(86·10·2·2, 미국 오크 95%, 새 통 100%)', 'https://www.ridgewine.com/wp-content/uploads/2025/07/22CMB.pdf'),
            ('Ridge Vineyards: 리턴 스프링스 2023 자료(진판델 76%, 미국 오크 16개월)', 'https://ridgewine.com/wp-content/uploads/2025/02/23ZLS.pdf'),
            ('Napa Valley Vintners: 나파의 날씨(긴 생육기, 따뜻한 낮과 안개 낀 밤, 마른 여름)', 'https://napavintners.com/press/presskit/docs/print/NVV-PressKit-Terroir.pdf'),
            ('Napa Valley Vintners: 골짜기 바닥과 산비탈 카베르네의 맛', 'https://napavintners.com/wines/red_wines/never_just_cabernet.asp'),
            ('Napa Valley Vintners: 1968년 농업 보전 지구와 샌타클래라 밸리', 'https://napavintners.com/about/ag_land_preservation.asp'),
            ('Decanter: 스택스 립 디스트릭트의 바람과 땅, 맛', 'https://www.decanter.com/features/regional-profile-stags-leap-district-245680/'),
            ('Wine with Seth: 내륙의 더위가 태평양의 안개를 끌어들이는 원리', 'https://www.winewithseth.com/winewiki/california-pacific-marine-fog/'),
            ('Sonoma County Winegrowers: 소노마의 안개와 품종', 'https://sonomawinegrape.org/sonoma-county-terroir'),
            ('Paso Robles Wine Country Alliance: 캘리포니아에서 가장 큰 일교차', 'https://pasowine.com/paso-robles/geography-climate/'),
            ('Wine Folly: 파소 로블스의 산맥과 바람길', 'https://paso.guides.winefolly.com/terroir/'),
            ('Lodi Winegrape Commission: 모래땅과 필록세라, 접붙이지 않은 늙은 나무', 'https://www.lodiwine.com/blog/The-significance-of-own-rooted-old-vines-in-Lodi'),
            ('Lodi Winegrape Commission: 1869년에 심었다고 전하는 애머도어의 진판델밭', 'https://www.lodiwine.com/blog/For-this-week-s-ZAP-celebration--answers-to-frequently-asked-questions-about-Zinfandel'),
            ('Oregon Wine Board: 윌래밋 밸리의 날씨와 피노 누아', 'https://trade.oregonwine.org/?p=27342'),
            ('The Drinks Business: 오리건이 1977년 연방보다 엄격한 라벨 규칙을 정한 까닭', 'https://www.thedrinksbusiness.com/2026/08/why-oregon-vowed-to-outstrip-federal-requirements/'),
            ('Washington State Wine Commission: 비그늘, 여름 해, 관개, 일교차', 'https://washingtonwine.org/?p=45226'),
            ('Wine Folly: 핑거 레이크스의 호수와 리슬링', 'https://newyork.guides.winefolly.com/terroir/winemaking/'),
            ('Dry Creek Vineyard: 메리티지라는 이름이 생긴 까닭', 'https://www.drycreekvineyard.com/what-is-meritage'),
            ('VinePair: 토 칼론 포도밭의 역사와 여섯 주인', 'https://vinepair.com/articles/to-kalon-napa-vineyard-mondavi/'),
            ('Établissements Jean-Pierre Moueix: 도미누스와 나파눅의 역사', 'https://www.moueix.com/en/napa-valley/dominus'),
            ('Decanter: 잉글눅과 코폴라', 'https://www.decanter.com/wine/producer-profiles/producer-profile-inglenook-32911/'),
            ('VinePair: 스크리밍 이글이 컬트 와인이 된 이야기', 'https://vinepair.com/articles/screaming-eagle-cult-wine-story/'),
            ('Decanter: 케이머스의 찰스 와그너 인터뷰', 'https://www.decanter.com/features/decanter-interview-with-chuck-wagner-248010/'),
            ('Ridge Vineyards: 미국 오크를 쓰는 까닭', 'https://www.ridgewine.com/about/news/ridge-and-american-oak/'),
            ('Ridge Vineyards: 리턴 스프링스의 섞어 심은 밭', 'https://www.ridgewine.com/about/news/modern-field-blend-wine-at-lytton-springs/'),
            ('Ridge Vineyards: 라벨에 밭 이름을 앞세우는 까닭', 'https://ridgewine.com/?p=68032'),
            ('Silver Oak: 미국 오크통과 긴 숙성', 'https://silveroak.com/pages/winemaking'),
        ] + paris.SOURCES,
        pager=country_pager('usa'))
    miss, idle = U.gap_check(html + U.pops())
    assert not miss, miss
    if idle:
        print('   열리지 않는 창:', idle)
    return html.replace('</body>', U.pops() + '</body>', 1)
