import re, subprocess, sys, os, copy, html
from pptx import Presentation
from pptx.util import Emu
from lxml import etree
D = r'D:/RMIT/system-architecture/pps-provider-portal-master/documents/presentations/m1-progress-meeting'
L = sys.argv[1]
CH = r'C:/Program Files/Google/Chrome/Application/chrome.exe'
src = open(f'{D}/slides.html', encoding='utf-8').read()
secs = re.findall(r'<section.*?</section>', src, re.S)
steps = []
for s in secs:
    st = set(int(x) for x in re.findall(r'data-step="(\d+)"', s))
    if 'id="grid"' in s: st |= {1, 2}
    if 'id="loop"' in s: st |= set(range(1, 7))
    steps.append(sorted(st))
def shot(n, mode, out):
    if os.path.exists(out) and '--fresh' not in sys.argv: return
    subprocess.run([CH, '--headless=new', '--disable-gpu', '--hide-scrollbars', '--force-device-scale-factor=1',
        '--window-size=1920,1080', '--default-background-color=00000000', '--virtual-time-budget=3000',
        f'--screenshot={out}', f'file:///{D}/slides.html?render={n},{mode}'], capture_output=True)
for i, st in enumerate(steps, 1):
    shot(i, 'base', f'{L}/s{i:02d}_base.png')
    for k in st: shot(i, str(k), f'{L}/s{i:02d}_{k}.png')
    print(i, st, flush=True)
# notes from script.html
sc = open(f'{D}/script.html', encoding='utf-8').read()
cards = re.findall(r'<div class="card"><div class="head"><b>(\d+) · .*?</b>(.*?)</div></div>\s*(?=<div class="card"|<h2>|</main>)', sc, re.S)
notes = {}
for num, body in cards:
    t = re.sub(r'<span class="n">(.*?)</span>', r'\1  ', body)
    t = re.sub(r'<div class="q">', '\n', t); t = re.sub(r'</div>', '\n', t)
    t = html.unescape(re.sub(r'<[^>]+>', '', t))
    notes[int(num)] = '\n'.join(l.strip() for l in t.splitlines() if l.strip())
prs = Presentation(); prs.slide_width, prs.slide_height = Emu(12192000), Emu(6858000)
P = '{http://schemas.openxmlformats.org/presentationml/2006/main}'
def add_anim(slide, pics):
    if not pics: return
    ns = 'xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main"'
    cid = [3]
    def nid(): cid[0] += 1; return cid[0]
    pars = ''
    for sid in pics:
        a, b, c = nid(), nid(), nid()
        pars += f'''<p:par><p:cTn id="{a}" fill="hold"><p:stCondLst><p:cond delay="indefinite"/></p:stCondLst><p:childTnLst>
<p:par><p:cTn id="{b}" fill="hold"><p:stCondLst><p:cond delay="0"/></p:stCondLst><p:childTnLst>
<p:par><p:cTn id="{c}" presetID="10" presetClass="entr" presetSubtype="0" fill="hold" nodeType="clickEffect"><p:stCondLst><p:cond delay="0"/></p:stCondLst><p:childTnLst>
<p:set><p:cBhvr><p:cTn id="{nid()}" dur="1" fill="hold"><p:stCondLst><p:cond delay="0"/></p:stCondLst></p:cTn><p:tgtEl><p:spTgt spid="{sid}"/></p:tgtEl><p:attrNameLst><p:attrName>style.visibility</p:attrName></p:attrNameLst></p:cBhvr><p:to><p:strVal val="visible"/></p:to></p:set>
<p:animEffect transition="in" filter="fade"><p:cBhvr><p:cTn id="{nid()}" dur="400"/><p:tgtEl><p:spTgt spid="{sid}"/></p:tgtEl></p:cBhvr></p:animEffect>
</p:childTnLst></p:cTn></p:par></p:childTnLst></p:cTn></p:par></p:childTnLst></p:cTn></p:par>'''
    xml = f'''<p:timing {ns}><p:tnLst><p:par><p:cTn id="1" dur="indefinite" restart="never" nodeType="tmRoot"><p:childTnLst>
<p:seq concurrent="1" nextAc="seek"><p:cTn id="2" dur="indefinite" nodeType="mainSeq"><p:childTnLst>{pars}</p:childTnLst></p:cTn>
<p:prevCondLst><p:cond evt="onPrev" delay="0"><p:tgtEl><p:sldTgt/></p:tgtEl></p:cond></p:prevCondLst><p:nextCondLst><p:cond evt="onNext" delay="0"><p:tgtEl><p:sldTgt/></p:tgtEl></p:cond></p:nextCondLst></p:seq>
</p:childTnLst></p:cTn></p:par></p:tnLst></p:timing>'''
    slide._element.append(etree.fromstring(xml))
for i, st in enumerate(steps, 1):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    s.shapes.add_picture(f'{L}/s{i:02d}_base.png', 0, 0, prs.slide_width, prs.slide_height)
    ids = [s.shapes.add_picture(f'{L}/s{i:02d}_{k}.png', 0, 0, prs.slide_width, prs.slide_height).shape_id for k in st]
    add_anim(s, ids)
    if i in notes: s.notes_slide.notes_text_frame.text = notes[i]
prs.save(f'{D}/slides-image-layers.pptx'); print('saved', len(notes))
