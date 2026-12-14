(()=>{
const box=document.querySelector('#show');if(!box)return;
const S=[...box.querySelectorAll('.slide')],T=[...box.querySelectorAll('.th button')],pp=box.querySelector('.pp');
const calm=matchMedia('(prefers-reduced-motion:reduce)').matches;
let i=0,timer=0,playing=!calm,hold=false,seen=true;
function go(n){i=(n+S.length)%S.length;S.forEach((s,k)=>{s.classList.toggle('on',k===i);s.inert=k!==i});
  T.forEach((t,k)=>t.setAttribute('aria-current',k===i));const t=T[i],r=t.parentNode;r.scrollTo({left:t.offsetLeft-r.clientWidth/2+t.clientWidth/2,behavior:calm?'auto':'smooth'})}
function arm(){clearInterval(timer);if(playing&&!hold&&seen&&!document.hidden)timer=setInterval(()=>go(i+1),6000);pp.textContent=playing?'Pause':'Play'}
const move=n=>{go(n);arm()};
box.querySelector('.pv').onclick=()=>move(i-1);box.querySelector('.nx').onclick=()=>move(i+1);
pp.onclick=()=>{playing=!playing;arm()};
T.forEach((t,k)=>t.onclick=()=>move(k));
const stage=box.querySelector('.stage');
stage.addEventListener('pointerenter',e=>{if(e.pointerType==='mouse'){hold=true;arm()}});
stage.addEventListener('pointerleave',e=>{if(e.pointerType==='mouse'){hold=false;arm()}});
box.addEventListener('keydown',e=>{if(e.key==='ArrowRight')move(i+1);if(e.key==='ArrowLeft')move(i-1)});
document.addEventListener('visibilitychange',arm);
new IntersectionObserver(e=>{seen=e[0].isIntersecting;arm()},{threshold:.2}).observe(box);
const lb=document.querySelector('#lb');
box.querySelectorAll('.zoom').forEach(b=>b.onclick=()=>{const im=b.querySelector('img');lb.querySelector('img').src=im.src;lb.querySelector('img').alt=im.alt;lb.querySelector('p').textContent=im.alt;playing=false;arm();lb.showModal()});
go(0);arm();
})();
