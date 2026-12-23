"""줄넘김 다듬기. 다 만들어진 쪽에 마지막으로 한 번만 적용(skin.shell).
글은 칸이 허락하는 만큼 한 줄로: 칸 수를 담긴 개수와 글 길이에 맞추고, 끝에 한 낱말만 남거나 한 글자 관형사에서 끊기는 줄은 앞뒤 말에 붙임."""
import math, re
from dom import El, Raw, parse

NB = '\u00a0'
DEP = re.compile(r'(?<=[가-힣]) (?=(?:것|수|쪽|때|곳|데|뿐|채|중)(?:[ .,)]|$))|(?<=둘) (?=다[ .,])')      # 앞말 없이는 못 서는 낱말
LONE = re.compile(r'(?<![^\s(「『“‘·])(이|그|저|제|한|두|세|네|첫|각|더|못|안|열|단|온|옛|새|몇|꼭|맨|약|총|곧|또) (?=[가-힣0-9])')
DOT = re.compile(r' ([·+=→] )')                                                # 가운뎃점이 줄 머리에 오지 않게
UNIT = re.compile(r'(?<=\d) (?=(?:m|km|cm|L|mL|ml|g|kg|ha|hl|kl|ppm|EUR|USD)(?![A-Za-z]))|(?<=\d억) (?=\d)|(?<=\d만) (?=\d)')      # 숫자와 단위


def width(t):
    """글자 크기를 1로 본 대략의 길이."""
    return sum(1 if ord(c) > 0x2e80 else .28 if c in ' .,·:;\'’‘' else .58 for c in re.sub(r'&\w+;', '-', t))


def rows(n, most, least=1):
    """줄 수는 그대로 두고 줄마다 고르게 놓는 칸 수."""
    return max(least, math.ceil(n / math.ceil(n / most))) if n else least


def grids(root):
    """칸 수를 개수에 맞춤. 바뀐 자리에 클래스만 붙이고 배치는 skin.css."""
    for e in list(root.walk()):
        k = [x for x in e.els()]
        if e.has('shelf'):
            e.a['class'] += f' c{rows(len(k), 7, 5) if len(k) != 8 else 4}'
        elif e.has('facts'):
            e.a['class'] += f' c{rows(len(k), 4, 2)}'
        elif e.has('fds'):
            fd = [x for x in k if x.has('fd')]
            long = max([width((x.find('b') or x).text()) for x in fd] or [0]) > 16.6
            if k and not fd:
                e.a['class'] += ' c1'
            elif len(fd) == 4 or long and len(fd) < 3:
                e.a['class'] += ' c2'
        elif e.has('nl', 'lk') and len(k) < 8 and any(width((x.find('.pn') or x.find('a') or x).text()) > 9 for x in k):
            e.a['class'] += ' lg1'                                              # 지도 곁의 긴 이름: 두 칸 대신 한 칸


def glue(html):
    """마지막 낱말이 세 글자 이하면 앞말에 붙이고, 한 글자 관형사는 뒷말에, '것' 같은 의존 명사는 앞말에 붙임. 짧은 이름표(열네 자 미만)는 그대로."""
    toks = re.split(r'(<style\b.*?</style>|<script\b.*?</script>|<!--.*?-->|<[^>]+>)', html, flags=re.S)
    st, svg = [], 0                                                            # [태그, 글 조각 번호들], 그림 속인가

    def close(ix):
        t = ''.join(toks[i] for i in ix)
        if len(t.strip()) < 14:
            return
        for i in ix:
            toks[i] = DEP.sub(NB, LONE.sub(lambda m: m[1] + NB, toks[i]))
        i = next((i for i in reversed(ix) if toks[i].strip()), None)
        s = toks[i].rstrip()
        m = re.search(r'(\S*)(?: )(\S+)$', s)
        if m and len(re.sub(r'[.,)」』”’·]', '', m[2])) <= 3 and len(m[1]) <= 7:
            toks[i] = s[:m.end(1)] + NB + m[2] + toks[i][len(s):]

    for n, t in enumerate(toks):
        if not t.startswith('<') or n % 2 == 0:
            if t.strip() and st and not svg:
                toks[n] = UNIT.sub(NB, DOT.sub(NB + r'\1', t))
                st[-1][1].append(n)
            continue
        m = re.match(r'<(/?)([a-z0-9]+)', t)
        if m and m[2] == 'svg':
            svg += -1 if m[1] else 1
        if not m or svg or m[2] in ('svg', 'style', 'script', 'path', 'img', 'link', 'meta', 'input', 'wbr'):
            continue
        if m[2] == 'br':
            if st and st[-1][1]:
                close(st[-1][1])
                st[-1][1] = []
            continue
        if not m[1]:
            st.append([m[2], []])
            continue
        while st:
            tag, ix = st.pop()
            if tag == m[2]:
                break
        else:
            continue
        up = st[-1] if st else None
        if tag == 'span' and up and up[1] or tag in ('b', 'strong', 'i', 'em', 'a', 'u', 'q', 'sup') and up and up[0] in ('p', 'dd', 'span', 'li', 'small', 'h2', 'h3'):
            up[1].extend(ix)                                                   # 문장 속의 굵은 글씨 따위는 문장에 합침
        elif ix:
            close(ix)
    return ''.join(toks)


def fix(html):
    i, j = html.index('<body'), html.index('</body>')
    i = html.index('<header', i)
    root = parse(html[i:j])
    grids(root)
    b = root.inner()
    b = re.sub(r'<h3 class="sub"([^>]*)>((?:(?!</h3>).)*?)<small>(.*?)</small></h3>', r'<h3 class="sub"\1><span>\2</span><small>\3</small></h3>', b, flags=re.S)      # 작은 제목과 그 풀이는 자리가 되면 한 줄
    b = re.sub(r'(<div class="foot">)(.*?)<br\s*/?>(.*?)(</div></footer>)', r'\1<span>\2</span><span>\3</span>\4', b, flags=re.S)
    return html[:i] + glue(b) + html[j:]
