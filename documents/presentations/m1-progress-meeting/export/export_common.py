import re, html
from lxml import etree
def notes_from_script(path):
    sc = open(path, encoding='utf-8').read()
    cards = re.findall(r'<div class="card"><div class="head"><b>(\d+) · .*?</b>(.*?)</div></div>\s*(?=<div class="card"|<h2>|</main>)', sc, re.S)
    out = {}
    for num, body in cards:
        t = re.sub(r'<span class="n">(.*?)</span>', r'\1  ', body)
        t = re.sub(r'<div class="q">', '\n', t); t = re.sub(r'</div>', '\n', t)
        t = html.unescape(re.sub(r'<[^>]+>', '', t))
        out[int(num)] = '\n'.join(l.strip() for l in t.splitlines() if l.strip())
    return out
def add_anim(slide, groups):
    """groups: list of lists of shape ids; each group appears on one click (fade)."""
    groups = [g for g in groups if g]
    if not groups: return
    cid = [2]
    def nid(): cid[0] += 1; return cid[0]
    def eff(sid, first):
        return f'''<p:par><p:cTn id="{nid()}" presetID="10" presetClass="entr" presetSubtype="0" fill="hold" nodeType="{'clickEffect' if first else 'withEffect'}"><p:stCondLst><p:cond delay="0"/></p:stCondLst><p:childTnLst>
<p:set><p:cBhvr><p:cTn id="{nid()}" dur="1" fill="hold"><p:stCondLst><p:cond delay="0"/></p:stCondLst></p:cTn><p:tgtEl><p:spTgt spid="{sid}"/></p:tgtEl><p:attrNameLst><p:attrName>style.visibility</p:attrName></p:attrNameLst></p:cBhvr><p:to><p:strVal val="visible"/></p:to></p:set>
<p:animEffect transition="in" filter="fade"><p:cBhvr><p:cTn id="{nid()}" dur="400"/><p:tgtEl><p:spTgt spid="{sid}"/></p:tgtEl></p:cBhvr></p:animEffect></p:childTnLst></p:cTn></p:par>'''
    pars = ''
    for g in groups:
        a, b = nid(), nid()
        inner = ''.join(eff(s, i == 0) for i, s in enumerate(g))
        pars += f'<p:par><p:cTn id="{a}" fill="hold"><p:stCondLst><p:cond delay="indefinite"/></p:stCondLst><p:childTnLst><p:par><p:cTn id="{b}" fill="hold"><p:stCondLst><p:cond delay="0"/></p:stCondLst><p:childTnLst>{inner}</p:childTnLst></p:cTn></p:par></p:childTnLst></p:cTn></p:par>'
    xml = f'''<p:timing xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main"><p:tnLst><p:par><p:cTn id="1" dur="indefinite" restart="never" nodeType="tmRoot"><p:childTnLst>
<p:seq concurrent="1" nextAc="seek"><p:cTn id="2" dur="indefinite" nodeType="mainSeq"><p:childTnLst>{pars}</p:childTnLst></p:cTn>
<p:prevCondLst><p:cond evt="onPrev" delay="0"><p:tgtEl><p:sldTgt/></p:tgtEl></p:cond></p:prevCondLst><p:nextCondLst><p:cond evt="onNext" delay="0"><p:tgtEl><p:sldTgt/></p:tgtEl></p:cond></p:nextCondLst></p:seq>
</p:childTnLst></p:cTn></p:par></p:tnLst></p:timing>'''
    slide._element.append(etree.fromstring(xml))
