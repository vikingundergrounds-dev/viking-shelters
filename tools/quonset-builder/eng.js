// ---- Engineered detail view (leader labels, section cut, layers, views)
var ENG=window.vsbEng={on:false,view:'overview',sec:0,ex:false,xr:false,lab:true,hide:{}};
var EL=[['earth','Earth cover & ground','#7a8a44',/^(Berm|EarthFill|WildGrass|Boulder)/],['memb','Waterproofing membrane','#2a2d30',/^Membrane/],['drain','Drain pipe','#555',/^Drain/],['crete','Shotcrete shell + SteelX','#8a8b8c',/^(Shotcrete|EscapeHatch_riser)/],['foam','Spray foam (4 in)','#e3c66d',/^SprayFoam/],['panel','24 ga NRM-7000 rib panel','#3b7fd0',/^RibPanel/],['arch','2x2 14 ga square tube arches','#c8ccd0',/^Arch_/],['sleeve','Footing sleeves + bolt','#8a939a',/^Sleeve/],['wstop','PVC waterstop (critical)','#ff7a1a',/^Waterstop/],['foot','Footing: 1st pour + 2nd-pour floor','#8e8f90',/^Footing/],['floor','Floor: vapor barrier + PEX','#30577f',/^(Floor|PEX|Zone)/],['entry','End walls, entry & hatch','#b0a89a',/./]];
function engKey(n){for(var i=0;i<EL.length;i++)if(EL[i][3].test(n||''))return EL[i][0];return 'entry'}
var EXO={earth:9,memb:5.5,drain:0,crete:4,foam:2.5,panel:1.2,arch:0,sleeve:0,wstop:0,foot:0,floor:0,entry:0};
var zc=new T.Plane(new T.Vector3(0,0,1),0),xc=new T.Plane(new T.Vector3(-1,0,0),0);
function engApply(){if(!tunnel)return;var planes=[];if(ENG.sec>0){zc.constant=-ENG.sec;planes.push(zc)}
tunnel.traverse(function(o){if(!o.isMesh)return;var k=engKey(o.name);o.visible=!ENG.hide[k]&&!(ENG.ex&&k==='earth');var m=o.material;m.clippingPlanes=planes.slice();m.clipShadows=true;
 if(ENG.xr&&k==='earth'){m.transparent=true;m.opacity=0.16;m.depthWrite=false}
 o.position.y=(o.userData.y0==null?(o.userData.y0=o.position.y):o.userData.y0)+(ENG.ex?EXO[k]||0:0);m.needsUpdate=true})}
window.vsbEngApply=engApply;
// UI
var eb=document.createElement('button');eb.className='btn sm';eb.id='vsb-engbtn';eb.type='button';eb.innerHTML='<span>Engineered detail</span>';eb.setAttribute('data-tip','Labeled layer-by-layer detail of the build');$('cut').parentNode.insertBefore(eb,$('cut').nextSibling);
var ep=document.createElement('div');ep.className='engp';ep.id='vsb-engp';
var VB=[['overview','Overview'],['cutaway','Cutaway'],['exploded','Exploded'],['xray','X-ray in ground'],['waterstop','\u2605 Waterstop close-up']];
ep.innerHTML='<div class="engh"><b>Engineered detail</b><button type="button" class="btn sm" id="vsb-engx">Close</button></div><div class="engsub">Your '+'<span id="vsb-engsz"></span> shelter, layer by layer. Drag to orbit, scroll or pinch to zoom, tap a view.</div>'
+'<div class="engv">'+VB.map(function(v){return '<button type="button" data-ev="'+v[0]+'"'+(v[0]==='waterstop'?' class="ws"':'')+'>'+v[1]+'</button>'}).join('')+'</div>'
+'<div class="engl">Section cut <span id="vsb-secv">off</span></div><input type="range" id="vsb-sec" min="0" max="40" step="0.5" value="0">'
+'<div class="engo"><label><input type="checkbox" id="vsb-elab" checked> Labels</label><label><input type="checkbox" id="vsb-eex"> Exploded layers</label><label><input type="checkbox" id="vsb-exr"> See-through earth</label></div>'
+'<div class="engl">Layers</div><div id="vsb-elay">'+EL.map(function(l){return '<label class="lr"><input type="checkbox" data-el="'+l[0]+'" checked><i style="background:'+l[2]+'"></i>'+l[1]+'</label>'}).join('')+'</div>'
+'<div class="engn">Sample, not an engineered design. Layers are drawn thicker than real so you can see them. Shotcrete thickness is per engineer, to be confirmed. Your engineer and local code decide the final design.</div>';
el.appendChild(ep);var svg=document.createElementNS('http://www.w3.org/2000/svg','svg');svg.setAttribute('class','engsvg');svg.id='vsb-engsvg';el.appendChild(svg);
function ft(v){return Math.round(v*10)/10}
function anchors(){var c=calc(),L=c.L,t=c.T/12,tO=RA+4/12+t,cv=st.cv||2,z=ENG.sec>0?ENG.sec+0.05:L*0.4,P=function(r,deg,k,dz){var a=deg*Math.PI/180;return[-r*Math.cos(a),LEG+r*Math.sin(a)+(ENG.ex?EXO[k]||0:0),z+(dz||0)]};
return[
 ['earth',P(tO+cv*0.7,62,'earth'),'Earth cover',cv+' ft clean soil over the shell'+(cv>2?' (engineer to confirm)':' (2 ft minimum)')],
 ['memb',P(tO+0.04,78,'memb'),'Waterproofing membrane','over the shotcrete, then drain'],
 ['crete',P(RA+4/12+t/2,96,'crete'),'Shotcrete + SteelX micro-rebar','thickness per engineer, to be confirmed'],
 ['foam',P(RA+2/12,118,'foam'),'Spray foam','4 in exterior foam over the rib panel'],
 ['panel',P(RA-0.05,140,'panel'),'24 ga NRM-7000 rib panel','36 in wide, pieces up to 33 ft'],
 ['arch',[-(RA-1/12),LEG*0.6,Math.min(L,Math.round(z/c.S)*c.S)],'2x2 14 ga square tube arch',c.arches+' arches, 144 in OD, ~32.5 in legs, 2 ft o.c.'],
 ['sleeve',[-(RA-1/12),-0.4,Math.min(L,Math.round(z/c.S)*c.S)],'Arch foot at floor-pour edge','slides over the cast-in sleeve, self-tapping bolt'],
 ['wstop',[-RA+0.3,-0.2,z],'PVC waterstop, critical','sits across the cold joint, half in each pour'],
 ['wstop',[-(RA+0.8),-0.33,z+0.6],'Cold joint: water path','outside water can run under the floor here; waterstop blocks it'],
 ['floor',[2.5,0.1,z+1],'Floor','vapor barrier + radiant PEX'],
 ['entry',[0,LEG+RA*0.55,-0.1],'End wall','rib panel, foamed & shotcreted, ~2 ft overhang']].concat(SUB[st.e.dr]?[['entry',[0,SUBO(st.e.dr).y0+SUBO(st.e.dr).h/2,-1.2],'Submarine-style steel door, '+SUB[st.e.dr].tier,SUB[st.e.dr].name+', '+SUB[st.e.dr].price+' listed (rough estimate, price at order)']]:[])}
var v3=new T.Vector3();
function drawLabels(){if(!ENG.on||!ENG.lab||walk){svg.innerHTML='';return}var W=el.clientWidth,H=el.clientHeight,pw=ep.offsetWidth&&innerWidth>820?ep.offsetWidth+24:0,A=anchors().filter(function(a){return !ENG.hide[a[0]]&&!(ENG.ex&&a[0]==='earth')}),pts=[];
A.forEach(function(a){if(ENG.sec>0&&a[1][2]<ENG.sec-0.01)return;v3.set(a[1][0],a[1][1],a[1][2]).project(cam);if(v3.z>1||Math.abs(v3.x)>1.05||Math.abs(v3.y)>1.05)return;pts.push({x:(v3.x+1)/2*W,y:(1-v3.y)/2*H,a:a})});
var sm=W<600;pts.sort(function(p,q){return p.y-q.y});var n=pts.length,top=sm?12:64,gap=Math.min(sm?34:46,(H-top-60)/Math.max(1,n)),lx=W-(sm?10:18),h='';
pts.forEach(function(p,i){var ly=top+i*gap+gap/2,ex2=lx-(sm?150:250);h+='<path class="ld" d="M'+p.x.toFixed(1)+' '+p.y.toFixed(1)+' L'+(ex2-8)+' '+ly+' L'+lx+' '+ly+'"/><circle class="dt" cx="'+p.x.toFixed(1)+'" cy="'+p.y.toFixed(1)+'" r="4"/><text class="lt" x="'+lx+'" y="'+(ly-5)+'" text-anchor="end">'+p.a[2]+'</text>'+(sm?'':'<text class="ls" x="'+lx+'" y="'+(ly+11)+'" text-anchor="end">'+p.a[3]+'</text>')});svg.innerHTML=h}
(function lab(){requestAnimationFrame(lab);if(ENG.on)drawLabels()})();
function engView(v){ENG.view=v;var c=calc(),L=c.L,sec=0;ENG.ex=v==='exploded';ENG.xr=v==='xray'||v==='waterstop';
 if(v==='cutaway')sec=Math.round(L*0.4*2)/2;if(v==='waterstop')sec=Math.round(L*0.3*2)/2;if(v==='exploded'||v==='xray')sec=ENG.sec;ENG.sec=sec;syncUI();window.vsbRebuild3d();
 var V={overview:[-30,20,-20,0,4,L*0.45],cutaway:[-15,11,sec-19,0,4.2,sec],exploded:[-30,26,-16,0,6,L*0.4],xray:[-28,16,-12,0,4,L*0.42],waterstop:[-(RA+3.2),1.6,sec-4.2,-RA,-0.2,sec]}[v];
 fly([V[0],V[1],V[2],V[3],V[4],0],L,1100);tw.t1.set(V[3],V[4],V[5]);[].forEach.call(ep.querySelectorAll('[data-ev]'),function(b){b.classList.toggle('on',b.dataset.ev===v)})}
function syncUI(){var L=calc().L,s=$('sec');s.max=L;s.value=ENG.sec;$('secv').textContent=ENG.sec>0?ft(ENG.sec)+' ft from the front':'off';$('eex').checked=ENG.ex;$('exr').checked=ENG.xr;$('elab').checked=ENG.lab;$('engsz').textContent=st.w+' \u00d7 '+L+' ft'}
function engOpen(on){ENG.on=on;var r=document.getElementById('vsb');r.classList.toggle('eng',on);eb.classList.toggle('on',on);if(on){if(walk)setMode(false);if(window.vsbBuildStep!=null&&window.VSB&&window.vsbSetStep)window.vsbSetStep(null);oc.zoomSpeed=0.6;oc.dampingFactor=0.06;oc.minDistance=2.5;engView(ENG.view)}else{ENG.sec=0;ENG.ex=ENG.xr=false;ENG.hide={};[].forEach.call(ep.querySelectorAll('[data-el]'),function(c){c.checked=true});oc.zoomSpeed=1;oc.dampingFactor=.08;oc.minDistance=6;svg.innerHTML='';lastStep=-1;window.vsbRebuild3d()}}
window.vsbEngOpen=engOpen;window.vsbEngView=engView;
eb.onclick=function(){engOpen(!ENG.on)};$('engx').onclick=function(){engOpen(false)};
ep.addEventListener('click',function(e){var b=e.target.closest('[data-ev]');if(b)engView(b.dataset.ev)});
$('sec').oninput=function(){ENG.sec=+this.value;$('secv').textContent=ENG.sec>0?ft(ENG.sec)+' ft from the front':'off';engApply()};
$('elab').onchange=function(){ENG.lab=this.checked;if(!ENG.lab)svg.innerHTML=''};$('eex').onchange=function(){ENG.ex=this.checked;window.vsbRebuild3d()};$('exr').onchange=function(){ENG.xr=this.checked;window.vsbRebuild3d()};
$('elay').onchange=function(e){var k=e.target.dataset.el;if(k){ENG.hide[k]=!e.target.checked;engApply()}};
