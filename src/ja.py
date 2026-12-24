"""일본어 병기. 다 만들어진 쪽의 글에 마지막으로 한 번 적용(skin.page).
한글을 먼저, 일본어는 그 뒤에 조금 작고 연하게. 구역과 창마다 처음 나오는 자리에 한 번만, 제목과 표의 머리에는 언제나.
글에 이미 「코지(麹)」처럼 적힌 말은 그 자리를 그대로 쓰고 다른 자리에는 덧붙이지 않음. 일본어 글자는 모두 lang="ja"로 감싸 일본 글꼴로(span은 곳에 따라 블록이라 bdi로).
공정 칸, 가로 띠, 지도 곁의 이름처럼 자리가 정해진 곳은 내용 모듈에서 직접 적음."""
import re

WORDS = {
    # 술과 법의 이름
    '니혼슈': '日本酒', '청주': '清酒', '본격소주': '本格焼酎', '아와모리': '泡盛', '특정명칭': '特定名称', '지리적 표시': '地理的表示',
    '단식 증류 소주': '単式蒸留焼酎', '연속식 증류 소주': '連続式蒸留焼酎', '갑류': '甲類', '을류': '乙類',
    '준마이 다이긴조': '純米大吟醸', '준마이다이긴조': '純米大吟醸', '준마이 긴조': '純米吟醸', '준마이긴조': '純米吟醸', '준마이슈': '純米酒', '준마이': '純米', '다이긴조': '大吟醸', '긴조': '吟醸',
    '특별준마이': '特別純米', '특별혼조조': '特別本醸造', '혼조조': '本醸造', '보통주': '普通酒', '일반주': '一般酒', '생원주': '生原酒', '원주': '原酒',
    '고구마소주': '芋焼酎', '보리소주': '麦焼酎', '쌀소주': '米焼酎', '메밀소주': 'そば焼酎', '흑당소주': '黒糖焼酎', '구마 소주': '球磨焼酎', '흑당': '黒糖', '미림': 'みりん',
    # 코지와 빚는 순서
    '쌀 코지': '米麹', '코지균': '麹菌', '코지': '麹', '황국': '黄麹', '흑국': '黒麹', '백국': '白麹', '주모': '酒母', '모로미': 'もろみ', '기모토': '生酛', '야마하이': '山廃', '속양': '速醸', '한정 흡수': '限定吸水',
    '정미비율': '精米歩合', '양조 알코올': '醸造アルコール', '상압 증류': '常圧蒸留', '감압 증류': '減圧蒸留', '도지': '杜氏', '구라비토': '蔵人', '협회 효모': 'きょうかい酵母',
    # 쌀과 물, 맛
    '야마다니시키': '山田錦', '고햐쿠만고쿠': '五百万石', '미야마니시키': '美山錦', '오마치': '雄町', '아이야마': '愛山', '고가네센간': '黄金千貫', '미야미즈': '宮水',
    '니혼슈도': '日本酒度', '산도': '酸度', '아미노산도': 'アミノ酸度', '감신': '甘辛', '아마쿠치': '甘口', '카라쿠치': '辛口', '단레이 카라쿠치': '淡麗辛口',
    # 마시는 법
    '오유와리': 'お湯割り', '미즈와리': '水割り', '탄산와리': '炭酸割り', '마에와리': '前割り', '구로조카': '黒ぢょか', '도쿠리': '徳利', '이자카야': '居酒屋', '마사무네': '正宗', '구스': '古酒',
    # 이름난 술(본문에 나오는 자리)
    '아라마사': '新政', '마스미': '真澄', '닷사이 23': '獺祭', '쇼랴쿠지': '正暦寺',
    # 고장
    '도호쿠': '東北', '규슈': '九州', '효고': '兵庫', '니가타': '新潟', '아오모리': '青森', '아키타': '秋田', '야마가타': '山形', '미야기': '宮城', '후쿠시마': '福島', '나가노': '長野', '후쿠이': '福井', '시즈오카': '静岡',
    '미에': '三重', '교토': '京都', '고베': '神戸', '히로시마': '広島', '야마구치': '山口', '고치': '高知', '사가': '佐賀', '오카야마': '岡山', '돗토리': '鳥取', '가고시마': '鹿児島', '미야자키': '宮崎', '오이타': '大分', '구마모토': '熊本',
    '후쿠오카': '福岡', '나가사키': '長崎', '오키나와': '沖縄', '아마미오시마': '奄美大島', '아마미': '奄美', '류큐': '琉球', '사쓰마': '薩摩', '이키': '壱岐', '도쿄시마자케': '東京島酒', '하치조지마': '八丈島',
    '나다': '灘', '후시미': '伏見', '니시노미야': '西宮', '히토요시': '人吉', '사이조': '西条', '쓰루가': '敦賀', '다카야마': '高山', '에도': '江戸', '기카이지마': '喜界島', '야쿠시마': '屋久島',
    '아오모리시': '青森市', '아키타시': '秋田市', '무라야마시': '村山市', '덴도시': '天童市', '시오가마시': '塩竈市', '아이즈반게마치': '会津坂下町', '나가오카시': '長岡市', '미나미우오누마시': '南魚沼市', '니가타시': '新潟市',
    '스와시': '諏訪市', '에이헤이지초': '永平寺町', '야이즈시': '焼津市', '스즈카시': '鈴鹿市', '나바리시': '名張市', '히가시히로시마': '東広島', '이와쿠니시': '岩国市', '고치시': '高知市', '가시마시': '鹿島市',
    '미야코노조시': '都城市', '다루미즈시': '垂水市', '사쓰마센다이시': '薩摩川内市', '긴코초': '錦江町', '우사시': '宇佐市', '히지마치': '日出町', '다카나베초': '高鍋町', '히토요시시': '人吉市', '고카세': '五ヶ瀬', '다쓰고초': '龍郷町',
    '중부': '中部', '기리시마슈조': '霧島酒造',
    '나라 시대': '奈良時代', '무로마치 시대': '室町時代', '에도 시대': '江戸時代', '겐로쿠 시대': '元禄時代',
}
for _k in ('효고', '니가타', '아오모리', '아키타', '야마가타', '미야기', '후쿠시마', '나가노', '후쿠이', '시즈오카', '미에', '히로시마', '야마구치', '고치', '사가', '오카야마', '돗토리', '가고시마', '미야자키', '오이타', '구마모토', '후쿠오카', '나가사키', '오키나와'):
    WORDS[_k + '현'] = WORDS[_k] + '県'
WORDS.update({'교토부': '京都府', '고베시': '神戸市'})
# 창 하나에서만 쓰는 말: 상품과 회사의 이름. 양조장이나 파는 곳의 표기로 확인한 것만(2026-12-24)
ONLY = {
    'ms-juyondai': {'긴센': '吟撰', '나카도리 조모로하쿠': '中取り 上諸白'}, 'ms-dewazakura': {'오카 긴조': '桜花吟醸酒'}, 'ms-kanbai': {'시로라벨': '白ラベル'}, 'ms-masumi': {'구로': '漆黒'},
    'ms-kokuryu': {'잇초라이': 'いっちょらい'}, 'ms-zaku': {'호노토모': '穂乃智'}, 'ms-kikumasamune': {'가호구라 미야비': '嘉宝蔵 雅'}, 'ms-hakutsuru': {'마루': 'まる'}, 'ms-kamotsuru': {'특제 골드': '特製ゴールド賀茂鶴'},
    'ms-dassai': {'주식회사 닷사이': '株式会社 獺祭', '아사히슈조': '旭酒造'}, 'ms-suigei': {'긴레이': '吟麗'}, 'sc-iichiko': {'시타마치의 나폴레옹': '下町のナポレオン'}, 'sc-hakutake': {'시로': 'しろ'}, 'sc-kirishima': {'기리시마': '霧島'},
}
PLAIN = ('정미비율', '니혼슈도', '산도', '니혼슈', '쌀 코지', '코지', '모로미')         # 술마다의 창에서는 본문에서 이미 읽은 말을 되풀이하지 않음
# 칸의 이름 전체가 이 말일 때만
WHOLE = {'중부': '中部', '서쪽': '西日本', '고구마': '芋', '보리': '麦', '쌀': '米', '메밀': 'そば', '쌀과 메밀': '米・そば'}
H1 = '日本酒と本格焼酎'
# 큰 제목 곁의 일본어
H2 = {'map': '麹で造る二つの酒', 'koji': '三つの麹菌', 'brew': '日本酒造りの工程', 'grade': '精米歩合と特定名称', 'rice': '米・水・酵母', 'taste': '日本酒度・酸度・甘辛・温度', 'sakemap': '日本酒の産地と銘酒',
      'shochu': '本格焼酎', 'shochumap': '本格焼酎の産地', 'numbers': '課税数量と輸出', 'drink': '飲み方', 'history': '年表'}

TAIL = '은|는|이|가|을|를|과|와|의|로|으로|에|도|만|부터|까지|라|란|처럼|보다|인|나|마다|용|술|쌀|다운|답'
JA = 'ぁ-ゖァ-ヺー一-龥々〆ヶ〇・'
RUN = re.compile(f'\\(([{JA}][{JA} ]*)\\)|[{JA}]*[ぁ-ゖァ-ヺ一-龥々][{JA}]*')
SKIPC = ('toc', 'idx', 'crumb', 'menu', 'idx-d', 'bd', 'pins', 'yr', 'src-n', 'foot', 'rd-t', 'dlg-bar', 'ends', 'bar', 'word', 'ax', 'nums')
VOID = ('br', 'img', 'input', 'wbr', 'meta', 'link', 'hr')


def rx(d):
    """긴 말부터 찾음. 앞에 한글이 붙어 있거나 뒤에 토씨가 아닌 말이 이어지면 다른 말로 봄."""
    alt = '|'.join(re.escape(k).replace('\\ ', '[ \u00a0]') for k in sorted(d, key=len, reverse=True))
    return re.compile(f'(?<![가-힣])({alt})(?=[^가-힣]|$|(?:{TAIL}))(?![  ](?:주조|국세국|세무|공업|홍보|보고|공통))')      # 뒤가 기관 이름이면 그대로


def wrap(t):
    """일본어 글자를 일본 글꼴로. 괄호째 적힌 것은 괄호까지 연하게."""
    return RUN.sub(lambda m: f'<bdi class="j" lang="ja">({m[1]})</bdi>' if m[1] else f'<bdi lang="ja">{m[0]}</bdi>', t)


AGAIN = ('본격소주', '니혼슈', '니혼슈도', '산도', '청주', '지리적 표시')      # 단추 글에서는 되풀이하지 않는 말


def names_ja():
    import nihonshu_meishu, nihonshu_shochu
    return {**{'ms-' + m[0]: m[3] for m in nihonshu_meishu.M}, **{'sc-' + p[0]: p[2] for p in nihonshu_shochu.P}}


def put(html):
    a, b = html.index('<body'), html.index('<script src=')
    head, body, tail = html[:a], html[a:b], html[b:]
    body = body.replace('</h1>', f'</h1><p class="h1-ja" lang="ja">{H1}</p>', 1)
    toks = re.split(r'(<style\b.*?</style>|<script\b.*?</script>|<svg\b.*?</svg>|<!--.*?-->|<[^>]+>)', body, flags=re.S)
    st, base = [], rx(WORDS)
    scopes = [dict(d=WORDS, rx=base, seen=set(), drop=(), quiet=False, brands=False, id='')]
    notes = set(re.findall(r'class="nt" data-pop="([^"]+)"', body)) - {'awamori'}                 # 근거를 적은 작은 글씨의 창은 그대로

    def ahead(n, tag):
        """이 구역이나 창에 이미 일본어가 적혀 있는 말들."""
        out = ''
        for t in toks[n + 1:]:
            if t.startswith(f'</{tag}'):
                break
            if not t.startswith('<'):
                out += t
        return {m[1].replace('\u00a0', ' ') for m in re.finditer(r'([가-힣]+(?:[ \u00a0][가-힣]+)?)\([' + JA + ']', out)} | {m[1] for m in re.finditer(r'([가-힣]+)\([' + JA + ']', out)}

    for n, t in enumerate(toks):
        if t.startswith('<') and n % 2:
            m = re.match(r'<(/?)([a-z0-9]+)', t)
            if not m or t.startswith(('<svg', '<style', '<script', '<!--')) or m[2] in VOID:
                continue
            tag = m[2]
            if not m[1]:
                c = re.search(r'class="?([^">]*)', t)
                i = re.search(r'\bid="?([^">\s]*)', t)
                e = dict(tag=tag, c=(c[1].split() if c else []), id=i[1] if i else '', ja='lang="ja"' in t, st='data-pop="st-' in t, br=(re.search(r'data-pop="((?:ms|sc)-[a-z]+)"', t) or [0, ''])[1])
                if tag in ('section', 'template'):
                    k = e['id'].replace('pop-', '')
                    d = {**WORDS, **ONLY.get(k, {})}
                    names = ahead(n, tag)
                    scopes.append(dict(d=d, rx=rx(d) if k in ONLY else base, seen=set(names), drop=PLAIN if k[:3] in ('ms-', 'sc-') else (), quiet=k in notes, id=k, brands='하쿠산(白山)' in ''.join(toks[n:n + 90]) and tag == 'template' or 'class="cmp' in ''.join(toks[n:n + 60]) and ('data-pop="ms-' in ''.join(toks[n:n + 60]) or 'data-pop="sc-' in ''.join(toks[n:n + 60]))))
                st.append(e)
            else:
                if tag == 'h2' and scopes[-1]['id'] in H2:
                    toks[n] = f' <span class="h-ja" lang="ja">{H2[scopes[-1]["id"]]}</span></h2>'
                while st:
                    e = st.pop()
                    if e['tag'] in ('section', 'template') and len(scopes) > 1:
                        scopes.pop()
                    if e['tag'] == tag:
                        break
            continue
        if not t.strip() or not st or any(e['ja'] for e in st):
            continue
        cl = {c for e in st for c in e['c']}
        br = next((e['br'] for e in st if e['br']), '')
        if br and 'gd' in cl:                                                  # 명주 목록의 칸: 이름 곁에 일본어 이름만
            toks[n] = f'{t} <bdi class="j" lang="ja">{names_ja()[br]}</bdi>' if st[-1]['tag'] == 'b' else wrap(t)
            continue
        tags = {e['tag'] for e in st}
        s = scopes[-1]
        near = ''.join([x for x in toks[n + 1:n + 9] if x.strip()][:7])
        quiet = s['quiet'] or cl & set(SKIPC) or tags & {'h1', 'h2', 'footer', 'dt'} or any(e['st'] for e in st) or s.get('brands') and 'td' in tags or 'pn' in cl or 'pl' in cl and s['id'].startswith('st-') \
            or 'h3' in tags and re.search('class="?(pop-)?en', near) or 'share-l' in cl and s['id'] == 'shochumap'
        if quiet:
            toks[n] = wrap(t)
            continue
        always = tags & {'h3', 'th'} or st[-1]['tag'] == 'b' and ('fd' in cl or 'picrow' in cl or 'lk' in cl) or 'share-l' in cl or 'legend' in cl
        w = t.strip()
        if w in WHOLE and (st[-1]['tag'] == 'b' and cl & {'fd', 'lk'} or st[-1]['tag'] == 'h3' and 'dlg-t' in cl):
            toks[n] = t.replace(w, f'{w}<bdi class="j" lang="ja">({WHOLE[w]})</bdi>')
            continue
        # 표를 이미 품은 창의 머리글은 그대로
        out, at = '', 0
        for m in s['rx'].finditer(t):
            key, rest = m[1].replace('\u00a0', ' '), t[m.end():]
            if re.match(f'\\([{JA}]', rest):                                   # 이미 적혀 있음
                s['seen'].add(key)
                continue
            if key in s['seen'] and (not always or 'fd' in cl and key in AGAIN) or cl & {'card', 'ln'} and st[-1]['tag'] == 'p' and s['d'][key].rstrip('県') in ''.join(toks[max(0, n - 30):n]) or key in s['drop'] or key.endswith('현') and t[m.start() - 1:m.start()] == '(' and rest[:1] == ')' \
                    or not rest.strip() and re.match(r'(<br>|</b>|</strong>)*<(span|small|bdi)[^>]*lang="ja"', near) or re.match(f'[ \u00a0][{JA}]{{2}}', rest):
                continue
            s['seen'].add(key)
            j = s['d'][key]
            wj = '' if 'h3' in tags or len(key + j) > 10 else '\u2060'                    # 이름과 괄호 사이에서 줄이 갈리지 않게
            deep = t[:m.start()].count('(') > t[:m.start()].count(')') or rest.startswith('(')
            out += wrap(t[at:m.end()]) + (f' <bdi class="j" lang="ja">{j}</bdi>' if deep else f'{wj}<bdi class="j" lang="ja">({j})</bdi>{wj if re.match("[가-힣.,]", rest) else ""}')      # 괄호 안에서는 괄호 없이
            at = m.end()
        toks[n] = out + wrap(t[at:])
    return head + ''.join(toks) + tail
