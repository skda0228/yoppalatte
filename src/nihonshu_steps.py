"""니혼슈와 본격소주의 빚는 순서, 그리고 단추 하나로 줄인 아와모리. 어느 폭에서나 한 줄, 칸 크기는 모두 같게. 칸을 누르면 설명 창.
칸의 이름은 세 글자까지(폰에서 한 줄에 여덟 칸이 들어가는 길이). 긴 이름과 설명은 창 안에만."""
import art
from nihonshu_meishu import pop

NI, SHO, AWA = '#2F4B7C', '#9A4A2A', '#1F7A8C'


def _steam(c):
    """김이 오르는 찜통."""
    return ('<svg class="pic" viewBox="0 0 80 80" aria-hidden="true"><path d="M27,30q-5,-6 0,-11t0,-11M40,30q-5,-6 0,-11t0,-11M53,30q-5,-6 0,-11t0,-11" fill="none" stroke="#A9B8BE" stroke-width="3.4" stroke-linecap="round"/>'
            '<path d="M14,36H66L62,70H18Z" fill="#D9B98A"/><path d="M14,36H66L65.200,43H14.800Z" fill="#C79F6B"/><path d="M16.500,57H63.500L63,62H17Z" fill="#A87F4F"/><path d="M28,43L30,57M40,43V57M52,43L50,57" stroke="#C09A68" stroke-width="1.600"/></svg>')


def _tank(c):
    """저장 탱크."""
    return ('<svg class="pic" viewBox="0 0 80 80" aria-hidden="true"><rect x="18" y="14" width="44" height="54" rx="8" fill="#D5DDE1"/><rect x="48" y="14" width="14" height="54" rx="7" fill="#B4C0C6"/>'
            '<ellipse cx="40" cy="16" rx="22" ry="6" fill="#E9EEF0"/><path d="M18,34H62M18,50H62" stroke="#A9B6BC" stroke-width="1.600"/><path d="M24,68V74M56,68V74" stroke="#8D9BA2" stroke-width="4" stroke-linecap="round"/><circle cx="33" cy="60" r="3.400" fill="#8D9BA2"/></svg>')


def _grain(c):
    """코지 칸: 흩어진 쌀알. 니혼슈는 황국의 노랑, 소주는 흑국의 검정."""
    return f'<svg class="pic" viewBox="0 0 80 80" aria-hidden="true">{art.kojimai(c)}</svg>'


def _vat(n):
    """덧술을 더할 때마다 차오르는 통."""
    y = {1: 56, 2: 44, 3: 28}[n]
    x = 15 + (y - 14) * 5 / 58
    dots = ''.join(f'<circle cx="{a}" cy="{b}" r="2.600" fill="#FFFDF6"/>' for a, b in ((29, 64), (41, 66), (52, 63), (34, 52), (47, 53), (28, 41), (41, 42), (53, 40)) if b > y + 5)
    return (f'<svg class="pic" viewBox="0 0 80 80" aria-hidden="true"><path d="M{x:.1f},{y}H{80 - x:.1f}L60,72H20Z" fill="#E3CF9F"/>{dots}'
            '<path d="M15,14L20,72H60L65,14" fill="none" stroke="#A9794A" stroke-width="4" stroke-linejoin="round" stroke-linecap="round"/></svg>')


# id: (칸 이름, 그림 낱말 또는 함수, 창 제목, 원어, [(항목, 글)])
S = {
    'ni-polish': ('정미', '쌀', '정미', '精米', [('왜', '쌀의 겉에 많은 단백질과 지방은 술의 향과 맛을 해침'), ('얼마나', '현미 1.4 kg 남짓을 백미 1 kg이 되게 깎으면 정미비율 70%. 긴조는 60% 이하, 다이긴조는 50% 이하')]),
    'ni-steam': ('찌기', _steam, '씻기 · 불리기 · 찌기', '洗米・浸漬・蒸米', [('왜', '물을 너무 먹은 쌀은 술덧에서 지나치게 녹아 맛이 어지러워짐'), ('어떻게', '담그는 시간을 재어, 머금는 물의 양을 <b>1% 안팎</b>까지 맞춘 뒤 찜. 이름은 한정 흡수')]),
    'ni-koji': ('코지', lambda c: _grain('#C9A227'), '코지 만들기', '製麹', [('왜', '쌀의 녹말을 당으로 바꿔 줄 효소를 얻으려고'), ('어떻게', '찐 쌀에 황국을 뿌리고, 첫날은 천으로 싸서 따뜻하게. 곰팡이가 자라며 열을 내는 둘째 날은 상자에 나누어 식힘. <b>43~45시간</b>이면 완성')]),
    'ni-shubo': ('밑술', '효모', '밑술(주모)', '酒母', [('왜', '큰 통에 담기 전에 효모부터 넉넉히 키우려고. 일본말로 슈보, 또는 모토(酛)'), ('어떻게', '<b>젖산</b>으로 시큼하게 만들어 잡균을 막음. 젖산균이 만들기를 기다리면 약 4주, 젖산을 넣으면 약 2주')]),
    'ni-three': ('덧술', lambda c: _vat(3), '덧술 세 번(삼단 담금)', '三段仕込み', [('왜', '한 번에 부으면 효모가 묽어져 발효가 늦어지고 잡균이 낌'), ('어떻게', '나흘에 세 번 나누어 더함. 첫날 소에(添), 둘째 날은 효모가 불어나게 쉬는 오도리(踊り), 셋째 날 나카(仲), 넷째 날 도메(留)')]),
    'ni-moromi': ('발효', '모로미', '모로미', 'もろみ', [('어떻게', '10~18℃의 낮은 온도에서 약 3주. 코지가 당을 만드는 대로 효모가 알코올로 바꿈'), ('도수', '한 주쯤에 가장 왕성하고, 3주쯤 잠잠해지면 <b>약 18~20%</b>')]),
    'ni-soe': ('덧술', lambda c: _vat(1), '첫 덧술, 소에', '添仕込み', [('때', '나흘 가운데 첫날'), ('담는 것', '밑술에 찐 쌀, 코지, 물'), ('이튿날', '아무것도 더하지 않고 효모가 불어나기를 기다림. 이름은 오도리(踊り)')]),
    'ni-naka': ('덧술', lambda c: _vat(2), '둘째 덧술, 나카', '仲仕込み', [('때', '셋째 날'), ('담는 것', '찐 쌀, 코지, 물을 다시 더함'), ('까닭', '한 번에 부으면 효모가 묽어져 잡균에 지기 때문')]),
    'ni-tome': ('덧술', lambda c: _vat(3), '마지막 덧술, 도메', '留仕込み', [('때', '넷째 날'), ('담는 것', '찐 쌀, 코지, 물을 마지막으로 더함'), ('그다음', '10~18℃에서 약 3주 발효해 <b>약 18~20%</b>까지')]),
    'ni-press': ('짜기', '거르기', '짜서 거르기', '上槽', [('하는 일', '술과 술지게미로 나눔. 법은 니혼슈를 「거른 것」으로 정하니, 여기서 비로소 니혼슈'), ('조심할 것', '산소에 닿으면 맛이 떨어지므로 낮은 온도에서 세게 누르지 않고 짬')]),
    'ni-store': ('저장', _tank, '데우기 · 저장 · 물 맞추기', '火入れ・貯蔵・割水', [('데우기', '60~70℃로 데워 잡균을 죽이고 효소를 멈춤. 저장 전과 병에 담을 때, 보통 두 번. 일본말로 히이레(火入れ)'), ('물 맞추기', '18~20%인 술에 물을 더해 마시기 좋은 <b>15~16%</b>로')]),
    'sho-steam': ('찌기', _steam, '원료 찌기', '蒸し', [('하는 일', '코지를 피울 쌀이나 보리, 나중에 더할 고구마나 곡물을 찜')]),
    'sho-koji': ('코지', lambda c: _grain('#4A4A4A'), '코지', '麹', [('재료', '대개 쌀이나 보리. 고구마로 만든 코지도 있음'), ('왜', '녹말을 당으로 바꾸고, 흑국이나 백국의 <b>구연산</b>으로 잡균을 막음. 니혼슈에서 젖산이 하는 일을 맡음')]),
    'sho-first': ('밑술', '효모', '1차 모로미', '一次もろみ', [('하는 일', '코지와 물에 효모를 넣어 먼저 충분히 키움. 니혼슈의 밑술에 해당')]),
    'sho-second': ('덧술', lambda c: _vat(3), '2차 모로미', '二次もろみ', [('하는 일', '밑술에 <b>찐 고구마나 곡물</b>과 물을 더해 약 2주 발효. 이때 더한 재료가 고구마소주, 보리소주 같은 이름이 됨'), ('역사', '1903년 무렵 가고시마 시내에서 시작한 방법. 효모를 먼저 키워 두려는 것')]),
    'sho-still': ('증류', '내리기', '단식 증류 한 번', '単式蒸留', [('하는 일', '한 번만 내려 원료의 향을 남김'), ('두 갈래', '보통 기압에서 끓이는 상압은 원료의 맛이 진하고, 기압을 낮춰 낮은 온도에서 끓이는 감압은 가벼움')]),
    'sho-store': ('저장', _tank, '저장과 블렌드', '貯蔵・ブレンド', [('하는 일', '전년도부터 익힌 원주와 섞어 맛을 맞춤'), ('도수', '물을 더해 대개 20%나 25%')]),
}
# 칸 이름 아래에 적는 일본어. 폰의 좁은 칸에도 들어가게 세 글자까지
UNDER = {'ni-polish': '精米', 'ni-steam': '蒸米', 'ni-koji': '製麹', 'ni-shubo': '酒母', 'ni-three': '三段', 'ni-moromi': '発酵', 'ni-soe': '添', 'ni-naka': '仲', 'ni-tome': '留', 'ni-press': '上槽', 'ni-store': '貯蔵', 'sho-steam': '蒸し', 'sho-koji': '製麹', 'sho-first': '一次', 'sho-second': '二次', 'sho-still': '蒸留', 'sho-store': '貯蔵'}
KEY = {'ni-press', 'sho-still'}         # 두 갈래가 갈라지는 단계
SIX = ['sho-steam', 'sho-koji', 'sho-first', 'sho-second', 'sho-still', 'sho-store']
# 맨 위 그림: 여덟 칸짜리 자리에 두 술의 같은 단계를 위아래로 맞춤. (칸 번호, 단계)
TOP = [('니혼슈', NI, list(enumerate(['ni-polish', 'ni-steam', 'ni-koji', 'ni-shubo', 'ni-soe', 'ni-naka', 'ni-tome', 'ni-press'], 1)), (4, 7, '밑술과\u00a0덧술\u00a0세\u00a0번, 우리\u00a0식으로\u00a0세면\u00a0사양주')),
       ('본격소주', SHO, [(2, 'sho-steam'), (3, 'sho-koji'), (4, 'sho-first'), (5, 'sho-second'), (8, 'sho-still')], (4, 5, '덧술\u00a0한\u00a0번, 이양주'))]
EIGHT = ['ni-polish', 'ni-steam', 'ni-koji', 'ni-shubo', 'ni-three', 'ni-moromi', 'ni-press', 'ni-store']


def _icon(k, c, style):
    w = S[k][1]
    return (w(c) if callable(w) else art.picto(w, c, 'drop')).replace('<svg ', f'<svg style="{style}" ', 1)


def _cell(k, c, g, gap, arrow, at='', way=0):
    on = k in KEY
    head = 'position:absolute;top:50%;margin:-3px 0 0 -4px;width:5px;height:5px;border-top:1.5px solid var(--ink3);border-right:1.5px solid var(--ink3);transform:rotate(45deg)'
    line = f'<i style="position:absolute;top:50%;right:calc(100% + {gap} / 2);width:calc({way * 100}% + {way} * {gap});border-top:1.5px solid var(--line)"></i>' if way else ''
    return (f'<button type="button" data-pop="st-{k}" data-g="{g}" aria-label="{S[k][2]} 설명 열기" style="{at}position:relative;display:grid;justify-items:center;gap:5px;padding:10px 0 9px;border-radius:10px;'
            f'background:var(--tint{"2" if on else ""}){f";box-shadow:inset 0 0 0 1.5px {c}" if on else ""}">'
            + line + (f'<i style="left:calc({gap} / -2);{head}"></i>' if arrow else '') + _icon(k, c, 'width:clamp(26px,6.4vw,54px);height:auto')
            + f'<b style="font:600 clamp(.8125rem,.7rem + .55vw,1.0625rem)/1.3 var(--sans);letter-spacing:-.03em;white-space:nowrap">{S[k][0]}</b><small class="j" lang="ja" style="margin-top:-4px;font-size:clamp(.75rem,.62rem + .5vw,.9rem);line-height:1.4;white-space:nowrap">{UNDER[k]}</small></button>')


GAP = 'clamp(3px,1vw,12px)'


def row(keys, c, g):
    """한 줄. 칸 수만큼 똑같이 나누고, 이름은 줄을 바꾸지 않음."""
    gap = GAP if len(keys) > 6 else 'clamp(5px,1vw,12px)'
    return f'<div style="display:grid;grid-template-columns:repeat({len(keys)},minmax(0,1fr));gap:{gap}">' + ''.join(_cell(k, c, g, gap, i) for i, k in enumerate(keys)) + '</div>'


def top():
    """두 술의 빚는 순서를 위아래로 견줌. 같은 단계는 같은 자리, 칸은 모두 같은 크기. 묶음표는 밑술과 덧술의 횟수."""
    o = '<div class="flow" style="margin-top:20px">'
    for i, (n, c, cells, (a, b, word)) in enumerate(TOP):
        o += f'<div class="fl" style="--c:{c}"><b>{n}</b><div style="display:grid;grid-template-columns:repeat(8,minmax(0,1fr));gap:6px {GAP}">'
        was = None
        for at, k in cells:
            o += _cell(k, c, f'st{i}', GAP, was, f'grid-column:{at};', at - was - 1 if was else 0)
            was = at
        o += (f'<i style="grid-column:{a}/{b + 1};padding-top:5px;border-top:2px solid {c};font:400 var(--t1)/1.45 var(--sans);text-align:center;text-wrap:balance;letter-spacing:-.03em;color:{c}">{word}</i></div></div>')
    return (o + '<p class="memo">덧술은 밑술에 재료를 더해 양을 늘리는 일. 한 번에 부으면 효모가 묽어져 잡균이 끼므로 니혼슈는 나흘에 걸쳐 세 번 나누어 더함. 네 번 담그면 사양주, 두 번 담그면 이양주. 칸을 누르면 설명</p>'
            '<button type="button" class="nt" data-pop="awamori">오키나와의 소주, 아와모리</button></div>')


def eight():
    return '<div class="flow" style="margin-top:20px">' + row(EIGHT, NI, 'st-ni') + '<p class="memo">덧술 한 칸에 세 번의 덧술을 묶음. 칸을 누르면 설명</p></div>'


def shochu():
    return '<div class="flow" style="margin-top:20px">' + row(SIX, SHO, 'st-sho') + '<p class="memo">칸을 누르면 설명</p></div>'


def pops():
    c = {'ni': NI, 'sho': SHO}
    n = {'ni': '니혼슈', 'sho': '본격소주'}
    o = ''
    for k, (_a, _w, h, ja, dl) in S.items():
        t = k.split('-')[0]
        o += pop('st-' + k, n[t] + ' 빚는 순서', h, ja, _icon(k, c[t], 'flex:none;width:92px;height:92px'), dl, '')
    return o


def awamori(old):
    """본문에서 덜어 낸 아와모리. 단추 하나와 이 창 하나. old: 시쓰기 그림."""
    return pop('awamori', '오키나와의 소주', '아와모리', '泡盛', old, [
        ('한마디로', '쌀을 모두 <b>흑국 코지</b>로 만들어 물과 함께 한 번에 담그고, 한 번 증류한 오키나와의 술. 찐 고구마나 곡물을 나중에 더하는 규슈의 소주와 갈리는 점'),
        ('왜 흑국', '신맛(구연산)을 많이 만드는 곰팡이라, 더운 섬에서도 술덧이 상하지 않음'),
        ('쌀', '대부분 알이 긴 <b>타이 쌀</b>. 술 자체도 15세기 중엽 시암(지금의 타이)에서 왔다는 것이 정설이고, 중국 푸젠성을 꼽는 연구도 있음'),
        ('도수', '증류 직후 약 50%. 물을 더해 30~40%로 낮춤'),
        ('구스(古酒)', '3년 이상 익힌 아와모리. 섞은 술은 <b>가장 어린 술</b>의 햇수로 적고, 2015년부터는 전부가 3년 이상이어야 구스. 예전에는 3년 된 술이 절반만 넘으면 되었음'),
        ('시쓰기(仕次ぎ)', '위의 그림. 가장 오래된 항아리에서 마신 만큼 다음 항아리의 술로 차례로 채워 대를 이음. 류큐 왕국은 구스를 슈리성에 두고 중국 사신을 대접'),
        ('가장 오래된 술', '전쟁 전에는 약 200년 된 것도 있었고, 지금 남은 것은 150년 된 구스로 전해짐'), ('균도 잃을 뻔', '1945년 양조장이 무너지며 흑국까지 사라졌다가, 불탄 터의 흙에 묻혀 타지 않은 멍석에서 되살림. 지금의 아와모리는 그 균이 이은 술'),
        ('지금', '양조장 46곳. 물, 얼음, 탄산, 뜨거운 물에 타서 마심'),
    ], 'JETRO, 일본 관광청 다국어 해설, 류큐신보, 도쿄 국세국')
