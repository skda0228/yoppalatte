"""파리의 심판(1976년, 2006년)과 오퍼스 원·로버트 몬다비의 관계. usa.py가 나파 밸리 구역의 끝과 그다음 구역에서 사용.
부품과 창은 jeontongju_ui.py의 것. 점수와 순위는 2026-12-23에 자료로 확인, 출처는 SOURCES.
1976년 점수는 프랑스 심사위원 아홉 명의 합계(스퍼리어와 갤러거의 점수는 빠짐). 열한 명 평균으로 적은 자료와는 3·4위와 7~9위가 다름."""
import art
import jeontongju_ui as U
from art import lt
from jeontongju_ui import P, a, h, memo, say, wrap
from lib import sec

US, FR = '#1F7A8C', '#8C2F4A'
WH, RE = '#E9D98C', '#8C2340'

CSS = '''<style>
.pj-r{display:grid;grid-template-columns:1fr 1fr;gap:6px}
.pj-r>p{font-size:var(--t2);font-weight:600;line-height:1.4;text-align:center}.pj-r>p small{display:block;font-weight:400}
.pj-r button{position:relative;display:block;width:100%;height:100%;padding:7px 6px 7px 29px;border-radius:10px;background:var(--b);text-align:left}
.pj-r button:hover{box-shadow:inset 0 0 0 1.5px var(--k)}
.pj-r i{position:absolute;left:0;top:7px;width:29px;font-size:var(--t2);font-weight:600;line-height:1.35;text-align:center;color:var(--k)}
.pj-r b{display:block;font-size:var(--t2);line-height:1.35;letter-spacing:-.05em}.pj-r small{display:block;font-size:var(--t1);line-height:1.4;letter-spacing:-.04em;color:var(--ink2)}.pj-r .pjl{display:none}
.pj-k{display:flex;justify-content:center;gap:18px;margin-bottom:9px;font-size:var(--t1);color:var(--ink2)}.pj-k span::before{content:"";display:inline-block;width:11px;height:11px;margin-right:5px;border-radius:3px;background:var(--b);box-shadow:inset 0 0 0 1px var(--k);vertical-align:-1px}
.pj-o>div{display:grid;grid-template-columns:4.2em minmax(0,1fr) minmax(0,1fr);column-gap:6px}.pj-o>div>*{padding:6px 9px;line-height:1.4;border-top:1px solid var(--tint2)}.pj-o>div>i{padding-left:0;font-size:var(--t1);line-height:1.7;letter-spacing:-.04em;color:var(--ink2)}
.pj-o>div>:nth-child(2){background:#FBF5E6}.pj-o>div>:nth-child(3){background:#F3F0F9}.pj-o>div:first-child>*{border-top:0;border-radius:10px 10px 0 0}.pj-o>div:last-child>*{border-radius:0 0 10px 10px}
.pj-o b{display:block;font-size:var(--t2);font-weight:600;letter-spacing:-.04em}.pj-o small{display:block;font-size:var(--t1);line-height:1.45;letter-spacing:-.04em;color:var(--ink2)}
.sec .pj-o.st>div{grid-template-columns:3.4em minmax(0,1fr) minmax(0,1fr);column-gap:6px}.sec .pj-o.st>div>*{padding:6px 9px}.sec .pj-o.st>div>i{padding-left:0}.sec .pj-o.st>div>div b,.sec .pj-o.st>div>div small{display:block;margin:0}
.ok{display:grid;gap:8px;margin:0;padding:0;list-style:none}.ok li{display:grid;grid-template-columns:8.4em minmax(0,1fr) 7.6em;column-gap:9px;align-items:center;font-size:var(--t2);line-height:1.3;letter-spacing:-.05em;white-space:nowrap}.ok b{font-weight:600}.ok .tr{display:flex;height:15px;border-radius:5px;overflow:hidden;background:#EAE5D9}.ok .tr i{height:100%}.ok .v{display:grid;grid-template-columns:4em 1fr;column-gap:6px;align-items:baseline}.ok em{font-style:normal;font-weight:600;text-align:right}.ok small{font-size:var(--t1);color:var(--ink2)}
.pj-k.ok-k{flex-wrap:nowrap;gap:12px;white-space:nowrap;letter-spacing:-.04em}
.pj-n{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:6px}.pj-n button{padding:8px 10px;border-radius:10px;background:var(--tint);text-align:left}.pj-n button:hover{background:var(--tint2)}.pj-n b,.pj-n small{display:block;letter-spacing:-.04em}.pj-n b{font-size:var(--t2);line-height:1.4}.pj-n small{font-size:var(--t1);line-height:1.4;color:var(--ink2)}
.pj-s{display:grid;gap:7px}.pj-s>div{display:grid;grid-template-columns:7em minmax(0,1fr);gap:10px;align-items:center;font-size:var(--t2);line-height:1.35}
.pj-s .tr{display:flex;height:30px;border-radius:8px;overflow:hidden}.pj-s .tr i{line-height:30px;text-align:center;font-size:var(--t1);letter-spacing:-.04em;white-space:nowrap;border-left:2px solid #fff}.pj-s .tr i:first-child{border-left:0}
.pj-p{max-width:640px;margin:0 auto}.pj-p svg{display:block;width:100%;height:auto}
@media (min-width:700px){.ok{max-width:760px}.ok li{grid-template-columns:10em minmax(0,1fr) 8.6em;column-gap:16px;letter-spacing:-.03em}.pj-r{gap:7px 12px}.pj-p{max-width:440px}.pj-r button{padding:6px 14px 6px 44px}.pj-r i{top:6px;width:44px}.pj-r b,.pj-r .pjy{display:inline}.pj-r .pjy{margin-left:8px}.pj-r .pjl{display:block}.pj-r .pjs{display:none}.pj-n{grid-template-columns:repeat(3,minmax(0,1fr));gap:8px}.pj-o>div{grid-template-columns:6em minmax(0,1fr) minmax(0,1fr);column-gap:10px}.pj-o>div>*{padding:6px 14px}.pj-o>div>div b,.pj-o>div>div small{display:inline}.pj-o>div>div small{margin-left:8px}.pj-s>div{grid-template-columns:11em minmax(0,1fr)}.pj-s .tr{max-width:560px}}
/* 화두 몇 줄 뒤로 희미해지는 글. 누르면 그 자리에서 펴짐 */
.fz{position:relative;--fh:var(--f1)}.sec .jt.flow>h4+.fz{margin-top:-16px}.fz-b{position:relative;max-height:var(--fh);overflow:hidden;transition:max-height .35s ease}
.fz:not(.on){cursor:pointer}.fz:not(.on) .fz-b::after{content:"";position:absolute;left:0;right:0;top:calc(var(--fh) - var(--fg));height:var(--fg);background:linear-gradient(rgba(255,254,252,0),rgba(255,254,252,.82) 55%,#FFFEFC)}
.fz.on .fz-b{max-height:none}
.jt .fz-o{display:flex;align-items:center;gap:8px;min-height:44px;font-size:var(--t2);font-weight:600;color:var(--pc)}
.fz-o::after{content:"";width:7px;height:7px;margin-top:-4px;border:solid currentColor;border-width:0 2px 2px 0;transform:rotate(45deg)}.fz.on>.fz-o{margin-top:8px}.fz.on>.fz-o::after{margin-top:4px;transform:rotate(225deg)}.fz-o:hover{text-decoration:underline;text-underline-offset:.25em}
.fz-b>*+*{margin-top:16px}.fz-b .say p+p{margin-top:9px}
/* 편 뒤에도 길게 쌓이지 않게, 1차와 2차 가운데 하나만 보임 */
.pj-t{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:4px;padding:4px;border-radius:12px;background:var(--tint)}
.pj-t button{min-height:40px;padding:4px 2px;border-radius:9px;font-size:var(--t2);line-height:1.3;letter-spacing:-.04em;text-align:center;color:var(--ink2)}.pj-t button[aria-selected=true]{background:#fff;font-weight:600;color:var(--ink);box-shadow:0 1px 3px rgba(43,38,35,.12)}
.pj-w h4{margin-bottom:8px!important}.pj-w .memo{margin-top:9px}.pj-w>*+.memo{margin-top:9px}.pj-w>*+*{margin-top:14px}
.pj-2{display:grid;gap:22px}
@media (min-width:700px){.fz{--fh:var(--f2)}.pj-2{grid-template-columns:1fr 1fr;gap:36px}.pj-2 .pj-s>div{grid-template-columns:6em minmax(0,1fr)}}
/* 나파 밸리: 작은 그림 옆에 단추 둘과 오퍼스 원 */
#napa{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:0 8px;align-items:start}#napa>h2{grid-column:1/3;grid-row:1}#napa>.lead{grid-column:1/3;grid-row:2}#napa>.fig{grid-column:1/3;grid-row:3;margin-top:20px}#napa>.cards{grid-column:1/2;grid-row:4}#napa>.fds{grid-column:2/3;grid-row:4}#napa>.jt{grid-column:1/3;grid-row:5}#napa>.jt>h4{margin-top:0}
#napa>.fig svg{display:block;width:100%;max-width:400px}#napa>.fig figcaption{margin-bottom:8px}#napa>.fig figcaption b,#napa>.fig figcaption span{display:inline}#napa>.fig figcaption span{margin-left:8px}#napa>.fig .nt{margin-top:2px}
#napa>.cards,#napa>.fds{display:block;margin:10px 0 0;border:0}
#napa .card,#napa .fd{position:relative;display:block;width:100%;min-height:58px;margin:0;padding:9px 24px 9px 12px;border:0;border-radius:12px;background:var(--tint);text-align:left}#napa .card svg{display:none}
#napa .card h3,#napa .fd b{display:block;font:600 var(--t2)/1.4 var(--sans);letter-spacing:-.03em;color:var(--ink)}#napa .card p,#napa .fd small{display:block;margin:0;font-size:var(--t1);line-height:1.4;color:var(--ink2)}
#napa .card::after,#napa .fd::after{content:"";position:absolute;right:13px;top:50%;width:7px;height:7px;margin:-4px 0 0;border:solid var(--ink3);border-width:1.5px 1.5px 0 0;transform:rotate(45deg)}#napa .card:hover,#napa .fd:hover{background:var(--tint2)}
@media (min-width:860px){#napa{grid-template-columns:400px minmax(0,1fr) minmax(0,1fr);gap:0 10px}#napa>h2,#napa>.lead{grid-column:1/4}#napa>.fig{grid-column:1/2;grid-row:3/5;margin:22px 26px 0 0}#napa>.cards,#napa>.fds{grid-row:3;margin-top:22px}#napa>.cards{grid-column:2/3}#napa>.fds{grid-column:3/4}#napa>.jt{grid-column:2/4;grid-row:4;margin-top:24px}}
#napa>.phs{grid-column:1/3;grid-row:3}#napa>.fig{grid-row:4}#napa>.cards{grid-column:1/3;grid-row:5}#napa>.jt{grid-row:6}
@media (min-width:860px){#napa{grid-template-rows:auto auto auto auto 1fr}#napa>.phs{grid-column:1/4}#napa>.fig{grid-row:4/6}#napa>.cards{grid-column:2/4;grid-row:4}#napa>.jt{grid-row:5}}
</style><noscript><style>.fz-b{max-height:none!important}.fz-b::after,.jt .fz-o,.pj-t{display:none!important}.pj-w[hidden]{display:block!important}</style></noscript>'''

# 접고 펴기와 1차, 2차 칸. 나란한 부등호와 따옴표 없이 적어 본문에 그대로 실림
JS = '''<script>(function(){
function set(f,on,go){var b=f.querySelector('.fz-b'),o=f.querySelector('.fz-o');if(f.classList.contains('on')===on)return;
 if(on){b.style.maxHeight=b.offsetHeight+'px';var t=b.scrollHeight;f.classList.add('on');b.scrollTop=0;b.offsetHeight;b.style.maxHeight=t+'px';setTimeout(function(){b.style.maxHeight=''},go?0:380)}
 else{f.classList.remove('on');b.style.maxHeight='';b.scrollTop=0;var h=f.closest('.sec#paris')||f.closest('.jt');if(0>h.getBoundingClientRect().top)h.scrollIntoView({block:'start'})}
 o.textContent=on?'접기':o.getAttribute('data-t');o.setAttribute('aria-expanded',on)}
document.addEventListener('click',function(e){var t=e.target,o=t.closest('.fz-o'),f=t.closest('.fz');
 if(o){set(f,!f.classList.contains('on'));return}
 var k=t.closest('.pj-t button');if(k){tab(k);return}
 if(f){if(!f.classList.contains('on')){e.preventDefault();e.stopPropagation();set(f,true)}return}
 var a=t.closest('dialog a[href="#opus"],dialog a[href="#paris"]');if(a){var x=document.getElementById(a.getAttribute('href').slice(1));f=(x.closest('.jt')||x).querySelector('.fz');if(f)set(f,true,true)}
},true);
function tab(k){[].forEach.call(k.parentNode.children,function(x){var on=x===k;x.setAttribute('aria-selected',on);x.tabIndex=on?0:-1;document.getElementById(x.getAttribute('aria-controls')).hidden=!on})}
document.addEventListener('keydown',function(e){var k=e.target.closest?e.target.closest('.pj-t button'):null;if(!k)return;var n=e.key==='ArrowRight'?k.nextElementSibling||k.parentNode.firstElementChild:e.key==='ArrowLeft'?k.previousElementSibling||k.parentNode.lastElementChild:null;if(n){e.preventDefault();tab(n);n.focus()}});
document.addEventListener('focusin',function(e){var b=e.target.closest('.fz-b');if(b)if(e.target.matches(':focus-visible'))set(b.parentNode,true)});
[].forEach.call(document.querySelectorAll('.fz-b'),function(b){b.addEventListener('scroll',function(){if(b.scrollTop)set(b.parentNode,true)})})})()</script>'''


def fade(label, f1, f2, fg, *x):
    """몇 줄 뒤로 희미해지는 글. f1, f2: 폰과 넓은 화면에서 접은 높이, fg: 희미해지는 높이"""
    return (f'<div class="fz" style="--f1:{f1};--f2:{f2};--fg:{fg}"><div class="fz-b">' + ''.join(x) + f'</div><button type="button" class="fz-o" aria-expanded="false" data-t="{label}">{label}</button></div>')


def tabs(rows):
    """한 줄의 같은 칸. 누른 칸의 내용만 보임. rows: (이름, 내용...)"""
    return ('<div class="pj-t" role="tablist">' + ''.join(f'<button type="button" role="tab" id="pj-t{i}" aria-controls="pj-w{i}" aria-selected="{"false" if i else "true"}"{" tabindex=" + chr(34) + "-1" + chr(34) if i else ""}>{r[0]}</button>' for i, r in enumerate(rows)) + '</div>'
            + ''.join(f'<div class="pj-w" role="tabpanel" id="pj-w{i}" aria-labelledby="pj-t{i}"{" hidden" if i else ""}>' + ''.join(r[1:]) + '</div>' for i, r in enumerate(rows)))


SRC76 = 'Decanter(2016년 6월호), 위키백과'
EXTRA = dict(roulot=', Noble Grape', chalone=', The Buzz, Wine Country This Week', spring=', Spring Mountain Vineyard', freew=', Wine Country This Week, Vinography', batard=', Wine Business International',
             veeder=', San Francisco Chronicle', bruce=', San Francisco Chronicle, Wine Country This Week', mouton=', Vinography', hautbrion=', Vinography', montrose=', Vinography', ridge=', Vinography',
             lascases=', Vinography', maya=', Vinography, Wine Country This Week', clos=', Vinography, 나파 와인 프로젝트', heitz=', Vinography', freer=', Vinography, Ridge Vineyards')

# 순위, 이름, 해, 점수, 나라, 한 줄, 창의 글, 출처
WHITES = [
    ('mont', '샤토 몬텔레나', 1973, '132', US, '사 온 포도로 빚은 나파의 샤르도네', '', 'Chateau Montelena', '나파 밸리 · 칼리스토가', None, None),
    ('roulot', '룰로 뫼르소 샤름', 1973, '126.5', FR, '부르고뉴 뫼르소의 1등급 밭', '', 'Meursault Charmes, Domaine Roulot', '부르고뉴 · 뫼르소',
     '뫼르소 마을의 1등급 밭 「샤름」에서 난 샤르도네. 프랑스 화이트 가운데 가장 높은 점수.', [('뒷이야기', '1위와의 차이는 5.5점. 채점표를 다시 더하면 130.5점으로 같다는 주장이 2026년에 나옴.')]),
    ('chalone', '샬론', 1974, '121', US, '몬터레이의 샤르도네. 2년 뒤에는 1위', '', 'Chalone Vineyard', '캘리포니아 · 몬터레이',
     '나파가 아닌 몬터레이 솔레다드 근처의 샤르도네. 출전한 화이트 가운데 가장 어린 1974년산.', [('다시 맛보기', '1978년 샌프란시스코에서 몬텔레나를 0.1점 차이로 누르고 1위.'), ('지금', '와이너리는 2026년에 문을 닫음(와인 컨트리 디스 위크).')]),
    ('spring', '스프링 마운틴', 1973, '104', US, '나파 서쪽 산자락의 와이너리', '', 'Spring Mountain Vineyard', '나파 밸리 · 스프링 마운틴',
     '나파 밸리 서쪽 언덕의 와이너리. 세운 사람은 마이크 로빈스.', [('다시 맛보기', '1978년 샌프란시스코에서는 3위.')]),
    ('mouches', '드루앵 클로 데 무슈', 1973, '101', FR, '부르고뉴 본의 1등급 밭', '', 'Beaune Clos des Mouches, Joseph Drouhin', '부르고뉴 · 본',
     '본 마을의 1등급 밭 「클로 데 무슈」에서 난 화이트. 만든 곳은 조제프 드루앵.', None),
    ('freew', '프리마크 애비', 1972, '100', US, '“아, 프랑스”라는 말을 들은 나파 와인', '', 'Freemark Abbey', '나파 밸리',
     '1886년에 시작한 와이너리. 화이트와 레드 두 부문에 모두 나간 유일한 곳.', [('뒷이야기', '식당 그랑 베푸르의 주인 레몽 올리베가 이 와인을 마시고 한 말이 “아, 프랑스로 돌아왔군”.')]),
    ('batard', '라모네 바타르 몽라셰', 1973, '94', FR, '특급 밭. 캘리포니아로 오해받은 병', '', 'Bâtard-Montrachet, Ramonet-Prudhon', '부르고뉴 · 바타르 몽라셰',
     '네 부르고뉴 가운데 유일한 특급(그랑 크뤼) 밭의 와인.', [('뒷이야기', '심사위원 클로드 뒤부아 미요는 이 와인을 “틀림없이 캘리포니아”라고 판정.')]),
    ('pucelles', '르플레브 레 퓌셀', 1972, '89', FR, '퓔리니 몽라셰의 1등급 밭', '', 'Puligny-Montrachet Les Pucelles, Domaine Leflaive', '부르고뉴 · 퓔리니 몽라셰',
     '퓔리니 몽라셰 마을의 1등급 밭 「레 퓌셀」에서 난 화이트.', [('다시 맛보기', '1978년 샌프란시스코에서는 4위로, 프랑스 화이트 가운데 1위.')]),
    ('veeder', '비더크레스트', 1972, '88', US, '마운트 비더 와이너리의 첫 샤르도네', '', 'Veedercrest Vineyards', '나파 밸리 · 마운트 비더',
     '와이너리가 처음으로 낸 샤르도네.', None),
    ('bruce', '데이비드 브루스', 1973, '42', US, '흠이 있던 병으로 꼴찌', '', 'David Bruce Winery', '산타크루즈 산맥',
     '피부과 의사가 1964년에 세운 와이너리. 점수가 유독 낮아 10위.', [('까닭', 'Decanter의 점수표에는 「흠 있음」 표시. 지금의 와인메이커는 귀부균이 앉은 포도로 디저트용을 생각하고 빚은 와인이었다고 설명.')]),
]
REDS = [
    ('slv', '스택스 립 와인 셀라', 1973, '127.5', US, '심은 지 3년 된 나무의 카베르네', '', "Stag's Leap Wine Cellars", '나파 밸리 · 스택스 립', None, None),
    ('mouton', '샤토 무통 로칠드', 1970, '126', FR, '1973년에 1등급으로 오른 보르도', '', 'Château Mouton-Rothschild', '보르도 · 포이약',
     '보르도 1등급 다섯 가운데 하나. 시음회 세 해 전인 1973년에 2등급에서 1등급으로 승급.', [('인연', '이 샤토의 필리프 드 로칠드 남작이 로버트 몬다비와 함께 만든 와인이 <a href="#opus">오퍼스 원</a>.')]),
    ('hautbrion', '샤토 오브리옹', 1970, '125.5', FR, '1855년부터 1등급인 보르도', '', 'Château Haut-Brion', '보르도 · 그라브',
     '1855년에 1등급이 된 네 샤토 가운데 하나. 2위와는 0.5점 차이.', None),
    ('montrose', '샤토 몽로즈', 1970, '122', FR, '생테스테프의 2등급 보르도', '', 'Château Montrose', '보르도 · 생테스테프',
     '1855년 분류의 2등급. 열한 명의 평균으로 적은 자료에서는 오브리옹을 앞선 3위.', None),
    ('ridge', '릿지 몬테 벨로', 1971, '105.5', US, '나파 밖의 산 위 밭. 2차에서는 1위', '', 'Ridge Vineyards Monte Bello', '산타크루즈 산맥',
     '레드 가운데 나파 밸리 밖에서 온 유일한 캘리포니아 와인. 해발 400 m가 넘는 석회암 땅의 카베르네.', [('지금의 몬테 벨로', '품종 비율과 오크통은 <a href="#inside">대표 와인의 병 속</a>에.')]),
    ('lascases', '레오빌 라스 카즈', 1971, '97', FR, '생쥘리앵의 2등급 보르도', '', 'Château Léoville Las Cases', '보르도 · 생쥘리앵',
     '1855년 분류의 2등급. 네 보르도 가운데 이 병만 1971년산.', None),
    ('maya', '마야카마스', 1971, '89.5', US, '마운트 비더 산비탈의 카베르네', '', 'Mayacamas Vineyards', '나파 밸리 · 마운트 비더',
     '1889년에 첫 포도밭이 생긴 산 위의 와이너리. 1968년부터 밥 트래버스 부부가 운영.', None),
    ('clos', '클로 뒤 발', 1972, '87.5', US, '와이너리의 첫 와인. 1986년에 1위', '', 'Clos Du Val', '나파 밸리 · 스택스 립',
     '프랑스인 베르나르 포르테가 빚은 첫 빈티지. 밭이 아직 어려 이웃과 하월 마운틴에서 포도를 사 와서 양조.', [('10년 뒤', '1986년 뉴욕 시음회에서 1위.')]),
    ('heitz', '하이츠 마르타스 빈야드', 1970, '84.5', US, '유칼립투스 향이 나는 오크빌의 밭', '', "Heitz Wine Cellars Martha's Vineyard", '나파 밸리 · 오크빌',
     '메이 부부의 밭 하나에서 난 카베르네. 밭 이름을 라벨에 적은 첫 빈티지는 1966년. 밭 둘레에 유칼립투스 나무가 서 있어 그 향으로 유명.', [('다시 맛보기', '1986년 와인 스펙테이터 시음에서는 1위.')]),
    ('freer', '프리마크 애비', 1969, '78', US, '가장 묵은 병. 화이트에도 출전', '', 'Freemark Abbey', '나파 밸리',
     '레드 열 종 가운데 가장 오래된 1969년산.', [('2차의 병', '릿지의 기록에는 2차에 나온 병이 1967년산.')]),
]
# 2차(2006년): 순위, 와인, 합계. 순서는 합계 순
Y06 = [('1', 'ridge', 137), ('2', 'slv', 119), ('3', 'heitz', 112), ('3', 'maya', 112), ('5', 'clos', 106),
       ('6', 'mouton', 105), ('7', 'montrose', 92), ('8', 'hautbrion', 82), ('9', 'lascases', 66), ('10', 'freer', 59)]
# 도시별: 런던 순위와 점수, 나파 순위와 점수(Vinography). 도시마다 합이 495점
CITY = dict(ridge=(1, 70, 1, 67), slv=(3, 56, 2, 63), heitz=(7, 50, 3, 62), maya=(6, 52, 4, 60), clos=(4, 53, 5, 53),
            mouton=(2, 59, 6, 46), montrose=(4, 53, 7, 39), hautbrion=(8, 46, 8, 36), lascases=(9, 32, 10, 34), freer=(10, 24, 9, 35))
assert all(CITY[k][1] + CITY[k][3] == v for _, k, v in Y06) and sum(c[1] for c in CITY.values()) == sum(c[3] for c in CITY.values()) == 495


def second(k):
    q, v = next((q, v) for q, x, v in Y06 if x == k)
    a_, b_, c_, d_ = CITY[k]
    return f'{"공동 " if q == "3" else ""}{q}위, {v}점. 런던 {a_}위 {b_}점, 나파 {c_}위 {d_}점'


def table_pic(groups, label):
    """라벨을 가린 병이 놓인 시음대. groups: (시음대 이름, [(와인 색, 병 수)]). 시음대 하나가 도시 하나."""
    W, base = 640, 102
    o = [f'<svg viewBox="0 0 {W} 112" role="img" aria-label="{label}">']
    n = len(groups)
    bw = (W - 16 - 20 * (n - 1)) / n
    for j, (name, sets) in enumerate(groups):
        x0 = 8 + j * (bw + 20)
        o.append(f'<text x="{x0 + bw / 2:.0f}" y="21" font-size="21" font-weight="600" text-anchor="middle" fill="#5E5348">{name}</text><rect x="{x0:.0f}" y="{base}" width="{bw:.0f}" height="7" rx="3.5" fill="#D9C3A3"/>')
        gap = 16 * (len(sets) - 1)
        step = (bw - 12 - gap) / sum(c for _, c in sets)
        x = x0 + 6 + step / 2
        for c, cnt in sets:
            for i in range(cnt):
                o.append(f'<g transform="translate({x:.1f},{base})"><rect x="-3.2" y="-62" width="6.4" height="24" rx="1.6" fill="{lt(c, .25)}"/><rect x="-3.6" y="-62" width="7.2" height="8" rx="1.6" fill="{c}"/>'
                         f'<path d="M-11,0V-38q0,-4 5,-5h12q5,1 5,5V0Z" fill="#EFE3CC" stroke="#CDB68F" stroke-width=".9"/><path d="M-11,-36q11,5 22,0" fill="none" stroke="#CDB68F" stroke-width=".9"/>'
                         f'<text y="-13" font-size="13" font-weight="700" text-anchor="middle" fill="#6B5B45">{i + 1}</text></g>')
                x += step
            x += 16
    return '<div class="pj-p">' + ''.join(o) + '</svg></div>'


def board(heads, cells, key=True):
    """1차와 2차가 함께 쓰는 순위판. heads: 두 칸의 머리, cells: 왼쪽 열 다섯이나 열과 오른쪽 열을 번갈아."""
    k = ''.join(f'<span style="--b:{lt(c, .8)};--k:{c}">{t}</span>' for t, c in (('캘리포니아', US), ('프랑스', FR)))
    return f'<div class="pj-k">{k}</div><div class="pj-r">' + ''.join(f'<p>{t} <small>{x}</small></p>' for t, x in heads) + ''.join(cells) + '</div>'


def cell(k, g, rank, n, y, s, l, c):
    return U._btn('pj-' + k, g, '', f'<i>{rank}</i><b>{n}</b><small class="pjy">{y}</small>{f'<small class="pjs">{s}</small>' if s else ""}<small class="pjl">{l}</small>', f'--b:{lt(c, .88)};--k:{c}')


def board1():
    return board([('화이트', '샤르도네'), ('레드', '카베르네 중심')],
                 [cell(k, 'pj' + g, i + 1, n, f'{pt}점 · {y}년산', '', line, c) for i in range(10) for L, g in ((WHITES, 'w'), (REDS, 'r')) for k, n, y, pt, c, line, *_ in [L[i]]])


def board2():
    red = {x[0]: (i + 1, x) for i, x in enumerate(REDS)}
    o = []
    for i in range(5):
        for q, k, v in (Y06[i], Y06[i + 5]):
            was, (_, n, y, _p, c, *_r) = red[k]
            a_, b_, c_, d_ = CITY[k]
            o.append(cell(k, 'pjz', q, n, f'{v}점 · 1차 {was}위', f'런던 {a_}위 · 나파 {c_}위', f'런던 {a_}위 {b_}점 · 나파 {c_}위 {d_}점', c))
    return board([('레드', '1위부터 5위'), ('레드', '6위부터 10위')], o)


def outline(rows, heads=('1차', '2차'), label='1차와 2차의 개요', cls=''):
    """두 때를 같은 줄에 나란히. rows: (항목, (굵은 말, 덧말), (굵은 말, 덧말))"""
    c = lambda x: f'<div role="cell"><b>{x[0]}</b><small>{x[1]}</small></div>'
    return ('<div class="pj-o' + cls + '" role="table" aria-label="' + label + '"><div role="row"><i role="columnheader" aria-label="항목"></i>' + ''.join(f'<b role="columnheader">{x}</b>' for x in heads) + '</div>'
            + ''.join(f'<div role="row"><i role="rowheader">{k}</i>{c(x)}{c(y)}</div>' for k, x, y in rows) + '</div>')


def shares(rows):
    """이름 옆의 한 줄 비율 막대. rows: (이름, [(몫, 글, 색)])"""
    o = ''
    for n, ps in rows:
        o += f'<div><b>{n}</b><div class="tr">' + ''.join(f'<i style="width:{w}%;background:{lt(c, .72)}">{t}</i>' for w, t, c in ps) + '</div></div>'
    return f'<div class="pj-s">{o}</div>'


def _wines():
    for L, kind, q in ((WHITES, '화이트', WH), (REDS, '레드', RE)):
        for i, (k, n, y, pt, c, line, _x, en, place, desc, rows) in enumerate(L):
            shape = 'bordeaux' if L is REDS else 'burgundy'
            dl = [('1차 순위', f'{kind} {i + 1}위, {pt}점')] + ([('2차 순위', second(k))] if k in CITY else []) + ([('어떤 와인', desc)] if desc else []) + (rows or [])
            src = SRC76 + EXTRA.get(k, '')
            if k == 'mont':
                dl += [('빚은 사람', '마이크 그르기치. 1973년산은 젖산 발효를 막고, 한 번 쓴 프랑스 리무쟁 오크통에서 8개월. 젖산 발효를 막은 것은 신맛을 살리려는 선택. 1977년 자기 와이너리 그르기치 힐스를 세움'),
                       ('포도', '알렉산더 밸리의 벨 테르 밭, 러시안 리버의 바시갈루피 밭, 나파 오크 놀의 해나 밭, 칼리스토가. 비율은 자료마다 다름: 와이너리의 2014년 설명은 39·35·23·3%, 나파 와인 프로젝트는 20·14·4·1톤'),
                       ('양과 값', '26,400병, 도수 13.2%. 나올 때 값은 6.50달러, 2010년 경매에서는 한 병에 11,325달러'),
                       ('다시 맛보기', '1978년 샌프란시스코에서는 샬론에 0.1점 뒤진 2위'),
                       ('와이너리', '1882년 밧줄 사업가 앨프리드 터브스가 땅을 사며 시작했지만 금주법 때 양조가 끊김. 1958년에 산 프랭크 부부가 중국식 정원과 제이드 호수를 만듦. 1972년 변호사 짐 배럿이 밭을 다시 심고, 그 뒤로 그 집안이 운영'),
                       ('팔릴 뻔한 해', '2008년 보르도 코스 데스투르넬의 주인에게 팔기로 했다가, 사는 쪽이 약속을 지키지 못해 무산'),
                       ('지금의 샤르도네', '나파 남쪽 오크 놀 지구의 포도로 양조. 자세한 것은 <a href="#inside">대표 와인의 병 속</a>에')]
                src = 'Decanter, 나파 와인 프로젝트, 위키백과'
            if k == 'slv':
                dl += [('빚은 사람', '워런 위니아르스키. 1970년에 산 자두밭을 갈아엎고 카베르네 소비뇽을 심음'),
                       ('포도', '그 밭 S.L.V.에서 세 번째로 거둔 포도'),
                       ('다시 맛보기', '1978년 샌프란시스코 1위, 1986년 뉴욕 6위'),
                       ('값', '2026년 7월 크리스티 경매에서 한 병에 22,500달러'),
                       ('지금의 S.L.V.', '품종 비율과 오크통은 <a href="#inside">대표 와인의 병 속</a>에')]
                src = 'Decanter, The Buzz'
            P('pj-' + k, f'파리의 심판 · {kind}', f'{n} {y}', dl, src, f'{en} {y} · {place}',
              art.bottle_svg(shape=shape, liquid=q if L is WHITES else '#5A1E30', cap=c, label='#FBF6EA', mark=str(y)[2:]))


def section(no):
    _wines()
    P('pj-judge', '1976년 파리', '심사위원 아홉 명', [
        ('와인과 식당', '오베르 드 빌렌(도멘 드 라 로마네콩티 공동 경영자), 피에르 타리(샤토 지스쿠르 주인), 크리스티앙 반케(라 투르 다르장 소믈리에), 레몽 올리베(르 그랑 베푸르 주인), 장클로드 브리나(타유방 주인)'),
        ('잡지와 기관', '오데트 칸(『라 르뷔 뒤 뱅 드 프랑스』 편집장), 피에르 브레주(원산지 명칭 기관 감독관), 클로드 뒤부아 미요(『르 누보 기드』), 미셸 도바즈(프랑스 와인 교육 기관)'),
        ('채점', '한 종마다 20점 만점. 스퍼리어와 갤러거도 점수를 적었지만 공식 합계에서는 빠짐'),
        ('미리 들은 말', '캘리포니아 와인 시음회라는 안내만 받음. 프랑스 와인이 섞였다는 말은 시음 직전에 들음')], '위키백과, Wine Spectator')
    P('pj-calc', '1976년 파리', '순위가 자료마다 다른 까닭', [
        ('이 쪽의 순위', '프랑스 심사위원 아홉 명의 점수를 더한 공식 합계. 한 종에 180점 만점'),
        ('다른 순위', '스퍼리어와 갤러거까지 열한 명의 평균으로 적은 자료에서는 몽로즈가 3위, 오브리옹이 4위, 하이츠가 7위, 마야카마스가 9위'),
        ('안 맞는 합계', '알려진 채점표를 다시 더하면 릿지, 마야카마스, 하이츠, 프리마크 애비의 레드가 공식 합계와 0.5~2점 어긋남. 레드 순위는 그대로'),
        ('화이트 동점설', '몬텔레나 130.5점, 룰로 130.5점으로 같다는 주장. 2026년 영국 와인상 리처드 밸런타인 한 사람의 계산')], '위키백과, Ridge Vineyards, Noble Grape')
    P('pj-y78', '1978년 1월', '샌프란시스코의 다시 맛보기', [
        ('어디서', '빈트너스 클럽. 스퍼리어도 파리에서 건너와 참석'), ('화이트', '1위 샬론, 2위 몬텔레나, 3위 스프링 마운틴'), ('레드', '1위 스택스 립, 2위 하이츠, 3위 릿지'),
        ('누가', '전문 심사위원이 아니라 클럽의 시음 참가자. 채점표는 화이트 55장, 레드 88장')], '위키백과, The Wine Gourd')
    P('pj-y86', '1986년', '뉴욕의 10주년 시음회', [
        ('어디서', '프렌치 컬리너리 인스티튜트. 스퍼리어가 도움'), ('무엇을', '화이트는 때가 지났다고 보아 빼고 레드 아홉 종만'), ('결과', '1위 클로 뒤 발, 2위 릿지, 3위 몽로즈. 1차의 1위 스택스 립은 6위, 오브리옹은 9위'),
        ('같은 해 다른 자리', '잡지 와인 스펙테이터의 시음에서는 1위 하이츠, 2위 마야카마스, 3위 릿지')], '위키백과, The Buzz')
    P('pj-y06', '2006년 5월 24일', '런던과 나파의 심사위원', [
        ('런던', '와인상 베리 브로스 앤 러드. 마이클 브로드벤트, 휴 존슨, 잰시스 로빈슨, 미셸 베탄 등 아홉 명. 1976년 심사위원 미셸 도바즈 참가'),
        ('나파', '와인 문화 센터 코피아. 아홉 명. 1976년 심사위원 크리스티앙 반케 참가'),
        ('점수 매기기', '심사위원마다 1위부터 10위까지 줄을 세워 1위에 10점, 10위에 1점. 열여덟 명이라 만점 180점'),
        ('두 도시의 차이', '런던은 릿지 70점, 무통 로칠드 59점, 스택스 립 56점 순. 나파는 릿지 67점, 스택스 립 63점, 하이츠 62점 순')], '위키백과, Vinography, jancisrobinson.com')

    P('pj-sheet', '1976년 파리', '채점표 소동', [
        ('무슨 일', '와인 잡지 편집장 오데트 칸이 자기 채점표를 돌려 달라고 했으나 거절당함'), ('프랑스 언론', '석 달쯤 조용하다가 『르 피가로』가 “웃음거리”라고 깎아내림')], '위키백과, The Attic')
    P('pj-six', '1976년 파리', '6 대 4', [
        ('출전한 수', '화이트와 레드 모두 캘리포니아 여섯 종, 프랑스 네 종'), ('지적', '수가 많은 쪽이 1위를 낼 가능성도 높았다는 비판')], '위키백과, The Buzz')
    P('pj-gap', '1976년 파리', '작은 점수 차', [
        ('레드', '1위 스택스 립과 2위 무통 로칠드의 차이는 180점 가운데 1.5점'), ('다시 계산', '점수를 다시 분석한 경제학자들도 1위는 그대로 두었지만, 가운데 일곱 종은 우열을 가릴 수 없다는 결론')], '위키백과, The Buzz')
    P('pj-film', '2008년', '영화 「와인 미라클」', [
        ('이야기', '1976년 파리에 와인을 내는 샤토 몬텔레나의 배럿 부자가 주인공'), ('빠진 사람', '그 와인을 빚은 마이크 그르기치는 나오지 않음'), ('스퍼리어', '사실과 다르다며 반발')], '씨네21, 위키백과')

    b = [sec(no, 'paris', '파리의 심판', '라벨을 가리고 맛본 프랑스와 캘리포니아 와인. 1차는 1976년 파리, 2차는 2006년 런던과 나파.')]
    first = lambda *x: '<div>' + ''.join(x) + '</div>'
    b.append(wrap(fade(
        '파리의 심판 펼치기', '13.6em', '8.4em', '4.6em',
        say('나파의 샤르도네를 마신 프랑스 심사위원의 말, “아, 프랑스로 돌아왔군.”',
            '1차의 1위는 화이트와 레드 모두 나파 밸리의 와인. “보르도가 아직 어렸다”는 반론이 나옴.',
            '꼭 30년 뒤, 1차의 레드 열 종을 런던과 나파 두 도시에서 같은 날 다시 겨룬 자리가 2차. 이번에는 1위부터 5위까지 모두 캘리포니아.'),
        outline([
            ('날짜', ('1976년 5월 24일', '미국 독립 200주년'), ('2006년 5월 24일', '1차에서 꼭 30년 뒤')),
            ('장소', ('파리 한 곳', '인터콘티넨털 호텔'), ('런던과 나파 두 도시', '베리 브로스 앤 러드, 코피아')),
            ('심사위원', (a('pj-judge', '아홉 명'), '모두 프랑스인'), (a('pj-y06', '열여덟 명'), '도시마다 아홉 명')),
            ('와인', ('스무 종', '화이트 열, 레드 열'), ('열 종', '1차의 레드만 다시')),
            ('점수', ('맛 점수의 합', '한 명이 20점까지, 180점 만점'), ('등수 점수의 합', '1위 10점, 10위 1점, 180점 만점')),
            ('1위', ('몬텔레나, 스택스 립', '화이트와 레드 하나씩'), ('릿지 몬테 벨로', '두 도시에서 모두 1위')),
        ]),
        tabs([
            ('1차 · 1976 파리',
             table_pic([('파리', [('#D8CC94', 10), ('#6B3346', 10)])], '파리의 시음대 하나. 라벨을 종이로 가린 화이트 열 병과 레드 열 병.'),
             say('파리에서 와인 가게를 하던 스티븐 스퍼리어와 동료 퍼트리샤 갤러거가 연 작은 시음회. 캘리포니아 와인은 세관에 걸릴 것이 뻔해, 때마침 프랑스로 떠나던 나파 여행단 35명이 두 병씩 들고 옴. 찾아온 기자는 『타임』의 조지 테이버 한 사람뿐이었지만, 그 기사가 나가면서 좋은 와인은 프랑스에서만 난다는 믿음이 흔들리기 시작.'),
             board1(),
             memo(f'점수는 아홉 명이 매긴 맛 점수의 합. 와인을 누르면 설명. {a("pj-calc", "자료마다 순위가 조금 다른 까닭")}'),
             '<div class="pj-2">',
             first(h('화이트 1위, 샤토 몬텔레나', '나파 밸리 북쪽 끝'),
                   say(f'새 밭이 자라는 동안 사 온 포도로 빚은 샤르도네. 이름은 나파지만 포도의 74%는 이웃 소노마산. 빚은 사람은 크로아티아에서 온 마이크 그르기치. {a("pj-mont", "자세히")}')),
             first(h('레드 1위, 스택스 립 와인 셀라', '나파 밸리 남쪽'),
                   say(f'워런 위니아르스키가 자두밭을 사서 심은 카베르네 소비뇽. 겨우 세 번째로 거둔 포도로 보르도 1등급 무통 로칠드를 1.5점 차이로 앞섬. {a("pj-slv", "자세히")}')),
             '</div>'),
            ('2차 · 2006 런던과 나파',
             table_pic([('런던', [('#6B3346', 10)]), ('나파', [('#6B3346', 10)])], '런던과 나파의 시음대 둘. 저마다 라벨을 종이로 가린 같은 레드 열 병.'),
             say('보르도는 오래 묵어야 제맛이 난다는 반론을, 30년 더 묵은 같은 와인들로 시험한 자리. 같은 날 두 도시에서 저마다 아홉 명이 같은 레드 열 종의 등수를 매기고, 두 도시의 점수를 더해 순위 하나를 발표.'),
             board2(),
             memo('점수는 열여덟 명이 매긴 등수 점수의 합. 매기는 법이 달라 1차 점수와는 견줄 수 없음. 와인을 누르면 설명.'),
             '<div class="pj-2">',
             first(h('레드 1위, 릿지 몬테 벨로', '나파 밖, 산타크루즈 산맥'),
                   say(f'해발 400 m가 넘는 산 위 밭의 카베르네. 1차 5위에서 1위로 올라섰고, 2위 스택스 립과는 18점 차이. {a("pj-ridge", "자세히")}')),
             first(h('두 도시의 차이', '1위만 같음'),
                   say('무통 로칠드는 런던에서 2위, 나파에서 6위. 하이츠는 거꾸로 런던에서 7위, 나파에서 3위.')),
             '</div>'),
        ]),
        '<div>' + h('뒷이야기', '1차와 2차 바깥의 이야기'),
        '<div class="pj-n">' + ''.join(U._btn('pj-' + i, 'pjn', '', f'<b>{t}</b><small>{x}</small>') for i, t, x in (
            ('sheet', '채점표 소동', '돌려 달라던 심사위원'), ('six', '6 대 4', '더 많이 나간 캘리포니아'), ('gap', '작은 점수 차', '레드 1위와 2위는 1.5점'),
            ('y78', '1978 샌프란시스코', '다시 맛본 화이트 1위는 샬론'), ('y86', '1986 뉴욕', '레드 1위는 클로 뒤 발'), ('film', '영화 「와인 미라클」', '주인공은 샤토 몬텔레나'))) + '</div>',
        memo('「2차」는 30주년인 2006년을 부르는 우리말 자료의 이름. 공식으로 매긴 차수는 없음.') + '</div>')))
    b.append(JS + '</section>')
    return ''.join(b)


# 새 오크통의 비율. 색은 통의 나라 하나만 뜻함
OF, OA, OU = '#A3B8D6', '#E6B584', '#EAE5D9'
# 이름, 미국 새 통, 프랑스 새 통, 값, 기준
OAK = [('오퍼스 원', 0, 100, '100%', '2021년산'), ('S.L.V.', 0, 100, '100%', '2023년산'), ('토 칼론 리저브', 0, 100, '100%', '2021년산'), ('몬테 벨로', 95, 5, '100%', '2022년산'),
       ('케이머스 스페셜', 0, 90, '최대 90%', '많을 때'), ('실버 오크 나파', 80, 0, '80%', '해마다'), ('실버 오크 알렉산더', 50, 0, '50%', '2019년산'), ('도미누스', 0, 40, '40%', '2021년산'),
       ('케이머스 나파', 0, 35, '35%', '2005년'), ('몬텔레나 샤르도네', 0, 25, '25%', '2023년산'), ('리턴 스프링스', 19, 0, '19%', '2023년산')]


def barrels():
    """새 통에서 네 번 쓴 통까지 한 줄. 쓸수록 옅어지는 나무 향."""
    o = ['<svg viewBox="0 0 640 116" role="img" aria-label="새 통부터 네 번 쓴 통까지 다섯 통. 쓸수록 와인에 보태는 나무 향이 옅어지고, 네 번쯤 쓰면 거의 없음.">']
    for i, (n, k) in enumerate((('새 통', 0), ('한 번 쓴 통', .3), ('두 번', .52), ('세 번', .7), ('네 번', .88))):
        x = 64 + i * 128
        c = lt('#C98A4B', k)
        o.append(f'<g transform="translate({x},40)"><path d="M-40,-22Q0,-34 40,-22Q48,0 40,22Q0,34 -40,22Q-48,0 -40,-22Z" fill="{c}" stroke="#B79468" stroke-width="1.4"/>'
                 + ''.join(f'<path d="M{a},-{b}Q{a * 1.18:.1f},0 {a},{b}" fill="none" stroke="#9C8262" stroke-width="3"/>' for a, b in ((-24, 26.5), (24, 26.5))) + '</g>'
                 + f'<text x="{x}" y="103" font-size="21" text-anchor="middle" fill="#5E5348">{n}</text>')
        if i < 4:
            o.append(f'<path d="M{x + 56},40h14m-5,-5l5,5l-5,5" fill="none" stroke="#B9AE9C" stroke-width="2"/>')
    return '<div class="pj-p">' + ''.join(o) + '</svg></div>'


def oak():
    """대표 와인의 병 속: 새 오크통의 비율."""
    key = ''.join(f'<span style="--b:{c};--k:{k}">{t}</span>' for t, c, k in (('프랑스 오크 새 통', OF, '#7C95B8'), ('미국 오크 새 통', OA, '#C48F58'), ('한 번 이상 쓴 통', OU, '#C9C0AC')))
    seg = lambda w, c: f'<i style="width:{w}%;background:{c}"></i>' if w else ''
    rows = ''.join(f'<li><b>{n}</b><span class="tr">{seg(us, OA)}{seg(fr, OF)}</span><span class="v"><em>{v}</em><small>{y}</small></span></li>' for n, us, fr, v, y in OAK)
    return wrap(
        h('새 오크통의 비율', '숙성에 쓴 통 가운데 새 통'),
        say('오크통은 쓸수록 와인에 보태는 나무 향이 옅어져, 네 번쯤 쓰면 향이 거의 없는 그릇. 새 통은 바닐라와 향신료 향을 진하게 입히고, 향을 덜 입히려는 곳은 쓰던 통을 섞음.',
            '쓰던 통이 많다고 낮은 와인은 아님. 도미누스도 60%는 쓰던 통.'),
        barrels(),
        f'<div class="pj-k ok-k">{key}</div><ul class="ok">{rows}</ul>',
        memo('색은 통을 만든 나무의 나라. 몬테 벨로만 두 나라의 새 통을 95 대 5로 섞음. 막대의 나머지는 모두 한 번 이상 쓴 통이고, 리턴 스프링스는 다섯 해 넘은 통만 58%. '
             '통값도 갈림: 미국 통은 하나에 500~600달러, 프랑스 통은 900달러부터(텍사스 A&amp;M 대학).'),
        memo('케이머스의 두 값은 회사가 아니라 잡지 기사에서 옮긴 수치.'))


def silver():
    """실버 오크: 같은 통, 다른 두 산지."""
    return wrap(h('실버 오크, 산지가 둘', '같은 미국 오크통, 다른 땅과 다른 섞기'), outline([
        ('산지', ('소노마 카운티', '힐즈버그의 와이너리, 2018년 개장'), ('나파 카운티', '오크빌의 와이너리')),
        ('품종', ('카베르네 95%', '2022년산. 거의 한 품종'), ('카베르네 77%', '2021년산. 메를로 14% 등을 섞음')),
        ('새 통', ('절반', '나머지는 한 번 쓴 통'), ('80%', '나머지는 한 번 쓴 통')),
        ('맛', ('밝고 산뜻한 쪽', '신맛이 살아 있고 허브 향'), ('진하고 묵직한 쪽', '잘 익은 과일 맛과 힘')),
        ('출시', ('네 해 뒤', '2021년산 기준'), ('다섯 해 뒤', '병에서 더 오래 숙성')),
    ], ('알렉산더 밸리', '나파 밸리'), '실버 오크 두 와인의 차이', ' st'),
        memo('두 와인 모두 미국 오크통에서만 24개월. 통은 미주리에 있는 자기 통 공장에서 제작.'))


def opus():
    """나파 밸리 구역의 끝: 같은 회사인가."""
    CO, RO = '#3F6E9A', '#8C2F4A'
    return wrap(
        '<span id="opus"></span>', U.STYLE, CSS,
        h('오퍼스 원과 로버트 몬다비는 같은 회사?', '다른 와이너리, 절반은 같은 주인'),
        fade('오퍼스 원 이야기 펼치기', '10.8em', '9em', '5.4em',
             say('나파의 로버트 몬다비와 보르도 샤토 무통 로칠드의 남작이 함께 세운 와이너리가 오퍼스 원. 첫 빈티지는 1979년.',
                 '2004년 콘스텔레이션 브랜즈가 로버트 몬다비를 사들이면서, 몬다비 몫이던 오퍼스 원의 절반도 함께 넘어감. 나머지 절반은 그대로 로칠드 집안의 몫. 1990년산까지는 로버트 몬다비 와이너리에서 양조.'),
             shares([('로버트 몬다비', [(100, '콘스텔레이션 브랜즈', CO)]), ('오퍼스 원', [(50, '콘스텔레이션 50%', CO), (50, '로칠드 집안 50%', RO)])]),
             memo('지분은 콘스텔레이션의 2026년 2월 결산 보고서 기준. 마트에서 흔한 우드브리지와 로버트 몬다비 프라이빗 셀렉션은 2025년 6월 더 와인 그룹에 팔려 이제 다른 회사의 와인.'),
             '<div>' + h('누가 어디서 빚나', '1991년산부터는 자기 와이너리'),
             outline([
                 ('어디서', ('몬다비 와이너리', '자기 건물이 없던 때'), ('오퍼스 원 와이너리', '길 건너, 1991년 완공')),
                 ('누가', ('시오노와 팀 몬다비', '1980년대 중반 시오노 자리에 파트리크 레옹'), ('레옹과 팀 몬다비, 이어 실라치', '마이클 실라치는 2001년 합류, 2003년부터 혼자 책임')),
             ], ('1979~1990년산', '1991년산부터'), '오퍼스 원을 빚은 곳과 사람', ' st'),
             memo('시오노와 레옹은 보르도 무통 로칠드 쪽, 팀은 로버트 몬다비의 아들. 실라치는 2026년 수확을 끝으로 은퇴한다고 발표했고, 후임은 2027년 초부터 찾을 예정. 2025년에 새로 생긴 양조 총괄 자리는 메건 조벡이 담당.') + '</div>'))


SOURCES = [
    ('Decanter 2016년 6월호: 1976년 와인 스무 종과 점수', 'https://www.pressreader.com/uk/decanter/20160601/291065642631596'),
    ('위키백과(영어) Judgment of Paris: 심사위원, 채점표, 1978·1986·2006년 재시음, 통계 분석', 'https://en.wikipedia.org/wiki/Judgment_of_Paris_(wine)'),
    ('Wine Spectator: 1976년 시음회의 진행과 채점(2026)', 'https://www.winespectator.com/articles/the-judgment-of-paris-turns-fifty'),
    ('NPR: 1976년 시음회와 조지 테이버(2016)', 'https://www.npr.org/sections/thesalt/2016/05/24/479163882/the-judgment-of-paris-the-blind-taste-test-that-decanted-the-wine-world'),
    ('Wine Business International: 심사위원의 말과 뒷이야기', 'https://www.wine-business-international.com/wine/general/judgement-history'),
    ('The Attic: 장소, 채점, 프랑스 언론의 반응(2026)', 'https://www.theattic.space/home-page-blogs/2026/5/21/it4g6v5tpglurxvpb140d96o4gix52'),
    ('The Buzz: 점수 분석과 비판, 1978·1986년 시음', 'https://www.csus.edu/indiv/s/shawg/courses/196B/readings/jop_the_buzz.pdf'),
    ('Noble Grape, 리처드 밸런타인: 화이트 합계 재계산(2026)', 'https://www.noblegrape.co.uk/articles/the-judgment-of-paris-fifty-years-of-the-wrong-story'),
    ('Vinography: 2006년 재대결의 심사단별 점수', 'https://www.vinography.com/2006/05/the_rejudgment_of_paris_result'),
    ('Decanter: 2006년 재대결 보도', 'https://www.decanter.com/wine-news/california-trounces-france-30-years-on-94214'),
    ('jancisrobinson.com: 파리 시음회 40년', 'https://www.jancisrobinson.com/articles/that-paris-judgment-40-years-on'),
    ('The Wine Gourd: 1978년 시음의 채점표 수', 'http://winegourd.blogspot.com/2017/04/was-judgment-of-paris-repeatable.html'),
    ('나무위키 파리의 심판: 2006년을 「2차」로 부름', 'https://en.namu.wiki/w/%ED%8C%8C%EB%A6%AC%EC%9D%98%20%EC%8B%AC%ED%8C%90'),
    ('The Napa Wine Project: 샤토 몬텔레나', 'https://www.napawineproject.com/chateau-montelena/'),
    ('위키백과(영어) Chateau Montelena: 연혁과 2008년 매각 무산', 'https://en.wikipedia.org/wiki/Chateau_Montelena'),
    ("Decanter: Stag's Leap 1973의 밭과 경매(2026)", 'https://www.decanter.com/wine/napa-valley/i-drank-the-usd22-500-judgment-of-paris-wine-and-this-is-what-it-tasted-like/'),
    ('The Napa Wine Project: 클로 뒤 발', 'https://www.napawineproject.com/clos-du-val'),
    ("Decanter: 하이츠 마르타스 빈야드", 'https://www.decanter.com/learn/heitz-cellar-marthas-vineyard-1974-cabernet-sauvignon-369324'),
    ('Wine Country This Week: 1976년 와이너리들의 지금(2026)', 'https://www.winecountrythisweek.com/stories/judgment-of-paris-50th-anniversary-where-are-they-now/article_7d0301df-6bbc-40e0-809d-8d5ea6bb4bf3.html'),
    ('Wine Country This Week: 데이비드 브루스의 1973년산(2026)', 'https://www.winecountrythisweek.com/judgment-of-paris-50th-anniversary-part-4/article_f43c72ce-e632-40a5-be4e-29f8cc29caef.html'),
    ('San Francisco Chronicle: 1976년에 나간 캘리포니아 와이너리', 'https://www.sfchronicle.com/wine/article/Relive-the-1976-Judgment-of-Paris-at-these-15812988.php'),
    ('Spring Mountain Vineyard: 1976년의 샤르도네', 'https://www.springmountainvineyard.com/stories/judgment-of-paris-wine-tasting'),
    ('씨네21: 영화 「와인 미라클」', 'https://cine21.com/news/view/?mag_id=53924'),
    ('Constellation Brands 연차 보고서(2026년 2월 결산): 오퍼스 원 지분 50%', 'https://www.sec.gov/Archives/edgar/data/16918/000001691826000011/stz-20260228.htm'),
    ('The Napa Wine Project: 오퍼스 원의 소유와 1990년산까지의 양조', 'https://www.napawineproject.com/opus-one/'),
    ('Decanter: 오퍼스 원 1979~2016년산, 빚은 곳과 사람', 'https://www.decanter.com/premium/tasting-opus-one-vertical-1979-to-2016-424677'),
    ('jancisrobinson.com: 1991년산에 맞춰 지은 오퍼스 원 와이너리(2026)', 'https://www.jancisrobinson.com/articles/when-napa-met-bordeaux'),
    ('Wine Industry Advisor: 마이클 실라치의 은퇴 발표(2026)', 'https://wineindustryadvisor.com/2026/07/09/opus-one-announces-planned-retirement-of-winemaker-michael-silacci-after-2026-harvest/'),
    ('Wine Industry Advisor: 양조 총괄 메건 조벡(2025)', 'https://wineindustryadvisor.com/?p=101707'),
    ('Silver Oak: 알렉산더 밸리 2022년산(95·2·2·1, 24개월)', 'https://www.silveroak.com/products/2022-alexander-valley-cabernet-sauvignon-750ml'),
    ('Silver Oak: 나파 밸리 2021년산(77·14·4·3·2, 미국 오크 24개월)', 'https://silveroak.com/products/2021-napa-valley-cabernet-sauvignon-3l'),
    ('Silver Oak: 나파 밸리의 새 통 80%, 밭', 'https://www.silveroak.com/wines/napa-valley'),
    ('Silver Oak: 나파와 알렉산더 밸리의 차이', 'https://silveroak.com/blogs/the-oak-journal/silver-oak-napa-and-alexander-valley-cabernets'),
    ('Silver Oak: 나파 밸리 2014년산 자료(새 통 85%)', 'https://winequest.fogodechao.com:443/wineinsight/winesheets/351230-2014-napa-product-sheet.pdf'),
    ('Decanter: 실버 오크의 미국 오크, 알렉산더 밸리 2019년산의 새 통 50%', 'https://www.decanter.com/premium/napa-valleys-silver-oak-revolutionising-the-use-of-american-oak-in-winemaking-561364'),
    ('Decanter: 실버 오크 생산자 소개', 'https://www.decanter.com/premium/producer-profile-silver-oak-433001/'),
    ('Decanter: 케이머스 척 와그너(2005). 새 통 35%, 스페셜 셀렉션의 숙성', 'https://www.decanter.com/features/decanter-interview-with-chuck-wagner-248010/'),
    ('The Wine Cellar Insider: 케이머스 스페셜 셀렉션의 새 통 최대 90%', 'https://www.thewinecellarinsider.com/california-wine/caymus-vineyards-california-wine-cabernet-sauvignon/'),
    ('Wine Folly: 케이머스 나파 밸리 2022년산(프랑스 오크 12개월)', 'https://napa.guides.winefolly.com/wineries/caymus-vineyards/wines/caymus-napa-valley-cabernet-sauvignon/'),
    ('위키백과(영어) Caymus Vineyards: 설립과 수상', 'https://en.wikipedia.org/wiki/Caymus_Vineyards'),
    ('Texas A&amp;M: 와인용 오크통(쓰는 횟수, 나라별 향과 값)', 'https://aggie-horticulture.tamu.edu/wp-content/uploads/sites/13/2020/08/Enology_OakBarrels_EHT-144.pdf'),
    ('The Drinks Business: 더 와인 그룹에 판 상표(2025)', 'https://www.thedrinksbusiness.com/2025/06/constellation-brands-seals-the-deal-with-the-wine-group/'),
]
