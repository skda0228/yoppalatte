"""창을 열어도 겉글의 되풀이거나 한두 마디뿐인 것은 단추를 없애고, 새로운 말만 본문으로 옮기는 층.
skin.page()가 목차를 뽑기 바로 전에 한 번 지나감. 이야기, 만드는 법, 이름의 유래처럼 읽을거리가 있는 창은 그대로 둠."""
import re
from dom import El, Raw, parse, ser
from plain_text import BOTTLE, DROP, LINE, OF, ONE, SAY, YEAR

NT, FD = 112, 112                      # 이보다 짧은 글은 본문에 바로 (설명과 근거, 이름만 있는 단추)
HINT = re.compile(r'\s*(칸|이름|줄)을 누르면 (자세한 조건|설명 창|설명)\.?')

# 가로 띠의 칸마다 있던 창 대신 띠 아래에 한 번만 적는 말. aria-label로 찾음
BAND = {
    '와인 종류별 마시는 온도': '스위트와 스파클링은 잘 식혀서, 가벼운 화이트와 로제는 식혀서, 묵직한 화이트는 살짝만 식혀서. 묵직한 레드의 실온은 15~18°C라 한국의 여름 실내라면 냉장고에 20분쯤 넣었다 꺼내는 편이 좋음. 자료마다 1~2°C 차이.',
    '스파클링 와인의 당도 표시와 잔당': 'Brut Nature는 당을 더하지 않은 것.',
    '맥아의 페놀 함량(ppm)': '탈리스커는 스카이섬, 나머지는 모두 아일라. 옥토모어 16.1은 101.4, 16.3은 189.5. 아드벡은 출처마다 숫자가 다름.',
    '단맛 상한': '파스티스만 100 g 미만.',
    '리큐르의 단맛 하한': '위 띠는 적힌 숫자까지, 아래 띠는 적힌 숫자부터. 체리는 체리 증류주만 쓴 것. 용담 칸에는 쓴쑥 리큐르, 일반 칸에는 노치노, 크렘 드 칸에는 마라스키노도 들어감.',
    '테킬라의 숙성 등급': '블랑코는 플라타라고도 부름. 아녜호와 엑스트라 아녜호는 600 L 이하의 통에서 익힘.',
    '향형의 축': '갈래마다의 대표 술과 곡 온도, 발효 그릇은 아래 「열두 향형」.',
    '니혼슈의 온도': '15℃까지는 차게, 30℃부터는 데워 마시는 술. 맨 오른쪽은 55℃ 이상.',
}
DROP_NT = {'와인 종류별 마시는 온도'}   # 띠 아래 글에 이미 담은 근거 단추
# 아래 구역을 미리 보여 주기만 하던 순서 카드: 누르면 그 구역으로
STEPS = {'sul/index.html': ['sugar', 'ferment', 'distill', 'aging', 'serve'], 'beer/origin.html': ['license', 'import', 'third']}
# 창의 짧은 글을 카드에 바로 적는 묶음 (묶음의 첫 카드 이름)
CARDS = {'sul/index.html': ['알코올'], 'whisky/index.html': ['몰트'], 'whisky/scotland.html': ['싱글 몰트'], 'whisky/usa.html': ['전통형'],
         'baijiu/index.html': ['고체법'], 'gin/index.html': ['노간주 열매']}


def plain(h):
    return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', h)).strip()


class Plain:
    def __init__(s, path, body, pops):
        s.path, s.root = path, parse(body)
        s.P = {m[1]: m[0] for m in re.finditer(r'(?s)<template id="pop-([^"]+)"[^>]*>.*?</template>', pops)}
        s.pops, s.log, s.rec = pops, [], []

    def body(s, pid):
        """창의 제목을 뺀 알맹이."""
        t = s.P.get(pid)
        if t is None:
            return None
        k = [x for x in parse(re.sub(r'(?s)^<template[^>]*>|</template>$', '', t)).kids if isinstance(x, El) or str(x).strip()]
        while k and isinstance(k[0], El) and (k[0].has('dlg-t', 'dlg-h') or k[0].tag == 'h3' or k[0].has('en')):
            k = k[1:]
        if len(k) == 1 and isinstance(k[0], El) and k[0].has('in'):
            k = k[0].kids
        return k

    def words(s, pid, cap):
        """문단으로만 된 짧은 창이면 그 글. 아니면 None."""
        k = s.body(pid)
        if not k or any(not isinstance(x, El) or x.tag != 'p' or any(isinstance(y, Raw) or (isinstance(y, El) and y.tag in ('img', 'button')) for y in [*x.kids, *x.walk()]) for x in k):
            return None
        o = [x.inner().strip() for x in k]
        o = ' '.join(x if re.search(r'[.?!)」]$', plain(x)) or i == len(o) - 1 else x + '.' for i, x in enumerate(o) if x)
        return o if o and len(plain(o)) <= cap else None

    def keep(s, name, pid):
        """본문에서 줄인 글의 원래 글. 끝에 쪽 전체와 견주어, 어디에도 없는 말이 있으면 출처에 남김."""
        k = s.body(pid)
        if k:
            s.rec.append((name, ' '.join((' · '.join(f'{d.find("dt").inner()} {d.find("dd").inner()}' for d in x.els()) if x.tag == 'dl' else x.inner()).strip() for x in k if isinstance(x, El))))

    def say(s, what, name, new=''):
        s.log.append(f'{what} | {name} | {new}')

    # ── 자리마다 ──────────────────────────────────
    def bands(s):
        for box in s.root.all('.bandbox'):
            key, hit = box.a.get('aria-label', ''), 0
            for li in box.find('.bd').els():
                b = li.els()[0]
                if b.tag == 'button':
                    s.keep(' '.join(re.sub('<br[^>]*>', ' ', b.find('.lg').inner()).split()), b.a['data-pop'])
                    b.tag, b.a, hit = 'div', {}, hit + 1
            if not hit:
                continue
            up = s.up(box)
            i = up.kids.index(box)
            if key in BAND:
                old = next((x for x in up.kids[i + 1:] if isinstance(x, El) and x.has('memo') and not HINT.search(x.text())), None)
                if old:
                    old.kids = [BAND[key] + ' ', *old.kids]
                else:
                    up.kids.insert(i + 1, El('p', {'class': 'memo'}, [BAND[key]]))
            if key in DROP_NT:
                s.keep(key, next(x for x in up.els() if x.has('nt')).a['data-pop'])
                up.kids = [x for x in up.kids if not (isinstance(x, El) and x.has('nt'))]
            s.say('띠', key, f'{hit}칸. {BAND.get(key, "")}')

    def up(s, node):
        return next(e for e in [s.root, *s.root.walk()] if any(k is node for k in e.kids))

    def names(s):
        """지도 곁의 번호와 이름: 창에 있던 한 줄을 이름 아래에."""
        li = [(x.find('.nb'), s.words(x.find('.nb').a['data-pop'], 90)) for x in s.root.walk() if x.tag == 'li' and x.find('.nb')]
        if s.path == 'baijiu/index.html' or not all(w for _, w in li):          # 술 회사마다 내력이 긴 바이주 지도는 창 그대로
            return
        for b, w in li:
            sp = s.up(b)
            s.say_list(b)
            sp.kids[sp.kids.index(b):sp.kids.index(b) + 1] = [*b.kids, El('small', {}, [w])]
            s.say('지도 이름', b.text(), plain(w))

    def say_list(s, node):
        """이름 아래에 말이 붙은 목록이라는 표시. 폰에서도 말은 이름 아래 줄에 나란히."""
        ol = next(e for e in s.root.all('.nl') if any(x is node for x in e.walk()))
        if not ol.has('sub'):
            ol.a['class'] += ' sub'

    def flows(s):
        for ol in [x for x in s.root.walk() if x.tag == 'ol' and x.has('stages') and x.has('tap')]:
            bs = [li.els()[0] for li in ol.els()]
            if any(b.tag != 'button' or s.more(b) for b in bs):
                continue
            rows = ''
            for b in bs:
                b.tag, b.a = 'div', {}
                t = b.find('.tx')
                rows += f'<li><b>{t.find(".lg").inner()}</b> {". ".join(x.inner() for x in t.els() if x.tag != "b")}</li>'
            up = s.up(ol)
            up.kids.insert(up.kids.index(ol) + 1, El('ol', {'class': 'st-l'}, parse(rows).kids))
            s.say('순서', ' '.join(b.find('.lg').text() for b in bs))
        for fl in s.root.all('.fl'):                                            # 세 갈래의 순서: 칸 하나에 한마디뿐이던 창
            ol = fl.find('ol')
            if not ol or not ol.has('run'):
                continue
            bs, T = [li.els()[0] for li in ol.els()], []
            for b in bs:
                m = b.tag == 'button' and re.search(r'(?s)<h3>(.*?)</h3></div></div>$', re.sub(r'</template>$', '', s.P.get(b.a['data-pop'], '')))
                T.append(m and m[1])
            if all(T) and all(len(plain(t)) < 40 for t in T):
                for b in bs:
                    b.tag, b.a = 'div', {'class': 'on'} if b.has('on') else {}
                fl.kids.append(El('p', {'class': 'memo'}, ['. '.join(f'<b>{b.find("b").inner()}</b> {t}' for b, t in zip(bs, T))]))
                s.say('순서', fl.find('b').text(), plain('. '.join(T)))

    def years(s):
        """연표: 칸마다 한마디뿐이던 창이면 그 말을 해와 일 아래에."""
        for ol in s.root.all('.yr'):
            bs = [li.els()[0] for li in ol.els()]
            T = [b.tag == 'button' and s.words(b.a['data-pop'], 150) for b in bs]
            if len(T) > 3 and all(T) and sorted(len(plain(t)) for t in T)[len(T) // 2] <= 62:
                Y = YEAR[s.path]
                for b, t in zip(bs, T):
                    n = b.find('b').text()
                    s.keep(f'{n} {b.find("span").text()}', b.a['data-pop'])
                    b.tag, b.a = 'div', {}
                    b.kids.append(El('p', {}, [next(v for k, v in Y.items() if n.startswith(k))]))
                ol.a['class'] += ' say'
                s.say('연표', bs[0].text(), f'{len(bs)}칸')

    def more(s, b):
        """단추에 적힌 말 밖의 새 글이 창에 있는가."""
        n = lambda t: re.sub(r'[^\w가-힣]+', '', t)
        have = n(b.text())
        return any(n(x) and n(x) not in have for x in re.split(r'<[^>]+>', re.sub(r'(?s)<svg.*?</svg>', '', s.P.get(b.a['data-pop'], ''))))

    def cards(s):
        for x in [x for x in s.root.walk() if x.tag == 'button' and x.has('card')]:
            t = ONE.get(s.path, {}).get(x.find('h3').text())
            if t:
                s.keep(x.find('h3').text(), x.a['data-pop'])
                x.tag = 'div'
                x.a = {k: v for k, v in x.a.items() if k in ('class', 'style', 'id')}
                x.all('p')[-1].kids = [t]
                s.say('카드', x.find('h3').text(), t)
        for box in s.root.all('.cards'):
            c = [x for x in box.els()]
            c = [x.els()[0] if x.tag == 'li' else x for x in c]
            if not c or any(x.tag != 'button' for x in c):
                continue
            first = c[0].find('h3').text()
            if box.has('steps') or s.path in STEPS and first.startswith('①'):
                to = STEPS.get(s.path) or [re.search(r'<a class="go" href="#([^"]+)"', s.P[x.a['data-pop']])[1] for x in c]
                for x, h in zip(c, to):
                    s.keep(x.find('h3').find('.lg').text() if x.find('.lg') else x.find('h3').text(), x.a['data-pop'])
                    x.tag = 'a'
                    x.a = {'class': x.a['class'], 'href': '#' + h, **{k: v for k, v in x.a.items() if k in ('style', 'id')}}
                s.say('구역 바로가기', first, f'{len(c)}칸')
            elif any(first.startswith(n) for n in CARDS.get(s.path, [])):
                for x in c:
                    k = s.body(x.a['data-pop'])
                    t = '. '.join(re.sub(r'\.$', '', (' '.join(f'{d.find("dt").inner()} {d.find("dd").inner()}' for d in y.els()) if y.tag == 'dl' else y.inner()).strip()) for y in k if isinstance(y, El)) + '.'
                    t = SAY.get(x.find('h3').text(), t)
                    s.keep(x.find('h3').text(), x.a['data-pop'])
                    x.tag = 'div'
                    x.a = {'class': x.a['class'] + ' say', **{k: v for k, v in x.a.items() if k in ('style', 'id')}}
                    x.find('div').kids.append(El('p', {'class': 'tx'}, [t]))
                    s.say('카드', x.find('h3').text(), plain(t))

    def lines(s):
        """짧은 글 단추: 창의 글이 겉글보다 조금 길 뿐이면 그 글을 그대로 적음. 이름만 있던 단추도 짧으면 같은 꼴로."""
        T = LINE.get(s.path, {})
        for b in [x for x in s.root.walk() if x.tag == 'button' and x.has('kl')]:
            k = next((k for k in T if b.find('b').text().startswith(k)), None)
            if k:
                old = b.find('span')
                s.keep(b.find('b').text(), b.a['data-pop'])
                link = re.search(r'<a [^>]*href="([^"]+)"[^>]*>(.*?)</a>', ''.join(x.inner() for x in s.body(b.a['data-pop']) if isinstance(x, El)))
                b.tag, b.a = 'div', {'class': 'kl say', **({'id': b.a['id']} if 'id' in b.a else {})}
                s.say('글', b.find('b').text(), T[k] or '겉글 그대로')
                if T[k]:
                    old.kids = [T[k]] + ([f' <a href="{link[1]}">{link[2]}</a>'] if link else [])
        for k in T:
            if not any(x[:2] == ['글', k] or x[1].startswith(k) for x in [l.split(' | ') for l in s.log if l.startswith('글')]):
                raise SystemExit(f'plain: {s.path}에 「{k}」 자리가 없음')
        for box in s.root.all('.fds'):
            mv, add = [], []
            for b in box.els():
                w = b.has('fd') and b.tag == 'button' and s.words(b.a['data-pop'], FD)
                if b.has('fd') and b.find('b').text() in DROP.get(s.path, []):
                    add.append((b, None))
                    s.keep(b.find('b').text(), b.a['data-pop'])
                    s.say('뺌', b.find('b').text(), '본문에 같은 말')
                elif w and b.find('b').text().startswith('덧붙임'):                  # 덧말은 작은 글씨 한 줄로
                    add.append((b, El('p', {'class': 'memo'}, [w])))
                    s.say('덧붙임', '', plain(w))
                elif w:
                    sm = b.find('small')
                    mv.append((b, El('li', {}, [El('div', {'class': 'kl say', **({'id': b.a['id']} if 'id' in b.a else {})}, [b.find('b'), El('span', {}, [w])])])))
                    s.say('단추', b.find('b').text(), (f'({sm.text()}) ' if sm else '') + plain(w))
            if not mv and not add:
                continue
            up = s.up(box)
            i = up.kids.index(box)
            up.kids[i + 1:i + 1] = [x for _, x in add if x]
            pre = next((x for x in reversed(up.kids[:i]) if isinstance(x, El)), None)
            if mv and not (pre and pre.has('kls')):
                pre = El('ul', {'class': 'kls'}, [])
                up.kids.insert(i, pre)
            if mv:
                pre.kids += [x for _, x in mv]
            box.kids = [k for k in box.kids if not any(k is b for b, _ in mv + add)]
            if not box.els():
                up.drop(box)
            elif len(box.els()) < 3 and box.has('c2') and len(box.els()) == 1:
                box.a['class'] = 'fds'

    def notes(s):
        for b in [x for x in s.root.walk() if x.tag == 'button' and x.has('nt')]:
            k = s.body(b.a['data-pop'])
            w = s.words(b.a['data-pop'], NT)
            up = s.up(b)
            i = up.kids.index(b)
            if w:
                pre = next((x for x in reversed(up.kids[:i]) if isinstance(x, El)), None)
                if pre and pre.has('memo') and not pre.has('onph') and not HINT.search(pre.text()) and not pre.find('button') and len(pre.text() + plain(w)) <= 170:
                    pre.kids += ['' if re.search(r'[.」)]$', pre.text()) else '.', ' ' + w]      # 바로 위의 덧말에 이어서
                    up.kids.pop(i)
                else:
                    up.kids[i] = El('p', {'class': 'memo'}, [w])
                s.say('근거', '', plain(w))
            elif k and len(k) == 1 and isinstance(k[0], El) and k[0].tag == 'ul' and '지도 속 이름' in b.text():
                if s.path == 'whisky/scotland.html':
                    s.say_list(s.root.find('.pn'))
                    # 스물두 곳의 특징은 읽을거리라 창으로 남김. 칸을 다시 눌러야 끝까지 읽히던 것을 한 번에
                    pid, lis = b.a['data-pop'], ''
                    for li in k[0].els():
                        x = li.els()[0]
                        full = s.body(x.a['data-pop'])[0].inner() if x.tag == 'button' else x.find('small').inner().strip()
                        lis += f'<li><div>{ser(x.find("b"))}<small>{full}</small></div></li>'
                    t = f'<template id="pop-{pid}" data-w><div class="dlg-t"><h3>증류소 스물두 곳의 특징</h3></div><ul class="gd">{lis}</ul></template>'
                    s.pops = s.pops.replace(s.P[pid], t, 1)
                    s.P[pid] = t
                    b.kids = ['증류소 스물두 곳의 특징']
                    s.say('지도 이름', '22곳', '한 창에 모음')
                    continue
                f = next(e for e in reversed([x for x in s.root.walk() if x.has('fig')]) if any(x is b for x in e.walk()))
                side, left = [x for x in f.walk() if x.tag == 'li' and s.up(x).has('nl')], []
                for y in k[0].els():
                    n = y.find('b').text()
                    to = next((x for x in side if x.text().lstrip('0123456789 ').startswith(n) and not x.find('.of')), None)
                    if to:                                                     # 곁의 이름 아래에 바로
                        y.drop(y.find('b'))
                        t = re.sub(r'^[\s·,]+', '', re.sub(r'</?(?:div|small|p|span)[^>]*>', '', y.inner())).strip()
                        if t in OF:
                            s.rec.append((n, t))
                        to.els()[-1].kids.append(El('small', {'class': 'of'}, [OF.get(t, t)]))
                        s.say_list(to.els()[-1])
                    else:
                        left.append(y)
                up.kids[i:i + 1] = [El('ul', {'class': 'nm'}, left)] if left else []
                s.say('지도 이름', f'{len(k[0].els())}곳', '남음: ' + ', '.join(x.text() for x in left) if left else '곁의 이름 아래로')

    def bottles(s):
        for b in [x for x in s.root.walk() if x.tag == 'button' and x.has('jt-c') and x.a.get('data-g') == 'jt-bott']:
            n = b.find('b').text()
            t = BOTTLE.get(n)
            if t:
                b.tag = 'div'
                b.a = {k: v for k, v in b.a.items() if k in ('class', 'style')}
                b.els()[-1].kids.append(El('small', {}, [t]))
                s.say('병', n, t)
            elif n == '경주법주':                                                # 회사의 술이 된 내력이 있어 창을 남김
                b.els()[-1].kids.append(El('small', {}, ['1972년 개발']))

    def rows(s):
        """줄을 눌러 조건을 보던 표: 창의 말이 짧으면 표에 바로."""
        for t in s.root.all('table'):
            tr = [x for x in t.walk() if x.tag == 'tr' and x.a.get('data-pop')]
            new = []
            for r in tr:
                k = s.body(r.a['data-pop'])
                td = [x for x in r.els() if x.tag == 'td']
                if not (k and len(k) == 1 and isinstance(k[0], El) and k[0].has('kv') and len(k[0].els()) == len(td) and all(len(d.find('dd').text()) < 60 for d in k[0].els())):
                    break
                new.append((r, td, [d.find('dd') for d in k[0].els()]))
            if not tr or len(new) != len(tr) or max(len(td) for _, td, _ in new) > 2:
                continue
            for r, td, dd in new:
                r.a = {k: v for k, v in r.a.items() if k not in ('data-pop', 'data-g')}
                th = r.els()[0]
                th.kids = [y for x in th.kids for y in (x.kids if isinstance(x, El) and x.tag == 'button' else [x])]
                for a, b in zip(td, dd):
                    a.kids = b.kids
                s.say('표의 줄', th.text(), ' / '.join(b.text() for b in dd))

    def tidy(s):
        """누를 것이 없어진 자리의 「누르면 설명」을 지우고, 아무도 부르지 않는 창을 뺌."""
        def has(e):
            return 'data-pop' in ser(e).replace('class="nt" data-pop', '')
        for up in [s.root, *s.root.walk()]:
            els = up.els()
            for i, e in enumerate(els):
                if e.tag == 'p' and e.has('memo') and HINT.search(e.text()) and not e.find('button'):
                    before = [x for x in els[:i] if not x.has('memo', 'st-l', 'nt')]
                    if before and not has(before[-1]):
                        t = HINT.sub('', e.inner()).strip()
                        if t:
                            e.kids = [t]
                        else:
                            up.kids = [k for k in up.kids if k is not e]
        for f in s.root.all('.fig'):
            c = f.find('figcaption')
            sp = c and c.find('span')
            if sp and HINT.search(sp.text()) and not has(f):
                t = HINT.sub('', sp.inner()).strip()
                if t: sp.kids = [t]
                else: c.drop(sp)

    def go(s):
        for f in (s.bands, s.names, s.flows, s.years, s.cards, s.lines, s.rows, s.bottles, s.notes, s.tidy):
            f()
        body = s.root.inner()
        used = set(re.findall(r'data-pop="([^"]+)"', body))
        todo = list(used)
        while todo:                                                            # 창 안에서 다시 여는 창
            for x in re.findall(r'data-pop="([^"]+)"', s.P.get(todo.pop(), '')):
                if x not in used:
                    used.add(x)
                    todo.append(x)
        pops = s.pops
        for k, t in s.P.items():
            if k not in used and re.match(r'(p-\d+|jt-b\d+)$', k):
                pops = pops.replace(t, '', 1)
        # 줄이면서 빠진 말: 쪽 어디에도 없으면 출처에 한 창으로
        W = lambda h: set(re.findall(r'[0-9][0-9,.]*[0-9]|[0-9]|[가-힣A-Za-z一-龥]{2,}', plain(re.sub(r'(?s)<svg.*?</svg>', ' ', h))))
        have = W(body + ' '.join(t for k, t in s.P.items() if k in used))
        flat = ' '.join(sorted(have))
        lost = []
        for n, h in s.rec:
            miss = [w for w in W(h) if w not in flat]
            if len(miss) > 1 or any(w[0].isdigit() or len(w) > 4 for w in miss) or '<a ' in h and h not in body:
                lost.append((n, h))
        s.lost = lost
        if lost:
            i = body.rindex('</div></section>', body.index('id="sources"'))
            body = body[:i] + '<button type="button" class="fd" data-pop="more-rec"><b>본문에서 줄인 기록</b><small>해와 수치의 근거</small></button>' + body[i:]
            pops += ('<template id="pop-more-rec"><div class="dlg-t"><h3>본문에서 줄인 기록</h3><p class=ln>짧게 적은 곳의 원래 글과 근거</p></div><div class="in">'
                     + ''.join(f'<p><b>{n}</b>. {re.sub(r"^<b>|</b>$", "", h) if h.startswith("<b>") and h.endswith("</b>") else h}</p>' for n, h in lost) + '</div></template>')
        return body, pops
