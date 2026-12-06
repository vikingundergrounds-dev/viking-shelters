// ---- simple layout UX: icons, room card, undo, plain summary, guided tips
function ZICO(k){var ZIC={living:'M4 11V8a2 2 0 0 1 2-2h12a2 2 0 0 1 2 2v3M3 11h18v6H3zM5 17v2M19 17v2',kitchen:'M4 10h16v8a2 2 0 0 1-2 2H6a2 2 0 0 1-2-2zM2 10h20M9 6c0-1 1-2 3-2s3 1 3 2',bath:'M4 20V8a4 4 0 0 1 8 0M9 8h6M11 12v1M15 12v1M19 12v1M11 16v1M15 16v1M19 16v1',bunks:'M3 18V6M3 13h18v5M7 13v-3h5v3',storage:'M3 7l9-4 9 4v10l-9 4-9-4zM3 7l9 4 9-4M12 11v10',mech:'M13 2L4 14h7l-1 8 9-12h-7z',water:'M12 3s6 7 6 11a6 6 0 0 1-12 0c0-4 6-11 6-11z',hatch:'M7 3v18M17 3v18M7 7h10M7 12h10M7 17h10'};return '<span class="zic" style="background:'+Z[k][2]+'"><svg viewBox="0 0 24 24"><path d="'+(ZIC[k]||'M4 4h16v16H4z')+'"/></svg></span>'}
function ZCARD(){if(!st.z.length)return '';var q=st.z[sel];if(sel<0||!q)return '<div class="segbar zcard empty"><b>Pick a room to change it</b><span>Tap a colored block in the bar above, or tap a room in the 3D picture.</span></div>';
 return '<div class="segbar zcard"><div class="zch">'+ZICO(q.type)+'<div><b>'+Z[q.type][0]+'</b><span>'+q.ft+' ft long &middot; starts '+q.at+' ft from the entry</span></div><button class="btn" type="button" data-a="done">Done</button></div>'+
 '<div class="zgrid"><button class="btn" type="button" data-a="-">&minus; Smaller<small>2 ft shorter</small></button><button class="btn" type="button" data-a="+">+ Bigger<small>2 ft longer</small></button><button class="btn" type="button" data-a="f">&#9664; Move left<small>toward the entry</small></button><button class="btn" type="button" data-a="b">Move right &#9654;<small>toward the back</small></button></div>'+ZUI(q)+'<button class="btn zrem" type="button" data-a="x">Remove this room</button></div>'}
function LSUM(c){var el=$('lsum');if(!el)return;var open=c.L-c.used;el.classList.toggle('bad',c.maxEnd>c.L);
 el.innerHTML=c.maxEnd>c.L?'Too full: rooms run <b>'+(c.maxEnd-c.L)+' ft</b> past the end. Make a room smaller or remove one.':!st.z.length?'Your shelter is <b>'+c.L+' ft</b> long. Tap a room below to add it.':open>0?'You have <b>'+open+' ft</b> open out of '+c.L+' ft &middot; '+st.z.length+' room'+(st.z.length>1?'s':''):'All <b>'+c.L+' ft</b> are used &middot; '+st.z.length+' rooms';
 var u=$('undo');if(u)u.disabled=!UH.length}
var UH=[],UL=null;function undoTrack(){var cur=JSON.stringify(st.z);if(UL!==null&&cur!==UL){UH.push(UL);if(UH.length>60)UH.shift()}UL=cur}
function undo(){if(!UH.length){toast('Nothing to undo');return}st.z=JSON.parse(UH.pop());UL=JSON.stringify(st.z);sel=-1;pend=null;render();persist();if(window.vsbRebuild3d)window.vsbRebuild3d();toast('Undone')}
window.vsbSelZone=function(i){sel=i;pend=null;render();if(window.vsbZoneHL)window.vsbZoneHL()};
// guided tips; help videos can be added later with window.VSB_HELP_VIDEOS={1:'https://...'} (key = step index 0-4)
var TOURS={1:[['#vsb-pal','Add a room','Tap a big button to add that room. It goes into the first open space, starting at the entry.'],['#vsb-strip','This bar is your shelter','The entry is on the left. Tap a colored block to pick that room. To move it, press and hold, then slide.'],['#vsb-segbar','Change the picked room','Use the big Smaller, Bigger and Move buttons. You can also pick sizes here, like a queen bed or a large dresser.'],['.lrow','Keep an eye on space','This line shows how many feet are still open. Made a mistake? Tap Undo.'],['.viewer','See it in 3D','Tap a room in the 3D picture to pick it. Drag to turn the view; pinch or scroll to zoom.']],
 0:[['.pane[data-pane="0"]','Start here','Set the length and the entry of your shelter. The 3D picture updates as you go. Tap Next at the bottom when you are ready.']],
 2:[['#vsb-scard','Build steps','Tap Next to watch the shelter go together one layer at a time.']],
 3:[['.pane[data-pane="3"]','SteelX','This step shows the SteelX micro-rebar for your shotcrete, based on your size.']],
 4:[['.pane[data-pane="4"]','Estimate and quote','Check your numbers, then tap Get my quote to send your plan.']]};
var TKEY=function(i){return 'vsbTour'+i},tourEl=null;
function tourSeen(i){try{return !!localStorage.getItem(TKEY(i))}catch(e){return true}}
function tourEnd(i){try{localStorage.setItem(TKEY(i),'1')}catch(e){}if(tourEl){tourEl.remove();tourEl=null}document.removeEventListener('keydown',tourKey)}
function tourKey(e){if(e.key==='Escape'&&tourEl)tourEnd(+tourEl.dataset.p)}
function tourShow(i,n){var T=TOURS[i];if(!T)return;if(n>=T.length){tourEnd(i);return}var s=T[n],tg=root.querySelector(s[0]);if(!tg||!tg.offsetParent&&s[0]!=='.viewer'){tourShow(i,n+1);return}
 if(i===1&&n===2&&sel<0&&st.z.length){sel=0;render()}
 if(!tourEl){tourEl=document.createElement('div');tourEl.className='tour';tourEl.innerHTML='<div class="tring"></div><div class="tpop" role="dialog" aria-live="polite"></div>';root.appendChild(tourEl);document.addEventListener('keydown',tourKey)}
 tourEl.dataset.p=i;var vid=(window.VSB_HELP_VIDEOS||{})[i],last=n===T.length-1,pop=tourEl.querySelector('.tpop');
 pop.innerHTML='<div class="tk">'+(T.length>1?'Tip '+(n+1)+' of '+T.length:'Quick tip')+'</div><h5>'+s[1]+'</h5><p>'+s[2]+'</p><div class="tbtns">'+(vid?'<button type="button" class="tv">&#9654; Watch video</button>':'')+(last?'':'<button type="button" class="ts">Skip</button>')+'<button type="button" class="tn">'+(last?'Got it':'Next')+'</button></div>';
 pop.querySelector('.tn').onclick=function(){tourShow(i,n+1)};var sk=pop.querySelector('.ts');if(sk)sk.onclick=function(){tourEnd(i)};var tv=pop.querySelector('.tv');if(tv)tv.onclick=function(){window.open(vid,'_blank','noopener')};
 try{tg.scrollIntoView({block:'center',behavior:'instant'})}catch(e){tg.scrollIntoView()}
 setTimeout(function(){if(!tourEl)return;var r=tg.getBoundingClientRect(),vh=innerHeight,vw=innerWidth,pad=6,top=Math.max(4,r.top-pad),bot=Math.min(vh-4,r.bottom+pad),ring=tourEl.querySelector('.tring');
  ring.style.left=Math.max(4,r.left-pad)+'px';ring.style.top=top+'px';ring.style.width=(Math.min(vw-4,r.right+pad)-Math.max(4,r.left-pad))+'px';ring.style.height=Math.max(20,bot-top)+'px';
  var ph=pop.offsetHeight,pw=pop.offsetWidth,py=bot+12+ph<vh?bot+12:top-12-ph>0?top-12-ph:Math.max(12,vh-ph-12);pop.style.top=py+'px';pop.style.left=Math.max(12,Math.min(vw-pw-12,r.left))+'px'},60)}
function vsbAutoTip(i){if(/selftest/.test(location.hash)||tourEl||tourSeen(i))return;tourShow(i,0)}
window.vsbTour=function(i){if(tourEl)tourEnd(+tourEl.dataset.p);tourShow(i==null?1:i,0)};
