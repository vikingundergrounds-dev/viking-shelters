import re
s=open('index.html').read()
def R(a,b,n=1):
    global s
    assert s.count(a)>=1,a[:60]
    s=s.replace(a,b) if n==0 else s.replace(a,b,n)
# tabs
R('grid-template-columns:repeat(4,1fr)','grid-template-columns:repeat(5,1fr)')
R('<button class="tab" data-tab="3" type="button"><span class="num">4</span>Estimate &amp; Quote</button>',
  '<button class="tab" data-tab="3" type="button"><span class="num">4</span>SteelX</button>\n   <button class="tab" data-tab="4" type="button"><span class="num">5</span>Estimate &amp; Quote</button>')
R('<div class="pane" data-pane="3">','''<div class="pane" data-pane="3">
   <div class="h">SteelX micro-rebar</div><div class="sub">SteelX fibers mix into the shotcrete shell. We figure the boxes from your tunnel size. Change the numbers below if you know better ones.</div>
   <div class="grid2">
    <div class="field"><div class="lab">Shotcrete thickness (in) <span class="pill" data-tip="Assumed value. Not final, pending John's revised set">assumed</span></div><input class="inp big" type="number" id="vsb-xth" min="1" step="0.5"><div class="hint">Assumed until the engineer confirms. Same number as the Size step.</div></div>
    <div class="field"><div class="lab">Foundation concrete (cu yd) <span class="pill" data-tip="Optional. Rate pending engineer confirmation">optional</span></div><input class="inp big" type="number" id="vsb-xf" min="0" step="0.5"><div class="hint">Leave 0 if you don't know it yet.</div></div>
   </div>
   <div class="est" id="vsb-sx"></div>
   <div class="card"><h4>How we count it</h4><ul class="specs"><li>One box is 22.5 lb of SteelX.</li><li>Shotcrete: 1 box per cubic yard.</li><li>Foundation: 1 box per 2 cubic yards <span class="pill" data-tip="pending engineer confirmation">pending engineer confirmation</span></li><li>No waste added. Each line rounds up to whole boxes.</li><li>$3 per lb, so $67.50 per box. Shipping not included.</li><li><b>Rough estimate, not guaranteed. Final SteelX price confirmed at order.</b></li></ul></div>
  </div>
  <div class="pane" data-pane="4">''')
# big buttons + next row css
R('#vsb .tabs{display:grid','#vsb .inp.big{font-size:20px;height:52px;font-weight:700}#vsb .nextrow{display:flex;gap:10px;margin:18px 0 6px}#vsb .nextrow .btn{flex:1;min-height:52px;font-size:16px;font-weight:700}#vsb .sxbig{font-size:34px!important}\n#vsb .tabs{display:grid')
# CTA labels
R('id="vsb-cta" type="button">Request a Quote</button>','id="vsb-cta" type="button">Get my quote</button>')
R('style="width:100%;height:44px">Request a Quote</button>','style="width:100%;height:56px;font-size:18px">Get my quote</button>')
R('id="vsb-sumcta">Get a quote</button>','id="vsb-sumcta">Get my quote</button>')
R("goTab(3);setTimeout","goTab(4);setTimeout")
# state
R('s:2,t:6,p:1,','s:2,t:6,f:0,p:1,')
R('t:st.t,z:','t:st.t,f:st.f,z:')
R('if(o.t>0)st.t=+o.t;','if(o.t>0)st.t=+o.t;st.f=o.f>0?+o.f:0;')
# calc: steelx
R("floor:L*12,W:st.w}}","floor:L*12,W:st.w,F:st.f||0}}\nvar BOXLB=22.5,LBP=3,BOXP=67.5,SXN='Rough estimate, not guaranteed. Final SteelX price confirmed at order.';function sx(c){var sb=Math.ceil(c.cy-1e-9),fb=Math.ceil(c.F/2-1e-9),b=sb+fb;return{sb:sb,fb:fb,boxes:b,lb:b*BOXLB,cost:b*BOXP}}\nvar LEAD='Lead time confirmed at order.';")
# inputs
R("num('th','t',1);","num('th','t',1);num('xth','t',1);$('xf').addEventListener('input',function(){var v=parseFloat(this.value);st.f=isNaN(v)||v<0?0:v;update('xf')});")
R("if(src!=='th')$('th').value=st.t;","if(src!=='th')$('th').value=st.t;if(src!=='xth')$('xth').value=st.t;if(src!=='xf')$('xf').value=st.f;")
# steelx pane + estimate stat
R("// estimate\n$('est').innerHTML=","""var X=sx(c);
$('sx').innerHTML='<div class="stat hl"><div class="l">SteelX boxes</div><div class="v sxbig">'+X.boxes+'</div><div class="f">'+fmt(X.lb)+' lb total &middot; no waste factor</div></div>'+
'<div class="stat hl"><div class="l">SteelX cost <span class="pill" data-tip="Rough estimate, not guaranteed. Final SteelX price confirmed at order.">rough estimate</span></div><div class="v sxbig">$'+fmt(X.cost)+'</div><div class="f">'+X.boxes+' boxes &times; $67.50 ($3/lb) &middot; Rough estimate, not guaranteed. Final SteelX price confirmed at order.</div></div>'+
'<div class="stat"><div class="l">Shotcrete</div><div class="v">~'+c.cy.toFixed(1)+' <small style="font-size:13px">cu yd</small></div><div class="f">at '+c.T+' in (assumed) &rarr; '+X.sb+' boxes</div></div>'+
'<div class="stat"><div class="l">Foundation <span class="pill" data-tip="pending engineer confirmation">pending</span></div><div class="v">'+c.F+' <small style="font-size:13px">cu yd</small></div><div class="f">&rarr; '+X.fb+' boxes (1 per 2 yd, pending engineer confirmation)</div></div>';
// estimate
$('est').innerHTML='<div class="stat hl"><div class="l">SteelX micro-rebar</div><div class="v">$'+fmt(X.cost)+'</div><div class="f">'+X.boxes+' boxes ('+fmt(X.lb)+' lb) &times; $67.50 &middot; shotcrete at '+c.T+' in assumed &middot; Rough estimate, not guaranteed. Final SteelX price confirmed at order.</div></div>'+""")
R("['Arches','$'+fmt(c.arches*PRICE)+' <small style=\"font-size:10px;opacity:.8\">+ freight</small>'],","['Arches','$'+fmt(c.arches*PRICE)+' <small style=\"font-size:10px;opacity:.8\">+ freight</small>'],['SteelX',sx(c).boxes+' boxes &middot; $'+fmt(sx(c).cost)+' <span class=\"pill\" data-tip=\"Rough estimate, not guaranteed. Final SteelX price confirmed at order.\" style=\"font-size:9.5px\">rough est.</span>'],")
# store card lead note
R('<div class="card"><h4>Store prices</h4><div id="vsb-store"></div></div>','<div class="card"><h4>Store prices</h4><div id="vsb-store"></div><div class="hint" style="margin-top:6px">Lead time confirmed at order.</div></div>')
# JSON
R("shotcreteCuYdEstimate:+c.cy.toFixed(1),","shotcreteCuYdEstimate:+c.cy.toFixed(1),steelx:(function(){var X=sx(c);return{shotcreteThicknessIn:c.T,thicknessStatus:'assumed, pending engineer',shotcreteCuYd:+c.cy.toFixed(1),shotcreteBoxes:X.sb,foundationCuYd:c.F,foundationBoxes:X.fb,foundationRateStatus:'pending engineer confirmation',boxLb:BOXLB,totalBoxes:X.boxes,totalLb:X.lb,pricePerLbUSD:LBP,pricePerBoxUSD:BOXP,costUSD:X.cost,priceNote:SXN,wasteFactor:'none',shipping:'not included'}})(),leadTime:LEAD,")
# print
R("Arch price: '+c.arches+' x $'+PRICE+' = $'+fmt(c.arches*PRICE)+', freight quoted at order.</div>'+",
  "Arch price: '+c.arches+' x $'+PRICE+' = $'+fmt(c.arches*PRICE)+', freight quoted at order. '+LEAD+'</div>'+(function(){var X=sx(c);return '<div class=\"pb\"><h4>SteelX micro-rebar</h4>Shotcrete ~'+c.cy.toFixed(1)+' cu yd at '+c.T+' in (assumed, pending engineer) = '+X.sb+' boxes. Foundation '+c.F+' cu yd = '+X.fb+' boxes (1 per 2 yd, pending engineer confirmation). Total '+X.boxes+' boxes x 22.5 lb = '+fmt(X.lb)+' lb x $3/lb = $'+fmt(X.cost)+' ($67.50 per box). No waste factor; shipping not included. <b>'+SXN+'</b></div>'})()+")
# email
R("(estimate, thickness not final)\\nZones:","(estimate, thickness not final)\\nSteelX: '+P.steelx.totalBoxes+' boxes ('+P.steelx.totalLb+' lb) = $'+P.steelx.costUSD.toFixed(2)+' at $67.50/box ($3/lb), '+P.steelx.priceNote+' Shotcrete '+P.steelx.shotcreteBoxes+' boxes at '+P.steelx.shotcreteThicknessIn+' in assumed, foundation '+P.steelx.foundationBoxes+' boxes (pending engineer confirmation), no waste, shipping not included\\nLead time: confirmed at order\\nZones:")
# next-step buttons
R("// ---- palette","var NXT=['Next: Layout','Next: Build steps','Next: SteelX','Next: Estimate &amp; quote'];for(var k=0;k<4;k++){var nr=document.createElement('div');nr.className='nextrow';nr.innerHTML=(k?'<button class=\"btn\" type=\"button\" data-go=\"'+(k-1)+'\">Back</button>':'')+'<button class=\"btn pri\" type=\"button\" data-go=\"'+(k+1)+'\">'+NXT[k]+' &rarr;</button>';panes[k].appendChild(nr)}\nroot.addEventListener('click',function(e){var b=e.target.closest('[data-go]');if(b){goTab(+b.dataset.go);root.querySelector('.panel').scrollTop=0;if(b.getBoundingClientRect().top<0||innerWidth<1000)root.querySelector('.tabs').scrollIntoView({block:'start'})}});\n// ---- palette")
s=s.replace('Confirm QUOTE_EMAIL in the script below.','Quote requests go to YOUR_EMAIL@example.com.')
R("ex2=sd*(w0+d*Math.tan(ang)+d*0.45),cxp=sd*w0,czp=z0-d*0.7","ex2=sd*(w0+d*Math.tan(ang)+d*0.8),cxp=sd*w0,czp=z0-d*1.0")
R('A real online backend comes later.</div></form>','We\'ll email you back.</div><div id="vsb-qmsg" class="hint" role="status" aria-live="polite" style="font-size:16px;margin-top:10px"></div></form>')
R("Opens your email app with your plan summary prefilled. Nothing is sent automatically.","Sends your plan straight to Viking Shelters. No email app needed.")
R("location.href='mailto:'+QUOTE_EMAIL+'?subject='+encodeURIComponent('Quote request: 12x'+P.lengthFt+' tunnel')+'&body='+encodeURIComponent(body)};",
 "var subj='Quote request: 12x'+P.lengthFt+' tunnel',msg=$('qmsg'),btn=$('qform').querySelector('[type=submit]'),mail=function(){location.href='mailto:'+QUOTE_EMAIL+'?subject='+encodeURIComponent(subj)+'&body='+encodeURIComponent(body)};btn.disabled=true;msg.style.color='';msg.textContent='Sending your quote...';"+
 "fetch(FORM_URL,{method:'POST',headers:{'Content-Type':'application/json','Accept':'application/json'},body:JSON.stringify({_subject:subj,_template:'box',_captcha:'false',_replyto:v('qe'),name:v('qn'),email:v('qe'),phone:v('qp'),location:v('ql'),timeline:v('qt'),notes:v('qx'),summary:body,plan:JSON.stringify(P)})}).then(function(r){return r.json().then(function(j){if(!r.ok||String(j.success)!=='true')throw new Error(j.message||r.status)})}).then(function(){msg.style.color='var(--ok)';msg.innerHTML='<b>Quote sent, we\\'ll be in touch.</b> A copy of your plan went to Viking Shelters.';$('qform').reset();toast('Quote sent')},function(){msg.style.color='var(--bad)';msg.textContent='Could not send online, so we opened your email app instead.';mail()}).then(function(){btn.disabled=false})};")
R('var QUOTE_EMAIL="YOUR_EMAIL@example.com";','var QUOTE_EMAIL="YOUR_EMAIL@example.com",FORM_URL="https://formsubmit.co/ajax/YOUR_EMAIL@example.com";')
R('<div class="app">','<div class="start" id="vsb-start"><div class="si"><div class="kick">Viking Shelters &middot; Tunnel Builder</div><h2>Design your arched tunnel shelter</h2><p>See a full 12 &times; 40 ft model right away, or let us walk you through size, layout, SteelX and your quote.</p><div class="sb"><button class="btn pri xl" type="button" id="vsb-go3d">Skip to the 3D model</button><button class="btn xl ghost2" type="button" id="vsb-goguide">Guide me step by step</button></div></div></div>\n<div class="app">')
R('#vsb .tabs{display:grid','''#vsb .start{padding:28px 28px 8px}#vsb .start .si{border:1px solid var(--line2);border-radius:20px;padding:32px 36px;background:linear-gradient(135deg,rgba(242,107,29,.14),rgba(255,255,255,.02) 55%),var(--s1);box-shadow:0 20px 60px rgba(0,0,0,.35)}
#vsb .start .kick{color:var(--or2);font-weight:700;font-size:12px;letter-spacing:.12em;text-transform:uppercase;margin-bottom:8px}#vsb .start h2{font-size:32px;line-height:1.15;font-weight:800;letter-spacing:-.02em;margin-bottom:10px}#vsb .start p{color:#c3c9cf;font-size:16px;max-width:640px;margin-bottom:22px}
#vsb .start .sb{display:flex;gap:12px;flex-wrap:wrap}#vsb .btn.xl{min-height:56px;padding:0 28px;font-size:17px;font-weight:700;border-radius:14px}#vsb .btn.ghost2{background:transparent;border:1.5px solid var(--line2);color:var(--tx)}#vsb .btn.ghost2:hover{border-color:var(--or)}
#vsb.picked .start{display:none}#vsb.full .app{grid-template-columns:1fr}#vsb.full .panel{display:none}#vsb.full .viewer{height:78vh;min-height:480px}#vsb .back3d{display:none}#vsb.full .back3d{display:inline-flex}
#vsb .h{font-size:22px;font-weight:800;letter-spacing:-.01em}#vsb .sub{font-size:14.5px;color:#aeb5bc;line-height:1.55}#vsb .card,#vsb .stat{border-radius:16px}#vsb .btn{font-weight:650;letter-spacing:.005em}#vsb .lab{color:#b6bdc4}
@media (max-width:820px){#vsb .start{padding:14px 12px 4px}#vsb .start .si{padding:22px 18px;border-radius:16px}#vsb .start h2{font-size:24px}#vsb .start p{font-size:15px}#vsb .start .sb .btn{flex:1 1 100%}#vsb.full .viewer{height:72vh;min-height:380px}}
#vsb .tabs{display:grid''')
R('<button class="btn pri" id="vsb-cta" type="button">','<button class="btn back3d" id="vsb-guide2" type="button">Guide me step by step</button><button class="btn pri" id="vsb-cta" type="button">')
R("// ---- palette","""function pick(full){root.classList.add('picked');root.classList.toggle('full',!!full);try{sessionStorage.setItem('vsbPick',full?'3d':'guide')}catch(e){}}
$('go3d').onclick=function(){st.l=40;st.w=12;st.s=2;st.t=st.t||6;update();pick(true);root.querySelector('.viewer').scrollIntoView({behavior:'smooth',block:'start'})};
$('goguide').onclick=$('guide2').onclick=function(){pick(false);goTab(0);root.querySelector('.panel').scrollIntoView({behavior:'smooth',block:'start'})};
try{var pk=sessionStorage.getItem('vsbPick');if(pk)pick(pk==='3d')}catch(e){}
// ---- palette""")
R("function quoteGo(){goTab(4);","function quoteGo(){root.classList.remove('full');root.classList.add('picked');goTab(4);")

R("W.push(P);","W.push(P);P.H=Hs;")
_t=open('terrain.js').read()
_a=s.index("var bry=tO+LEG+2.2");_b=s.index("(function(){var pos=[],pos2=[]")
s=s[:_a]+_t+s[_b:]
R("var hy=function(x){var q=1-(x*x)/(brx*brx);return q>0?-1.02+(bry+1)*Math.sqrt(q):-1.02};","")
R("cx=(r()*2-1)*(brx+6)","cx=(r()*2-1)*(CR+EXT+14)")
R("cz=-1+r()*(L+3)","cz=-1+r()*(L+23)")
R("y=hy(x)-0.05","y=hy(x,z)-0.05")
# state
R('s:2,t:6,f:0,','s:2,t:6,f:0,so:12,hs:40,cv:2,')
R('t:st.t,f:st.f,','t:st.t,f:st.f,so:st.so,hs:st.hs,cv:st.cv,')
R('st.f=o.f>0?+o.f:0;','st.f=o.f>0?+o.f:0;st.so=o.so>=2&&o.so<=30?+o.so:10;st.hs=o.hs>=0&&o.hs<=100?Math.round(+o.hs):40;st.cv=o.cv>=2&&o.cv<=6?Math.round(o.cv*2)/2:2;')
# UI in Size step
R('<div id="vsb-widnote"></div>','<div id="vsb-widnote"></div>\n   <div class="card" id="vsb-site"><h4>Site &amp; soil</h4><div class="hint" style="margin-top:0">Every Viking tunnel is built into a hillside.</div><div class="sl" style="margin-top:12px"><div class="lab">Hillside slope <b id="vsb-hsv"></b></div><input type="range" class="range" id="vsb-hs" min="0" max="100" step="5" aria-label="Hillside slope"><div class="hint" style="display:flex;justify-content:space-between;gap:12px;margin-top:4px"><span>&larr; Gentle hill, level side to side</span><span style="text-align:right">Hill slopes down from the tunnel top &rarr;</span></div></div><div class="sl" style="margin-top:12px"><div class="lab">Soil over the top <b id="vsb-cvv"></b></div><input type="range" class="range" id="vsb-cv" min="2" max="6" step="0.5" aria-label="Soil over the top"><div class="hint" style="margin-top:4px">2 ft minimum per spec. More soil adds weight; the engineer must confirm anything over 2 ft.</div></div><div class="sl" style="margin-top:12px"><div class="lab">Soil extends out each side <b id="vsb-sov"></b></div><input type="range" class="range" id="vsb-so" min="2" max="30" step="1" aria-label="Soil extends out each side"></div><div class="hint" id="vsb-soilv"></div></div>')
R("$('eac').onchange=","$('hs').addEventListener('input',function(){st.hs=+this.value;update('hs')});$('cv').addEventListener('input',function(){st.cv=+this.value;update('cv')});$('so').addEventListener('input',function(){st.so=+this.value;update('so')});\n$('eac').onchange=")
R("$('edv').textContent=E.d+' ft';","$('edv').textContent=E.d+' ft';if(src!=='so')$('so').value=st.so;$('so').style.setProperty('--p',((st.so-2)/28*100)+'%');$('sov').textContent=st.so+' ft';if(src!=='hs')$('hs').value=st.hs;$('hs').style.setProperty('--p',st.hs+'%');$('hsv').textContent=HSN();if(src!=='cv')$('cv').value=st.cv;$('cv').style.setProperty('--p',((st.cv-2)/4*100)+'%');$('cvv').textContent=st.cv+' ft';$('soilv').innerHTML='Soil cover &amp; side slopes: about '+fmt(c.soil)+' cu yd <span class=\"pill ex\" data-tip=\"Rough geometric estimate, not a takeoff\">approximate</span>'+' (soil brought in to cover the tunnel; the native hill is not counted)';")
R("floor:L*12,W:st.w,F:st.f||0}}","floor:L*12,W:st.w,F:st.f||0,soil:soilYd(L,T)}}\nfunction HSN(){var k=st.hs;return k<=15?'Gentle, level side to side':k>=85?'From the tunnel top':k<50?'Mostly gentle ('+k+'%)':'Mostly steep ('+k+'%)'}function soilYd(L,T){var tO=RA+(4+T)/12,CV=st.cv||2,K=(st.hs==null?40:st.hs)/100,CR=tO+CV,E=st.so||12,G0=-1.02,A=0,n=200,X=CR+E;for(var i=0;i<n;i++){var x=-X+(i+.5)*2*X/n,ax=Math.abs(x),h;if(ax<=CR)h=LEG+Math.sqrt(CR*CR-ax*ax);else{var u=(ax-CR)/E;h=G0+(LEG-G0)*(1-u*u*(3-2*u))}A+=(h-G0)*2*X/n}A-=2*tO*(LEG-G0)+Math.PI*tO*tO/2;var core=Math.PI*(CR*CR-tO*tO)/2+2*CV*(LEG-G0);A=core+(A-core)*(1-0.7*K);return Math.max(0,Math.round(A*(L+E*0.45*(1-0.6*K))/27))}")
R("leadTime:LEAD,","leadTime:LEAD,site:'Hillside',hillsideSlope:HSN(),hillsideSlopePct:st.hs,soilOverTopFt:st.cv,soilExtendsEachSideFt:st.so,soilCoverCuYdApprox:c.soil,")
R("'+LEAD+'</div>'+","'+LEAD+'</div><div class=\"pb\"><h4>Site &amp; soil</h4>Site: Hillside, slope '+HSN()+'. '+st.cv+' ft clean soil over the top'+(st.cv>2?' (over the 2 ft spec, engineer must confirm)':'')+'. Soil extends '+st.so+' ft out each side. Soil cover approximately '+fmt(c.soil)+' cu yd (rough estimate).</div>'+")
R("\\nLead time: confirmed at order","\\nSite: Hillside, slope '+P.hillsideSlope+', '+P.soilOverTopFt+' ft soil over top, soil out '+P.soilExtendsEachSideFt+' ft each side, ~'+P.soilCoverCuYdApprox+' cu yd soil (approx.)\\nLead time: confirmed at order")
R("setPixelRatio(Math.min(2,window.devicePixelRatio||1));","setPixelRatio(Math.min(MOB?1.5:2,window.devicePixelRatio||1));")
R("HemisphereLight(0xdde6f0,0x6a6560,1.0)","HemisphereLight(0xdde6f0,0x5f6a45,1.0)")
R("g.position.set(x,-1,z);S.add(g)}})();","g.position.set(x,-1,z);g.userData.bx=x;g.userData.bz=z;g.name='Fir';S.add(g);FIRS.push(g)}})();")
R("(function(){var fm=new T.MeshStandardMaterial({color:0x1f4a2c","var FIRS=[];(function(){var fm=new T.MeshStandardMaterial({color:0x1f4a2c")
R("var hy=function(x,z){return tH(x,z)};","var hy=function(x,z){return tH(x,z)};if(cur!==undefined&&typeof FIRS!=='undefined')FIRS.forEach(function(f){var x=f.userData.bx,z=f.userData.bz,keep=CR+EXT+5;if(z>z0-4&&z<L+EXT+6&&Math.abs(x)<keep)x=(x<0?-1:1)*(keep+Math.abs(x)*0.15);var y=Math.min(tH(x-1.2,z),tH(x+1.2,z),tH(x,z-1.2),tH(x,z+1.2),tH(x,z));f.position.set(x,y,z)});")
R("add(stripGeo(top,bot),'soil',9,'EarthFill_wing');","add(stripGeo(top,bot),'soil',9,'EarthFill_wing').material.color.setHex(0x63713d);")
# nav: back to start / view full 3D
R('<div class="tabs" role="tablist">','<div class="ghd"><button class="btn home" id="vsb-home" type="button">&larr; Back to start</button><span class="ghl">Guided setup</span><button class="btn ghost2" id="vsb-view3d" type="button">View full 3D</button></div>\n  <div class="tabs" role="tablist">')
R('<button class="btn back3d" id="vsb-guide2" type="button">','<button class="btn back3d home" id="vsb-home2" type="button">&larr; Back to start</button><button class="btn back3d" id="vsb-guide2" type="button">')
R("nr.innerHTML=(k?'<button class=\"btn\" type=\"button\" data-go=\"'+(k-1)+'\">Back</button>':'')","nr.innerHTML=(k?'<button class=\"btn\" type=\"button\" data-go=\"'+(k-1)+'\">Back</button>':'<button class=\"btn\" type=\"button\" data-home=\"1\">&larr; Back to start</button>')")
R("try{var pk=sessionStorage","function goHome(){root.classList.remove('picked','full');try{sessionStorage.removeItem('vsbPick')}catch(e){}root.querySelector('.start').scrollIntoView({behavior:'smooth',block:'start'})}\n$('home').onclick=$('home2').onclick=goHome;root.addEventListener('click',function(e){if(e.target.closest('[data-home]'))goHome()});$('view3d').onclick=function(){pick(true);root.querySelector('.viewer').scrollIntoView({behavior:'smooth',block:'start'})};\ntry{var pk=sessionStorage")
R('#vsb .tabs{display:grid','#vsb .ghd{display:none;align-items:center;gap:10px;margin-bottom:12px;position:sticky;top:0;z-index:6;background:var(--s1);padding:8px 0}#vsb.picked .ghd{display:flex}#vsb .ghd .ghl{flex:1;text-align:center;color:#aeb5bc;font-size:13px;font-weight:700;letter-spacing:.08em;text-transform:uppercase}#vsb .btn.home{border:1.5px solid var(--or);color:var(--tx);font-weight:750}@media (max-width:820px){#vsb .ghd .ghl{display:none}#vsb .ghd .btn{flex:1;min-height:48px;font-size:15px}}\n#vsb .tabs{display:grid',1)
R("['Soil cover','2 ft clean soil']","['Soil cover',st.cv+' ft clean soil'+(st.cv>2?' (engineer to confirm)':' (spec minimum)')]")
R("'Drain','2 ft clean soil cover']","'Drain',st.cv+' ft clean soil cover']")
R("<li>Clean soil cover: 2 ft</li>","<li>Clean soil cover: '+st.cv+' ft</li>")
R("window.vsbRear=function(){fly([-32,24,calc().L+46,0,5,calc().L-4],calc().L,900)};","window.vsbRear=function(){var K=(st.hs==null?40:st.hs)/100,C=(st.cv||2)-2,up=18*K+3*C;fly([-32-up*1.6,24+up*2.6,calc().L+46,0,3,calc().L*(0.5-0.5*K)-4*K],calc().L,900)};")

# tabs drive the 3D view (fix: switching 1-5 changed only the panel)
R("for(var k=0;k<tabs.length;k++)tabs[k].onclick=(function(i){return function(){goTab(i)}})(k);",
  "function tabGo(i){goTab(i);if(i===2){if(step===null)setStep(0)}else if(i===3){setStep(5)}else{if(step!==null)setStep(null)}if(window.vsbTabView)window.vsbTabView(i)};for(var k=0;k<tabs.length;k++)tabs[k].onclick=(function(i){return function(){tabGo(i)}})(k);")
R("var b=e.target.closest('[data-go]');if(b){goTab(+b.dataset.go);","var b=e.target.closest('[data-go]');if(b){tabGo(+b.dataset.go);")
R("$('cut').onclick=function(){cut=!cut;this.classList.toggle('on',cut);window.vsbRebuild3d()};",
  "$('cut').onclick=function(){cut=!cut;this.classList.toggle('on',cut);window.vsbRebuild3d()};window.vsbTabView=function(i){if(walk)setMode(false);var c=calc(),L=c.L,want=(i===1||i===3);if(cut!==want){cut=want;$('cut').classList.toggle('on',cut)}window.vsbRebuild3d();var V={0:VIEWS[0],1:[24,40,L*0.5-16,0,1,L*0.5],2:null,3:[22,12,L*0.25,0,4,L*0.45],4:[-34,24,-36,0,3,L*0.35]}[i];if(V)fly(V,L,900)};")



# arch base per Michael's sketch: 2 pours, cold joint, waterstop across joint, arch foot at floor edge
R("add(new T.BoxGeometry(1.6,1,L+1),'foot',1,'Footing',x,-0.5,L/2);add(new T.BoxGeometry(0.25,0.12,L+0.6),'water',1,'Waterstop',x,0.02,L/2)});","add(new T.BoxGeometry(1.6,0.67,L+1),'foot',1,'Footing_FoundationPour',x,-0.665,L/2);var sx=Math.sign(x);add(new T.BoxGeometry(0.05,0.035,L+1),'memb',1,'Footing_ColdJoint',x+sx*0.8,-0.33,L/2);add(new T.BoxGeometry(0.06,0.34,L+0.6),'water',1,'Waterstop',x-sx*0.3,-0.33,L/2);add(new T.BoxGeometry(0.22,0.03,L+0.6),'water',1,'Waterstop_bulb',x-sx*0.3,-0.33,L/2)});add(new T.BoxGeometry(2*RA+1.6,0.33,L+1),'foot2',1,'Footing_SecondPourFloor',0,-0.165,L/2);")
R("sleeve:[0x8a939a,.85,.35]","foot2:[0xa9a59c,.9,.05],sleeve:[0x8a939a,.85,.35]")
R("add(sg,'sleeve',1,'Sleeve',-AR,-0.4,z);add(sg,'sleeve',1,'Sleeve',AR,-0.4,z)}","add(sg,'sleeve',1,'Sleeve',-AR,-0.4,z);add(sg,'sleeve',1,'Sleeve',AR,-0.4,z);[-AR,AR].forEach(function(bx){var bt=add(new T.CylinderGeometry(0.035,0.035,0.5,8),'pipe',2,'Sleeve_bolt',bx,0.08,z);bt.rotation.z=Math.PI/2;add(new T.CylinderGeometry(0.07,0.07,0.04,6),'pipe',2,'Sleeve_bolthead',bx-Math.sign(bx)*0.25,0.08,z).rotation.z=Math.PI/2})}")
R("Pour the footing with the smaller sleeve pipes and the waterstop cast in. The top of the waterstop gets captured in the shotcrete.","Pour 1: the foundation footing, with the sleeve pipes and the PVC waterstop cast in. Pour 2: the floor slab on top. The waterstop crosses the cold joint between the two pours, where outside water could otherwise run under the floor. Each arch foot attaches at the edge of the second-pour floor, sliding over its cast-in sleeve with a self-tapping bolt.")
R("function setStep(s,show){","window.vsbSetStep=function(s){setStep(s,true)};function setStep(s,show){")



# zone item sizes
R('</style>','.zopt{display:flex;flex-wrap:wrap;gap:8px 12px;align-items:center;width:100%;margin-top:8px;font-size:12px}.zopt label{display:flex;gap:6px;align-items:center;color:var(--mu,#9aa)}.zopt select{background:#1e2226;color:inherit;border:1px solid #3a4046;border-radius:8px;padding:5px 8px;font:inherit;font-size:12px}.zdesc{opacity:.85}.zwarn{width:100%;color:#ffb04a;font-weight:600}</style>')
R('var ZK=Object.keys(Z);',open('zoneopt.js').read()+'var ZK=Object.keys(Z);')
R("z:st.z.map(function(q){return[ZK.indexOf(q.type),q.ft,q.at]})","z:st.z.map(function(q){return q.o?[ZK.indexOf(q.type),q.ft,q.at,q.o]:[ZK.indexOf(q.type),q.ft,q.at]})")
R("var list=zs.map(function(q){return{type:ZK[q[0]],ft:+q[1],at:+q[2]}})","var list=zs.map(function(q){var r={type:ZK[q[0]],ft:+q[1],at:+q[2]};if(Array.isArray(q[3]))r.o=q[3].map(function(v){return v|0});return r})")
R("var o={type:q.type,ft:q.ft,at:x};","var o={type:q.type,ft:q.ft,at:x};if(q.o)o.o=q.o;")
R('data-a="x">Remove</button></div>\':\'\'','data-a="x">Remove</button>\'+ZUI(st.z[sel])+\'</div>\':\'\'')
R("$('segbar').addEventListener('click',","$('segbar').addEventListener('change',function(e){var s=e.target.closest('[data-zo]');if(!s||sel<0)return;var q=st.z[sel];q.o=ZOV(q).slice();q.o[+s.dataset.zo]=+s.value;update()});$('segbar').addEventListener('click',")
R("zones:st.z.map(function(z){return{zone:Z[z.type][0],startFt:z.at,lengthFt:z.ft}})","zones:st.z.map(function(z){var zp=ZPLAN(z);return{zone:Z[z.type][0],startFt:z.at,lengthFt:z.ft,items:zp.desc,itemOptions:ZOPT[z.type].map(function(d,i){return d.n+': '+d.c[zp.o[i]]}),fitWarning:zp.warn||undefined}})")
R("z.zone+' '+z.lengthFt+' ft @ '+z.startFt+' ft'}).join(', ')","z.zone+' '+z.lengthFt+' ft @ '+z.startFt+' ft ('+z.items+')'}).join(', ')")
R("<div>Zones use '+c.used","<div>'+st.z.map(function(z){var zp=ZPLAN(z);return Z[z.type][0]+': '+zp.desc+(zp.warn?' ('+zp.warn+')':'')}).join('<br>')+'</div><div>Zones use '+c.used")

# zone furniture (generic low-poly setups per Layout zone)
R("var E=st.e,tO=RA+4/12+t,DR=E.dr,ST=E.s;",open('zonefurn2.js').read()+"var E=st.e,tO=RA+4/12+t,DR=E.dr,ST=E.s;")
R("add(new T.CylinderGeometry(1.6,1.6,0.25,24),'door',8,'EscapeHatch_lid',0,y1+0.12,hz)});","add(new T.CylinderGeometry(1.6,1.6,0.25,24),'door',8,'EscapeHatch_lid',0,y1+0.12,hz);ZHATCH(q,hz,y0,y1)});")

# submarine-style steel door tiers
R('window.vsbCam=function(){','window.vsbSetCam=function(a){cam.position.set(a[0],a[1],a[2]);oc.target.set(a[3],a[4],a[5]);oc.update()};window.vsbCam=function(){')
R('DSN=["Single","Double + sidelights","Round \\u2018hobbit\\u2019"];','DSN=["Single","Double + sidelights","Round \\u2018hobbit\\u2019","Sub steel door \\u00b7 Budget","Sub steel door \\u00b7 Mid","Sub steel door \\u00b7 Premium"];'+open('subdoor.js').read())
R('DS=["single","double","round"]','DS=["single","double","round","sub-budget","sub-mid","sub-premium"]')
R("dr:cl(e[4],0,2,0)","dr:cl(e[4],0,5,0)")
R('<div class="opts c3" id="vsb-edoor"></div>','<div class="opts c3" id="vsb-edoor"></div><div class="hint subinfo" id="vsb-subinfo"></div>')
R("root.querySelectorAll('#vsb-edoor .opt').forEach(function(b){b.classList.toggle('on',+b.dataset.v===E.dr)});","root.querySelectorAll('#vsb-edoor .opt').forEach(function(b){b.classList.toggle('on',+b.dataset.v===E.dr)});$('subinfo').innerHTML=SUBH(E.dr);")
R("(st.e.ac?', AC condenser in the well':'')+'</div>","(st.e.ac?', AC condenser in the well':'')+'</div><div>Door: '+(SUB[st.e.dr]?SUBT(st.e.dr):DSN[st.e.dr]+' (standard), price at order')+'</div>")
R("door:DSN[st.e.dr],","door:DSN[st.e.dr],doorDetail:SUB[st.e.dr]?SUBT(st.e.dr):'standard door, price at order',")
R("thickness not final)\\nSteelX: '","thickness not final)\\nDoor: '+(SUB[st.e.dr]?SUBT(st.e.dr):DSN[st.e.dr]+' (standard), price at order')+'\\nSteelX: '")
R('\'<div class="stat hl"><div class="l">Arches <span class="pill ok"','(SUB[st.e.dr]?\'<div class="stat hl"><div class="l">Entry door <span class="pill" data-tip="Supplier list price">rough estimate</span></div><div class="v">\'+SUB[st.e.dr].price+\'</div><div class="f">Submarine-style steel door, \'+SUB[st.e.dr].tier+\': \'+SUB[st.e.dr].name+\' &middot; source: <a href="\'+SUB[st.e.dr].url+\'" target="_blank" rel="noopener">\'+SUB[st.e.dr].src+\'</a> &middot; \'+SUBN+\'</div></div>\':\'<div class="stat"><div class="l">Entry door</div><div class="v" style="font-size:18px">Price at order</div><div class="f">\'+DSN[st.e.dr]+\' (standard door)</div></div>\')+\'<div class="stat hl"><div class="l">Arches <span class="pill ok"')
R("sleeve:[0x8a939a,.85,.35]};","sleeve:[0x8a939a,.85,.35],subd:[0x56606a,.65,.42],subf:[0x30363c,.75,.38]};")
R("function opening(dr,g,P){P=P||new T.Path();","function opening(dr,g,P){P=P||new T.Path();if(dr>=3){var o=SUBO(dr),w=o.w/2+g,y0=o.y0-g,y1=o.y0+o.h+g,r=Math.min(o.r+g,w);P.moveTo(-w+r,y0);P.lineTo(w-r,y0);P.absarc(w-r,y0+r,r,-Math.PI/2,0,false);P.lineTo(w,y1-r);P.absarc(w-r,y1-r,r,0,Math.PI/2,false);P.lineTo(-w+r,y1);P.absarc(-w+r,y1-r,r,Math.PI/2,Math.PI,false);P.lineTo(-w,y0+r);P.absarc(-w+r,y0+r,r,Math.PI,Math.PI*1.5,false);return P}")
R("var efg=ribWall(-1,DR===2?","var efg=ribWall(-1,DR>=3?function(x,y){var o=SUBO(DR);return Math.abs(x)<o.w/2+0.5&&y<o.y0+o.h+0.5}:DR===2?")
R("var dz=-t-0.02;if(DR===2){","var dz=-t-0.02;if(DR>=3){}else if(DR===2){")
R("else{var rl=add(",open('subdoor3d.js').read()+"else{var rl=add(")

# engineered detail view
R("tunnel=build(s==null?null:s+1);","tunnel=build(window.vsbEng&&vsbEng.on?null:(s==null?null:s+1));")
R("tunnel.visible=!(user&&solo);S.add(tunnel);","tunnel.visible=!(user&&solo);S.add(tunnel);if(window.vsbEng&&vsbEng.on)vsbEngApply();")
R("function setMode(w){",open('eng.js').read()+"\nfunction setMode(w){")
R('#vsb .tabs{display:grid',open('eng.css').read()+'\n#vsb .tabs{display:grid')

# simple layout UX (room icons, room card, undo, summary, guided tips, 3D pick + highlight)
R('<div class="h">Lay out the interior</div><div class="sub">Tap a zone to drop it into the first open space. Drag a segment anywhere along the tunnel (long-press first on touch), tap an open gap or a + to place the next zone there.</div>\n   <div class="chips" id="vsb-pal"></div>','<div class="lhead"><div class="h">Lay out the interior</div><button class="btn help" id="vsb-help" type="button">? How to use</button></div><div class="sub">1. Tap a room below to add it. 2. Tap a room in the bar or in the 3D picture to change it.</div>\n   <div class="llab">Add a room</div><div class="chips" id="vsb-pal"></div>\n   <div class="llab">Your shelter (entry on the left)</div><div class="lrow"><div class="lsum" id="vsb-lsum" aria-live="polite"></div><button class="btn big" id="vsb-undo" type="button">&#8630; Undo</button></div>')
R("b.innerHTML='<i style=\"background:'+Z[k][2]+'\"></i>'+Z[k][0]+' <small>'+Z[k][1]+' ft</small>';","b.innerHTML=ZICO(k)+'<span class=\"zcl\"><b>'+Z[k][0]+'</b><small>adds '+Z[k][1]+' ft</small></span>';b.setAttribute('aria-label','Add '+Z[k][0]);")
import re as _re
_m=_re.search(r"\$\('segbar'\)\.innerHTML=sel>=0&&st\.z\[sel\]\?'<div class=\"segbar\">.*?\+ZUI\(st\.z\[sel\]\)\+'</div>':'';",s)
assert _m
s=s[:_m.start()]+"$('segbar').innerHTML=ZCARD();"+s[_m.end():]
R("// ---- render\n",open('layoutux.js').read()+"\n// ---- render\n")
R("$('usedhint').innerHTML=","LSUM(c);if(window.vsbZoneHL)window.vsbZoneHL();$('usedhint').innerHTML=")
R("function render(src){var c=calc();","function render(src){undoTrack();var c=calc();")
R("var a=b.dataset.a,q=st.z[sel],ok=true;","var a=b.dataset.a,q=st.z[sel],ok=true;if(a==='done'){sel=-1;render();return}")
R("function tabGo(i){goTab(i);","function tabGo(i){goTab(i);setTimeout(function(){vsbAutoTip(i)},400);if(window.vsbZoneHL)window.vsbZoneHL();")
R("var lastH=false;window.vsbRear=","var lastH=false;"+open('layout3d.js').read()+"window.vsbRear=")
R("window.VSB={calc:calc,","$('undo').onclick=undo;$('help').onclick=function(){tabGo(1);window.vsbTour(1)};undoTrack();\nwindow.VSB={calc:calc,")
R('#vsb .tabs{display:grid',open('layoutux.css').read()+'\n#vsb .tabs{display:grid')

# ===== audit fixes 2026-10-30 =====
R('</style>',open('fixes.css').read()+'\n</style>')
# 1 arch price
R('PRICE=240,','PRICE=315,')
R('["Arches (up to 12 ft wide)","$240 per arch, freight quoted at order"]','["Arches, 2x2 14ga square tube (up to 12 ft wide)","~$315 per arch rough placeholder ($165 labor + $150 pole), pending supplier quote, not guaranteed; freight quoted at order"]')
R('<span class="pill" data-tip="Store price, up to 12 ft wide. Freight quoted at order.">store price</span>','<span class="pill" data-tip="Rough placeholder: $165 labor + $150 pole per arch. Pending supplier quote, not guaranteed.">rough placeholder</span>')
R("arches &times; $'+PRICE+' &middot; freight quoted at order","arches &times; ~$'+PRICE+' ($165 labor + $150 pole, 2x2 14ga square tube) &middot; pending supplier quote, not guaranteed &middot; freight quoted at order")
R('Arches are $240 each up to 12 ft wide, with freight quoted at order.','Arch price is a rough placeholder (~$315 each: $165 labor + $150 pole) pending a supplier quote for the 2x2 14ga square tube. Freight quoted at order.')
R("['Arches','$'+fmt(c.arches*PRICE)+' <small style=\"font-size:10px;opacity:.8\">+ freight</small>']","['Arches','~$'+fmt(c.arches*PRICE)+' <span class=\"pill\" data-tip=\"Rough placeholder, pending supplier quote\">placeholder</span>']")
# 15 grand total line
R("'<div class=\"stat\"><div class=\"l\">Shotcrete <span class=\"pill\" data-tip=\"not final, pending John\\'s revised set\">thickness not final</span>","(function(){var dp=SUB[st.e.dr]?+String(SUB[st.e.dr].price).replace(/[^0-9.]/g,''):0,tot=c.arches*PRICE+X.cost+dp;return '<div class=\"stat hl gtot\" style=\"grid-column:1/-1\"><div class=\"l\">Rough total of priced items</div><div class=\"v\">~$'+fmt(tot)+'</div><div class=\"f\">Arches ~$'+fmt(c.arches*PRICE)+' + SteelX $'+fmt(X.cost)+(dp?' + door $'+fmt(dp):' + door (price at order)')+'. Excludes concrete, foam, rib panel, membrane, labor beyond arches, freight, permits and site work. Rough estimate, not guaranteed.</div></div>'})()+'<div class=\"stat\"><div class=\"l\">Shotcrete <span class=\"pill\" data-tip=\"not final, pending John\\'s revised set\">thickness not final</span>")
R('e:{s:2,d:8,a:20,tp:60,dr:0,ac:1}','e:{s:2,d:8,a:20,tp:60,dr:3,ac:1}')
# 12 disclaimer
R('var SAMPLE="This is a sample, not an engineered design. A licensed engineer must stamp plans for each site.";','var SAMPLE="Estimates only, not guaranteed.";')
R('DISC="Preliminary drawings and DIY guidance. Final design must be reviewed and stamped by a licensed engineer for your site and state. The builder is responsible for site conditions, permits and code compliance."','DISC="Preliminary preparedness drawings and DIY guidance. A licensed engineer must review and stamp the final design for your site and state. The builder is responsible for site conditions, permits and code compliance."')
R(' <span class="tag">Sample</span>','')
R('<div class="foot">Sample prototype. Estimates and example rules are placeholders unless marked otherwise.</div>','<div class="foot">Estimates only, not guaranteed. A licensed engineer must review and stamp the final design for your site. Preparedness planning tool; not a rated or certified shelter.</div>')
R("product:'Viking Shelters arched tunnel (sample)'","product:'Viking Shelters arched tunnel'")
# 4 waterstop wording
WS='Waterstop crosses the cold joint between the foundation pour and the second-pour floor. Each arch slides over a sleeve pipe cast into the footing and is locked with a self-tapping bolt.'
R('<b>The most important step</b>Footing with the waterstop and sleeve pipes cast in. The waterstop top is captured in the shotcrete.','<b>The most important step</b>'+WS)
R('Waterstop cast into the footer, with its top captured in the shotcrete. A smaller sleeve pipe is cast into the footing; each arch slides over it and is locked with a self-tapping bolt.',WS,0)
R(' The top of the waterstop is captured in the shotcrete.','')
R('Footing with cast-in waterstop, top captured in shotcrete','Waterstop across the cold joint (pour 1 / pour 2)')
R('waterstop cast into the footer, with its top captured in the shotcrete. Smaller sleeve pipes are cast in for the arch legs.','waterstop crosses the cold joint between the foundation pour and the second-pour floor. Sleeve pipes are cast into the footing; each arch is locked with a self-tapping bolt.')
# 5 tabs short labels for phone
for a,b in [('Size','Size'),('Layout','Layout'),('Build Steps','Build'),('SteelX','SteelX'),('Estimate &amp; Quote','Quote')]:
    pass
R('</span>Build Steps</button>','</span><span class="lf">Build Steps</span><span class="ls">Build</span></button>')
R('</span>Estimate &amp; Quote</button>','</span><span class="lf">Estimate &amp; Quote</span><span class="ls">Quote</span></button>')
# 2/6 tips: close other step tips on tab change; place after layout
R("function vsbAutoTip(i){if(/selftest/.test(location.hash)||tourEl||tourSeen(i))return;tourShow(i,0)}","function vsbAutoTip(i){if(/selftest/.test(location.hash))return;if(tourEl){if(+tourEl.dataset.p===i)return;tourEnd(+tourEl.dataset.p)}if(tourSeen(i))return;tourShow(i,0)}")
R("function goTab(i){","function goTab(i){if(typeof tourEl!=='undefined'&&tourEl&&+tourEl.dataset.p!==i)tourEnd(+tourEl.dataset.p);")
R("pop.innerHTML='<div class=\"tk\">'","pop.style.visibility='hidden';pop.innerHTML='<div class=\"tk\">'")
R("pop.style.top=py+'px';pop.style.left=Math.max(12,Math.min(vw-pw-12,r.left))+'px'},60)}","var lx=Math.max(12,Math.min(vw-pw-12,r.left));if(vw>820&&r.right+16+pw<vw&&r.height>ph*0.6){lx=r.right+16;py=Math.max(12,Math.min(vh-ph-12,r.top))}else if(vw>820&&r.left-16-pw>0&&r.height>ph*0.6){lx=r.left-16-pw;py=Math.max(12,Math.min(vh-ph-12,r.top))}pop.style.top=py+'px';pop.style.left=lx+'px';pop.style.visibility='visible'},250)}")
# 3 refresh
R("$('undo').onclick=undo;",open('fixes.js').read()+"\n$('undo').onclick=undo;")
# 10 honeypot in submit
R("$('qform').onsubmit=function(e){e.preventDefault();var P=plan(),v=function(i){return $(i).value};","$('qform').onsubmit=function(e){e.preventDefault();if(($('qh')&&$('qh').value)||Date.now()-(+this.dataset.t0||0)<3000){$('qmsg').textContent='Thanks!';return}var P=plan(),v=function(i){return $(i).value};")
R("_captcha:'false',","_captcha:'false',_honey:'',")
# 11 end wall rib face + rib overhang
R("ex(ring(RA,tO),2,'crete',4,'FrontOverhang_2ft',-2);","ex(ring(RA,tO),2,'panel',4,'FrontOverhang_2ft_ribpanel',-2);")
R("ex(fc,t,'crete',6,'Shotcrete_frontwall',-t);","ex(fc,t,'crete',6,'Shotcrete_frontwall',-t);duo(efg,0,new T.Vector3(0,0,-1),6,'EndWall_front_ribface',0,0,-t-0.03);")
R("'<span class=\"zcl\"><b>'+Z[k][0]+'</b>","'<span class=\"zcl\"><b>'+Z[k][0].replace('/','/<wbr>')+'</b>")
# 16 furniture fit
R("st.z.forEach(function(q){if(q.at>=L)return;ZBUILD(q)});","st.z.forEach(function(q){if(q.at>=L)return;ZFIT(q,L,G,T)});"+open('zfit.js').read())
# 17 walkway on grass
R("add(new T.BoxGeometry(5,0.1,16),'gravel',8,'GravelWalk',-0.5,-0.97,z0-dg*0.9-8)","add(new T.BoxGeometry(5,0.7,16),'gravel',8,'GravelWalk',-0.5,-1.33,z0-dg*0.9-8)")
# 14 three.js fallback
R("var B='https://cdn.jsdelivr.net/npm/three@0.160.0/';\nPromise.all([import(B+'+esm'),import(B+'examples/jsm/controls/OrbitControls.js/+esm'),import(B+'examples/jsm/loaders/GLTFLoader.js/+esm'),import(B+'examples/jsm/exporters/GLTFExporter.js/+esm'),import(B+'examples/jsm/environments/RoomEnvironment.js/+esm')]).then(",
 "var B='https://cdn.jsdelivr.net/npm/three@0.160.0/',B2='https://esm.sh/three@0.160.0';function L3(){return Promise.all([import(B+'+esm'),import(B+'examples/jsm/controls/OrbitControls.js/+esm'),import(B+'examples/jsm/loaders/GLTFLoader.js/+esm'),import(B+'examples/jsm/exporters/GLTFExporter.js/+esm'),import(B+'examples/jsm/environments/RoomEnvironment.js/+esm')]).catch(function(){return Promise.all([import(B2),import(B2+'/examples/jsm/controls/OrbitControls.js'),import(B2+'/examples/jsm/loaders/GLTFLoader.js'),import(B2+'/examples/jsm/exporters/GLTFExporter.js'),import(B2+'/examples/jsm/environments/RoomEnvironment.js')])})}\nL3().then(")

R("$('strip').innerHTML=h;","$('strip').innerHTML=h;"+open('segico.js').read())
open('combined.html','w').write(s)
old=open('v-backup-2026-10-21-embed.html').read().split('\n')
body=s.split('<!--VSB-START-->',1)[1].split('<!--VSB-END-->',1)[0].strip('\n')
open('combined-embed.html','w').write('\n'.join(old[:9]).replace('Confirm QUOTE_EMAIL in the script below.','Quote requests go to YOUR_EMAIL@example.com.')+'\n'+body+'\n')
