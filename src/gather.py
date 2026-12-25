"""한두 줄뿐인 창을 하나로 모으는 층. plain.py 바로 뒤에 지나감.

  - 창 안에서 또 누르던 짧은 칸  → 그 자리에 글까지 바로
  - 본문에서 여럿이 나란한 짧은 창 → 「모음」 창 하나. 무엇을 눌러도 다 보이고, 누른 것은 표시(skin.js의 data-to)
  - 나란한 작은 도표 단추        → 한 단추, 한 창
"""
import os
import re
from dom import El, Raw, parse, ser
from gather_text import FIGS, FOLD, OPEN, KEEP, MERGE, SMALL, TITLE

SPREAD = 290                             # 홀로 선 단추의 창이 이보다 짧으면 본문에 펼침
IN, OUT = 130, 110                       # 가운뎃값이 이보다 짧은 묶음만 (창 안, 본문)


def n(t):
    return len(re.sub(r'\s', '', t))


class Gather:
    def __init__(s, path, body, pops):
        s.path, s.body, s.log = path, body, []
        s.T = {}                                                              # 창 번호 → (여는 태그, 몸통)
        s.rest = []
        for m in re.finditer(r'(?s)(<template id="pop-([^"]+)"[^>]*>)(.*?)</template>', pops):
            s.T[m[2]] = [m[1], m[3]]
        s.other = re.sub(r'(?s)<template id="pop-[^"]+"[^>]*>.*?</template>', '', pops)
        s.dead = set()

    # ── 창 하나를 제목과 알맹이로 ──
    def split(s, i):
        k = [x for x in parse(s.T[i][1]).kids if isinstance(x, (El, Raw)) or str(x).strip()]
        h, sub = '', []
        while k and isinstance(k[0], El) and (k[0].has('dlg-t', 'dlg-h') or k[0].tag == 'h3' or k[0].has('en')):
            e = k.pop(0)
            t = e if e.tag == 'h3' else e.find('h3')
            if t:
                h = t.inner()
            sub += [(x.cls[0], x.inner()) for x in ([e] if e.has('en') else e.walk()) if x.has('pl', 'en', 'ln')]
        if len(k) == 1 and isinstance(k[0], El) and k[0].has('in'):
            k = k[0].kids
        return h, sub, k

    def size(s, i):
        return n(''.join(x.text() for x in s.split(i)[2] if isinstance(x, El) and not x.has('src-n')))

    def plainish(s, i, pics=False):
        """글로만 된 창인가. pics면 작은 그림도 괜찮음."""
        for x in s.split(i)[2]:
            if isinstance(x, Raw):
                return False
            for e in [x, *x.walk()] if isinstance(x, El) else []:
                if e.tag in ('table', 'figure', 'button', 'img', 'ol') or e.has('gscroll', 'hb', 'share', 'gd', 'flow'):
                    return False
                if not pics and any(isinstance(y, Raw) for y in e.kids):
                    return False
        return True

    def flat(s, i, src=None):
        """알맹이를 짧은 문단들로."""
        o = ''
        for x in s.split(i)[2]:
            if not isinstance(x, El):
                continue
            if x.has('src-n'):
                t = re.sub(r'^출처: ', '', x.inner())
                if src is not None and x.text().startswith('출처'):
                    src += [y for y in re.split(r', (?![^(]*\))', t) if y not in src]
                else:
                    o += f'<p>{x.inner()}</p>'
            elif x.has('kv'):
                d = [(y.find('dt'), y.find('dd')) for y in x.els()]
                o += f'<p>{d[0][1].inner()}</p>' if len(d) == 1 else ''.join(f'<p><i class="k">{a.inner()}</i> {b.inner()}</p>' for a, b in d)
            elif x.has('wl'):
                o += ''.join(f'<p>{y.inner()}</p>' for y in x.els())
            elif x.has('chips'):
                o += '<p class="ch">' + ', '.join(ser(y) if y.tag == 'a' else y.inner() for y in x.els()) + '</p>'
            elif x.has('pics'):
                o = f'<div class="pc">{"".join(str(y) for y in x.kids if isinstance(y, Raw))}</div>' + o
            else:
                o += ser(x)
        return o

    # ── 1. 창 안의 창 ──
    def inside(s):
        for i in list(s.T):
            r = parse(s.T[i][1])
            hit = False
            for box in [e for e in r.walk() if e.has('gd', 'yr', 'mx', 'run')]:
                bs = [b for b in box.walk() if b.tag == 'button' and b.a.get('data-pop') in s.T]
                ids = [b.a['data-pop'] for b in bs]
                if not ids or not all(s.plainish(x) for x in ids):
                    continue
                L = sorted(s.size(x) for x in ids)
                if L[len(L) // 2] > IN or L[-1] > 260:
                    continue
                hit = True
                if box.has('gd', 'yr'):
                    yr = box.has('yr')
                    for li in box.els():
                        b = li.els()[0]
                        if b.tag != 'button':
                            sm = b.find('small') or b.find('span')
                            li.kids = [El('div', {}, [b.find('b'), El('p', {}, sm.kids if sm else [])])]
                            continue
                        h, sub, _ = s.split(b.a['data-pop'])
                        t = s.flat(b.a['data-pop'])
                        nm = b.find('b')
                        if yr:                                                # 해, 일, 이야기
                            li.kids = [El('div', {}, [nm, El('span', {}, [h]), Raw(t)])]
                        else:
                            tag = [x for x in b.els() if x.has('tag', 'v')]
                            en = [x for c, x in sub if c == 'en']
                            li.kids = [El('div', {}, [*tag, El('b', {}, nm.kids + ([f' <small lang="und">{en[0]}</small>'] if en and en[0] not in nm.inner() else [])), Raw(t)])]
                    box.a['class'] = 'gx yy' if yr else 'gx'
                    box.a.pop('style', None)
                elif box.has('run'):
                    up = next(e for e in [r, *r.walk()] if any(k is box for k in e.kids))
                    o = ''
                    for b in bs:
                        h, _, _ = s.split(b.a['data-pop'])
                        t = re.sub(r'^<p>|</p>$', '', s.flat(b.a['data-pop']))
                        nm = b.find('b').inner()
                        o += f'<li><b>{nm}</b> {t or ("" if h == nm else h)}</li>' if t or h != nm else ''
                    for b in bs:
                        b.tag, b.a = 'div', {k: v for k, v in b.a.items() if k == 'class'}
                    if o:
                        up.kids.insert(up.kids.index(box) + 1, Raw(f'<ol class="st-l on">{o}</ol>'))
                else:                                                         # 견줌 표: 줄마다의 조건을 표 아래에
                    up = next(e for e in [r, *r.walk()] if any(k is box for k in e.kids))
                    o = ''
                    for tr in [x for x in box.walk() if x.tag == 'tr' and x.a.get('data-pop')]:
                        o += f'<li><div><b>{s.split(tr.a["data-pop"])[0]}</b>{s.flat(tr.a["data-pop"])}</div></li>'
                        tr.a = {k: v for k, v in tr.a.items() if k not in ('data-pop', 'data-g')}
                        th = tr.els()[0]
                        th.kids = [y for x in th.kids for y in (x.kids if isinstance(x, El) and x.tag == 'button' else [x])]
                    j = up.kids.index(box) + 1
                    while j < len(up.kids) and not (isinstance(up.kids[j], El) and up.kids[j].has('memo')) and not isinstance(up.kids[j], El):
                        j += 1
                    up.kids.insert(j + 1 if j < len(up.kids) and isinstance(up.kids[j], El) and up.kids[j].has('memo') else j, Raw(f'<ul class="gx">{o}</ul>'))
                s.dead |= set(ids)
            if hit:
                for up in [r, *r.walk()]:                                      # 누를 것이 없어진 자리의 안내 지움
                    for e in list(up.els()):
                        if e.tag == 'p' and e.has('memo') and re.search(r'누르면', e.text()) and not any(b.tag == 'button' and b.a.get('data-pop') for q in up.els() for b in [q, *q.walk()]):
                            t = re.sub(r'\s*(칸|이름|줄)을 누르면 (자세한 조건|설명 창|설명)\.?', '', e.inner()).strip(' .')
                            t = re.sub(r'^\. ?', '', t)
                            if t:
                                e.kids = [t]
                            else:
                                up.kids = [k for k in up.kids if k is not e]
                s.T[i][1] = r.inner()
                if 'data-w' not in s.T[i][0] and 'class="gx' in s.T[i][1]:
                    s.T[i][0] = s.T[i][0][:-1] + ' data-w>'
                s.log.append(f'창 안 | {s.split(i)[0]}')

    # ── 2. 본문의 묶음 → 모음 창 ──
    def heading(s, at):
        m = list(re.finditer(r'<figcaption><b>(.*?)</b>|<h([234])[^>]*>(.*?)</h\2>', s.body[:at]))
        t = (m[-1][1] or m[-1][3]) if m else ''
        return re.sub(r'<small.*?</small>', '', t).strip()

    def groups(s):
        G, at = {}, {}
        for m in re.finditer(r'<(?:button|g|a)\b[^>]*data-pop="([^"]+)"[^>]*>', s.body):
            g = re.search(r'data-g="([^"]+)"', m[0])
            if g and m[1] in s.T:
                G.setdefault(g[1], [])
                at.setdefault(g[1], m.start())
                if m[1] not in G[g[1]]:
                    G[g[1]].append(m[1])
        r = parse(s.body)
        for q, box in enumerate(e for e in r.walk() if e.has('cards', 'nl')):       # 묶음 이름이 없는 카드
            ids = [b.a['data-pop'] for b in box.walk() if b.tag == 'button' and b.a.get('data-pop') in s.T and not b.a.get('data-g')]
            if len(ids) > 2:
                G[f'box{q}'] = ids
                at[f'box{q}'] = s.body.index(f'data-pop="{ids[0]}"')
        return G, at

    def merge(s):
        G, at = s.groups()
        for g, ids in G.items():
            first = re.sub('<[^>]+>', '', s.split(ids[0])[0])
            key = (s.path, first)
            if all(i in s.dead for i in ids):
                continue
            if key in KEEP or not all(s.plainish(i, True) for i in ids) or not 2 < len(ids) < 27:
                continue
            L = sorted(s.size(i) for i in ids)
            if L[len(L) // 2] > OUT and key not in MERGE:
                continue
            src, o = [], ''
            for i in ids:
                h, sub, _ = s.split(i)
                pl = next((x for c, x in sub if c == 'pl'), '')
                en = next((x for c, x in sub if c == 'en'), '')
                yr = re.fullmatch(r'[\d.·~년 무렵초쯤월]+', re.sub('<[^>]+>', '', pl) or '-')
                t = s.flat(i, src)
                sm = f' <small>{en}</small>' if en else ''
                o += (f'<li data-k="{i}"' + (' class="p"' if 'class="pc"' in t else '') + '>' + (re.search(r'(?s)<div class="pc">.*?</div>', t)[0] if 'class="pc"' in t else '')
                      + f'<div>{f"<i class=y>{pl}</i>" if yr else ""}<b>{h}{sm}</b>{re.sub(r"(?s)<div class=.pc.>.*?</div>", "", t)}</div></li>')
            title = TITLE.get(key) or s.heading(at[g])
            nid = 'all-' + re.sub(r'\W', '', g)
            tail = f'<p class="src-n">출처: {", ".join(src)}</p>' if src else ''
            s.T[nid] = [f'<template id="pop-{nid}" data-w>', f'<div class="dlg-t"><h3>{title}</h3></div><ul class="gx">{o}</ul>{tail}']
            pat = re.compile(r'data-pop="(' + '|'.join(map(re.escape, ids)) + ')"')
            s.body = pat.sub(lambda m: f'data-pop="{nid}" data-to="{m[1]}"', s.body)
            for k in s.T:
                if k != nid and k not in ids:
                    s.T[k][1] = pat.sub(lambda m: f'data-pop="{nid}" data-to="{m[1]}"', s.T[k][1])
            s.dead |= set(ids)
            s.log.append(f'모음 | {title} | {len(ids)}개 | {first} | 가운데 {L[len(L) // 2]}')

    # ── 3. 나란한 도표 단추 ──
    def figs(s):
        for names, title, sub in FIGS.get(s.path, []):
            r = parse(s.body)
            box = None
            for e in r.walk():
                if e.has('fds'):
                    bs = [b for b in e.els() if b.tag == 'button' and any(b.find('b').text().startswith(x) for x in names)]
                    if len(bs) == len(names):
                        box = e
                        break
            if box is None:
                raise SystemExit(f'gather: {s.path}에 {names} 자리가 없음')
            o = ''
            for b in bs:
                h, sb, k = s.split(b.a['data-pop'])
                ln = next((x for c, x in sb if c == 'ln'), '')
                o += f'<section><h4>{h}{f"<small>{ln}</small>" if ln else ""}</h4>{"".join(ser(x) for x in k)}</section>'
                s.dead.add(b.a['data-pop'])
            nid = 'fig-' + bs[0].a['data-pop']
            s.T[nid] = [f'<template id="pop-{nid}" data-w>', f'<div class="dlg-t"><h3>{title}</h3></div><div class="gf">{o}</div>']
            keep = {k: v for k, v in bs[0].a.items() if k in ('type', 'class', 'data-at', 'id')}
            new = El('button', {**keep, 'data-pop': nid}, [El('b', {}, [title]), El('small', {}, [sub])] if sub else [El('b', {}, [title])])
            box.kids = [new if x is bs[0] else x for x in box.kids if not any(x is b for b in bs[1:])]
            s.body = r.inner()
            s.log.append(f'도표 | {title} | {len(bs)}개')

    # ── 4. 홀로 선 작은 단추: 짧은 창은 본문에 펼치고, 긴 창은 한 줄 단추로 ──
    def lone(s):
        r = parse(s.body)
        pv = {}
        for e in [r, *r.walk()]:
            ks = [x for x in e.kids if isinstance(x, (El, Raw)) or str(x).strip()]
            pv.update({id(b): a for a, b in zip(ks, ks[1:])})
        for box in list(r.walk()):
            if not box.has('fds'):
                continue
            bs = box.els()
            if len(bs) != 1 or bs[0].tag != 'button' or not bs[0].has('fd'):
                continue
            b = bs[0]
            i, t = b.a['data-pop'], b.find('b').text()
            if t.startswith('근거 자료') or i not in s.T:
                b.a['class'] += ' one'
                box.a['class'] += ' solo'
                continue
            if (s.size(i) > SPREAD and t.strip() not in OPEN.get(s.path, ())) or t.strip() in FOLD.get(s.path, ()) or s.body.count(f'data-pop="{i}"') > 1 or any(f'data-pop="{i}"' in v[1] for v in s.T.values()):
                b.a['class'] += ' one'
                box.a['class'] += ' solo'
                continue
            h, sb, k = s.split(i)
            ln = next((x for c, x in sb if c == 'ln'), '')
            up = pv.get(id(box))
            bare = isinstance(up, El) and up.tag == 'h3'                      # 바로 위가 제목이면 제목을 되풀이하지 않음
            hd = '' if bare else f'<figcaption{chr(32)+"id=" + chr(34) + b.a["id"] + chr(34) if b.a.get("id") else ""}><b>{h}</b>{f"<span>{ln}</span>" if ln else ""}</figcaption>'
            box.tag, box.a = 'figure', {**{x: y for x, y in box.a.items() if x != 'class'}, 'class': 'fig un'}
            box.kids = parse(hd + ''.join(ser(x) for x in k)).kids
            s.dead.add(i)
            s.log.append(f'펼침 | {t} | {s.size(i)}자')
        # 나파 밸리: 펼친 글은 지도 그림 아래 칸으로
        for sec in r.walk():
            if sec.tag == 'section' and sec.a.get('id') == 'napa':
                F, U = [x for x in sec.els() if x.has('fig') and not x.has('un')], [x for x in sec.els() if x.has('un')]
                for u in U if F else ():
                    sec.kids.remove(u)
                    F[0].kids.append(u)
        s.body = r.inner()

    def go(s):
        s.inside()
        s.figs()
        s.merge()
        s.lone()
        # 같은 목록을 두 창이 되풀이하면 한 창으로
        L = {}
        for i, v in s.T.items():
            m = re.search(r'(?s)<([ou]l) class="gx.*?</\1>', v[1])
            if m:
                L.setdefault(re.sub(r'\s|<[^>]+>|\u2060', '', m[0]), []).append(i)
        for ks in L.values():
            k = next((x for x in ks if x.startswith('all-')), None)
            for i in ks if k and len(ks) > 1 else ():
                if i != k:
                    ids = re.findall(r'<li data-k="([^"]+)"', s.T[k][1])
                    ids.reverse()
                    s.T[k] = (s.T[i][0].replace(f'pop-{i}"', f'pop-{k}"'), re.sub(r'<li(?= style)', lambda m: f'<li data-k="{ids.pop()}"' if ids else m[0], s.T[i][1]))
                    s.body = s.body.replace(f'data-pop="{i}"', f'data-pop="{k}"')
                    s.dead.add(i)
                    s.log.append(f'겹친 창 | {i} -> {k}')
        def small(m):
            n = re.sub(r'<[^>]+>|\u2060', '', m[2]).replace('\xa0', ' ')
            t = next((v for k, v in SMALL.items() if n.startswith(k)), None)
            return m[1] + m[2] + m[3] + (t or m[4]) + '</small>'
        s.body = re.sub(r'(?s)(<button[^>]*class="fd[^"]*"[^>]*>(?:(?!</button>|<b[ >]).)*<b[^>]*>)(.*?)(</b>\s*<small>)(.*?)</small>', small, s.body)
        used, todo = set(), re.findall(r'data-pop="([^"]+)"', s.body)
        while todo:
            i = todo.pop()
            if i not in used and i in s.T:
                used.add(i)
                todo += re.findall(r'data-pop="([^"]+)"', s.T[i][1])
        if os.environ.get('GLOG'):
            open(os.environ['GLOG'], 'a').write(''.join(f'{s.path} | {x}\n' for x in s.log))
        gone = [k for k in s.T if k not in used and k in s.dead]
        for k in gone:
            del s.T[k]
        return s.body, s.other + ''.join(a + b + '</template>' for a, b in s.T.values())
