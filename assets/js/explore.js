(()=>{
const E=window.EX,G=window.GEO,$=s=>document.querySelector(s),tip=$('#tip');
const COL=['#AB0634','#2b7bba','#d08a1e','#6d5aa8','#296B64','#79BDE8','#9DB2C0'];
const home=[-68.67,44.9];
const esc=s=>String(s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
const hover=(sel,html)=>sel.on('pointerenter pointermove',(e,d)=>{tip.innerHTML=html(d);tip.style.display='block';tip.style.left=Math.min(e.clientX+14,innerWidth-270)+'px';tip.style.top=(e.clientY+14)+'px'}).on('pointerleave',()=>tip.style.display='none');
addEventListener('scroll',()=>tip.style.display='none',{passive:true});
function drill(title,ws,keep){
  $('#dh').textContent=`${title}: ${ws.length} paper${ws.length==1?'':'s'}`;
  $('#dl').innerHTML=(keep?ws:[...ws].sort((a,b)=>b[1]-a[1])).map(w=>`<li>${w[2]?`<a href="https://doi.org/${encodeURI(w[2])}">${esc(w[0])}</a>`:esc(w[0])} <span class="meta">${w[1]}</span></li>`).join('');
  $('#dl').scrollTop=0;
}
/* map */
const years=E.w.map(w=>w[1]),y0=d3.min(years),y1=d3.max(years);
const narrow=()=>innerWidth<700;
const W=1100,H=narrow()?760:520;
const msvg=d3.select('#vMap').append('svg').attr('viewBox',`0 0 ${W} ${H}`).attr('role','img').attr('aria-label','Map of co-author institutions linked to Orono, Maine');
const proj=d3.geoNaturalEarth1(),path=d3.geoPath(proj);
const land=topojson.feature(G.world,G.world.objects.countries).features.filter(f=>f.id!=='010');
const states=topojson.mesh(G.states,G.states.objects.states,(a,b)=>a!==b);
const box=(a,b)=>({type:'MultiPoint',coordinates:d3.range(a[0],b[0]+1,4).flatMap(x=>[[x,a[1]],[x,b[1]]]).concat([b,[a[0],b[1]]])});
const VIEWS={world:box([-165,-48],[175,70]),na:box([-128,24],[-58,55]),ne:box([-80,39],[-61,48])};
const gL=msvg.append('g'),gS=msvg.append('path').attr('class','st'),gA=msvg.append('g'),gP=msvg.append('g');
const hm=msvg.append('circle').attr('class','home').attr('r',7);
let view='world',year=y1,cur;
const target=v=>{const p=d3.geoNaturalEarth1().fitExtent([[10,10],[W-10,H-10]],VIEWS[v]);return[p.scale(),...p.translate()]};
function place([s,x,y]){cur=[s,x,y];proj.scale(s).translate([x,y]).clipExtent([[-20,-20],[W+20,H+20]]);
  gL.selectAll('path').data(land).join('path').attr('class','land').attr('d',path);gS.attr('d',path(states));
  gA.selectAll('path').attr('d',path);gP.selectAll('circle').attr('cx',d=>proj(d.ll)[0]).attr('cy',d=>proj(d.ll)[1]);
  const h=proj(home);hm.attr('cx',h[0]).attr('cy',h[1]);}
function update(){
  const ws=E.w.filter(w=>w[1]<=year),by=new Map();
  ws.forEach(w=>w[6].forEach(i=>{if(!by.has(i))by.set(i,[]);by.get(i).push(w)}));
  const data=[...by].map(([i,l])=>({i,l,name:E.i[i][0],ll:[E.i[i][1],E.i[i][2]],place:[E.i[i][4],E.i[i][3]].filter(Boolean).join(', ')})).sort((a,b)=>b.l.length-a.l.length);
  const r=n=>(narrow()?4:2.6)+Math.sqrt(n)*(narrow()?2:1.4);
  gA.selectAll('path').data(data.filter(d=>d.name!=='University of Maine'),d=>d.i).join('path').attr('class','arc').attr('stroke-width',d=>.5+Math.sqrt(d.l.length)*.45).datum(function(d){d3.select(this).datum(d);return d}).attr('d',d=>path({type:'LineString',coordinates:[home,d.ll]}));
  const c=gP.selectAll('circle').data(data,d=>d.i).join('circle').attr('class','pt').attr('r',d=>r(d.l.length)).attr('cx',d=>proj(d.ll)[0]).attr('cy',d=>proj(d.ll)[1])
    .on('click',(e,d)=>drill(d.name,d.l));
  hover(c,d=>`<b>${esc(d.name)}</b><br>${esc(d.place)}<br>${d.l.length} shared paper${d.l.length==1?'':'s'}`);
  redraw();$('#yrl').textContent=year;$('#kP').textContent=ws.length;$('#kA').textContent=new Set(ws.flatMap(w=>w[5])).size;
  $('#kI').textContent=data.length;$('#kC').textContent=new Set(data.map(d=>E.i[d.i][3]).filter(Boolean)).size;
}
/* arcs need their own path function because data is bound, not GeoJSON */
const inView=d=>{const b={world:[-180,-90,180,90],na:[-128,24,-58,55],ne:[-80,39,-61,48]}[view];return d.ll[0]>=b[0]&&d.ll[1]>=b[1]&&d.ll[0]<=b[2]&&d.ll[1]<=b[3]};
const redraw=()=>gA.selectAll('path').attr('d',d=>path({type:'LineString',coordinates:[home,d.ll]})).style('display',d=>inView(d)?null:'none');
const _place=place;place=t=>{gA.style('display','none');_place(t);gA.style('display',null);redraw()};
d3.selectAll('#views button').on('click',function(){view=this.dataset.v;d3.selectAll('#views button').classed('on',false);d3.select(this).classed('on',true);
  const from=cur,to=target(view),I=d3.interpolate(from,to);
  if(matchMedia('(prefers-reduced-motion:reduce)').matches)return place(to);
  const t=d3.timer(el=>{const k=Math.min(1,el/600);place(I(d3.easeCubicOut(k)));if(k===1)t.stop()})});
const yr=$('#yr');Object.assign(yr,{min:y0,max:y1,value:y1});let timer;
const stop=()=>{clearInterval(timer);timer=0;$('#play').innerHTML='&#9654; Play'};
yr.oninput=()=>{stop();year=+yr.value;update()};
$('#play').onclick=()=>{if(timer)return stop();if(year>=y1)year=y0-1;$('#play').textContent='Pause';timer=setInterval(()=>{year++;yr.value=year;update();if(year>=y1)stop()},450)};
/* legends that filter */
const off=new Set();
function legend(el,names,cols,cb){const s=d3.select(el).selectAll('button').data(names.map((n,i)=>({n,i}))).join('button').attr('type','button');s.html(d=>`<i style="background:${cols[d.i]}"></i>${d.n}`);s.on('click',function(e,d){cb(d.i,this)})}
/* paper constellation */
(()=>{const S=600,sv=d3.select('#vDots').append('svg').attr('viewBox',`0 0 ${S} ${S}`).attr('role','img').attr('aria-label','Each paper as a dot grouped by topic');
const k=E.cats.length,cen=i=>i==6?[S/2,S/2]:[S/2+200*Math.cos(i/6*2*Math.PI-Math.PI/2),S/2+200*Math.sin(i/6*2*Math.PI-Math.PI/2)];
const n=E.w.map(w=>({w,c:w[4],r:4+Math.sqrt(w[3])*.55,x:cen(w[4])[0]+Math.random(),y:cen(w[4])[1]+Math.random()}));
d3.forceSimulation(n).randomSource(d3.randomLcg(7)).force('x',d3.forceX(d=>cen(d.c)[0]).strength(.12)).force('y',d3.forceY(d=>cen(d.c)[1]).strength(.12)).force('c',d3.forceCollide(d=>d.r+1.2).iterations(3)).stop().tick(250);
const ext=d3.max(n,d=>Math.max(Math.abs(d.x-S/2),Math.abs(d.y-S/2))+d.r),f=Math.min(1,(S/2-4)/ext);
const g=sv.append('g').attr('transform',`translate(${S/2},${S/2}) scale(${f}) translate(${-S/2},${-S/2})`);
const c=g.selectAll('circle').data(n).join('circle').attr('class','dot').attr('cx',d=>d.x).attr('cy',d=>d.y).attr('r',d=>d.r).attr('fill',d=>COL[d.c])
 .on('click',(e,d)=>drill(E.cats[d.c],E.w.filter(w=>w[4]==d.c)));
hover(c,d=>`<b>${esc(d.w[0])}</b><br>${d.w[1]} · cited ${d.w[3]}<br>${E.cats[d.c]}`);
g.selectAll('text').data(E.cats.map((c,i)=>i).filter(i=>n.some(d=>d.c==i))).join('text').attr('x',i=>d3.mean(n.filter(d=>d.c==i),d=>d.x)).attr('y',i=>d3.min(n.filter(d=>d.c==i),d=>d.y-d.r)-7).attr('text-anchor','middle').attr('font-size',narrow()?26:15).attr('font-weight',700).text(i=>n.filter(d=>d.c==i).length);
legend('#lgDots',E.cats,COL,i=>{drill(E.cats[i],E.w.filter(w=>w[4]==i));c.classed('dim',d=>d.c!=i)});
})();
/* co-author network */
(()=>{const S=600,cnt=new Map();E.w.forEach(w=>w[5].forEach(a=>cnt.set(a,(cnt.get(a)||0)+1)));
const top=[...cnt].sort((a,b)=>b[1]-a[1]).slice(0,40).map(([a,n],k)=>({a,n,k,name:E.a[a][0],g:E.a[a][1],r:5+Math.sqrt(n)*2.4}));
const at=new Map(top.map(d=>[d.a,d])),L=new Map();
E.w.forEach(w=>{const m=w[5].filter(a=>at.has(a));for(let i=0;i<m.length;i++)for(let j=i+1;j<m.length;j++){const key=[m[i],m[j]].sort((x,y)=>x-y).join();L.set(key,(L.get(key)||0)+1)}});
const links=[...L].map(([key,v])=>{const [a,b]=key.split(',').map(Number);return{source:at.get(a),target:at.get(b),v}});
d3.forceSimulation(top).randomSource(d3.randomLcg(3)).force('l',d3.forceLink(links).strength(d=>Math.min(.25,d.v*.03)).distance(90)).force('q',d3.forceManyBody().strength(-260)).force('x',d3.forceX(S/2).strength(.09)).force('y',d3.forceY(S/2).strength(.09)).force('c',d3.forceCollide(d=>d.r+4)).stop().tick(400);
const sx=d3.scaleLinear(d3.extent(top,d=>d.x),[55,S-55]),sy=d3.scaleLinear(d3.extent(top,d=>d.y),[30,S-30]);
const NC=['#296B64','#2b7bba','#AB0634','#d08a1e'];
const sv=d3.select('#vNet').append('svg').attr('viewBox',`0 0 ${S} ${S}`).attr('role','img').attr('aria-label','Network of the 40 most frequent co-authors');
const l=sv.append('g').selectAll('line').data(links).join('line').attr('class','lk').attr('stroke-width',d=>Math.sqrt(d.v)).attr('x1',d=>sx(d.source.x)).attr('y1',d=>sy(d.source.y)).attr('x2',d=>sx(d.target.x)).attr('y2',d=>sy(d.target.y));
const c=sv.append('g').selectAll('circle').data(top).join('circle').attr('class','nd').attr('cx',d=>sx(d.x)).attr('cy',d=>sy(d.y)).attr('r',d=>d.r).attr('fill',d=>NC[d.g]);
const t=sv.append('g').selectAll('text').data(top).join('text').attr('x',d=>sx(d.x)).attr('y',d=>sy(d.y)-d.r-4).attr('text-anchor','middle').attr('font-size',narrow()?20:13).attr('pointer-events','none').text(d=>d.name.split(' ').pop()).style('display',d=>d.k<(narrow()?6:14)?null:'none');
const near=d=>new Set([d.a,...links.flatMap(k=>k.source===d?[k.target.a]:k.target===d?[k.source.a]:[])]);
const light=d=>{const s=d&&near(d);c.classed('dim',x=>s&&!s.has(x.a));l.classed('on',x=>d&&(x.source===d||x.target===d));t.style('display',x=>(d?s.has(x.a):x.k<(narrow()?6:14))?null:'none')};
hover(c,d=>`<b>${esc(d.name)}</b><br>${d.n} shared papers`);
c.on('pointerenter.h',(e,d)=>light(d)).on('pointerleave.h',()=>light()).on('click',(e,d)=>drill(d.name,E.w.filter(w=>w[5].includes(d.a))));
legend('#lgNet',['University of Maine','Other US','Canada','Elsewhere or unknown'],NC,i=>c.classed('dim',d=>d.g!=i));
})();
/* yearly charts */
function bars(el,data,keys,cols,click,label){const Wd=600,Hd=300,sv=d3.select(el).append('svg').attr('viewBox',`0 0 ${Wd} ${Hd}`).attr('role','img').attr('aria-label',label);
const x=d3.scaleBand(data.map(d=>d.y),[34,Wd-4]).padding(.18),max=d3.max(data,d=>d3.sum(keys,k=>d.v[k])),y=d3.scaleLinear([0,max],[Hd-24,8]).nice();
y.ticks(4).forEach(t=>{sv.append('line').attr('x1',34).attr('x2',Wd-4).attr('y1',y(t)).attr('y2',y(t)).attr('class','lk');sv.append('text').attr('class','ax').attr('x',30).attr('y',y(t)+4).attr('text-anchor','end').attr('font-size',narrow()?20:12).text(t)});
data.forEach((d,n)=>{let acc=0;keys.forEach(k=>{const v=d.v[k];if(!v)return;const r=sv.append('rect').datum(d).attr('class','hit').attr('x',x(d.y)).attr('width',x.bandwidth()).attr('y',y(acc+v)).attr('height',y(acc)-y(acc+v)).attr('fill',cols[k]).attr('data-k',k);acc+=v;hover(r,()=>click.tip(d,k));r.on('click',()=>click.go&&click.go(d,k))});
if((data.length-1-n)%(narrow()?4:2)==0)sv.append('text').attr('class','ax').attr('x',x(d.y)+x.bandwidth()/2).attr('y',Hd-6).attr('text-anchor','middle').attr('font-size',narrow()?20:12).text(d.y)});return sv}
const c0=y0;
const stack=d3.range(c0,y1+1).map(y=>({y,v:E.cats.map((_,i)=>E.w.filter(w=>w[1]==y&&w[4]==i).length)}));
const ss=bars('#vStack',stack,d3.range(E.cats.length),COL,{tip:(d,k)=>`<b>${d.y}</b><br>${E.cats[k]}: ${d.v[k]} of ${d3.sum(d.v)}`,go:(d,k)=>drill(`${E.cats[k]}, ${d.y}`,E.w.filter(w=>w[1]==d.y&&w[4]==k))},'Articles and books per year, stacked by topic');
legend('#lgStack',E.cats,COL,(i,btn)=>{const on=!btn.classList.contains('sel');d3.selectAll('#lgStack button').classed('sel',false).classed('off',on);if(on){btn.classList.add('sel');btn.classList.remove('off')}ss.selectAll('rect').classed('dim',function(){return on&&+this.dataset.k!=i})});
bars('#vCites',E.cites.map(([y,v])=>({y,v:[v]})),[0],['#296B64'],{tip:d=>`<b>${d.y}</b><br>${d.v[0].toLocaleString()} citations`},'Google Scholar citations per year');
cur=target('world');place(cur);update();
drill('Most cited',[...E.w].sort((a,b)=>b[3]-a[3]).slice(0,10),true);
})();

(()=>{
const C=window.CX,E=window.EX,box=document.querySelector('#cg'),svg=box.querySelector('svg'),why=document.querySelector('#why'),base=why.textContent;
const cols=box.querySelectorAll('.cc');
const btn=C.nodes.map((n,i)=>{const b=document.createElement('button');b.type='button';b.className='cn';b.textContent=n.l;b.title=n.s;cols[n.c].appendChild(b);b.onclick=()=>pick(i);return b});
let paths=[],sel=null;
function draw(){const o=box.getBoundingClientRect();svg.innerHTML='';
  paths=C.edges.map(([a,b,solid])=>{let A=btn[a].getBoundingClientRect(),B=btn[b].getBoundingClientRect();if(A.left>B.left)[A,B]=[B,A];
    const x1=A.right-o.left,y1=A.top+A.height/2-o.top,x2=B.left-o.left,y2=B.top+B.height/2-o.top,m=(x1+x2)/2;
    const p=document.createElementNS('http://www.w3.org/2000/svg','path');p.setAttribute('d',`M${x1},${y1}C${m},${y1} ${m},${y2} ${x2},${y2}`);if(!solid)p.classList.add('inf');svg.appendChild(p);return p});
  paint();}
function paint(){const near=new Set([sel]);C.edges.forEach(([a,b],k)=>{const on=sel!==null&&(a===sel||b===sel);paths[k]&&paths[k].classList.toggle('on',on);if(on){near.add(a);near.add(b)}});
  btn.forEach((x,i)=>{x.classList.toggle('sel',i===sel);x.classList.toggle('on',i!==sel&&sel!==null&&near.has(i));x.classList.toggle('dim',sel!==null&&!near.has(i));x.setAttribute('aria-pressed',i===sel)})}
function pick(i){sel=sel===i?null:i;paint();why.textContent='';if(sel===null){why.textContent=base;return}
  const n=C.nodes[sel],h=document.createElement('b');h.textContent=n.l+'. ';why.appendChild(h);
  if(n.u){const a=document.createElement('a');a.href=n.u;a.textContent='Open';why.appendChild(a);why.append('. ')}
  const links=C.edges.filter(e=>e[0]===sel||e[1]===sel).map(e=>`${C.nodes[e[0]===sel?e[1]:e[0]].l} (${e[3]})`);
  why.append(links.length?'Connects to '+links.join('; ')+'.':'No links to the other items shown.')}
addEventListener('resize',draw);document.fonts.ready.then(draw);draw();
/* chord of shared co-authors */
const S=520,R=S/2-122,cats=E.cats.slice(0,6),COL=['#AB0634','#2b7bba','#d08a1e','#6d5aa8','#296B64','#79BDE8'],short=['Disturbance','Inventory','Climate, carbon','Tree form','Growth, yield','Silviculture'];
const sv=d3.select('#vChord').append('svg').attr('viewBox',`${-S/2} ${-S/2} ${S} ${S}`).attr('role','img').attr('aria-label','Chord diagram of co-authors shared between topics');
const ch=d3.chord().padAngle(.05).sortSubgroups(d3.descending)(C.chord);
const fs=innerWidth<700?17:14;
const rib=sv.append('g').selectAll('path').data(ch).join('path').attr('d',d3.ribbon().radius(R-2)).attr('fill',d=>COL[d.source.index]).attr('fill-opacity',.45);
const g=sv.append('g').selectAll('g').data(ch.groups).join('g').style('cursor','pointer');
g.append('path').attr('d',d3.arc().innerRadius(R).outerRadius(R+12)).attr('fill',d=>COL[d.index]);
g.append('text').each(function(d){const a=(d.startAngle+d.endAngle)/2;d3.select(this).attr('x',Math.sin(a)*(R+20)).attr('y',-Math.cos(a)*(R+20)+4).attr('text-anchor',Math.abs(Math.sin(a))<.25?'middle':Math.sin(a)>0?'start':'end')}).attr('font-size',fs).text(d=>short[d.index]);
const f=i=>rib.attr('fill-opacity',d=>i==null?.45:(d.source.index==i||d.target.index==i)?.8:.06);
g.on('pointerenter',(e,d)=>f(d.index)).on('pointerleave',()=>f()).on('click',(e,d)=>f(d.index));
rib.append('title').text(d=>`${cats[d.source.index]} and ${cats[d.target.index]}: ${d.source.value} co-authors on both`);
/* findings open their papers in the list below */
document.querySelectorAll('.fd button').forEach(b=>b.onclick=()=>{const[t,ws]=C.finds[+b.dataset.f];
  document.querySelector('#dh').textContent=`${t}: ${ws.length} papers`;const ol=document.querySelector('#dl');ol.textContent='';
  ws.map(i=>E.w[i]).sort((x,y)=>y[1]-x[1]).forEach(w=>{const li=document.createElement('li'),a=document.createElement(w[2]?'a':'span');a.textContent=w[0];if(w[2])a.href='https://doi.org/'+encodeURI(w[2]);li.append(a,' '+w[1]);ol.appendChild(li)});
  document.querySelector('.drill').scrollIntoView({behavior:'smooth',block:'center'})});
})();

(()=>{const lb=document.querySelector('#lb');document.querySelectorAll('.gal button').forEach(b=>b.onclick=()=>{const i=b.querySelector('img'),p=lb.querySelector('p');lb.querySelector('img').src=i.src;lb.querySelector('img').alt=i.alt;p.textContent=b.closest('figure').querySelector('figcaption').textContent.split(' \u00b7 ')[0]+' ';if(b.dataset.u){const a=document.createElement('a');a.href=b.dataset.u;a.textContent=b.dataset.l;p.append(a)}lb.showModal()});lb.onclick=e=>{if(e.target===lb)lb.close()}})();
