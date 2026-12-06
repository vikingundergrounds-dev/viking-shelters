// audit fixes 2026-10-30
(function(){
// 3: clamp typed width/length on blur/change
function clampIn(id,key,mn,mx){var el=$(id);if(!el)return;el.setAttribute('min',mn);el.setAttribute('max',mx);el.addEventListener('change',function(){var v=parseFloat(this.value);if(isNaN(v))v=st[key];v=Math.max(mn,Math.min(mx,v));if(key==='l')v=Math.round(v/2)*2;this.value=v;st[key]=v;update(id)})}
clampIn('wid','w',8,12);clampIn('lennum','l',12,200);
// 10: honeypot
var f=$('qform');if(f&&!$('qh')){var h=document.createElement('div');h.className='qhp';h.setAttribute('aria-hidden','true');h.innerHTML='<label>Leave this empty<input type="text" id="vsb-qh" name="_honey" tabindex="-1" autocomplete="off"></label>';f.insertBefore(h,f.firstChild);f.dataset.t0=Date.now()}
})();
