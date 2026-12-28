"""04 「정미비율과 여덟 가지 이름」에 넣는 세 조각: 두 물음 도표, 「특별」의 조건, 준마이가 전부는 아닌 까닭.
CSS는 이 쪽에만 쓰이므로 build.py가 니혼슈 쪽의 머리에 바로 넣음(다른 쪽은 그대로)."""
from lib import box, chart

CSS = """/* 두 가지 물음으로 갈리는 이름(니혼슈): 네 칸씩 두 줄, 칸은 모두 같은 크기 */
.nmx .ax,.nmx ul{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:5px;text-align:center}
.nmx .ax{font-size:var(--t1);line-height:1.5;letter-spacing:-.02em;color:var(--ink2)}
.nmx p{margin:12px 0 6px;font-size:var(--t1);line-height:1.5;color:var(--ink2)}
.nmx p b{margin-right:6px;font-size:var(--t2);color:var(--ink)}
.nmx li{display:flex;flex-direction:column;align-items:center;justify-content:center;height:84px;padding:0 4px;border-radius:10px;background:color-mix(in srgb,var(--c) 15%,#fff)}
.nmx li b{font-size:var(--t2);line-height:1.35}
.nmx li i{font-style:normal}
.nmx li bdi{margin-top:2px;font-size:var(--t1);line-height:1.4;letter-spacing:-.03em;color:var(--ink2)}
.why2{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:8px}
.why2 li{padding:13px 14px 14px;border-radius:10px;background:color-mix(in srgb,var(--c) 12%,#fff)}
.why2 small{display:block;color:var(--ink2)}
.why2>li>b{display:block;margin-top:2px;font-size:var(--t2);line-height:1.45}
.why2 span{display:block;margin-top:4px;font-size:var(--t1);line-height:1.55;color:var(--ink2)}
.nmx .no{background:none;box-shadow:inset 0 0 0 1.5px var(--line);font-size:var(--t1);color:var(--ink3)}"""

GRAY, OCHRE, GREEN, BLUE = '#8C8377', '#C98A3A', '#4E8A6A', '#3F6FA0'
SOURCES = [
    ('令和6酒造年度 全国新酒鑑評会出品酒の分析について（第18表 アルコール添加量別出品点数）｜酒類総合研究所', 'https://www.nrib.go.jp/data/pdf/nrl/198-01.pdf'),
    ('酒税法基本通達 第86条の6 酒類の表示の基準（特別純米酒, 特別本醸造酒の客観的事項）｜国税庁', 'https://www.nta.go.jp/law/tsutatsu/kihon/sake/8-09a.htm'),
    ('日本酒を楽しむ基礎知識（KUBOTAYA）｜朝日酒造', 'https://magazine.asahi-shuzo.co.jp/lookfor/gUAtp'),
    ('日本酒「久保田 千寿」を徹底解剖（KUBOTAYA）｜朝日酒造', 'https://magazine.asahi-shuzo.co.jp/know/NOei7'),
    ('久保田 千寿 純米吟醸｜朝日酒造', 'https://www.asahi-shuzo.co.jp/kubota/senjyujunmaiginjo/'),
    ('醸造アルコールとはどのような目的で使用しますか？｜酒類総合研究所', 'https://www.nrib.go.jp/sake/sakefaq02.html'),
    ('当蔵の醸造アルコール添加についての考え方｜尾畑酒造', 'https://www.obata-shuzo.com/home/alcohol_tenka.asp'),
    ('日本酒でも偽装 醸造アルコールとは何か（2013）｜日本経済新聞', 'https://www.nikkei.com/article/DGXNASFK0604V_Z01C13A2000000/'),
    ('仲野あかり「出羽桜酒造株式会社の紹介」生物工学 93巻6号（2015）', 'https://www.sbj.or.jp/wp-content/uploads/file/sbj/9306/9306_branch_spirit.pdf'),
    ('Dewazakura Oka Ginjo｜出羽桜酒造', 'https://www.dewazakura.co.jp/en/item/cat03/oka.html'),
    ('Trophy Results 2016（Sake: Ginjo Trophy）｜International Wine Challenge', 'https://www.internationalwinechallenge.com/trophy-results-2016.html'),
    ('出羽桜 桜花吟醸酒（原材料）｜未来堂', 'https://www.miraido-onlineshop.com/item/0104dbz-ouka-b/'),
]


def grid():
    J = lambda t: f'<bdi lang="ja">{t}</bdi>'
    on = lambda c, ko, jp: f'<li style="--c:{c}"><b>{ko}</b>{J(jp)}</li>'
    no = '<li class="no"><span>없음</span></li>'
    jm = '<i>준마이</i> '
    ax = ''.join(f'<span>{t}</span>' for t in ('조건 없음', '70% 이하', '60% 이하', '50% 이하'))
    key = [(GRAY, '준마이', '쌀의 풍미가 넉넉하고 진한 맛. 얼마를 깎든 쌀과 코지로만 빚으면 붙는 이름'), (OCHRE, '혼조조', '알코올을 조금 더해 쌀의 풍미가 알맞고 산뜻한 맛'),
           (GREEN, '긴조', '낮은 온도에서 천천히 발효. 사과나 멜론, 바나나 같은 향'), (BLUE, '다이긴조', '긴조와 같은 방법으로, 쌀을 절반까지 깎아 빚은 술')]
    body = (f'<div class="cells-n nmx"><div class="ax" aria-hidden="true">{ax}</div>'
            '<p><b>쌀과 코지만</b> 이름 앞에 준마이</p><ul>' + on(GRAY, '준마이', '純米') + no + on(GREEN, jm + '긴조', '純米吟醸') + on(BLUE, jm + '다이긴조', '純米大吟醸')
            + '</ul><p><b>양조 알코올을 조금 더함</b> 준마이가 붙지 않음</p><ul>' + no + on(OCHRE, '혼조조', '本醸造') + on(GREEN, '긴조', '吟醸') + on(BLUE, '다이긴조', '大吟醸') + '</ul></div>'
            '<ul class="keyl">' + ''.join(f'<li><i style="background:{c}"></i><b>{a}</b><span>{t}</span></li>' for c, a, t in key) + '</ul>')
    return chart('두 가지 물음으로 갈리는 이름', body, '옆으로는 쌀을 깎은 정도, 위아래로는 양조 알코올의 유무')


def special():
    li = lambda c, s, b, t: f'<li style="--c:{c}"><small>{s}</small><b>{b}</b><span>{t}</span></li>'
    return ('<div class="maker"><h3>「특별」을 붙일 수 있는 경우</h3><p>특별(<bdi lang="ja">特別</bdi>, 토쿠베츠)은 준마이와 혼조조에만 붙는 말. 맛과 색이 특히 좋고, <b>그 까닭을 라벨에 적어야</b> 함. '
            '까닭이 되는 것은 60% 이하로 깎은 쌀, 절반 넘게 쓴 술쌀, 남다른 제조 방법. 알코올을 적게 넣은 것은 까닭이 되지 못함. 같은 60%라도 낮은 온도에서 천천히 빚는 긴조 방식까지 지켜야 긴조, 그 조건이 없는 이름이 특별.</p></div>'
            + chart('같은 「특별」, 다른 까닭', '<ul class="cells-n why2">' + li(OCHRE, '쌀을 많이 깎음', '핫카이산 특별혼조조', '정미비율 <b>55%</b>. 60% 조건에 맞음')
                    + li(GRAY, '술쌀만 사용', '하쿠쓰루 특별준마이', '정미비율은 70%. 대신 효고의 야마다니시키 <b>100%</b>') + '</ul>', '양조장이 밝힌 정미비율과 쌀을 표시 기준에 견준 것'))


def not_all():
    a, b = 146, 56                                                       # 금상: 알코올을 더한 술(전체에서 준마이를 뺀 값), 준마이
    bar = lambda n, c: f'<i style="width:{n / (a + b) * 100:.2f}%;background:{c};color:#17191B">{n}</i>'
    leg = lambda t, n, c, d: f'<span><b style="background:{c};box-shadow:inset 0 0 0 1.5px {d}"></b>{t} {n}</span>'
    return ('<div class="maker"><h3>준마이가 전부는 아님</h3><p>준마이는 등급이 아니라 재료의 이름. 긴조에 알코올을 더하는 까닭도 양을 불리던 시절과 다름. 백미 무게의 10%까지만 넣어, 쌀알에 남을 향을 술로 녹여 내고 맛을 산뜻하게 다듬음. '
            '술을 상하게 하는 균도 덜 자람. 그해의 쌀과 날씨를 많이 타는 준마이에 견주면 <b>일정한 품질</b>을 지키기 쉬운 길. 「구보타」를 빚는 아사히슈조도 품질이 안정되는 것을 양조 알코올의 특징으로 꼽음. '
            '그 「구보타 센주」는 긴조와 준마이 긴조 두 가지. 쌀 품종과 정미비율, 도수가 같고, 긴조에만 알코올을 더함.</p></div>'
            + chart('전국 대회의 금상, 열에 일곱은 준마이가 아닌 술', '<div class="share" style="height:26px">' + bar(a, '#A9BED4') + bar(b, '#CBC7C2') + '</div><div class="share-l">'
                    + leg('알코올을 더한 술', a, '#A9BED4', BLUE) + leg('준마이', b, '#CBC7C2', GRAY) + '</div>', '해마다 긴조로 겨루는 전국신주감평회, 2025년 5월 발표',
                    '금상 202점. 출품은 알코올을 더한 술 477점, 준마이 332점. 출품한 술 가운데 금상을 받은 몫은 31%와 17%. 주류종합연구소 보고 제198호(2024 주조연도). 알코올을 더한 술의 수는 전체에서 준마이를 뺀 값.')
            + box('예: 데와자쿠라의 「오카 긴조」', '원재료는 쌀, 쌀 코지, 양조 알코올. 그래서 준마이가 붙지 않지만, 쌀은 다이긴조만큼 50%까지 깎음. 1980년에 나와 긴조를 널리 알렸고, 2016년에는 국제 대회 IWC에서 <b>긴조 부문 최고상</b>. '
                  '양조장은 한 해에 빚은 술을 모두 영하 5도에 둘 수 있는 저장고를 갖추고, 품질 높은 긴조를 한 해 내내 내보냄.'))
