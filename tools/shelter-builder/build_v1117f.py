#!/usr/bin/env python3
"""Build shelter-picker-embed-v1117f.html from v1117e with the Nov 25 fix list."""
import difflib, json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SRC_E = ROOT / 'shelter-picker-embed-v1117e.html'
OUT = ROOT / 'shelter-picker-embed-v1117f.html'
if not SRC_E.exists():
    raise SystemExit(
        'v1117e is not in this public repo. '
        'shelter-picker-embed-v1117f.html is already built.'
    )
OUT_TXT = ROOT / 'builder-v1117f.txt'

MARK = '%VSBX%'

def get_script(text, sid):
    m = re.search(r'<script type="text/plain" id="%s">(.*?)</script>' % re.escape(sid), text, re.S)
    if not m:
        raise SystemExit('missing script ' + sid)
    return m.group(1).replace('<%VSBX%', '<')

def patch(a, ops):
    a = a.split('\n')
    o, k = [], 0
    for p in ops:
        while k < p[0]:
            o.append(a[k]); k += 1
        o.extend(p[2])
        k = p[1]
    o.extend(a[k:])
    return '\n'.join(o)

def ops_from(a, b):
    a, b = a.split('\n'), b.split('\n')
    ops = [[i1, i2, b[j1:j2]] for t, i1, i2, j1, j2 in
           difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes() if t != 'equal']
    out, k = [], 0
    for i1, i2, l in ops:
        out += a[k:i1]; out += l; k = i2
    out += a[k:]
    assert '\n'.join(out) == '\n'.join(b), 'patch does not reproduce Quonset source'
    return ops

def esc(t):
    assert MARK not in t
    assert t.upper().count('</SCRIPT') == t.count('</script')
    return t.replace('</script', '<' + MARK + '/script').replace('<!--', '<' + MARK + '!--')

def sub_once(s, old, new, label):
    n = s.count(old)
    if n != 1:
        raise SystemExit('%s: expected 1 occurrence, found %d\nOLD START: %s' % (label, n, old[:180]))
    return s.replace(old, new, 1)

def sub_all_count(s, old, new, expected, label):
    n = s.count(old)
    if n != expected:
        raise SystemExit('%s: expected %d occurrences, found %d\nOLD: %s' % (label, expected, n, old[:180]))
    return s.replace(old, new)

# ---------- load v1117e ----------
raw = SRC_E.read_text()
V = get_script(raw, 'vsbx-src-v')
Q = patch(V, json.loads(get_script(raw, 'vsbx-src-q')))
# wrapper = everything except the two text/plain sources; we'll splice back

# ---------- CSS additions (Viking source, inherited by Quonset) ----------
CSS_ADD = (
    '#vsb .qhp{position:absolute;left:-9999px;width:1px;height:1px;overflow:hidden}'
    '#vsb:not(.picked) .sum{display:none!important}'
    '#vsb .viewer,#vsb .start{scroll-margin-top:76px}'
    '#vsb.full .viewer{height:calc(78vh - 110px);min-height:420px}'
    '#vsb.picked .app{padding-bottom:8px}'
)
# Insert before closing style in the inner builder
V = sub_once(V, '#vsb .start p.vs-roughnote{max-width:720px;margin:-8px 0 18px;font-size:15px}</style>',
             '#vsb .start p.vs-roughnote{max-width:720px;margin:-8px 0 18px;font-size:15px}' + CSS_ADD + '</style>',
             'css add')
Q = sub_once(Q, '#vsb .start p.vs-roughnote{max-width:720px;margin:-8px 0 18px;font-size:15px}</style>',
             '#vsb .start p.vs-roughnote{max-width:720px;margin:-8px 0 18px;font-size:15px}' + CSS_ADD + '</style>',
             'css add Q')

# ---------- PDF button rename (both) ----------
for name, src in [('V', V), ('Q', Q)]:
    src2 = src.replace('Download PDF Plan', 'Print / Save as PDF')
    if src2.count('Print / Save as PDF') < 3:
        raise SystemExit(name + ' PDF rename did not hit button title/aria/label')
    if 'Download PDF Plan' in src2:
        raise SystemExit(name + ' leftover Download PDF Plan')
    if name == 'V':
        V = src2
    else:
        Q = src2

# ---------- Viking start card: dynamic size span (keep Viking wording) ----------
V = sub_once(
    V,
    'See a full 12 &times; 40 ft model right away, or let us walk you through size, layout, SteelX and a rough estimate.',
    'See a full <span id="vsb-startsz">12 &times; 40</span> ft model right away, or let us walk you through size, layout, SteelX and a rough estimate.',
    'viking start size span')

# ---------- Viking go3d: scroll the bar into view so Orbit/Walk/Save are not covered ----------
V = sub_once(
    V,
    "$('go3d').onclick=function(){st.l=40;st.w=12;st.s=2;st.t=st.t||6;update();pick(true);root.querySelector('.viewer').scrollIntoView({behavior:'smooth',block:'start'})};",
    "$('go3d').onclick=function(){st.l=40;st.w=12;st.s=2;st.t=st.t||6;update();pick(true);(document.getElementById('vsbx-bar')||root).scrollIntoView({behavior:'smooth',block:'start'})};",
    'viking go3d scroll')

V = sub_once(
    V,
    "$('view3d').onclick=function(){pick(true);root.querySelector('.viewer').scrollIntoView({behavior:'smooth',block:'start'})};",
    "$('view3d').onclick=function(){pick(true);(document.getElementById('vsbx-bar')||root).scrollIntoView({behavior:'smooth',block:'start'})};",
    'viking view3d scroll')

# ---------- sync start size in update() - add a small hook near start of update or after it is defined ----------
# Find `function update` body start and prepend startsz sync. Safer: add just after function update(...){ 
# In V, update is at a known pattern.
# I'll add a helper call at the beginning of update().
def hook_update(src, label):
    # function update(){ or function update(x){
    m = re.search(r'function update\([^)]*\)\{', src)
    if not m:
        raise SystemExit(label + ' no function update')
    insert = m.group() + 'var _ss=$("startsz");if(_ss)_ss.innerHTML=st.w+" &times; "+st.l;'
    return src[:m.start()] + insert + src[m.end():]

V = hook_update(V, 'V')
Q = hook_update(Q, 'Q')

# ---------- Camera: slightly wider default on viewports under 600px (both) ----------
CAM_OLD = "var cam=new T.PerspectiveCamera(45,1,0.1,800);window.vsbSetCam=function(a){cam.position.set(a[0],a[1],a[2]);oc.target.set(a[3],a[4],a[5]);oc.update()};window.vsbCam=function(){return{p:cam.position.toArray().map(function(v){return +v.toFixed(2)}),d:+cam.position.distanceTo(oc.target).toFixed(2)}};cam.position.set(-4,3,-44);var oc=new OC(cam,R.domElement);oc.enableDamping=true;oc.touches={ONE:T.TOUCH.ROTATE,TWO:T.TOUCH.DOLLY_PAN};oc.enablePan=true;oc.dampingFactor=.08;oc.maxPolarAngle=Math.PI*0.49;oc.minDistance=6;oc.maxDistance=160;oc.target.set(0,4,20);"
# Need exact string from file - maxPolarAngle might be 0.49 vs truncated
# Let me read exact from V
cam_line = None
for line in V.split('\n'):
    if 'new T.PerspectiveCamera(45,1,0.1,800)' in line:
        cam_line = line
        break
if not cam_line:
    raise SystemExit('camera line missing in V')

if cam_line != Q.split('\n')[[i for i,l in enumerate(Q.split('\n')) if 'new T.PerspectiveCamera(45,1,0.1,800)' in l][0]]:
    # allow if identical besides being in Q at different line; compare content
    qcam = [l for l in Q.split('\n') if 'new T.PerspectiveCamera(45,1,0.1,800)' in l][0]
    if qcam != cam_line:
        raise SystemExit('V and Q camera lines differ\nV: %s\nQ: %s' % (cam_line[:200], qcam[:200]))

# Insert PHONE fov + farther default camera around the existing statement.
# Replace the PerspectiveCamera constructor and initial position/target.
CAM_NEW = cam_line.replace(
    'var cam=new T.PerspectiveCamera(45,1,0.1,800);',
    "var PHONECAM=window.matchMedia&&matchMedia('(max-width:599.98px)').matches;var cam=new T.PerspectiveCamera(PHONECAM?56:45,1,0.1,800);window.vsbPhoneCam=!!PHONECAM;"
).replace(
    'cam.position.set(-4,3,-44);',
    'cam.position.set(PHONECAM?-5: -4,PHONECAM?4:3,PHONECAM?-56:-44);'.replace('PHONECAM?-5: -4','PHONECAM?-5:-4')
).replace(
    'oc.target.set(0,4,20);',
    'oc.target.set(PHONECAM?3:0,PHONECAM?4.5:4,PHONECAM?-4:20);'
)
# Wait, I shouldn't change the initial target to VIEWS[0] in a sloppy way if it affects first frame only.
# Safer: keep target, only fov + pull camera back along its existing vector.
# Revert target/position to a cleaner formula.

# Let's do a clean replacement instead of the messy one above.
# Re-read cam_line and do a precise substitution.
assert 'new T.PerspectiveCamera(45,1,0.1,800)' in cam_line
assert 'cam.position.set(-4,3,-44)' in cam_line
assert 'oc.target.set(0,4,20)' in cam_line

CAM_NEW = cam_line.replace(
    'var cam=new T.PerspectiveCamera(45,1,0.1,800);',
    "var PHONECAM=window.matchMedia&&matchMedia('(max-width:599.98px)').matches;var cam=new T.PerspectiveCamera(PHONECAM?56:45,1,0.1,800);window.vsbPhoneCam=!!PHONECAM;"
)
# Pull default camera ~28% farther from its look-at on phones, after oc is created.
# The initial set is (-4,3,-44) looking at (0,4,20). Then VIEWS[0] flies to [-4,3,-44,3,4.5,-4].
# I'll also patch VIEWS[0] below.
# For initial position, pull back:
# Don't change target here. Change only position farther along the same axis for phones:
# From (-4,3,-44) to target (0,4,20): vector = (-4, -1, -64). Farther: scale from target.
# That's a big change of z. Simpler: z: -44 -> -58 on phone, y a bit higher.
CAM_NEW = CAM_NEW.replace(
    'cam.position.set(-4,3,-44);',
    'cam.position.set(PHONECAM?-5:-4,PHONECAM?5:-3,PHONECAM?-58:-44);'
)
# typo check: PHONECAM?5:-3 should be PHONECAM?5:3
CAM_NEW = CAM_NEW.replace('PHONECAM?5:-3', 'PHONECAM?5:3')

V = sub_once(V, cam_line, CAM_NEW, 'V camera')
Q = sub_once(Q, cam_line, CAM_NEW, 'Q camera')

# Widen VIEWS[0] on phones (default finished-shelter view)
VIEWS_OLD = 'var VIEWS={1:[16,6,-9,0,0,10],2:[24,14,-16,0,4,0.5],3:[26,16,-18,0,4,0.5],4:[-13,8,-19,0,4,0],5:[26,16,-18,0,4,0.5],6:[-24,14,-22,0,4,0.3],7:[0,8,-3,0,0,0.6],8:[-17,9,-24,0,3,-3],9:[-34,24,-36,0,3,0.35],0:[-4,3,-44,3,4.5,-4]};'
VIEWS_NEW = VIEWS_OLD[:-1] + ";if(typeof PHONECAM!=='undefined'&&PHONECAM)VIEWS[0]=[-5,5,-58,3,4.5,-4];"
# VIEWS_OLD ends with '};'  so [:-1] drops ';' leaving '}' then we add ;if...
# Actually VIEWS_OLD ends with '};'  - [:-1] is '}'  wait: '};' [:-1] = '}'  no:
# '};' last char is ';', [:-1] = '}'
# Then + ";if..." => '};if...'  GOOD if I do VIEWS_OLD[:-1] which is '...' + '}'  hmm
# VIEWS_OLD = '...0:[-4,3,-44,3,4.5,-4]};'
# [:-1] = '...0:[-4,3,-44,3,4.5,-4]}'
# + ";if..." = '...0:[-4,3,-44,3,4.5,-4]};if...'
assert VIEWS_OLD in V and VIEWS_OLD in Q
V = V.replace(VIEWS_OLD, VIEWS_NEW)
Q = Q.replace(VIEWS_OLD, VIEWS_NEW)

# ---------- Quonset-specific ----------
# Start card wording + dynamic size
Q_START_OLD = '<div class="start" id="vsb-start"><div class="si"><div class="kick">Viking Shelters &middot; Tunnel Builder</div><h2>Design your Quonset hut shelter</h2><p>See a full 20 &times; 40 ft model right away, or let us walk you through size, layout, SteelX and a rough estimate.</p><p class="vs-roughnote">Rough estimates only. This 3D model shows how a Viking Shelter goes together and roughly what it takes. It is not an exact quote or engineered plan. Final numbers come after a site review and engineering. Contact us for pricing.</p><div class="sb"><button class="btn pri xl" type="button" id="vsb-go3d">Skip to the 3D model</button><button class="btn xl ghost2" type="button" id="vsb-goguide">Guide me step by step</button></div></div></div>'
Q_START_NEW = '<div class="start" id="vsb-start"><div class="si"><div class="kick">Quonset hut</div><h2>Design your Quonset hut shelter</h2><p>See a full <span id="vsb-startsz">20 &times; 40</span> ft model right away, or let us walk you through size, layout, SteelX and a rough estimate.</p><p class="vs-roughnote">Rough estimates only. This 3D model shows how a Quonset hut goes together and roughly what it takes. It is not an exact quote or engineered plan. Final numbers come after a site review and engineering. Contact us for pricing.</p><div class="sb"><button class="btn pri xl" type="button" id="vsb-go3d">Skip to the 3D model</button><button class="btn xl ghost2" type="button" id="vsb-goguide">Guide me step by step</button></div></div></div>'
Q = sub_once(Q, Q_START_OLD, Q_START_NEW, 'quonset start card')

# Brand subtitle
Q = sub_once(Q, '<div><b>VIKING SHELTERS</b><span>Arched Tunnel Shelter Builder</span></div></div>',
             '<div><b>VIKING SHELTERS</b><span>Quonset Hut Builder</span></div></div>',
             'quonset brand')

# go3d: keep valid selected size, else default 20x40; never 12; min width 16
# Current e line:
Q_GO_OLD = None
for line in Q.split('\n'):
    if "$('go3d').onclick=function()" in line:
        Q_GO_OLD = line
        break
if not Q_GO_OLD:
    raise SystemExit('Q go3d missing')
# Replace the whole onclick assignment (the line may also have only that statement)
if "st.w=20" not in Q_GO_OLD and "st.w=12" not in Q_GO_OLD:
    raise SystemExit('unexpected go3d: ' + Q_GO_OLD)
Q_GO_NEW = "$('go3d').onclick=function(){if(!(st.w>=16&&st.w<=30))st.w=20;if(!(st.l>=12&&st.l<=200))st.l=40;st.s=2;st.t=st.t||6;update();pick(true);(document.getElementById('vsbx-bar')||root).scrollIntoView({behavior:'smooth',block:'start'})};"
# If the line is exactly the onclick plus maybe nothing else
if Q_GO_OLD.strip().startswith("$('go3d').onclick"):
    Q = sub_once(Q, Q_GO_OLD, Q_GO_NEW if Q_GO_OLD.endswith('\n') else Q_GO_NEW, 'Q go3d')
    # sub_once on line without newline - the line in file doesn't include \n when we got it from split
    # We used Q_GO_OLD from split so it's without \n. Q_GO_NEW has no extra. Good if old line equals Q_GO_OLD exactly as a line.
else:
    raise SystemExit('go3d line has extra content: ' + Q_GO_OLD)

# view3d already patched via V then... WAIT. view3d was patched in V, then Q was already extracted BEFORE I patched V's view3d...
# No: I extracted Q at the start from original V+ops, then patched V and Q in parallel for CSS, PDF, etc.
# I patched view3d only in V, not Q! Need to patch Q view3d too.
if "$('view3d').onclick=function(){pick(true);root.querySelector('.viewer').scrollIntoView({behavior:'smooth',block:'start'})};" in Q:
    Q = sub_once(Q, "$('view3d').onclick=function(){pick(true);root.querySelector('.viewer').scrollIntoView({behavior:'smooth',block:'start'})};",
                 "$('view3d').onclick=function(){pick(true);(document.getElementById('vsbx-bar')||root).scrollIntoView({behavior:'smooth',block:'start'})};",
                 'Q view3d')
elif "$('view3d').onclick=function(){pick(true);(document.getElementById('vsbx-bar')||root).scrollIntoView({behavior:'smooth',block:'start'})};" in Q:
    pass
else:
    raise SystemExit('Q view3d not found')

# $360 removal from public UI
Q = sub_once(Q,
    'from an arched door in the hut end wall out to your chosen door at a rounded hobbit-style mouth. Arches are $360 each plus shipping.',
    'from an arched door in the hut end wall out to your chosen door at a rounded hobbit-style mouth. Contact us for pricing.',
    'entry hint 360')

Q = sub_once(Q,
    "c.ent.l+' ft long, 12 ft wide, about 9 ft at the peak &middot; arches $360 each plus shipping ($'+fmt(c.ent.n*ARCHP)+' plus shipping) &middot; roofing",
    "c.ent.l+' ft long, 12 ft wide, about 9 ft at the peak &middot; Contact us for pricing &middot; roofing",
    'est panel 360')

Q = sub_once(Q,
    "(c.ent?[['Viking arch entry',c.ent.l+' ft, '+c.ent.n+' arches'],['Entry arches','$'+fmt(c.ent.n*ARCHP)+' plus shipping']]:[])",
    "(c.ent?[['Viking arch entry',c.ent.l+' ft, '+c.ent.n+' arches']]:[])",
    'sum bar 360')

Q = sub_once(Q,
    "c.ent.n+' arches at 2 ft on center, $360 each plus shipping ($'+fmt(c.ent.n*ARCHP)+' plus shipping). Roofing",
    "c.ent.n+' arches at 2 ft on center. Contact us for pricing. Roofing",
    'print plan 360')

# Start-card wording is already fixed. Also use Quonset wording on the other
# on-page rough-estimate notes so the public Quonset UI does not say "Viking Shelter".
Q = Q.replace(
    "This 3D model shows how a Viking Shelter goes together and roughly what it takes.",
    "This 3D model shows how a Quonset hut goes together and roughly what it takes.")
if Q.count("how a Viking Shelter goes together") != 0:
    raise SystemExit("leftover how a Viking Shelter in Q: %d" % Q.count("how a Viking Shelter goes together"))
if "how a Quonset hut goes together" not in Q:
    raise SystemExit("Quonset wording missing after replace")

# Leave plan() archPrice and quote email body intact.
# Confirm leftover public $360
public_360 = []
for i, line in enumerate(Q.split('\n'), 1):
    if '$360' in line or '360 each' in line:
        # classify
        if 'function plan(' in line or 'archPrice' in line:
            kind = 'plan-json (keep)'
        elif "var body=" in line or 'Quote request' in line:
            kind = 'quote-email (keep)'
        elif 'ARCHP=360' in line:
            kind = 'constant (keep)'
        else:
            kind = 'CHECK'
        public_360.append((i, kind, line[:200]))

# ---------- Loft: confirm 25 ft (already in e); fix any leftover 20 ft loft text ----------
# Don't change "20 x 40" presets. Only loft help if any says 20 ft and up.
loft_20 = [ (i,l[:200]) for i,l in enumerate(Q.split('\n'),1) if re.search(r'loft.*20 ft|20 ft and (up|wider)', l, re.I) ]
# leave report for later

# ---------- Wrapper edits ----------
# Split raw into head (comment+picker css+html), src-v, src-q, tail js
m_v = re.search(r'<script type="text/plain" id="vsbx-src-v">.*?</script>', raw, re.S)
m_q = re.search(r'<script type="text/plain" id="vsbx-src-q">.*?</script>', raw, re.S)
if not m_v or not m_q or m_v.end() > m_q.start():
    raise SystemExit('unexpected wrapper structure')
head = raw[:m_v.start()]
tail = raw[m_q.end():]

# version comment
old_cmt = head.split('\n', 1)[0]
new_cmt = '<!-- Builder v1117f (from v1117e): Quonset Skip keeps 20x40 (min width 16, never 12); honeypot .qhp off-screen; start-card estimate bar hidden so Skip/Guide stay clear; desktop Orbit/Walk/Save not covered by the top bar; Quonset start card says Quonset and shows the selected size; loft stays gated at 25 ft; PDF button renamed Print / Save as PDF; slightly wider default camera on phones under 600px; "still under development" softened to "New: design tool"; $360 arch price only in the quote email, not on the public page. Earlier: v1117e Viking arch entry on Quonset; v1117d escape shaft; v1117c Loft on 25 ft and wider; logo palette. Paste the whole file into ONE Squarespace Code Block. Quote requests go to YOUR_EMAIL@example.com. -->'
if not old_cmt.startswith('<!-- Builder v1117e'):
    raise SystemExit('unexpected header: ' + old_cmt[:80])
head = new_cmt + '\n' + head.split('\n', 1)[1]

head = sub_once(head,
    'This 3D builder is still under development.',
    'New: design tool.',
    'dev note')

# help dictionary in wrapper (and possibly inner - inner may not have this key in a standalone dict)
# Wrapper tail
if "'vsb-pdf':['Download PDF plan'" in tail:
    tail = sub_once(tail, "'vsb-pdf':['Download PDF plan','Downloads a printable PDF of your design. Numbers in it are rough estimates.']",
                    "'vsb-pdf':['Print / Save as PDF','Opens the print dialog so you can print or save a PDF of your design. Numbers in it are rough estimates.']",
                    'wrapper help pdf')
# Inner sources may have the same help dict (picker decorate is wrapper-only; inner might too)
for name in ('V', 'Q'):
    src = V if name == 'V' else Q
    if "'vsb-pdf':['Download PDF plan'" in src:
        src = src.replace("'vsb-pdf':['Download PDF plan','Downloads a printable PDF of your design. Numbers in it are rough estimates.']",
                          "'vsb-pdf':['Print / Save as PDF','Opens the print dialog so you can print or save a PDF of your design. Numbers in it are rough estimates.']")
        if name == 'V':
            V = src
        else:
            Q = src

# Wrapper CSS: scroll-margin already in inner; also hide nothing else.
# Soften vsx-dev style remains.

# ---------- Rebuild patches and file ----------
ops = ops_from(V, Q)
src_v = '<script type="text/plain" id="vsbx-src-v">' + esc(V) + '</script>'
src_q = '<script type="text/plain" id="vsbx-src-q">' + json.dumps(ops, separators=(',', ':')) + '</script>'
out = head + src_v + '\n' + src_q + tail

# ASCII check (v1116c constraint). Allow existing non-ascii if e already had it.
def is_ascii(s):
    return all(ord(c) < 128 for c in s)

if not is_ascii(out):
    # Compare with e
    e_non = sorted({c for c in raw if ord(c) >= 128})
    o_non = sorted({c for c in out if ord(c) >= 128})
    new_non = [c for c in o_non if c not in e_non]
    if new_non:
        raise SystemExit('introduced non-ASCII: ' + repr(new_non))
    print('NOTE: file contains pre-existing non-ASCII from v1117e:', [hex(ord(c)) for c in e_non])

# Size
print('v1117e bytes', len(raw), 'lines', raw.count('\n')+1)
print('v1117f bytes', len(out), 'lines', out.count('\n')+1)
print('delta bytes', len(out)-len(raw))
print('Quonset ops', len(ops))

# Verify extract+patch equals Q
V2 = get_script(out, 'vsbx-src-v')
Q2 = patch(V2, json.loads(get_script(out, 'vsbx-src-q')))
assert V2 == V, 'V roundtrip failed'
assert Q2 == Q, 'Q roundtrip failed'
print('roundtrip OK')

# Sanity searches
def hits(label, src, pats):
    print('---', label, '---')
    for p in pats:
        print(' ', p, '->', len(re.findall(p, src)))

hits('VIKING', V, [
    r"st\.w=12", r"Print / Save as PDF", r"PHONECAM", r"vsb-startsz",
    r"still under development", r"qhp\{position:absolute", r":not\(\.picked\) \.sum",
])
hits('QUONSET', Q, [
    r"st\.w=12", r"st\.w=20", r"if\(!\(st\.w>=16", r"Quonset hut", r"Tunnel Builder",
    r"how a Viking Shelter", r"how a Quonset hut", r"LOFT_MINW=25",
    r"\$360 each", r"archPrice", r"Print / Save as PDF", r"vsb-startsz",
])

print('360 lines in Q:')
for i, kind, s in public_360:
    print(' ', i, kind, s)

print('loft 20 leftovers:', loft_20)

OUT.write_text(out)
OUT_TXT.write_text(out)
(ROOT/'src'/'v1117f-viking.html').write_text(V)
(ROOT/'src'/'v1117f-quonset.html').write_text(Q)
print('Wrote', OUT)
print('Wrote', OUT_TXT)
