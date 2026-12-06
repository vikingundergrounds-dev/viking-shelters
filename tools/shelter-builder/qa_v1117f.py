#!/usr/bin/env python3
"""Headless QA for builder v1117f vs v1117e (and v1117a where e already fixed a bug)."""
import json, os, sys, time, threading, http.server, socketserver
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DATE = '1125'

EMBEDS = {
    'v1117a': ROOT / 'shelter-picker-embed-v1117a.html',
    'v1117e': ROOT / 'shelter-picker-embed-v1117e.html',
    'v1117f': ROOT / 'shelter-picker-embed-v1117f.html',
}
missing = [name for name, path in EMBEDS.items() if not path.exists()]
if missing:
    raise SystemExit(
        'Prior builds are not in this public repo: '
        + ', '.join(missing)
        + '. The shipped file is shelter-picker-embed-v1117f.html.'
    )

from playwright.sync_api import sync_playwright

SHOT = ROOT / 'shots'
SHOT.mkdir(parents=True, exist_ok=True)

PORT = 8766
WWW = ROOT / '_www'
WWW.mkdir(exist_ok=True)

def wrap(src: Path, dest: Path):
    body = src.read_text()
    dest.write_text(
        '<!doctype html><html><head><meta charset="utf-8">'
        '<meta name="viewport" content="width=device-width,initial-scale=1">'
        '<title>Builder QA</title>'
        '<style>html,body{margin:0;background:#0b0c0d;}</style></head><body>\n'
        + body + '\n</body></html>\n'
    )

for ver, p in EMBEDS.items():
    wrap(p, WWW / f'{ver}.html')

class Handler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *a, **k):
        super().__init__(*a, directory=str(WWW), **k)
    def log_message(self, *a):
        pass

httpd = socketserver.TCPServer(('127.0.0.1', PORT), Handler)
httpd.allow_reuse_address = True
threading.Thread(target=httpd.serve_forever, daemon=True).start()
BASE = f'http://127.0.0.1:{PORT}'

results = {'checks': {}, 'bugs': [], 'shots': []}

def rec(key, ok, detail=None):
    results['checks'][key] = {'ok': bool(ok), 'detail': detail}
    print(('PASS' if ok else 'FAIL'), key, '' if detail is None else (detail if isinstance(detail, str) else json.dumps(detail)[:400]))

def shot(page, name):
    png = SHOT / f'{name}.png'
    jpg = SHOT / f'{name}.jpg'
    page.screenshot(path=str(png), full_page=False)
    # convert
    try:
        from PIL import Image
        im = Image.open(png).convert('RGB')
        im.save(jpg, 'JPEG', quality=85, optimize=True)
    except Exception as e:
        # fallback: keep png only
        print('jpg convert failed', e)
        results['shots'].append(str(png))
        return str(png)
    results['shots'].append(str(jpg))
    return str(jpg)

def overlap_js():
    return '''
    (ids) => {
      const rec = (el) => {
        if (!el) return null;
        const r = el.getBoundingClientRect();
        const st = getComputedStyle(el);
        return {id: el.id, w: r.width, h: r.height, top: r.top, left: r.left, bottom: r.bottom, right: r.right,
                display: st.display, vis: st.visibility, hidden: el.hidden || st.display==='none' || st.visibility==='hidden' || r.width===0 || r.height===0};
      };
      const hit = (el) => {
        if (!el) return null;
        const r = el.getBoundingClientRect();
        const x = r.left + r.width/2, y = r.top + r.height/2;
        const top = document.elementFromPoint(x, y);
        return {cx:x, cy:y, hit: top ? (top.id || top.className || top.tagName) : null,
                covered: !!(top && el !== top && !el.contains(top) && !top.contains(el))};
      };
      const ov = (a,b) => {
        if (!a || !b || a.hidden || b.hidden) return false;
        return !(a.right<=b.left || a.left>=b.right || a.bottom<=b.top || a.top>=b.bottom);
      };
      const out = {};
      for (const id of ids) out[id] = rec(document.getElementById(id));
      out.pxbar = rec(document.getElementById('vsbx-bar'));
      out.sum = rec(document.getElementById('vsb-sum'));
      out.start = rec(document.getElementById('vsb-start'));
      out.go3d = rec(document.getElementById('vsb-go3d'));
      out.goguide = rec(document.getElementById('vsb-goguide'));
      out.orbit = rec(document.getElementById('vsb-m_orbit'));
      out.walk = rec(document.getElementById('vsb-m_walk'));
      out.glbout = rec(document.getElementById('vsb-glbout'));
      out.pdf = rec(document.getElementById('vsb-pdf'));
      out.hit = {};
      for (const k of ['go3d','goguide','orbit','walk','glbout']) {
        const el = document.getElementById(k==='glbout'?'vsb-glbout': k==='go3d'?'vsb-go3d': k==='goguide'?'vsb-goguide': k==='orbit'?'vsb-m_orbit':'vsb-m_walk');
        out.hit[k] = hit(el);
      }
      const pairs = [];
      const addp = (n,a,b) => { if (a && b) pairs.push({name:n, overlap: ov(a,b), a, b}); };
      addp('sum-go3d', out.sum, out.go3d);
      addp('sum-goguide', out.sum, out.goguide);
      addp('sum-orbit', out.sum, out.orbit);
      addp('sum-walk', out.sum, out.walk);
      addp('sum-save3d', out.sum, out.glbout);
      addp('pxbar-orbit', out.pxbar, out.orbit);
      addp('pxbar-walk', out.pxbar, out.walk);
      addp('pxbar-save3d', out.pxbar, out.glbout);
      out.pairs = pairs;
      return out;
    }
    '''

def open_page(page, ver, w, h, touch):
    page.set_viewport_size({'width': w, 'height': h})
    page.add_init_script("try{localStorage.clear();sessionStorage.clear()}catch(e){}")
    page.goto(f'{BASE}/{ver}.html', wait_until='domcontentloaded', timeout=60000)
    page.wait_for_selector('#vsbx', timeout=20000)

def pick_type(page, t):
    page.locator(f'#vsbx .px-card[data-t="{t}"]').first.click()
    page.wait_for_selector('#vsb-start', timeout=20000)
    # wait a beat for scripts to bind
    page.wait_for_timeout(400)

def wait_3d(page, timeout=25000):
    page.wait_for_function(
        "() => { const c=document.querySelector('#vsb-v3 canvas'); return !!(c && c.width>0); }",
        timeout=timeout)

def st_eval(page):
    return page.evaluate('''() => {
      const r = document.getElementById('vsb');
      const st = (window.VSB && window.VSB.state) ? window.VSB.state() : null;
      const sum = (document.getElementById('vsb-sum')||{}).innerText || '';
      const start = (document.getElementById('vsb-start')||{}).innerText || '';
      const startsz = (document.getElementById('vsb-startsz')||{}).innerText || '';
      const kick = document.querySelector('#vsb-start .kick');
      const pdf = document.getElementById('vsb-pdf');
      const loft = document.getElementById('vsb-lo');
      const lohint = (document.getElementById('vsb-lohint')||{}).innerText || '';
      const dev = document.querySelector('.vsx-dev');
      const qhp = document.querySelector('#vsb .qhp, .qhp');
      const qhin = document.getElementById('vsb-qh');
      let qhpStyle = null;
      if (qhp) {
        const s = getComputedStyle(qhp);
        const r = qhp.getBoundingClientRect();
        qhpStyle = {left:s.left, position:s.position, display:s.display,
                    text:qhp.innerText, aria:qhp.getAttribute('aria-hidden'),
                    offscreen: r.right < 0 || r.bottom < 0 || parseFloat(s.left) < -1000 || s.display==='none',
                    visibleInView: r.width>1 && r.height>1 && r.top>=0 && r.left>=0 && r.bottom<=(window.innerHeight||0)+1};
      }
      const qhinInfo = qhin ? {tabindex:qhin.getAttribute('tabindex'), ac:qhin.getAttribute('autocomplete'), name:qhin.name} : null;
      return {
        st, sum, start, startsz,
        kick: kick ? kick.innerText : '',
        pdfText: pdf ? (pdf.innerText||'') : '',
        pdfTitle: pdf ? (pdf.getAttribute('title')||'') : '',
        pdfAria: pdf ? (pdf.getAttribute('aria-label')||'') : '',
        loft: loft ? {checked: !!loft.checked, disabled: !!loft.disabled} : null,
        lohint,
        dev: dev ? dev.innerText : '',
        bodyHas360: /\\$360/.test(document.body.innerText),
        estHas360: /\\$360/.test((document.getElementById('vsb-est')||{}).innerText||''),
        sumHas360: /\\$360/.test(sum),
        entryHas360: /\\$360/.test((document.getElementById('vsb-entry')||{}).innerText||''),
        qhpStyle, qhinInfo,
        fov: (window.vsbPhoneCam!=null) ? window.vsbPhoneCam : null,
        cam: (typeof window.vsbCam==='function') ? window.vsbCam() : null,
        picked: r ? r.classList.contains('picked') : null,
        type: (document.getElementById('vsbx')||{}).dataset.type || null,
      };
    }''')

def run():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True, args=['--use-gl=angle', '--ignore-gpu-blocklist'])
        # ---------- BEFORE + AFTER matrix ----------
        cases = [
            # ver, device, w, h, touch, typ
            ('v1117e', 'phone', 390, 844, True),
            ('v1117e', 'desktop', 1280, 800, False),
            ('v1117f', 'phone', 390, 844, True),
            ('v1117f', 'desktop', 1280, 800, False),
            ('v1117a', 'phone', 390, 844, True),
            ('v1117a', 'desktop', 1280, 800, False),
        ]
        for ver, device, w, h, touch in cases:
            ctx = browser.new_context(
                viewport={'width': w, 'height': h},
                has_touch=touch,
                is_mobile=touch,
                device_scale_factor=2 if touch else 1,
                user_agent=('Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1'
                            if touch else 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36'),
            )
            page = ctx.new_page()
            page.set_default_timeout(20000)
            tag = f'{ver}-{device}'
            try:
                open_page(page, ver, w, h, touch)
                page.wait_for_timeout(500)
                # Fix 9: under development wording on picker
                picker_txt = page.inner_text('#vsbx')
                rec(f'{tag}-picker-devnote',
                    True,  # record facts; pass/fail judged later for f
                    {'has_under_dev': 'still under development' in picker_txt.lower(),
                     'has_new_design': 'New: design tool' in picker_txt,
                     'snippet': picker_txt[:400]})
                shot(page, f'builder-{ver}-{device}-picker-{DATE}')

                # ---- Viking path ----
                pick_type(page, 'v')
                page.wait_for_timeout(600)
                info = st_eval(page)
                lay = page.evaluate(overlap_js(), [])
                rec(f'{tag}-viking-start-text', True, {
                    'kick': info['kick'], 'startsz': info['startsz'],
                    'start': info['start'][:300], 'st': info['st']
                })
                rec(f'{tag}-viking-start-overlap', True, {
                    'pairs': [x for x in lay['pairs'] if 'go3d' in x['name'] or 'goguide' in x['name']],
                    'sum_hidden': (lay.get('sum') or {}).get('hidden'),
                    'go3d': lay.get('go3d'), 'goguide': lay.get('goguide'),
                    'hit': {k: lay['hit'][k] for k in ('go3d','goguide')}
                })
                shot(page, f'builder-{ver}-{device}-viking-start-{DATE}')

                # Skip
                page.locator('#vsb-go3d').click()
                page.wait_for_timeout(800)
                try:
                    wait_3d(page)
                except Exception as e:
                    rec(f'{tag}-viking-3d-load', False, str(e))
                else:
                    rec(f'{tag}-viking-3d-load', True)
                page.wait_for_timeout(1200)
                info2 = st_eval(page)
                lay2 = page.evaluate(overlap_js(), [])
                rec(f'{tag}-viking-skip-size', True, {'st': info2['st'], 'sum': info2['sum'][:250], 'cam': info2['cam'], 'fov_flag': info2['fov']})
                rec(f'{tag}-viking-3d-overlap', True, {
                    'pairs': [x for x in lay2['pairs'] if x['name'].startswith('sum-') or x['name'].startswith('pxbar-')],
                    'hit': lay2['hit'],
                    'orbit': lay2.get('orbit'), 'walk': lay2.get('walk'), 'save': lay2.get('glbout'),
                    'sum': lay2.get('sum'), 'pxbar': lay2.get('pxbar')
                })
                rec(f'{tag}-pdf-label', True, {'text': info2['pdfText'], 'title': info2['pdfTitle'], 'aria': info2['pdfAria']})
                rec(f'{tag}-viking-360-public', True, {'body': info2['bodyHas360'], 'est': info2['estHas360'], 'sum': info2['sumHas360']})
                shot(page, f'builder-{ver}-{device}-viking-3d-after-skip-{DATE}')

                # ---- Quonset: reload clean ----
                open_page(page, ver, w, h, touch)
                page.wait_for_timeout(400)
                pick_type(page, 'q')
                page.wait_for_timeout(700)
                qinfo = st_eval(page)
                qlay = page.evaluate(overlap_js(), [])
                rec(f'{tag}-quonset-start-text', True, {
                    'kick': qinfo['kick'], 'startsz': qinfo['startsz'],
                    'start': qinfo['start'][:400], 'st': qinfo['st']
                })
                rec(f'{tag}-quonset-start-overlap', True, {
                    'pairs': [x for x in qlay['pairs'] if 'go3d' in x['name'] or 'goguide' in x['name']],
                    'sum_hidden': (qlay.get('sum') or {}).get('hidden'),
                    'go3d': qlay.get('go3d'), 'goguide': qlay.get('goguide'),
                    'hit': {k: qlay['hit'][k] for k in ('go3d','goguide')}
                })
                shot(page, f'builder-{ver}-{device}-quonset-start-{DATE}')

                page.locator('#vsb-go3d').click()
                page.wait_for_timeout(800)
                try:
                    wait_3d(page)
                except Exception as e:
                    rec(f'{tag}-quonset-3d-load', False, str(e))
                else:
                    rec(f'{tag}-quonset-3d-load', True)
                page.wait_for_timeout(1200)
                q2 = st_eval(page)
                qlay2 = page.evaluate(overlap_js(), [])
                rec(f'{tag}-quonset-skip-size', True, {'st': q2['st'], 'sum': q2['sum'][:300], 'cam': q2['cam'], 'fov_flag': q2['fov']})
                rec(f'{tag}-quonset-3d-overlap', True, {
                    'pairs': [x for x in qlay2['pairs'] if x['name'].startswith('sum-') or x['name'].startswith('pxbar-')],
                    'hit': qlay2['hit'],
                    'orbit': qlay2.get('orbit'), 'walk': qlay2.get('walk'), 'save': qlay2.get('glbout')
                })
                shot(page, f'builder-{ver}-{device}-quonset-3d-after-skip-{DATE}')

                # Loft: back to start / guide, set widths 16 then 25 (desktop+phone but once per ver is enough; do both)
                # Use Guide me from home
                home = page.locator('#vsb-home, #vsb-home2').first
                if home.count():
                    try:
                        home.click(timeout=3000)
                    except Exception:
                        page.evaluate("() => { const b=document.getElementById('vsb-home')||document.getElementById('vsb-home2'); if(b)b.click(); }")
                page.wait_for_timeout(400)
                # if still picked, click guide
                if page.locator('#vsb-goguide').count():
                    try:
                        if page.locator('#vsb-goguide').is_visible():
                            page.locator('#vsb-goguide').click()
                    except Exception:
                        pass
                # ensure not full, show size pane
                page.evaluate("() => { const r=document.getElementById('vsb'); if(r){r.classList.add('picked');r.classList.remove('full');} }")
                # set width 16
                def set_width(val):
                    page.evaluate('''(w) => {
                        const el = document.getElementById('vsb-wid');
                        if (el) { el.value = w; el.dispatchEvent(new Event('input',{bubbles:true})); el.dispatchEvent(new Event('change',{bubbles:true})); }
                        const pre = document.querySelector('.preset[data-w="'+w+'"]');
                        if (pre) pre.click();
                    }''', val)
                    page.wait_for_timeout(400)
                set_width(16)
                loft16 = st_eval(page)
                rec(f'{tag}-loft-at-16', True, {'st': loft16['st'], 'loft': loft16['loft'], 'lohint': loft16['lohint']})
                if device == 'desktop':
                    shot(page, f'builder-{ver}-{device}-quonset-loft-16ft-{DATE}')
                set_width(25)
                loft25 = st_eval(page)
                rec(f'{tag}-loft-at-25', True, {'st': loft25['st'], 'loft': loft25['loft'], 'lohint': loft25['lohint']})
                if device == 'desktop':
                    shot(page, f'builder-{ver}-{device}-quonset-loft-25ft-{DATE}')

                # Enable entry tunnel if present, check $360 on public UI
                page.evaluate('''() => {
                  const btns = [...document.querySelectorAll('#vsb-entry button, #vsb-entry .opt, #vsb-qent button')];
                  const t = btns.find(b => /tunnel|viking arch|entry tunnel/i.test(b.innerText));
                  if (t) t.click();
                  const tog = document.querySelector('#vsb-tun, #vsb-qtun, input[id*="tun"]');
                  if (tog && tog.type==='checkbox' && !tog.checked) { tog.click(); }
                }''')
                page.wait_for_timeout(400)
                money = st_eval(page)
                rec(f'{tag}-360-after-entry', True, {
                    'body': money['bodyHas360'], 'est': money['estHas360'],
                    'sum': money['sumHas360'], 'entry': money['entryHas360'],
                    'entryText': page.evaluate("() => (document.getElementById('vsb-entry')||{}).innerText||''").strip()[:400]
                })

                # Quote form honeypot: go to quote tab
                page.evaluate("() => { const b=document.getElementById('vsb-cta')||document.getElementById('vsb-sumcta'); if(b)b.click(); }")
                page.wait_for_timeout(600)
                # scroll quote into view
                page.evaluate("() => { const f=document.getElementById('vsb-qform'); if(f)f.scrollIntoView({block:'center'}); }")
                page.wait_for_timeout(300)
                hp = st_eval(page)
                rec(f'{tag}-honeypot', True, {'qhp': hp['qhpStyle'], 'input': hp['qhinInfo']})
                shot(page, f'builder-{ver}-{device}-quote-form-{DATE}')

            except Exception as e:
                rec(f'{tag}-ERROR', False, str(e))
                try:
                    shot(page, f'builder-{ver}-{device}-ERROR-{DATE}')
                except Exception:
                    pass
            finally:
                ctx.close()

        browser.close()

    httpd.shutdown()
    out = ROOT / 'qa-results.json'
    out.write_text(json.dumps(results, indent=2))
    print('Wrote', out)
    print('checks', len(results['checks']), 'fails', sum(1 for v in results['checks'].values() if not v['ok']))

if __name__ == '__main__':
    run()
