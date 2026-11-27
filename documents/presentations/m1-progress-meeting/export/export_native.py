import re, html, math, sys
sys.path.insert(0, sys.argv[1])
from export_common import notes_from_script, add_anim
from pptx import Presentation
from pptx.util import Emu, Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE, MSO_CONNECTOR
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.oxml.ns import qn
S = sys.argv[1]
D = r'D:/RMIT/system-architecture/pps-provider-portal-master/documents/presentations/m1-progress-meeting'
A = D + '/assets'
BG, SURF, LINE, TXT, MUTED, ACC = '0B1E3F', '132B55', '3B5A92', 'FFFFFF', 'C9D6EE', 'FF3355'
FONT = 'Inter'
px = lambda v: Emu(int(v * 6350))
prs = Presentation(); prs.slide_width, prs.slide_height = px(1920), px(1080)
rgb = lambda h: RGBColor.from_string(h)
class Slide:
    def __init__(s):
        s.s = prs.slides.add_slide(prs.slide_layouts[6]); s.anim = []
        f = s.s.background.fill; f.solid(); f.fore_color.rgb = rgb(BG)
    def reg(s, shp, step):
        if step: s.anim.append((step, shp.shape_id))
        return shp
    def text(s, x, y, w, h, t, size, color=TXT, bold=True, align='l', step=0, anchor='t', spacing=None):
        tb = s.s.shapes.add_textbox(px(x), px(y), px(w), px(h)); tf = tb.text_frame; tf.word_wrap = True
        tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
        tf.vertical_anchor = {'t': MSO_ANCHOR.TOP, 'm': MSO_ANCHOR.MIDDLE}[anchor]
        for i, line in enumerate(t.split('\n')):
            p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
            p.alignment = {'l': PP_ALIGN.LEFT, 'c': PP_ALIGN.CENTER}[align]
            r = p.add_run(); r.text = line; f = r.font
            f.size = Pt(size * 0.5); f.bold = bold; f.name = FONT; f.color.rgb = rgb(color)
        return s.reg(tb, step)
    def box(s, x, y, w, h, fill, t='', size=30, color=TXT, line=None, lw=3, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=20, step=0, bold=True, dash=False):
        sh = s.s.shapes.add_shape(shape, px(x), px(y), px(w), px(h))
        if fill: sh.fill.solid(); sh.fill.fore_color.rgb = rgb(fill)
        else: sh.fill.background()
        if line: sh.line.color.rgb = rgb(line); sh.line.width = px(lw)
        else: sh.line.fill.background()
        if dash: sh.line.dash_style = 4
        if shape == MSO_SHAPE.ROUNDED_RECTANGLE: sh.adjustments[0] = min(0.5, radius / min(w, h))
        sh.shadow.inherit = False
        tf = sh.text_frame; tf.margin_left = tf.margin_right = px(8); tf.word_wrap = True
        tf.vertical_anchor = MSO_ANCHOR.MIDDLE
        for i, ln in enumerate(t.split('\n') if t else []):
            p = tf.paragraphs[0] if i == 0 else tf.add_paragraph(); p.alignment = PP_ALIGN.CENTER
            r = p.add_run(); r.text = ln; f = r.font; f.size = Pt(size * 0.5); f.bold = bold; f.name = FONT; f.color.rgb = rgb(color)
        return s.reg(sh, step)
    def circle(s, cx, cy, r, fill, t='', size=30, color=TXT, step=0, sub=None):
        sh = s.box(cx - r, cy - r, 2 * r, 2 * r, fill, t, size, color, shape=MSO_SHAPE.OVAL, step=step)
        if sub:
            p = sh.text_frame.add_paragraph(); p.alignment = PP_ALIGN.CENTER
            rr = p.add_run(); rr.text = sub; rr.font.size = Pt(19 * .5); rr.font.name = FONT; rr.font.color.rgb = rgb(color)
        return sh
    def line(s, pts, color='FFFFFF', w=5, step=0, dash=False):
        out = []
        for (x1, y1), (x2, y2) in zip(pts, pts[1:]):
            c = s.s.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, px(x1), px(y1), px(x2), px(y2))
            c.line.color.rgb = rgb(color); c.line.width = px(w)
            if dash: c.line.dash_style = 4
            out.append(s.reg(c, step))
        return out
    def pic(s, path, x, y, w=None, h=None, step=0):
        return s.reg(s.s.shapes.add_picture(path, px(x), px(y), px(w) if w else None, px(h) if h else None), step)
    def fit_pic(s, path, x, y, w, h, step=0, card=True, pad=20):
        from PIL import Image
        iw, ih = Image.open(path).size; k = min((w - 2 * pad) / iw, (h - 2 * pad) / ih); pw, ph = iw * k, ih * k
        cx, cy = x + (w - pw - 2 * pad) / 2, y + (h - ph - 2 * pad) / 2
        if card: s.box(cx, cy, pw + 2 * pad, ph + 2 * pad, 'FFFFFF', radius=20, step=step)
        return s.pic(path, cx + pad, cy + pad, pw, ph, step=step)
    def logo(s):
        s.box(1770, 36, 102, 58, 'FFFFFF', radius=10); s.pic(A + '/rmit-logo.png', 1776, 41, 90, 48)
    def chrome(s, sec=None, title=None):
        s.logo()
        if sec:
            s.text(120, 44, 900, 30, f'{sec[0]}  ', 20, ACC)
            s.text(160, 44, 900, 30, sec[1].upper(), 20, MUTED)
        if title: s.text(120, 90, 1600, 80, title, 56)
SEC = {'01': 'Progress & teamwork', '02': 'Clarifying the brief', '03': 'Workflow & agents', '04': 'Design in progress'}
def content(sec, title):
    sl = Slide(); sl.chrome((sec, SEC[sec]), title); return sl
def section(num, title, pill=None):
    sl = Slide(); sl.logo()
    sl.text(120, 280, 1000, 230, num, 220, ACC, step=1); sl.text(120, 520, 1700, 120, title, 96, step=1)
    if pill: sl.box(120, 680, 620, 64, 'F4C542', pill, 28, BG, radius=32, step=2)
    return sl
slides = []
# 1 title
sl = Slide(); sl.box(120, 230, 380, 150, 'FFFFFF', radius=16, step=1); sl.pic(A + '/rmit-logo.png', 134, 244, 267, 150 - 28, step=1)
sl.text(120, 444, 1700, 40, 'EEET2582 SYSTEM ARCHITECTURE · MILESTONE 1', 26, ACC, step=1)
sl.text(120, 500, 1700, 110, 'Provider Portal', 96, step=1); sl.text(120, 600, 1700, 110, 'Progress Meeting', 96, MUTED, bold=False, step=1)
sl.text(120, 770, 1700, 50, 'Squad 9 · Team 17 · Week 5', 32, MUTED, bold=False, step=2); slides.append(sl)
# 2 agenda
sl = Slide(); sl.chrome(None, 'Agenda')
items = [('01', 'Progress & teamwork', 'Roadmap · board · rhythm · Git'), ('02', 'Clarifying the brief', 'Questions to the lecturer · forum · Teams'), ('03', 'Workflow & agents', 'Repo layout · AGENTS.md · generated diagrams'), ('04', 'Design in progress', 'Optional · working drafts'), ('05', 'QnA', '')]
for i, (n, t, sub) in enumerate(items):
    y = 240 + i * 147
    sl.box(310, y, 1300, 128, SURF, line=LINE, lw=1, step=i + 1)
    sl.text(350, y + 24, 120, 80, n, 64, ACC, step=i + 1)
    sl.text(480, y + (22 if sub else 38), 1100, 60, t, 44, step=i + 1)
    if sub: sl.text(480, y + 80, 1100, 40, sub, 24, MUTED, bold=False, step=i + 1)
slides.append(sl)
slides.append(section('01', 'Progress & teamwork'))
# 4 team
sl = content('01', 'The team')
for i, (ini, name, role) in enumerate([('B', 'Luong Chi Bach', 'Data model · Review'), ('M', 'Tran Nhat Minh', 'Storage · Messaging · Backend C4'), ('H', 'Tran Dinh Hai', 'Edge · Frontend · Deployment')]):
    x = 222 + i * 516
    sl.box(x, 300, 420, 520, SURF, line=LINE, lw=1, step=i + 1)
    sl.circle(x + 210, 430, 90, '1A3A70', ini, 64, step=i + 1)
    sl.text(x, 560, 420, 50, name, 34, align='c', step=i + 1)
    sl.text(x + 20, 620, 380, 80, role, 24, MUTED, bold=False, align='c', step=i + 1)
slides.append(sl)
# 5 roadmap
sl = content('01', 'Milestone 1 roadmap'); oy = 300
sl.line([(200, oy + 260), (1720, oy + 260)], LINE, 10, step=1)
sl.line([(200, oy + 260), (880, oy + 260)], ACC, 10, step=3)
for cx, d, l, c, st in [(240, '22 Nov', 'Sprint 1', '2ECC71', 1), (740, '29 Nov', 'Sprint 2', '4EA1FF', 2), (1220, '01 Dec', 'Diagram freeze', 'F4C542', 2), (1680, '04 Dec', 'Submit', ACC, 2)]:
    sl.circle(cx, oy + 260, 26, c, step=st); sl.text(cx - 150, oy + 160, 300, 50, d, 34, align='c', step=st); sl.text(cx - 150, oy + 310, 300, 40, l, 26, MUTED, False, 'c', step=st)
sl.box(810, oy + 350, 140, 52, ACC, 'Today', 26, radius=26, step=4); slides.append(sl)
# 6 grid
sl = content('01', 'Design progress: D01 to D18'); ok = [2]; wip = [1, 3, 4, 5, 6, 7, 8, 9, 10, 12, 13]
for i in range(1, 19):
    c = '2ECC71' if i in ok else 'F4C542' if i in wip else '6B7FA6'; col, row = (i - 1) % 9, (i - 1) // 9
    sl.box(210 + col * 166, 230 + row * 230, 146, 200, c, f'D{i:02d}', 40, BG if c != '6B7FA6' else TXT, step=row + 1)
for j, (t, c, tc) in enumerate([('Approved', '2ECC71', BG), ('Drafted, in review', 'F4C542', BG), ('Next', '6B7FA6', TXT)]):
    sl.box(520 + j * 330, 760, 300, 56, c, t, 22, tc, radius=28, step=3)
slides.append(sl)
# 7 github
sl = content('01', 'Every task lives on GitHub Project')
sl.fit_pic(A + '/photos/p1-github-project-board.png', 120, 230, 1100, 560, step=1, card=False, pad=0)
sl.fit_pic(A + '/photos/p1b-github-project-table.png', 420, 530, 940, 420, step=2, card=False, pad=0)
sl.text(1500, 380, 380, 150, '78', 140, step=3); sl.text(1500, 530, 380, 40, 'issues tracked', 28, MUTED, False, step=3)
sl.text(1500, 640, 380, 150, '11', 140, '2ECC71', step=4); sl.text(1500, 790, 380, 40, 'pull requests', 28, MUTED, False, step=4)
slides.append(sl)
# 8 rhythm
sl = content('01', 'Our weekly rhythm'); cx, cy, r = 420, 600, 230
ring = sl.circle(cx, cy, r, None, step=4); ring.line.color.rgb = rgb(LINE); ring.line.width = px(6)
for (dx, dy, t, c, st) in [(0, -1, 'Planning', '4EA1FF', 1), (1, 0, 'Stand-up', '1BA98F', 2), (0, 1, 'PR review', '8B6CF0', 3), (-1, 0, 'Retro', 'E60028', 4)]:
    sl.circle(cx + dx * r, cy + dy * r, 84, c, t, 28, step=st)
sl.text(cx - 150, cy - 25, 300, 50, '1 week', 40, MUTED, align='c', step=1)
sl.fit_pic(A + '/photos/p2-standup-documentation.png', 860, 260, 940, 680, step=2, card=False, pad=0); slides.append(sl)
# 9 git
sl = content('01', 'Nothing reaches main without review'); k = 1.6; ox, oy = 240, 130
P = lambda x, y: (ox + x * k, oy + y * k)
sl.line([P(60, 440), P(840, 440)], '2ECC71', 14, step=1); sl.text(*P(60, 455), 200, 50, 'main', 40, '2ECC71', step=1)
sl.line([P(140, 440), P(220, 200), P(560, 200)], '4EA1FF', 10, step=2); sl.text(*P(280, 140), 600, 50, 'feature/<name>/D10', 40, step=2)
for x in (340, 440, 540): sl.circle(*P(x, 200), 24, '4EA1FF', step=2)
sl.box(*P(590, 160), 140 * k, 80 * k, '8B6CF0', 'PR', 44, step=3)
sl.line([P(730, 200), P(820, 440)], '8B6CF0', 10, step=4); sl.circle(*P(820, 440), 34, '2ECC71', step=4)
sl.text(*P(560, 280), 400, 50, 'review + approve', 38, MUTED, False, step=4); slides.append(sl)
# 10 squad
sl = content('01', 'Working across the squad'); ox, oy = 160, 280
sl.text(ox, oy, 1600, 40, 'Teams meetings · Squad chat · Team chat', 28, MUTED, False, 'c', step=4)
sl.box(ox + 80, oy + 200, 360, 200, '1F5FA8', 'Provider\nPortal', 40, step=1); sl.box(ox + 1160, oy + 200, 360, 200, '6E3A8A', 'Customer\nPortal', 40, step=1)
sl.line([(ox + 440, oy + 300), (ox + 1160, oy + 300)], 'FFFFFF', 5, step=2)
sl.box(ox + 620, oy + 250, 360, 100, BG, 'Contract · PR #3', 30, line='FFFFFF', radius=50, step=2)
sl.box(ox + 620, oy + 490, 360, 110, '8A7209', 'Shared PMS', 36, step=3)
sl.line([(ox + 260, oy + 400), (ox + 260, oy + 545), (ox + 620, oy + 545)], 'F4C542', 5, step=3)
sl.line([(ox + 1340, oy + 400), (ox + 1340, oy + 545), (ox + 980, oy + 545)], 'F4C542', 5, step=3); slides.append(sl)
slides.append(section('02', 'Clarifying the brief'))
# 12 process
sl = content('02', 'How we clarify the brief'); ox, oy = 120, 330
for i, (t, sub, c) in enumerate([('Spot', 'ambiguity in SRS', '1F5FA8'), ('Check', 'already answered?', '127A66'), ('Ask', 'forum or Teams', '8B6CF0'),
                                 ('Record', 'verbatim + meaning', '8A7209'), ('Apply', 'update designs', 'E60028')]):
    x = ox + i * 352.5
    if i: sl.line([(x - 82.5, oy + 85), (x, oy + 85)], 'FFFFFF', 5, step=i + 1)
    sl.box(x, oy, 270, 170, c, f'{t}\n{sub}', 36, step=i + 1)
sl.text(120, 610, 1680, 40, 'One note per question, tracked until applied', 26, MUTED, False, 'c', step=6)
for j, (t, c, tc) in enumerate([('Waiting', '6B7FA6', TXT), ('Answered', '2ECC71', BG), ('Applied', '4EA1FF', BG)]):
    x = 420 + j * 390
    if j: sl.line([(x - 90, 705), (x, 705)], MUTED, 4, step=6)
    sl.box(x, 670, 300, 70, c, t, 28, tc, radius=35, step=6)
slides.append(sl)
# 13 priority
sl = content('02', 'Whose answer wins')
for i, (t, c) in enumerate([('1   Lecturer answer · forum or Teams', 'FF3355'), ('2   Original assignment PDF', '1F5FA8'), ('3   Vietnamese translation', '3B5A92'), ('4   Team assumption', '6B7FA6')]):
    w = 1400 - i * 250
    sl.box(960 - w / 2, 270 + i * 140, w, 110, c, t, 34, step=i + 1)
sl.text(120, 860, 1680, 50, 'Forum answers to other teams count too', 32, align='c', step=5); slides.append(sl)
# 14 so far + example
sl = content('02', 'So far, and one example')
sl.text(150, 330, 440, 150, '2', 140, '2ECC71', step=1); sl.text(150, 490, 440, 40, 'lecturer clarifications applied', 28, MUTED, False, step=1)
sl.text(150, 580, 440, 150, '4', 140, step=2); sl.text(150, 740, 440, 80, 'forum threads tracked\n2 answered · 2 waiting', 28, MUTED, False, step=2)
sl.text(690, 300, 1080, 40, 'EXAMPLE · CL-02 · TEAMS · 25 NOV', 26, ACC, step=3)
sl.fit_pic(A + '/photos/asking-for-clarification.png', 690, 360, 1080, 440, step=3, card=False, pad=0)
sl.box(690, 830, 1080, 110, SURF, '→  Elasticsearch index in D05 and D08; PostgreSQL stays the source of truth', 30, line='F4C542', lw=3, step=4, bold=False)
slides.append(sl)
# 15 while waiting
sl = content('02', 'While we wait for an answer'); ox, oy = 160, 270
sl.box(ox + 40, oy + 200, 380, 160, '1F5FA8', 'Question posted', 38, step=1)
sl.line([(ox + 420, oy + 280), (ox + 660, oy + 280), (ox + 660, oy + 100), (ox + 900, oy + 100)], '2ECC71', 6, step=2)
sl.box(ox + 900, oy + 20, 660, 160, SURF, 'Answered\napply it and cite the source in every design', 32, line='2ECC71', lw=4, step=2)
sl.line([(ox + 420, oy + 280), (ox + 660, oy + 280), (ox + 660, oy + 460), (ox + 900, oy + 460)], 'F4C542', 6, step=3)
sl.box(ox + 900, oy + 380, 660, 160, SURF, 'Still waiting\nagree an assumption, label it, revisit on reply', 32, line='F4C542', lw=4, step=3)
sl.box(ox + 1010, oy + 566, 440, 60, 'F4C542', 'Now: Forum D03, D04', 26, BG, radius=30, step=4); slides.append(sl)
slides.append(section('03', 'Workflow & agents'))
# 12 problem
sl = content('03', 'Where should our hours go?')
sl.box(200, 280, 700, 560, SURF, line='2ECC71', lw=2, step=1); sl.circle(550, 470, 90, None, step=1).line.color.rgb = rgb('2ECC71')
sl.text(200, 650, 700, 60, 'Decisions & trade-offs', 40, align='c', step=1)
sl.box(1020, 280, 700, 560, SURF, line=LINE, lw=2, step=2)
sl.line([(1290, 560), (1450, 380)], ACC, 12, step=2); sl.box(1290, 400, 90, 60, None, line=MUTED, lw=6, step=2); sl.box(1370, 480, 90, 60, None, line=MUTED, lw=6, step=2)
sl.text(1020, 650, 700, 60, 'Redrawing & syncing', 40, MUTED, align='c', step=2); slides.append(sl)
# 13 repo tree (same spec as Excalidraw)
sl = content('03', 'Everything in one master repo'); ox, oy = 100, 230
sl.box(ox + 640, oy, 440, 80, '1A3A70', 'pps-provider-portal-master', 28, line=MUTED, step=1)
sl.line([(ox + 860, oy + 80), (ox + 860, oy + 130)], MUTED, 4, step=1)
sl.box(ox + 660, oy + 130, 400, 90, 'E60028', 'AGENTS.md  (hub)', 34, line='FFB3C0', step=1)
cols = [('Requirements', '1F4E79', ['assignment-reqs', 'clarifications', 'forum-qna'], 2, False), ('Rules', '8E2B22', ['c4-rules', 'obsidian-skills', 'templates'], 3, False),
        ('Decisions', '8A7209', ['design-rationales'], 3, False), ('Outputs', '127A66', ['technical-documents', 'c4 / sdd / devops'], 4, False),
        ('Tracking', '5B2D73', ['sandbox (plans, PQ)', 'meeting-minutes', 'group-contract'], 4, False), ('Codebase', BG, ['cloned later', 'git-ignored'], 5, True)]
cw, gap = 262, 30; x0 = ox + (1720 - (6 * cw + 5 * gap)) / 2; bus = oy + 280
sl.line([(ox + 860, oy + 220), (ox + 860, bus)], MUTED, 4, step=2); sl.line([(x0 + cw / 2, bus), (x0 + 5 * (cw + gap) + cw / 2, bus)], MUTED, 4, step=2)
for i, (t, c, its, st, dash) in enumerate(cols):
    x = x0 + i * (cw + gap); cx = x + cw / 2
    sl.line([(cx, bus), (cx, oy + 320)], MUTED, 4, step=st, dash=dash)
    sl.box(x, oy + 320, cw, 80, c, t, 30, line='7FB2FF' if dash else MUTED, step=st, dash=dash)
    for j, it in enumerate(its):
        y = oy + 440 + j * 86
        sl.line([(cx, y - (40 if j == 0 else 26)), (cx, y)], MUTED, 4, step=st, dash=dash)
        sl.box(x + 12, y, cw - 24, 60, SURF, it, 21, 'E6EEFB', line='7FB2FF' if dash else LINE, step=st, bold=False, dash=dash)
slides.append(sl)
# 14 agents hub
sl = content('03', 'AGENTS.md: read first, every time'); ox, oy = 210, 260
sl.line([(ox + 560, oy + 320), (ox + 360, oy + 320)], 'FFFFFF', 5, step=2); sl.line([(ox + 750, oy + 240), (ox + 750, oy + 120)], 'FFFFFF', 5, step=3)
sl.line([(ox + 940, oy + 320), (ox + 1140, oy + 320)], 'FFFFFF', 5, step=3); sl.line([(ox + 750, oy + 400), (ox + 750, oy + 520)], 'FFFFFF', 5, step=3)
sl.box(ox + 560, oy + 240, 380, 160, 'E60028', 'AGENTS.md', 44, step=1)
sl.box(ox + 40, oy + 250, 320, 140, SURF, 'Rules', 34, line='4EA1FF', lw=4, step=2)
sl.box(ox + 590, oy, 320, 120, SURF, 'Live status', 34, line='1BA98F', lw=4, step=3)
sl.box(ox + 1140, oy + 250, 320, 140, SURF, 'Work queue', 34, line='F4C542', lw=4, step=3)
sl.box(ox + 590, oy + 520, 320, 120, SURF, 'Ultimo target', 34, line='8B6CF0', lw=4, step=3); slides.append(sl)
# 15 loop
sl = content('03', 'The same loop for every task'); cx, cy, r = 960, 610, 270
ring = sl.circle(cx, cy, r, None); ring.line.color.rgb = rgb(LINE); ring.line.width = px(6)
steps = [('Sync', 'git fetch'), ('Read rules', 'AGENTS + Qs'), ('Check', 'decided yet?'), ('Do', 'trace to req'), ('Record', 'same batch'), ('PR', 'human review')]
colz = ['4EA1FF', '1BA98F', '8B6CF0', 'F4C542', 'E60028', '2ECC71']
for i, (t, sub) in enumerate(steps):
    a = -math.pi / 2 + i * math.pi / 3; tc = BG if i in (3, 5) else TXT
    sl.circle(cx + r * math.cos(a), cy + r * math.sin(a), 82, colz[i], t, 26, tc, step=i + 1, sub=sub)
sl.text(cx - 150, cy - 25, 300, 50, 'per task', 40, MUTED, align='c', step=6); slides.append(sl)
# 16 pipeline
sl = content('03', 'Diagrams are generated, not hand-drawn'); oy = 220
for i, (t, sub, c) in enumerate([('Spec JSON', 'components, links', '1F5FA8'), ('Agent + script', 'C4 rules checked', '127A66'), ('Excalidraw + SVG', 'editable by humans', 'E60028')]):
    x = 200 + i * 560
    if i: sl.line([(x - 180, oy + 75), (x, oy + 75)], 'FFFFFF', 6, step=i + 1)
    sl.box(x, oy, 380, 150, c, f'{t}\n{sub}', 34, step=i + 1)
sl.fit_pic(S + '/dg/erd-booking-v02.png', 220, 420, 1000, 540, step=4)
sl.box(1260, 430, 460, 520, '0E2449', 'P4\nAgent session\ngenerating a diagram', 26, MUTED, line=LINE, lw=3, dash=True, step=4); slides.append(sl)
# 17 trace
sl = content('03', 'Every box traces back to a requirement'); oy = 380
for i, (t, c, st) in enumerate([('Req ID', '1F5FA8', 1), ('Design', '127A66', 2), ('Rationale', '8A7209', 2), ('Open Q', '8E2B22', 3), ('Status', '5B2D73', 3)]):
    x = 120 + i * 350
    if i: sl.line([(x - 60, oy + 60), (x, oy + 60)], 'FFFFFF', 5, step=st)
    sl.box(x, oy, 290, 120, c, t, 30, radius=60, step=st)
sl.text(120, 640, 1680, 60, 'Humans approve every decision', 34, align='c', step=4); slides.append(sl)
# 18 so far
sl = content('03', 'So far, and next')
for i, (n, l, c, st) in enumerate([('5', 'C4 diagrams drafted', TXT, 1), ('8', 'PRs merged', TXT, 1), ('39', 'open questions closed', '2ECC71', 2)]):
    x = 360 + i * 440; sl.text(x - 100, 280, 400, 150, n, 140, c, align='c', step=st); sl.text(x - 150, 440, 500, 40, l, 28, MUTED, False, 'c', step=st)
for i, (t, c) in enumerate([('Review D05 to D13', 'F4C542'), ('D11, D14, D15, D18', 'F4C542'), ('Freeze 01 Dec', ACC)]):
    sl.box(210 + i * 530, 660, 440, 110, SURF, t, 30, line=c, lw=4, step=3)
slides.append(sl)
slides.append(section('04', 'Design in progress', 'Working drafts, pending team review'))
for img, title, pill, pc in [('01-context-provider-portal.excalidraw', 'System Context', 'v0.3 approved', '2ECC71'), ('erd-booking-v02', 'Booking Service data', 'v0.2 draft', 'F4C542'),
                             ('erd-account-v02', 'Account Service data', 'v0.2 draft', 'F4C542'),
                             ('03-container-frontend.excalidraw', 'Frontend containers', 'v1 in review', 'F4C542'), ('06-component-booking-components.excalidraw', 'Booking UI components', 'v1 in review', 'F4C542'),
                             ('headless-components-view', 'Headless UI components', 'v0.1 draft', 'F4C542'),
                             ('02-container-provider-portal.excalidraw', 'Backend containers', 'v2 in review', 'F4C542'), ('04-component-booking-service.excalidraw', 'Booking Service components', 'v1 in review', 'F4C542'),
                             ('05-component-pms-integration-service.excalidraw', 'PMS Integration components', 'v1 in review', 'F4C542')]:
    sl = content('04', title); sl.box(120 + len(title) * 31, 104, 260, 56, pc, pill, 24, BG, radius=28)
    sl.fit_pic(f'{S}/dg/{img}.png', 120, 210, 1680, 820, step=1); slides.append(sl)
# QnA
sl = Slide(); sl.box(780, 260, 360, 140, 'FFFFFF', radius=16, step=1); sl.pic(A + '/rmit-logo.png', 793, 272, 334, 116, step=1)
sl.text(0, 450, 1920, 40, '05', 26, ACC, align='c', step=1); sl.text(0, 500, 1920, 120, 'QnA', 96, align='c', step=1)
sl.text(0, 660, 1920, 50, 'Thank you', 32, MUTED, False, 'c', step=2); slides.append(sl)
notes = notes_from_script(D + '/script.html')
for i, sl in enumerate(slides, 1):
    groups = {}
    for st, sid in sl.anim: groups.setdefault(st, []).append(sid)
    add_anim(sl.s, [groups[k] for k in sorted(groups)])
    if i in notes: sl.s.notes_slide.notes_text_frame.text = notes[i]
prs.save(D + '/slides-native-shapes.pptx'); print('saved', len(slides))
