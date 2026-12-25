(function(){
var d=document.getElementById('dlg'),m=document.getElementById('menu'),k1=document.getElementById('tocd'),b=d&&d.querySelector('.dlg'),n=d&&d.querySelector('.pn-b'),c=d&&d.querySelector('.cnt'),list=[],at=-1,cur='',back=[],k0=d&&d.querySelector('.bk'),pushed=false;
function tpl(id){return document.getElementById('pop-'+id)}
function draw(id){var t=tpl(id);if(!t)return false;cur=id;d.classList.toggle('w',t.hasAttribute('data-w'));k0.hidden=!back.length;b.textContent='';b.appendChild(t.content.cloneNode(true));
 var q=b.querySelector('.copy'),o=document.querySelector('[data-pop="'+id+'"] svg');if(q)o?q.replaceWith(o.cloneNode(true)):q.remove();
 d.setAttribute('aria-label',(b.querySelector('h3')||{}).textContent||'설명');
 at=list.indexOf(id);n.hidden=list.length<2||at<0;c.textContent=n.hidden||back.length?'':(at+1)+' / '+list.length;d.scrollTop=0;return true}
function open(x,over){if(x.open)return;x.showModal?x.showModal():x.setAttribute('open','');
 x.tabIndex=-1;x.focus({preventScroll:true});                                 // 첫 단추 대신 창에 초점. 테두리는 Tab으로 옮길 때만
 if(over)return;                                                             // 창에서 창으로 바꿔 열 때는 뒤로 가기 한 번으로 닫히게
 try{history.scrollRestoration='manual';history.pushState({yo:1},'');history.scrollRestoration='auto';pushed=true}catch(e){pushed=false}}   // 창을 닫을 때 목차로 고른 자리로 되돌아가지 않게
function shut(x){if(!x.open)return;x.close?x.close():x.removeAttribute('open')}
function leave(x){shut(x);if(pushed){pushed=false;try{history.back()}catch(e){}}}
function show(id,from){if(!d||!tpl(id))return false;
 if(from&&d.open&&d.contains(from))back.push([cur,list,d.scrollTop]);else back=[];
 var k=from&&from.getAttribute('data-g'),g=k?document:from&&from.closest('.shelf,.cards,.fds');list=g?[].map.call((k&&from&&d.contains(from)?b:g).querySelectorAll(k?'[data-g="'+k+'"]':'[data-pop]'),function(e){return e.getAttribute('data-pop')}).filter(function(v,i,l){return l.indexOf(v)===i}):(from&&d.contains(from)?list:[]);
 draw(id);open(d);var to=from&&from.getAttribute('data-to'),hi=to&&b.querySelector('[data-k="'+to+'"]');
 if(hi){hi.classList.add('hit');d.scrollTop=Math.max(0,hi.getBoundingClientRect().top-d.getBoundingClientRect().top+d.scrollTop-76)}                       // 모음 창: 누른 것의 자리로
 return true}
function reveal(id){if(!id)return;try{id=decodeURIComponent(id)}catch(e){}
 var e=document.getElementById(id);
 if(e){for(var p=e;p;p=p.parentElement){if(p.tagName==='DETAILS')p.open=true;                            // 접혔거나 가려진 칸 안의 자리도 먼저 펴고 이동
   if(p.classList.contains('fz')&&!p.classList.contains('on')){var fo=p.querySelector('.fz-o'),fb=p.querySelector('.fz-b');if(fo&&e.className.indexOf('fz')<0){fo.click();fb.style.transition='none';fb.style.maxHeight='none'}}
   if(p.hidden&&p.getAttribute('role')==='tabpanel'){var tb=document.querySelector('[aria-controls="'+p.id+'"]');if(tb)tb.click()}}
  setTimeout(function(){e.scrollIntoView()},0);return}
 var t=document.querySelector('[data-at="'+(window.CSS&&CSS.escape?CSS.escape(id):id)+'"]');
 if(t){for(var q=t;q;q=q.parentElement)if(q.tagName==='DETAILS')q.open=true;t.scrollIntoView({block:'center'});show(t.getAttribute('data-pop'),t);return}
 [].some.call(document.querySelectorAll('template'),function(q){var o=q.content.getElementById?q.content.getElementById(id):null;       // 창 안에 있는 자리
  if(!o)return false;var w=q.id.slice(4),r=document.querySelector('[data-pop="'+w+'"]');show(w,r);var y=d.querySelector('[id="'+id+'"]');if(y)y.scrollIntoView();return true})}
document.addEventListener('click',function(e){
 var t=e.target.closest('[data-pop]');if(t){show(t.getAttribute('data-pop'),t);return}
 if(e.target.closest('.menu-b,.rd-m')){var y=e.target.closest('dialog');if(y)shut(y);if(m)open(m,y&&pushed);return}
 var gb=e.target.closest('.rd-b');if(gb){gb.setAttribute('aria-expanded',gb.parentNode.classList.toggle('o'));return}
 if(e.target.closest('.bk')&&back.length){var p=back.pop();list=p[1];draw(p[0]);d.scrollTop=p[2];return}
 var x=e.target.closest('dialog');
 if(x&&(e.target===x||e.target.closest('.x'))){leave(x);return}
 var s=e.target.closest('[data-step]');if(s&&list.length){draw(list[(at+ +s.getAttribute('data-step')+list.length)%list.length]);return}
 var a=e.target.closest('a[href]');if(a){var h=a.getAttribute('href');
  if(h.charAt(0)==='#'){if(x){pushed=false;shut(x)}reveal(h.slice(1))}
  else if(x){pushed=false;shut(x)}}
});
document.addEventListener('keydown',function(e){var r=e.target;if(r&&r.getAttribute&&r.getAttribute('role')==='button'&&r.hasAttribute('data-pop')&&(e.key==='Enter'||e.key===' ')){e.preventDefault();show(r.getAttribute('data-pop'),r);return}
 if(!d||!d.open||n.hidden)return;var k=e.key==='ArrowRight'?1:e.key==='ArrowLeft'?-1:0;if(k)draw(list[(at+k+list.length)%list.length])});
[d,m,k1].forEach(function(x){if(x)x.addEventListener('cancel',function(e){e.preventDefault();leave(x)})});
addEventListener('popstate',function(){pushed=false;setTimeout(function(){if(!pushed)try{history.scrollRestoration='auto'}catch(e){}},300);[d,m,k1].forEach(function(x){if(x)shut(x)})});
addEventListener('hashchange',function(){reveal(location.hash.slice(1))});
if(location.hash)addEventListener('load',function(){reveal(location.hash.slice(1))});
// 목차: 얇은 줄, 오른쪽 목차, 「목차」 창이 같은 자리를 가리킴
var strip=document.querySelector('.toc .wrap'),ix=document.querySelector('.ib');
if(strip&&ix){
 var S=[].map.call(ix.querySelector('ol').children,function(l,i){var a=l.firstChild;return{el:document.getElementById(a.getAttribute('href').slice(1)),li:l,st:strip.children[i],sub:[].map.call(l.querySelectorAll('ol a'),function(b){return{el:document.getElementById(b.getAttribute('href').slice(1)),li:b.parentNode}})}});
 var now=null,sb=null,pin=null,pinY=0,wait=0,busy=false;
 var top=function(e){return e&&e.getClientRects().length?e.getBoundingClientRect().top:1e9};
 var put=function(l,on,c){if(l)l.classList.toggle(c,on)};
 var mark=function(){busy=false;if(pin&&!wait&&Math.abs(scrollY-pinY)>40)pin=null;
  var y=Math.max(90,innerHeight*.22),s=S[0],b=null,t=-1e9;
  if(pin){s=pin.s;b=pin.b}
  else{S.forEach(function(x){if(top(x.el)<=y)s=x});
   s.sub.forEach(function(x){var v=top(x.el);if(v<=y&&v>t+4){t=v;b=x}})}
  if(s!==now){if(now){put(now.li,false,'on');put(now.st,false,'on')}now=s;put(s.li,true,'on');put(s.st,true,'on');if(s.st)strip.scrollTo({left:s.st.offsetLeft-strip.offsetLeft-40,behavior:'smooth'})}
  if(b!==sb){if(sb)put(sb.li,false,'at');sb=b;if(b)put(b.li,true,'at')}
  var g=(b||s).li.getBoundingClientRect(),o=ix.getBoundingClientRect();if(o.height&&(g.top<o.top+30||g.bottom>o.bottom-20&&b||!b&&g.top>o.bottom-60))ix.scrollTop+=g.top-o.top-o.height*.4};
 var free=function(){if(wait){clearTimeout(wait);wait=0}pinY=scrollY;mark()};
 var aim=function(id){S.some(function(x){var b=x.sub.filter(function(q){return q.el&&q.el.id===id})[0];if(!b&&!(x.el&&x.el.id===id))return false;pin={s:x,b:b||null};clearTimeout(wait);wait=setTimeout(free,1400);mark();return true})};
 addEventListener('scroll',function(){if(!busy){busy=true;requestAnimationFrame(mark)}},{passive:true});
 addEventListener('scrollend',function(){if(wait)free()});addEventListener('resize',mark);mark();
 if(location.hash)addEventListener('load',function(){try{aim(decodeURIComponent(location.hash.slice(1)))}catch(e){}});                    // 주소로 바로 온 자리도 그 이름을 표시
 document.addEventListener('click',function(e){var a=e.target.closest('.idx a[href^="#"],.idx-d a[href^="#"],.toc a[href^="#"]');if(a)aim(a.getAttribute('href').slice(1));
  if(k1&&e.target.closest('.toc-b')){var w=k1.querySelector('.idx-d');w.textContent='';w.appendChild(ix.querySelector('ol').cloneNode(true));var gd=k1.querySelector('.rd-d');gd.textContent='';gd.appendChild(document.querySelector('.idx .rd').cloneNode(true));open(k1);var c=w.querySelector('.on');if(c)k1.scrollTop=Math.max(0,c.offsetTop-70)}},true)}
})();
