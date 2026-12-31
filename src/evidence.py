"""까닭 설명을 받치는 자료. 쪽마다 「근거 자료」 목록 끝에 더한다. 모두 열어 읽은 쪽(2026-12-24)."""
import html as H, re
from evidence_1226 import NEW
from evidence_1231 import NEW as NEW2

MORE = {
    'sul/index.html': [
        ('영국 맥아 협회(UK Malt): 맥아 만들기', 'https://www.ukmalt.com/?p=26'),
        ('옥스퍼드 맥주 안내서: 맥아 만들기', 'https://beerandbrewing.com/dictionary/kJavT7eNYH/'),
        ('디캔터: 토기에서 익힌 와인의 맛', 'https://www.decanter.com/learn/can-you-taste-amphora-ageing-ask-decanter-410096'),
        ('바르셀로나대 외 LWT 논문(2026): 토기가 와인에 하는 일', 'https://diposit.ub.edu/bitstreams/c575e891-9fa7-41e5-bc78-465d2d64f7ec/download'),
    ],
    'beer/index.html': [
        ('영국 맥아 협회(UK Malt): 맥아 만들기', 'https://www.ukmalt.com/?p=26'),
        ('옥스퍼드 맥주 안내서: 맥아 만들기', 'https://beerandbrewing.com/dictionary/kJavT7eNYH/'),
        ('미국홈브루어협회 2015 발표(브리스): 말린 맥아와 볶은 맥아', 'https://www.homebrewersassociation.org/attachments/presentations/pdf/2015/2015%20AHA%20Kilned%20vs%20Roasted%20-%20Do%20You%20Really%20Know%20Your%20Specialty%20Malt.pdf'),
        ('옥스퍼드 맥주 안내서: 인디아 페일 에일', 'https://beerandbrewing.com/dictionary/MPYebz08UV/india-pale-ale/'),
        ('CAMRA: 인디아 페일 에일의 역사', 'https://learn.camra.org.uk/courses/india-pale-ale-a-history'),
        ('옥스퍼드 맥주 안내서: 드라이 호핑', 'https://beerandbrewing.com/dictionary/96jvGQTSdT/'),
        ('옥스퍼드 맥주 안내서: 밀', 'https://beerandbrewing.com/dictionary/eoj4aWUzeb'),
        ('옥스퍼드 맥주 안내서: 호가든', 'https://www.beerandbrewing.com/dictionary/rirPYQpTS8'),
        ('칼스버그: 에밀 한센과 순수 효모', 'https://www.carlsberg.com/en/pioneers/emil-c-hansen'),
        ('옥스퍼드 맥주 안내서: 에밀 크리스티안 한센', 'https://beerandbrewing.com/dictionary/iq3dcW8sAR/'),
        ('올 어바웃 비어: 메르첸과 옥토버페스트', 'https://allaboutbeer.com/article/marzenoktoberfest/'),
        ('옥스퍼드 맥주 안내서: 메르첸', 'https://beerandbrewing.com/dictionary/F6izwsAEpA'),
        ('Beverages 논문(2020): 병 속 재발효의 기술과 원리', 'https://mdpi.com/2306-5710/6/3/56'),
        ('올 어바웃 비어: 베스트말레 트리펠', 'https://allaboutbeer.com/article/westmalle-tripel'),
        ('오르발 수도원 양조장: 만드는 법', 'https://www.orval.be/en/page/485-how-orval-beer-is-made'),
        ('린데만스 양조장: 람빅', 'https://lindemans.be/pages/lambic'),
        ('BJCP 2021: 바이스비어(바이젠)', 'https://www.bjcp.org/style/2021/10/10A/weissbier/'),
        ('BJCP 2021: 위트비어', 'https://www.bjcp.org/style/2021/24/24A/witbier/'),
        ('BJCP 2021: 람빅', 'https://www.bjcp.org/style/2021/23/23D/lambic/'),
        ('올 어바웃 비어: 람빅의 마법', 'https://allaboutbeer.com/article/the-magic-of-lambic'),
        ('3 폰타이넌 양조장: 람빅을 빚는 철', 'https://www.3fonteinen.be/blog/why-we-cannot-make-standard-lambic'),
        ('비어시티 브뤼셀: 캉티용과 기후 변화', 'https://www.beercity.brussels/home/2018/climate-change-brasserie-cantillon-lambic'),
    ],
    'wine/index.html': [
        ('Jancis Robinson: 병 크기와 숙성', 'https://www.jancisrobinson.com/articles/does-bottle-size-matter'),
        ('Falstaff: 큰 병의 숙성', 'https://www.falstaff.com/en/nd/large-bottles-is-bigger-really-better/'),
    ],
    'wine/france.html': [
        ('INAO: 보르도 AOC 명세서(2026)', 'https://extranet.inao.gouv.fr/fichier/2-CDC-Bordeaux2026.pdf'),
        ('루아르 와인 협회(InterLoire): 흙과 기후', 'https://www.vinsdeloire.fr/en/vines-and-faces/soils-and-climate'),
        ('호주와인연구소(AWRI): 탄산 침용', 'https://www.awri.com.au/industry_support/winemaking_resources/winemaking-practices/winemaking-treatment-carbonic-maceration/'),
        ('학술 논문(PMC): 탄산 침용 와인의 성분', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC9546269'),
        ('IVES: 무르베드르 품종의 성질(Garcia)', 'https://ives-openscience.eu/wp-content/uploads/2022/03/Comportement_Cepage_Mourvedre_Garcia.pdf'),
        ('Decanter: 방돌', 'https://www.decanter.com/features/new-blood-in-bandol-wine-249027/'),
        ('Decanter: 효모 찌꺼기 숙성', 'https://decanter.com/learn/what-is-sur-lie-ageing-and-what-does-it-do-to-wine-ask-decanter-465202/'),
    ],
    'wine/italy.html': [
        ('프로세코 DOC 협회: 프로세코', 'https://www.prosecco.wine/en/prosecco'),
        ('미쉐린 가이드: 프란차코르타', 'https://guide.michelin.com/en/article/features/what-is-franciacorta'),
        ('VinePair: 프로세코와 프란차코르타의 차이', 'https://vinepair.com/articles/differences-prosecco-franciacorta/'),
        ('Decanter: 마세토 생산자 소개', 'https://www.decanter.com/wine/producer-profiles/producer-profile-masseto-365862/'),
        ('World of Fine Wine: 마세토', 'https://worldoffinewine.com/homepage-featured-articles/masseto-caveau-seven-vintages-auction'),
    ],
    'wine/spain.html': [
        ('D.O. 루에다 규제위원회: 기후와 베르데호', 'https://dorueda.com/en/?p=84171'),
        ('Botha 외, Foods(2020): 오크통과 와인의 향', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC7555073'),
        ('학술 논문(PMC): 통을 거듭 쓸 때의 나무 성분(증류주)', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC7911483'),
        ('Wine Folly: 리오하의 숙성 규정', 'https://winefolly.com/deep-dive/rioja-wine-gets-a-new-classification-system/'),
    ],
    'wine/usa.html': [
        ('미국 지질조사국(USGS): 샌프란시스코만의 기후와 안개', 'https://pubs.usgs.gov/bul/b2188/b2188ch7.pdf'),
        ('미국 국립공원청(프레시디오): 기후', 'https://www.nps.gov/prsf/learn/nature/climate.htm'),
        ('핑거 레이크스 관광 안내 기관: 서늘한 산지 핑거 레이크스', 'https://www.fingerlakeswinecountry.com/?p=5018'),
        ('Napa Valley Vintners: 스택스 립 디스트릭트 AVA', 'https://www.napavintners.com/napa_valley/stags-leap-district-ava'),
    ],
    'wine/chile.html': [
        ('GuildSomm(소믈리에 교육 단체): 카르메네르', 'https://www.guildsomm.com/public_content/features/articles/b/courtney-schiessl/posts/carmenere'),
        ('보르도 와인 협회(CIVB): 카르메네르', 'https://www.bordeaux.com/en/grape-varieties/carmenere'),
        ('Decanter: 새로운 칠레 카르메네르', 'https://www.decanter.com/premium/the-new-chilean-carmenere-wines-423696/'),
        ('NUVO 매거진: 옮겨 심으며 잃어버린 포도', 'https://nuvomagazine.com/magazine/spring-2010/lost-in-transplantation'),
        ('남아프리카 포도·와인 학술지(2012): 포도의 메톡시피라진', 'https://www.journals.ac.za/sajev/article/view/1315/530'),
    ],
    'wine/argentina.html': [
        ('Decanter: 멘도사 말벡의 작은 산지들', 'https://www.decanter.com/features/malbec-mendoza-sub-zones-259670/'),
        ('Wine Folly: 멘도사 말벡과 카오르 말벡', 'https://winefolly.com/argentina/mendoza-malbec-vs-cahors-malbec/'),
    ],
    'wine/oceania.html': [
        ('Winetitles, 뉴질랜드 와인 통계: 산지별 포도밭 면적(2025), 오클랜드와 그 밖의 산지', 'https://winetitles.com.au/statistics-2/nz-wine-industry-statistics/'),
        ('말버러 와인 협회(Wine Marlborough): 기후', 'https://www.marlboroughwinenz.com/climate'),
        ('New Zealand Winegrowers: 말버러', 'https://www.nzwine.com/en/regions/marlborough/'),
    ],
    'wine/others.html': [
        ('Oxford Companion to Wine: 포트 양조', 'https://app.ckbk.com/reference/wine05383c16s001e227e005/port-winemaking'),
        ('Jancis Robinson: 조지아 와인', 'https://www.jancisrobinson.com/articles/georgia-no-lack-tension'),
        ('OIV 결의 OIV-ECO 647-2020: 껍질과 함께 둔 화이트 와인', 'https://www.oiv.int/node/2760'),
    ],
    'whisky/index.html': [
        ('디아지오 바 아카데미: 스카치 위스키(발효는 약 48시간에서 100시간 넘게)', 'https://diageobaracademy.com/en-us/home/alcohol-categories/scotch-whisky'),
        ('위스키 매거진: 스타일의 요소 2', 'https://www.whiskymag.com/articles/the-elements-of-style-part-2/'),
    ],
    'whisky/scotland.html': [
        ('위스키 익스체인지: 캠벨타운 안내', 'https://www.thewhiskyexchange.com/inspiration/article/17616/campbeltown'),
        ('영국 양조·증류 협회(CIBD): 캠벨타운', 'https://www.cibd.org.uk/media/5e2hin4o/5-campbeltown.pdf'),
        ('마스터 오브 몰트(2026.5.27): 위치번 증류소', 'https://www.masterofmalt.com/blog/post/witchburn-the-6-million-gamble/'),
    ],
    'whisky/speyside.html': [
        ('듀어스: 올트모어', 'https://shop.dewars.com/collections/aultmore'),
    ],
    'whisky/usa.html': [
        ('위스키 매거진: 와일드 터키 증류소', 'https://www.whiskymag.com/articles/a-rare-breed-wild-turkey/'),
        ('래빗 홀 증류소: 버번의 증류', 'https://www.rabbitholedistillery.com/blogs/bourbon-101/bourbon-distillation-a-complete-guide'),
    ],
    'nihonshu/index.html': [
        ('고단샤 블루백스(와다 미요코, 다카하시 도시나리): 정미와 맛', 'https://gendai.media/articles/-/158416'),
        ('미야자키대: 소주 찌꺼기 처리 연구', 'https://miyazaki-u.repo.nii.ac.jp/record/5853/files/sbu-20_91.pdf'),
        ('일본 국토교통성: 구마소주의 증류', 'https://www.mlit.go.jp/tagengo-db/en/R4-00312.html'),
    ],
    'baijiu/index.html': [
        ('식품공업과기 논문(2025): 수수의 타닌과 쓰촨 소곡주', 'https://www.spgykj.com/cn/article/pdf/preview/10.13386/j.issn1002-0306.2024070195.pdf'),
        ('Foods 논문(2021): 단수수로 빚은 청향 바이주', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC8306382'),
        ('Frontiers in Microbiology(2022): 바이주의 카프로산 세균', 'https://frontiersin.org/journals/microbiology/articles/10.3389/fmicb.2022.883142/full'),
        ('Applied and Environmental Microbiology(2014): 나이가 다른 구덩이의 진흙', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC3993157'),
        ('PeerJ(2024): 10년과 40년 구덩이 진흙의 비교', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC10909342'),
        ('화룽망(시나 게재): 얼랑진과 랑주의 동굴', 'https://news.sina.com.cn/c/2017-05-21/doc-ifyfkkmc9963914.shtml'),
    ],
    'jeontongju/index.html': [
        ('경기도농업기술원, 한국식품과학회지(2021): 밑술 방법과 탁주의 품질', 'https://koreascience.kr/article/JAKO202130865136550.pdf'),
        ('경기도농업기술원: 가양주 제조 연구', 'https://nongup.gg.go.kr/wp-content/uploads/sites/2/2013/08/20100906574702724.pdf'),
        ('국립농업과학원, 동아시아식생활학회지(2011): 삼해주의 제조방법과 품질', 'https://koreascience.kr/article/JAKO201111436235963.pdf'),
        ('Applied and Environmental Microbiology(2014): 효모가 알코올을 견디는 힘', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC4018909'),
    ],
    'vodka/index.html': [
        ('EU 규정 2019/787 부속서 I 15항: 보드카의 정의', 'https://www.legislation.gov.uk/eur/2019/787/annex/I/adopted'),
    ],
    'brandy/index.html': [
        ('INAO: 코냑 AOC 사양서(2024 개정안)', 'https://extranet.inao.gouv.fr/fichier/2---CDC-Cognac---PNO-2024.pdf'),
        ('Oxford Companion to Wine: 브랜디 항목 모음', 'https://jancisrobinson.com/zh-hans/node/203060'),
        ('미국 연방규정 27 CFR 30.32: 고형분이 가리는 도수', 'https://www.ecfr.gov/current/title-27/chapter-I/subchapter-A/part-30/subpart-D/section-30.32'),
    ],
    'gin/index.html': [
        ('SevenFifty Daily: 진 증류에서 식물 향을 뽑는 과학', 'https://daily.sevenfifty.com/the-science-of-botanical-extraction-in-gin-distillation'),
        ('영국 왕립화학회 Chemistry World: 페르노가 흐려지는 까닭', 'https://chemistryworld.com/news/pernod-baffles-chemists/3003140.article'),
        ('맥길대학교 과학과 사회 사무소: 우조가 흐려지는 까닭', 'https://www.mcgill.ca/oss/article/you-asked/why-does-ouzo-turn-cloudy-when-water-added'),
    ],
}


def add(rel, s):
    """근거 자료 창의 목록 끝에 더하고 건수를 맞춘다."""
    have = set(re.findall(r'href="([^"]+)"', s))
    new = [r for r in MORE.get(rel, []) + NEW.get(rel, []) + NEW2.get(rel, []) if H.escape(r[1]) not in have]
    if not new:
        return s
    m = next((m for m in re.finditer(r'(?s)<template id="pop-([^"]+)"[^>]*>(?:(?!</template>).)*?<h3>근거 자료 ([\d,]+)건</h3>.*?</template>', s)), None)
    assert m, rel
    t, n = m[0], int(m[2].replace(',', ''))
    i = t.rindex('</ol>')
    li = ''.join(f'<li><a href="{H.escape(u)}">{H.escape(n_, quote=False)}</a></li>' for n_, u in new)
    t = t[:i] + li + t[i:]
    s = s[:m.start()] + t + s[m.end():]
    return s.replace(f'근거 자료 {m[2]}건', f'근거 자료 {n + len(new)}건')
