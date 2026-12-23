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
                  '50개 주 모두에 와이너리가 있지만 네 주가 92% 생산. 나머지 세 주는 아래 마지막 구역에서 설명.')
            + box('AVA는 경계만 규정', '미국의 산지 표시 AVA(American Viticultural Area)는 2026년 현재 280곳이고 그중 154곳이 캘리포니아. '
                  '첫 AVA는 1980년 미주리주의 오거스타. 유럽의 원산지 명칭과 달리 품종도 수확량도 양조법도 정하지 않음.'))
    return mapbox(svg, side)


def ca_map():
    R = [(1, 'mendocino', '멘도시노', NC, '피노 누아, 스파클링'), (2, 'lake', '레이크 카운티', NC, '소비뇽 블랑, 카베르네'),
         (3, 'sonoma', '소노마', NC, '피노 누아, 샤르도네, 진판델'), (4, 'napa', '나파 밸리', NC, '카베르네 소비뇽'),
         (5, 'sierra', '시에라 풋힐스', SF, '오래된 진판델'), (6, 'lodi', '로다이', CV, '진판델, 대량 생산'),
         (7, 'valley', '샌와킨 밸리', CV, '대량 생산의 중심'), (8, 'bay', '샌프란시스코 베이 · 산타크루즈', CC, '카베르네, 피노 누아'),
         (9, 'monterey', '몬터레이', CC, '샤르도네, 피노 누아'), (10, 'paso', '파소 로블스', CC, '카베르네, 론 품종, 진판델'),
         (11, 'santabarbara', '산타바버라', CC, '피노 누아, 샤르도네'), (12, 'south', '사우스 코스트', SC, '테메큘라')]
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
    o = [sec('06', 'inside', '대표 와인의 병 속: 무슨 포도로, 어떻게',
             '나파 밸리와 그 밖의 캘리포니아에서 이름난 와인 열네 병을 골라, 무슨 포도를 얼마나 쓰고 어떤 통에서 얼마나 익히는지 생산자 자료 중심으로 정리. '
             '막대는 품종 비율, 그 아래는 양조와 숙성. 블렌드 비율은 빈티지마다 달라 기준 연도를 함께 표기.')]
    o.append(subh('나파 밸리', '카베르네 소비뇽과 새 프랑스 오크통'))
    o.append(bottles([
        dict(name='오퍼스 원', en='Opus One', place='나파 밸리 · 오크빌',
             grapes=[(CS, 93), (CF, 4), (PV, 2), ('메를로 · 말벡', 1, '#B0566D')], basis='2021년산 블렌드. 메를로와 말벡은 0.5%씩',
             facts=[('밭', '오크빌 서쪽의 네 구획. 토 칼론 안의 두 구획 100에이커와 와이너리를 둘러싼 두 구획 70에이커'),
                    ('양조', '껍질과 우린 기간 19일(2021년산)'),
                    ('숙성', '새 프랑스 오크통에서 19.5개월. 병에서 15개월 더 두고 해마다 10월 1일 출시'),
                    ('함께', '둘째 와인 오버추어(Overture)')]),
        dict(name='스택스 립 와인 셀라 S.L.V.', en="Stag's Leap Wine Cellars S.L.V.", place='나파 밸리 · 스택스 립 디스트릭트',
             grapes=[(CS, 95), (CF, 5)], basis='2023년산. 2021년산은 카베르네 소비뇽 100%',
             facts=[('밭', '화산성 토양의 자기 밭. 가장 오래된 4구획은 1972년 식재'),
                    ('양조', '스테인리스 탱크에서 발효, 젖산 발효 100%'),
                    ('숙성', '새 프랑스 오크통 100%에서 21개월'),
                    ('함께', 'CASK 23: 페이(FAY)와 S.L.V. 두 밭에서 고른 와인. 2020년산은 카베르네 소비뇽 100%, 22개월')]),
        dict(name='로버트 몬다비 토 칼론 리저브', en='Robert Mondavi Winery To Kalon Reserve', place='나파 밸리 · 오크빌',
             grapes=[(CS, 94), (CF, 3), (PV, 3)], basis='2021년산 블렌드',
             facts=[('밭', '오크빌 벤치의 토 칼론 단일 포도밭. 그 가운데 다섯 구획을 골라 사용'),
                    ('숙성', '새 프랑스 오크통 100%에서 20개월. 도수 14.5%'),
                    ('함께', '퓌메 블랑: 로버트 몬다비가 1960년대 말, 오크통에서 익힌 드라이 소비뇽 블랑에 붙인 이름. 루아르의 푸이 퓌메에서 따온 말(Decanter)')]),
        dict(name='도미누스', en='Dominus Estate', place='나파 밸리 · 욘트빌',
             grapes=[(CS, 95), (CF, 5)], basis='2021년산 블렌드',
             facts=[('밭', '나파눅 포도밭 42 ha, 자갈 섞인 점토질. 물을 대지 않는 농법이 원칙'),
                    ('양조', '손 수확, 부드러운 추출'),
                    ('숙성', '프랑스 오크통 18개월, 새 통은 40%'),
                    ('양', '2021년산 3,700상자. 같은 밭에서 나파눅과 오셀로도 생산')]),
        dict(name='조르주 드 라투르 프라이빗 리저브', en='Beaulieu Vineyard Georges de Latour Private Reserve', place='나파 밸리 · 러더퍼드',
             grapes=[(CS, 94), (PV, 6)], basis='2021년산, 생산자 표기. 캐나다 수입사는 97 : 3',
             facts=[('밭', '러더퍼드 서쪽 벤치의 BV 1번, 2번 농장'),
                    ('양조', '일부는 새 프랑스 오크통에서, 나머지는 스테인리스와 콘크리트 탱크에서 발효. 그 뒤 통으로 옮겨 젖산 발효와 숙성'),
                    ('연혁', '1936년산부터 생산, 첫 출시는 1940년. 도수 14.7%')]),
        dict(name='잉글눅 루비콘', en='Inglenook Rubicon', place='나파 밸리 · 러더퍼드',
             grapes=[(CS, 78), (ME, 11), (CF, 6.5), (PV, 4.5)], basis='2023년산 블렌드',
             facts=[('밭', '러더퍼드의 자기 밭 아홉 구획. 구획마다 알맞은 때에 손 수확'),
                    ('숙성', '프랑스 오크통에서 20개월. 그 가운데 26%는 향이 빠진 묵은 통'),
                    ('병입', '2025년 5월. 도수 14.2%')]),
        dict(name='할란 에스테이트', en='Harlan Estate', place='나파 밸리 · 오크빌 서쪽 언덕',
             grapes=[(CS, 70), (ME, 20), (CF, 8), (PV, 2)], basis='포도밭에 심은 비율. 해마다의 블렌드는 미공개',
             facts=[('밭', '97 ha 가운데 포도밭 17 ha, 해발 68~374 m. 전부 비탈, 계단식 밭과 촘촘한 식재'),
                    ('양조', '토착 효모 발효(Decanter)'),
                    ('숙성', '오크통에서 24개월 이상(Decanter)'),
                    ('양', '한 해 평균 2,000상자. 둘째 와인 더 메이든')]),
        dict(name='스크리밍 이글', en='Screaming Eagle Cabernet Sauvignon', place='나파 밸리 · 오크빌',
             facts=[('포도', '카베르네 소비뇽. 생산자는 비율 미공개, 1997년산은 100%(Decanter)'),
                    ('밭', '오크빌의 단일 포도밭 19.4 ha'),
                    ('양조', '구획마다, 압착 단계마다 따로 양조해 100가지가 넘는 원액에서 선별'),
                    ('양', '와인마다 한 해 500~850상자. 메를로 중심의 더 플라이트도 생산'),
                    ('근거', '생산자 자료가 거의 없어 Decanter 기사')]),
        dict(name='케이머스 스페셜 셀렉션', en='Caymus Vineyards Special Selection', place='나파 밸리 · 러더퍼드',
             grapes=[(CS, 100)], basis='2007년 시음 기사의 표기. 생산자 자료는 찾지 못함',
             facts=[('밭', '러더퍼드의 자기 밭에서 고른 포도'),
                    ('숙성', '평균 18개월, 새 통은 많게는 90%(The Wine Cellar Insider). 예전에는 길게 4년까지 통에서 익혔고, 1997년부터 단축(Decanter)'),
                    ('연혁', '1972년 찰스 와그너가 설립. 스페셜 셀렉션은 1975년부터, 좋은 해에만 생산. 와인 스펙테이터 올해의 와인을 두 번(1989, 1994) 받은 유일한 와이너리'),
                    ('나파 밸리 카베르네', '더 널리 파는 기본 와인. 나파의 여러 마을 포도를 섞고 2022년산은 프랑스 오크통 12개월. 새 통 비율은 2005년 Decanter 기사의 35%가 마지막으로 확인한 수치')]),
        dict(name='샤토 몬텔레나 샤르도네', en='Chateau Montelena Chardonnay', place='나파 밸리', kind=WHITE,
             grapes=[('샤르도네', 100)], basis='2023년산 자료',
             facts=[('밭', '나파 남쪽의 서늘한 오크 놀 지구'),
                    ('양조', '토착 효모 발효'),
                    ('숙성', '프랑스 오크통 10개월, 새 통은 25%. 진한 오크와 버터 향을 피하는 방식'),
                    ('1973년산', '젖산 발효를 막고 한 번 쓴 통에서 8개월. 포도는 대부분 소노마산(Decanter)')]),
    ], cols=3))
    o.append(subh('미국 오크통을 쓰는 두 곳', '릿지와 실버 오크'))
    o.append(bottles([
        dict(name='릿지 몬테 벨로', en='Ridge Monte Bello', place='산타크루즈 마운틴스',
             grapes=[(CS, 86), (ME, 10), (PV, 2), (CF, 2)], basis='2022년산 블렌드',
             facts=[('밭', '해발 400~840 m, 갈라진 석회암 위의 점토질 토양. 첫 빈티지 1962년'),
                    ('양조', '줄기를 떼고 알갱이째 발효. 토착 효모, 젖산 발효도 저절로'),
                    ('선별', '31개 원액 가운데 18개를 블라인드 시음으로 선택'),
                    ('숙성', '새 통 100%에서 21개월. 미국 오크 95%, 프랑스 오크 5%')]),
        dict(name='릿지 리턴 스프링스', en='Ridge Lytton Springs', place='소노마 · 드라이 크리크 밸리',
             grapes=[('진판델', 76), ('프티트 시라', 14), ('카리냥', 7), ('그 밖', 3, '#B9BEC4')], basis='2023년산. 그 밖은 알리칸테 부셰 2, 마타로 1',
             facts=[('밭', '동쪽 구획은 1901년과 1910년에 진판델, 프티트 시라, 카리냥을 섞어 심은 밭. 1990년대에 심은 구획도 함께 사용'),
                    ('양조', '토착 효모 발효, 젖산 발효도 저절로'),
                    ('숙성', '자연 건조한 미국 오크통 100%에서 16개월. 새 통은 19%, 다섯 해 넘은 통이 58%')]),
        dict(name='실버 오크 알렉산더 밸리', en='Silver Oak Alexander Valley', place='소노마 · 알렉산더 밸리',
             grapes=[(CS, 95), (CF, 2), (PV, 2), (ME, 1)], basis='2022년산 블렌드',
             facts=[('밭', '알렉산더 밸리의 자기 밭'),
                    ('숙성', '미국 오크통에서 24개월. 2019년산은 새 통과 한 번 쓴 통이 절반씩(Decanter)'),
                    ('연혁', '1972년 레이먼드 덩컨과 저스틴 마이어가 설립. 처음 낸 와인도 대부분 알렉산더 밸리의 포도'),
                    ('통', '미주리의 통 공장 디 오크(The Oak)를 2015년 완전히 인수해 직접 제작')]),
        dict(name='실버 오크 나파 밸리', en='Silver Oak Napa Valley', place='나파 밸리',
             grapes=[(CS, 77), (ME, 14), (PV, 4), (CF, 3), (MB, 2)], basis='2021년산 블렌드',
             facts=[('밭', '1999년부터 소다 캐니언 랜치가 중심. 다른 밭의 포도도 함께 사용'),
                    ('숙성', '미국 오크통에서 24개월. 새 통 80%, 한 번 쓴 통 20%(생산자 누리집). 2014년산은 새 통 85%'),
                    ('맛', '알렉산더 밸리보다 진하고 묵직한 쪽. 병에서 더 익혀 한 해 늦게 출시')]),
    ], cols=2))
    o.append(paris.silver())
    o.append(paris.oak())
    o.append('<p class="note">라벨에 카베르네 소비뇽이라고 적힌 와인도 한 품종만은 아님. 품종 표기 기준이 75%라서 S.L.V. 2023년산은 카베르네 프랑 5%, '
             '토 칼론 리저브 2021년산은 다른 품종 6%를 섞은 블렌드. 규정은 아래 <a href="#labels">라벨 읽기</a>에 정리.</p>')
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
                 '찬 태평양과 가까운 해안은 서늘하고, 산맥 너머 내륙은 더움. 캘리포니아에서는 남북보다 바다에서 얼마나 떨어졌는지가 기후를 좌우.'))
    b.append(ca_map())
    ac = lambda a: a * 0.404686 / 10000
    gr = [('카베르네 소비뇽', ac(94906), RED), ('샤르도네', ac(85840), WHITE), ('피노 누아', ac(46899), RED), ('진판델', ac(35906), RED), ('메를로', ac(31924), RED),
          ('소비뇽 블랑', ac(17663), WHITE), ('피노 그리', ac(16034), WHITE), ('프렌치 콜롬바드', ac(15290), WHITE, '대량 생산용'), ('시라', ac(14290), RED),
          ('프티트 시라', ac(11757), RED)]
    b.append('<div class="g2">'
             + chart('캘리포니아의 품종', hbar(gr, d=2, lw='9em'), '2024 · 만 ha', '미국 농무부 통계의 에이커를 헥타르로 환산(1에이커 = 0.4047 ha). 빨강은 적포도, 금색은 청포도.')
             + '<div>'
             + chart('포도는 어디서 수확하나', share([('샌와킨 밸리', 44.2, CV), ('로다이 일대', 19.3, '#D0B458'), ('그 밖(해안 산지 포함)', 36.5, '#B9BEC4')], d=1),
                     '2025 수확량 %', '2025년 캘리포니아 양조용 포도 수확량은 276만 톤. 이름난 나파 밸리는 캘리포니아 수확량의 4% 안팎.')
             + box('진판델의 정체', '진판델은 오랫동안 미국 고유 품종으로 여겨짐. 2001년 유전자 분석으로 크로아티아의 츠를레나크 카슈텔란스키, '
                   '이탈리아 풀리아의 프리미티보와 같은 품종으로 확인. 분홍빛의 달콤한 화이트 진판델도 같은 적포도로 양조.')
             + '</div></div>')
    b.append('</section>')

    # 03 나파 밸리 — 따로 다루는 산지
    b.append(sec('03', 'napa', '나파 밸리',
                 '길이 약 50 km의 좁은 골짜기. 수확량은 캘리포니아의 4%뿐인데 포도값은 주 평균의 약 6.8배.'))
    GREY = '#B9BEC4'
    why = ('<div><ul class="terms">'
           '<li><b>첫 AVA</b>1981년 지정. 캘리포니아에서 첫째, 미국 전체에서 둘째. 안쪽에 작은 AVA 17곳.</li>'
           '<li><b>작은 규모</b>재배 면적 19,108 ha(47,216에이커). 캘리포니아 양조용 포도 수확량의 4%.</li>'
           '<li><b>가족 경영</b>와이너리 약 475곳, 그 가운데 95%가 가족 소유.</li>'
           '<li><b>농지 보전</b>1968년 나파 밸리 농업 보전 지구(Agricultural Preserve) 지정. 생산자 단체 설명으로는 이런 제도로 미국 첫 사례.</li>'
           '<li><b>한 품종 집중</b>카베르네 소비뇽이 재배 면적의 54%. 진하고 잘 익은 과일 맛이 특징. 오크빌, 러더퍼드, 스택스 립 디스트릭트가 이름난 마을.</li>'
           '<li><b>1976년 파리</b>5월 24일 파리의 블라인드 시음회에서 스택스 립 와인 셀라의 카베르네 소비뇽이 레드 1위, 샤토 몬텔레나의 샤르도네가 화이트 1위. '
           '둘 다 나파 밸리 와이너리의 1973년산이고, 두 병은 스미스소니언 국립미국사박물관 소장.</li>'
           '<li><b>라벨 규정</b>나파 카운티 안에 온전히 든 AVA 이름을 적은 와인은 라벨에 Napa Valley도 함께 표기. 1990년 1월 1일 이후 병입한 와인부터 적용하는 캘리포니아 주법.</li>'
           '</ul><p class="note">AVA 지정 연도와 순서, 면적, 수확량 비중, 와이너리 수, 품종 비중은 생산자 단체 나파 밸리 빈트너스(Napa Valley Vintners) 자료.</p></div>')
    price = chart('양은 4%, 값은 약 6.8배',
                  '<p class="fc-wh">수확량 · 캘리포니아 전체 가운데 %</p>'
                  + hbar([('나파 밸리', 4, NC), ('그 밖의 산지', 96, GREY)], unit='%', maxv=100, lw='7em')
                  + '<p class="fc-wh" style="margin-top:16px">포도값 · 2025년 톤당 평균</p>'
                  + hbar([('나파 카운티', 6635.85, NC, '4구역 · 모든 포도'), ('캘리포니아 평균', 977.76, GREY, '모든 품종'),
                          ('캘리포니아 평균', 2122.49, '#DADDE0', '카베르네 소비뇽만')], fmt=lambda v: f'${v:,.2f}', lw='7em'),
                  '적은 양, 높은 값',
                  '포도값은 캘리포니아 식품농업부와 미국 농무부의 Grape Crush Report 2025년 확정치(2026년 4월 30일). 나파 카운티인 4구역의 6,635.85달러는 '
                  '캘리포니아 구역 가운데 최고가이고, 주 평균 977.76달러로 나누면 약 6.8배. 셋째 막대는 참고용으로, 카베르네 소비뇽만 따진 주 평균.')
    w76 = winelist([
        ('스택스 립 와인 셀라 S.L.V.', "Stag's Leap Wine Cellars S.L.V.", '1973년산 카베르네 소비뇽. 같은 집의 캐스크 23(CASK 23)도 자사 밭 카베르네'),
        ('샤토 몬텔레나 샤르도네', 'Chateau Montelena Chardonnay', '1973년산. 양조는 마이크 그르기치'),
    ], '1976년 파리 시음회 1위 와인')
    b.append(cards([
        dict(no='NORTH COAST', name='나파가 이름난 까닭', color=NC, soft=SOFT[RED], line='수확량, 포도값, 이력', feat='따로 다루는 산지',
             spec=[('수확량', '캘리포니아의 4%'), ('포도값', '주 평균의 약 6.8배'), ('AVA 지정', '1981년')],
             desc='<b>이 페이지가 나파를 따로 다루는 까닭.</b> 수확량은 캘리포니아의 4%뿐인데 2025년 포도값은 주 평균의 약 6.8배. '
                  '1981년 캘리포니아에서 가장 먼저 AVA로 지정된 곳이고, 1976년 파리 시음회에서 레드와 화이트 1위를 모두 이곳 와이너리가 차지. '
                  '양은 적고 값은 높은 산지라 다른 산지와 묶지 않고 한 구역으로 분리.',
             body='<div class="g2" style="margin-top:16px">' + why + '<div>' + price + w76 + '</div></div>',
             chips=[('파리의 심판 자세히', '#paris'), ('오퍼스 원과 로버트 몬다비', '#opus')]),
    ], cols=1))
    nwines = (f'<div style="--fc:{NC};--fs:{SOFT[RED]}">'
              + winelist([
                  ('보리우 빈야드 조르주 드 라투르 프라이빗 리저브', 'Georges de Latour Private Reserve', 'Beaulieu Vineyard의 카베르네 소비뇽. 첫 빈티지 1936년'),
                  ('잉글눅 루비콘', 'Inglenook Rubicon', '와이너리 설립 1879년. 대표 레드 루비콘은 1978년부터 생산'),
                  ('케이머스 스페셜 셀렉션', 'Caymus Vineyards Special Selection', '카베르네 소비뇽. 와인 스펙테이터 올해의 와인 두 번(1989, 1994)'),
              ], '러더퍼드')
              + winelist([
                  ('로버트 몬다비 와이너리', 'Robert Mondavi Winery', '토 칼론 포도밭(To Kalon Vineyard). 1966년 로버트 몬다비가 개장'),
                  ('오퍼스 원', 'Opus One', '필리프 드 로칠드 남작과 로버트 몬다비의 합작. 첫 빈티지 1979년'),
              ], '오크빌')
              + winelist([
                  ('조셉 펠프스 인시그니아', 'Joseph Phelps Vineyards Insignia', '세인트 헬레나. 보르도식 레드 블렌드. 첫 빈티지 1974년'),
                  ('도미누스', 'Dominus Estate', '욘트빌 나파눅 포도밭. 크리스티앙 무엑스. 첫 빈티지 1983년'),
                  ('슈램스버그 블랑 드 블랑', 'Schramsberg Blanc de Blancs', '칼리스토가. 1969년산이 1972년 베이징에서 닉슨 대통령의 건배에 사용'),
              ], '그 밖의 마을')
              + '</div>')
    b.append('<div class="g2">'
             + chart('나파 밸리 개략도', napa(), '위치를 단순하게 그린 그림',
                     '남쪽 끝 카르네로스는 소노마와 걸친 곳. 바다 안개로 서늘해 피노 누아와 샤르도네를, 가운데와 북쪽은 카베르네 소비뇽을 재배. 산비탈 산지는 안개 위에 있어 일조 시간이 긴 편.')
             + chart('나파 밸리의 대표 와인', nwines, '마을별 정리',
                     '1976년 파리 시음회 1위 두 와인은 위 카드에 표시.')
             + '</div>')
    b.append(paris.opus())
    b.append('</section>')

    # 04 파리의 심판과 오퍼스 원(napa 구역 끝)은 paris.py
    b.append(paris.section('04'))

    # 05 캘리포니아의 다른 산지
    b.append(sec('05', 'regions', '캘리포니아의 다른 산지',
                 '아래 네 곳은 나파 밸리의 일부가 아닌 별개의 산지. 소노마는 나파의 서쪽 이웃, 나머지는 센트럴 코스트와 내륙에 위치.'))
    b.append(cards([
        dict(no='NORTH COAST', name='소노마', color=NC, soft=SOFT[RED], line='나파보다 넓고 다양',
             spec=[('서늘한 곳', '러시안 리버 밸리, 소노마 코스트'), ('따뜻한 곳', '드라이 크리크, 알렉산더 밸리')],
             desc='바다 쪽 러시안 리버 밸리는 피노 누아와 샤르도네, 내륙 드라이 크리크 밸리는 진판델, 알렉산더 밸리는 카베르네 소비뇽이 우수.',
             wines=[('부에나 비스타 와이너리', 'Buena Vista Winery', '1857년 설립, 소노마 마을 바로 바깥. 생산자 설명으로는 캘리포니아 첫 프리미엄 와이너리'),
                    ('릿지 리튼 스프링스', 'Ridge Lytton Springs', '드라이 크리크 밸리. 수령 100년이 넘는 포도나무 밭. 1991년부터 릿지 소유')]),
        dict(no='CENTRAL COAST', name='산타바버라 · 몬터레이', color=CC, soft=CS_, line='서늘한 해안',
             spec=[('품종', '피노 누아, 샤르도네'), ('이름난 곳', '산타 리타 힐스, 산타 루시아 하일랜즈')],
             desc='골짜기가 바다 쪽으로 열려 있어 찬 바람과 안개가 깊이 유입. 남쪽인데도 서늘한 까닭.'),
        dict(no='CENTRAL COAST', name='파소 로블스', color=CC, soft=CS_, line='따뜻한 내륙',
             spec=[('품종', '카베르네 소비뇽, 시라, 그르나슈, 진판델')],
             desc='낮이 덥고 밤이 서늘함. 시라, 그르나슈 같은 프랑스 론 지방 품종으로 유명.'),
        dict(no='INLAND', name='로다이 · 시에라 풋힐스', color=CV, soft=SOFT[WHITE], line='오래된 진판델',
             spec=[('로다이', '센트럴 밸리 북쪽'), ('시에라 풋힐스', '골드러시 때의 산지')],
             desc='수령이 오래된 진판델 밭이 남아 있음. 센트럴 밸리 남쪽 샌와킨 밸리는 값싼 대량 생산 와인의 중심.'),
    ], cols=2))
    b.append('</section>')

    # 06 병 속, 07 라벨
    b.append(inside())

    b.append(sec('07', 'labels', '라벨 읽기', '유럽 라벨이 산지를 앞세운다면 미국 라벨은 품종을 앞세움. 라벨에 적은 말이 병 속 와인의 몇 %에 해당해야 하는지를 법으로 규정.'))
    lab = hbar([('품종 이름', 75, '#6FB3C1'), ('주 · 카운티 이름', 75, '#6FB3C1'), ('AVA 이름', 85, '#3F97A8'), ('빈티지(AVA 표기 와인)', 95, '#1F7A8C'),
                ('Estate Bottled', 100, '#145A68')], unit='%', maxv=100, lw='11em')
    ok, no = '<b class="ck y">●</b>', '<span class="ck n">—</span>'
    b.append('<div class="g2">'
             + chart('라벨에 적으려면 최소 몇 %', lab, '연방 규정',
                     '주마다 더 엄격하게 정할 수 있음. 캘리포니아라고 적으려면 캘리포니아 포도 100%여야 함. 오리건은 품종 90%(일부 품종 75%)와 산지 95%, 워싱턴은 산지 95%를 요구.')
             + '<div>'
             + table(['무엇을 정하나', '프랑스 AOC', '미국 AVA'], [
                 ['산지 경계', ok, ok], ['쓸 수 있는 품종', ok, no], ['수확량 상한', ok, no], ['양조·숙성 방법', ok, no]], cls='ckt')
             + chart('법에 없는 말', '<ul class="terms"><li><b>Reserve</b>연방 규정에 정의가 없음. 생산자가 붙이는 이름.</li>'
                     '<li><b>Old Vine</b>수령 기준이 법에 없음.</li>'
                     '<li><b>Meritage</b>보르도 품종을 섞은 와인에 쓰는 민간 협회의 상표.</li></ul>', '믿을 것은 생산자')
             + '</div></div></section>')

    # 06 다른 주
    b.append(sec('08', 'states', '오리건 · 워싱턴 · 뉴욕', '캘리포니아 밖의 세 주는 기후가 서로 전혀 다름.'))
    b.append(cards([
        dict(no='OREGON', name='오리건', color=C, soft=CS_, line='피노 누아',
             spec=[('피노 누아', '재배 면적의 59%'), ('면적', '1.8만 ha'), ('AVA', '23곳')],
             desc='윌래밋 밸리가 중심. 서늘하고 비가 잦아 부르고뉴 품종이 잘 맞음. 라벨 규정이 미국에서 가장 엄격.'),
        dict(no='WASHINGTON', name='워싱턴', color=C, soft=CS_, line='산맥 너머의 사막',
             spec=[('품종', '카베르네 소비뇽, 메를로, 리슬링, 시라'), ('AVA', '22곳')],
             desc='포도밭은 대부분 캐스케이드산맥 동쪽 컬럼비아 밸리에 분포. 산맥이 비를 막아 건조하고, 강물을 끌어 재배. 여름 일조가 긴 편.'),
        dict(no='NEW YORK', name='뉴욕', color=C, soft=CS_, line='호숫가의 리슬링',
             spec=[('중심', '핑거 레이크스'), ('품종', '리슬링')],
             desc='겨울이 매우 춥지만 깊은 호수가 기온을 누그러뜨림. 독일과 닮은 서늘한 기후에서 리슬링 생산.'),
    ]))
    b.append(chart('같은 위도, 다른 기후', '<div class="narrow">' + latitude() + '</div>', '주요 산지의 위도',
                   '나파는 시칠리아, 윌래밋 밸리는 보르도와 위도가 비슷. 그런데도 캘리포니아 해안이 서늘한 것은 찬 바다와 안개 때문. 위도만으로는 기후 짐작 불가.'))
    b.append('</section>')

    html = page(
        key='usa', title='미국 와인 — 와인의 세계',
        search='미국 주별 와인 생산 비중 지도, 캘리포니아 산지 지도와 품종, 나파 밸리를 따로 다루는 까닭과 대표 와인, 나파 밸리 개략도, 1976년과 2006년 파리의 심판에 나온 와인 스무 종과 순위, 샤토 몬텔레나, 오퍼스 원(오푸스 원)과 로버트 몬다비의 관계, AVA와 라벨 표기 규정, 오퍼스 원·S.L.V.·도미누스·릿지 몬테 벨로 등 대표 와인의 품종 비율과 오크통, 오리건·워싱턴·뉴욕, 유럽 산지와의 위도 비교를 그림으로 정리.',
        kicker=kicker('usa'), h1='품종 이름을 앞세우는<br><em>미국</em>',
        sub='세계에서 와인을 가장 많이 마시는 나라. 산지 이름을 외워야 하는 유럽과 달리 <b>라벨에 품종을 크게 표기</b>. '
            '생산의 80%가 캘리포니아산.',
        facts=[('3,190', '만 hl', '2025년 소비량. <b>세계 1위</b>.'), ('2,000', '만 hl', '2025년 생산량. 세계 4위.'),
               ('280', '곳', 'AVA 수. 그중 154곳이 캘리포니아.'), ('79.7', '%', '캘리포니아의 생산 비중(2022).')],
        toc=[('map', '주별 지도', C), ('california', '캘리포니아', CV), ('napa', '나파 밸리', NC), ('paris', '파리의 심판', '#8C2F4A'), ('regions', '캘리포니아의 다른 산지', SF), ('inside', '대표 와인의 병 속', '#93344D'),
             ('labels', '라벨 읽기', INK3), ('states', '다른 세 주', '#3F97A8')],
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
        ] + paris.SOURCES,
        pager=country_pager('usa'))
    miss, idle = U.gap_check(html + U.pops())
    assert not miss, miss
    if idle:
        print('   열리지 않는 창:', idle)
    return html.replace('</body>', U.pops() + '</body>', 1)
