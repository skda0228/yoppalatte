"""니혼슈·본격소주·아와모리의 빚는 순서. 어느 폭에서나 한 줄, 칸 크기는 모두 같게. 칸을 누르면 설명 창.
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


# id: (칸 이름, 그림 낱말 또는 함수, 창 제목, 원어, [(항목, 글)])
S = {
    'ni-polish': ('정미', '쌀', '정미', '精米', [('하는 일', '쌀을 깎아 겉을 버림'), ('숫자', '정미비율 70% 백미 1 kg에 현미 <b>1.4 kg 남짓</b>. 긴조는 60% 이하, 다이긴조는 50% 이하.')]),
    'ni-steam': ('찌기', _steam, '씻기 · 불리기 · 찌기', '洗米・浸漬・蒸米', [('하는 일', '깎은 쌀을 씻고, 물에 불리고, 찌는 원료 처리'), ('숫자', '물을 머금는 양을 시간으로 재는 <b>한정 흡수</b>, 오차 약 1% 이내.')]),
    'ni-koji': ('코지', '코지', '코지 만들기', '製麹', [('하는 일', '찐 쌀에 누룩곰팡이를 피움'), ('기간', '약 2일. 첫날 도코(床), 둘째 날 다나(棚). 보통 <b>43~45시간</b>에 완성.')]),
    'ni-shubo': ('주모', '효모', '주모', '酒母', [('하는 일', '효모를 키우는 밑술'), ('핵심', '<b>젖산</b>으로 잡균을 막는 것. 기모토 4주, 속양은 약 2주 단축.')]),
    'ni-three': ('담금', '담금', '삼단 담금', '三段仕込み', [('하는 일', '나흘에 세 번 나누어 담금'), ('차례', '첫날 소에(添), 둘째 날 쉬는 오도리(踊り), 셋째 날 나카(仲), 넷째 날 도메(留).')]),
    'ni-moromi': ('발효', '모로미', '모로미', 'もろみ', [('하는 일', '10~18℃에서 약 3주 발효'), ('흐름', '약 1주 뒤 왕성, 약 3주 뒤 잠잠. 마칠 때 알코올 <b>약 18~20%</b>.')]),
    'ni-ferment': ('발효', '모로미', '발효: 주모, 삼단 담금, 모로미', '酒母・三段仕込み・もろみ', [('주모', '효모를 먼저 키우는 밑술'), ('삼단 담금', '찐 쌀과 코지와 물을 나흘에 세 번 나누어 담금'), ('모로미', '10~18℃에서 약 3주. 마칠 때 알코올 <b>약 18~20%</b>.')]),
    'ni-press': ('거르기', '거르기', '짜서 거르기', '上槽', [('하는 일', '술과 술지게미로 나눔. 니혼슈가 되는 순간'), ('핵심', '낮은 온도, 지나친 압력과 <b>공기 접촉을 피하는</b> 공정. 법의 정의 「거른 것(こしたもの)」이 이 단계.')]),
    'ni-store': ('저장', _tank, '화입 · 저장 · 물 맞추기', '火入れ・貯蔵・割水', [('화입', '60~70℃로 가열 살균. 저장 전과 병입 전후, 보통 두 번'), ('물 맞추기', '물을 더해 <b>15~16%</b>로.')]),
    'sho-steam': ('찌기', _steam, '원료 찌기', '', [('하는 일', '코지를 피울 쌀이나 보리, 나중에 더할 고구마나 곡물을 찜')]),
    'sho-koji': ('코지', '코지', '코지', '麹', [('원료', '쌀, 보리, 고구마'), ('핵심', '흑국이나 백국 코지가 <b>구연산</b>을 만들어 잡균을 막음. 코지 만들기 약 2일(사쓰마).')]),
    'sho-first': ('밑술', '효모', '1차 모로미', '一次もろみ', [('담는 것', '코지, 물, 효모'), ('하는 일', '효모를 충분히 키우는 밑술. 니혼슈의 주모에 해당.')]),
    'sho-second': ('덧술', '담금', '2차 모로미', '二次もろみ', [('담는 것', '1차 모로미에 <b>찐 고구마나 곡물</b>과 물을 더함'), ('기간', '약 2주'), ('역사', '1903년 무렵 가고시마 시내에서 쓰이기 시작한 이차 담금.')]),
    'sho-still': ('증류', '내리기', '단식 증류 한 번', '単式蒸留', [('하는 일', '단식 증류기로 한 번만 내림. 상압이면 원료의 맛이 진하게, 감압이면 가볍게'), ('역사', '1960년대 후반 스테인리스 증류기, 1972년 무렵 감압 증류기 도입.')]),
    'sho-store': ('저장', _tank, '저장과 블렌드', '貯蔵・ブレンド', [('하는 일', '전년도부터 숙성한 원주와 섞어 맛을 맞춤(도쿄 국세국)'), ('도수', '대개 25%')]),
    'awa-steam': ('찌기', _steam, '쌀 찌기', '', [('원료', '쌀만 사용. 대부분 알이 긴 <b>인디카 타이 쌀</b>')]),
    'awa-koji': ('코지', '흑국', '흑국 쌀 코지', '黒麹', [('하는 일', '쌀 전부를 <b>흑국</b> 코지로 만듦')]),
    'awa-mash': ('담금', '담금', '전량 코지 담금', '全麹仕込み', [('담는 것', '코지에 물과 효모만. 소주처럼 찐 원료를 나중에 더하지 않음'), ('기간', '약 2주')]),
    'awa-still': ('증류', '내리기', '단식 증류 한 번', '単式蒸留', [('하는 일', '보통 한 번만 내림. 직후 약 50%')]),
    'awa-store': ('저장', _tank, '저장', '貯蔵', [('도수', '저장 전 약 30~40%로 조정')]),
    'awa-kusu': ('구스', '구스', '구스', '古酒', [('이름의 조건', '3년 이상 저장한 아와모리. 지금은 <b>전량</b>이 3년 이상이어야 표시 가능')]),
}
KEY = {'ni-press', 'sho-still', 'awa-still'}         # 두 갈래가 갈라지는 단계
TOP = [('니혼슈', NI, ['ni-polish', 'ni-steam', 'ni-koji', 'ni-ferment', 'ni-press', 'ni-store']),
       ('본격소주', SHO, ['sho-steam', 'sho-koji', 'sho-first', 'sho-second', 'sho-still', 'sho-store']),
       ('아와모리', AWA, ['awa-steam', 'awa-koji', 'awa-mash', 'awa-still', 'awa-store', 'awa-kusu'])]
EIGHT = ['ni-polish', 'ni-steam', 'ni-koji', 'ni-shubo', 'ni-three', 'ni-moromi', 'ni-press', 'ni-store']


def _icon(k, c, style):
    w = S[k][1]
    return (w(c) if callable(w) else art.picto(w, c, 'drop')).replace('<svg ', f'<svg style="{style}" ', 1)


def row(keys, c, g):
    """한 줄. 칸 수만큼 똑같이 나누고, 이름은 줄을 바꾸지 않음."""
    gap = 'clamp(3px,1vw,12px)' if len(keys) > 6 else 'clamp(5px,1vw,12px)'
    o = f'<div style="display:grid;grid-template-columns:repeat({len(keys)},minmax(0,1fr));gap:{gap}">'
    for i, k in enumerate(keys):
        on = k in KEY
        o += (f'<button type="button" data-pop="st-{k}" data-g="{g}" aria-label="{S[k][2]} 설명 열기" style="position:relative;display:grid;justify-items:center;gap:5px;padding:10px 0 9px;border-radius:10px;'
              f'background:var(--tint{"2" if on else ""}){f";box-shadow:inset 0 0 0 1.5px {c}" if on else ""}">'
              + (f'<i style="position:absolute;top:50%;left:calc({gap} / -2);width:5px;height:5px;margin:-3px 0 0 -4px;border-top:1.5px solid var(--ink3);border-right:1.5px solid var(--ink3);transform:rotate(45deg)"></i>' if i else '')
              + _icon(k, c, 'width:clamp(26px,6.4vw,54px);height:auto')
              + f'<b style="font:600 clamp(.8125rem,.7rem + .55vw,1.0625rem)/1.3 var(--sans);letter-spacing:-.03em;white-space:nowrap">{S[k][0]}</b></button>')
    return o + '</div>'


def top():
    """세 술의 빚는 순서를 위아래로 견줌. 줄마다 여섯 칸."""
    return ('<div class="flow" style="margin-top:20px">' + ''.join(f'<div class="fl" style="--c:{c}"><b>{n}</b>{row(ks, c, f"st{i}")}</div>' for i, (n, c, ks) in enumerate(TOP))
            + '<p class="memo">칸을 누르면 설명. 테두리가 있는 칸이 두 갈래의 갈림길, 거르기와 증류</p></div>')


def eight():
    return '<div class="flow" style="margin-top:20px">' + row(EIGHT, NI, 'st-ni') + '<p class="memo">칸을 누르면 설명</p></div>'


def shochu():
    return '<div class="flow" style="margin-top:20px">' + row(TOP[1][2], SHO, 'st-sho') + '<p class="memo">칸을 누르면 설명</p></div>'


def pops():
    c = {'ni': NI, 'sho': SHO, 'awa': AWA}
    n = {'ni': '니혼슈', 'sho': '본격소주', 'awa': '아와모리'}
    o = ''
    for k, (_a, _w, h, ja, dl) in S.items():
        t = k.split('-')[0]
        o += pop('st-' + k, n[t] + ' 빚는 순서', h, ja, _icon(k, c[t], 'flex:none;width:92px;height:92px'), dl, '')
    return o
