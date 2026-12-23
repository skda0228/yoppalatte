(function(){
var d=document.getElementById('dlg'),m=document.getElementById('menu'),b=d&&d.querySelector('.dlg'),n=d&&d.querySelector('.pn-b'),c=d&&d.querySelector('.cnt'),list=[],at=-1,cur='',back=[],k0=d&&d.querySelector('.bk'),pushed=false;
function tpl(id){return document.getElementById('pop-'+id)}
function draw(id){var t=tpl(id);if(!t)return false;cur=id;d.classList.toggle('w',t.hasAttribute('data-w'));k0.hidden=!back.length;b.textContent='';b.appendChild(t.content.cloneNode(true));
 var q=b.querySelector('.copy'),o=document.querySelector('[data-pop="'+id+'"] svg');if(q)o?q.replaceWith(o.cloneNode(true)):q.remove();
 d.setAttribute('aria-label',(b.querySelector('h3')||{}).textContent||'설명');
 at=list.indexOf(id);n.hidden=list.length<2||at<0;c.textContent=n.hidden||back.length?'':(at+1)+' / '+list.length;d.scrollTop=0;return true}
function open(x){if(x.open)return;x.showModal?x.showModal():x.setAttribute('open','');
 x.tabIndex=-1;x.focus({preventScroll:true});                                 // 첫 단추 대신 창에 초점. 테두리는 Tab으로 옮길 때만
 try{history.scrollRestoration='manual';history.pushState({yo:1},'');history.scrollRestoration='auto';pushed=true}catch(e){pushed=false}}   // 창을 닫을 때 목차로 고른 자리로 되돌아가지 않게
function shut(x){if(!x.open)return;x.close?x.close():x.removeAttribute('open')}
function leave(x){shut(x);if(pushed){pushed=false;try{history.back()}catch(e){}}}
function show(id,from){if(!d||!tpl(id))return false;
 if(from&&d.open&&d.contains(from))back.push([cur,list,d.scrollTop]);else back=[];
 var k=from&&from.getAttribute('data-g'),g=k?document:from&&from.closest('.shelf,.cards,.fds');list=g?[].map.call((k&&from&&d.contains(from)?b:g).querySelectorAll(k?'[data-g="'+k+'"]':'[data-pop]'),function(e){return e.getAttribute('data-pop')}).filter(function(v,i,l){return l.indexOf(v)===i}):(from&&d.contains(from)?list:[]);
 draw(id);open(d);return true}
function reveal(id){if(!id)return;try{id=decodeURIComponent(id)}catch(e){}
 var e=document.getElementById(id);
 if(e){for(var p=e;p;p=p.parentElement)if(p.tagName==='DETAILS')p.open=true;setTimeout(function(){e.scrollIntoView()},0);return}
 var t=document.querySelector('[data-at="'+(window.CSS&&CSS.escape?CSS.escape(id):id)+'"]');
 if(t){for(var q=t;q;q=q.parentElement)if(q.tagName==='DETAILS')q.open=true;t.scrollIntoView({block:'center'});show(t.getAttribute('data-pop'),t);return}
 [].some.call(document.querySelectorAll('template'),function(q){var o=q.content.getElementById?q.content.getElementById(id):null;       // 창 안에 있는 자리
  if(!o)return false;var w=q.id.slice(4),r=document.querySelector('[data-pop="'+w+'"]');show(w,r);var y=d.querySelector('[id="'+id+'"]');if(y)y.scrollIntoView();return true})}
document.addEventListener('click',function(e){
 var t=e.target.closest('[data-pop]');if(t){show(t.getAttribute('data-pop'),t);return}
 if(e.target.closest('.menu-b')){if(m)open(m);return}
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
[d,m].forEach(function(x){if(x)x.addEventListener('cancel',function(e){e.preventDefault();leave(x)})});
addEventListener('popstate',function(){pushed=false;setTimeout(function(){if(!pushed)try{history.scrollRestoration='auto'}catch(e){}},300);[d,m].forEach(function(x){if(x)shut(x)})});
addEventListener('hashchange',function(){reveal(location.hash.slice(1))});
if(location.hash)addEventListener('load',function(){reveal(location.hash.slice(1))});
var toc=document.querySelector('.toc .wrap');
if(toc&&window.IntersectionObserver){var L={};[].forEach.call(toc.children,function(a){L[a.getAttribute('href').slice(1)]=a});var cur;
 var io=new IntersectionObserver(function(es){es.forEach(function(x){if(x.isIntersecting){var a=L[x.target.id];if(!a||a===cur)return;if(cur)cur.classList.remove('on');cur=a;a.classList.add('on');toc.scrollTo({left:a.offsetLeft-toc.offsetLeft-60,behavior:'smooth'})}})},{rootMargin:'-20% 0px -70% 0px'});
 Object.keys(L).forEach(function(k){var e=document.getElementById(k);if(e)io.observe(e)})}
})();
