# Builds classes/physics-11.json (Unit 1) from the Cambridge VCE Physics Units 1&2 resources.
# Replaces the old Pearson pipeline (tools/build_unit1_pearson.py and friends, kept for reference only).
# Usage (from the repo root):  python tools/physics11/build_cambridge_unit1.py
#
# Sources (Rocco's Desktop: 2027 Planning\Year 11 Physics\CambridgeGO Resources):
#   curriculum grid (key knowledge -> section), chapter checklists (success criteria),
#   textbook PDFs Ch01-06 (worked examples + page numbers), check-in questions (do-nows),
#   section/chapter review questions (exit tickets), chapter tests (CFATs), practicals.
import json, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
T = 'VCE Physics Units 1&2 - Teacher resources/'
PB = 'Part B - Sections 11-13/' + T
PC = 'Part C - Sections 14-16/' + T

AOS = {
 1: ('U1 AoS1', 'How are light and heat explained?', 'Outcome 1: model, investigate and evaluate the wave-like nature of light, thermal energy and the emission and absorption of light by matter.'),
 2: ('U1 AoS2', 'How is energy from the nucleus utilised?', 'Outcome 2: explain, apply and evaluate nuclear radiation, radioactive decay and nuclear energy.'),
 3: ('U1 AoS3', 'How can electricity be used to transfer energy?', 'Outcome 3: investigate and apply a basic DC circuit model to simple battery-operated devices and household electrical systems, apply mathematical models to analyse circuits, and describe the safe and effective use of electricity by individuals and the community.'),
}
CH = {  # chapter: (title, first book page, AoS)
 1: ('Electromagnetic radiation', 2, 1), 2: ('Thermal energy and electromagnetic radiation', 46, 1),
 3: ('Radiation from the nucleus', 80, 2), 4: ('Nuclear energy', 148, 2),
 5: ('Electricity and energy transfer', 196, 3), 6: ('Using electricity', 290, 3)}
SEC = {  # section: (title, first page, last page)
 '1A': ('The properties of waves', 6, 10), '1B': ('Electromagnetic waves', 11, 19), '1C': ('Reflection, refraction and dispersion', 20, 38),
 '2A': ('Thermal energy', 50, 66), '2B': ('Thermal energy, electromagnetic radiation and global warming', 67, 74),
 '3A': ('Nuclear stability: forces in the nucleus', 84, 97), '3B': ('Alpha, beta and gamma radiation', 98, 110),
 '3C': ('Modelling radioactive decay', 111, 120), '3D': ('Analysing decay series diagrams', 121, 124), '3E': ('The effect of radiation on humans', 125, 142),
 '4A': ('Nuclear energy and energy–mass equivalence', 151, 167), '4B': ('Comparing fusion and fission', 168, 180), '4C': ('Nuclear energy for Australia', 181, 189),
 '5A': ('Charge (Q) and current (I)', 201, 216), '5B': ('Electrical energy and potential difference', 217, 236), '5C': ('Modelling resistance in series circuits', 237, 252),
 '5D': ('Modelling resistance in parallel circuits', 253, 268), '5E': ('Electric power', 269, 282),
 '6A': ('Useful electronic components', 294, 310), '6B': ('Electricity at home', 311, 324), '6C': ('Electrical safety', 325, 335)}
REVIEW_PAGES = {1: 39, 2: 75, 3: 143, 4: 190, 5: 283, 6: 336}
ORDER = list(SEC)

# ---- success criteria (Cambridge chapter checklists, verbatim) ----
SC = {}
for line in open(os.path.join(HERE, 'checklists.txt'), encoding='utf-8'):
    m = re.match(r'(\d[A-E]\.\d+) (.+)', line.strip())
    if m: SC[m.group(1)] = m.group(2)

# ---- key knowledge per section (Cambridge curriculum grid) ----
KK = json.load(open(os.path.join(HERE, 'key_knowledge.json'), encoding='utf-8'))

# ---- worked examples: (section, n, title, pdf page) ----
WE = []
for line in open(os.path.join(HERE, 'worked_examples.txt'), encoding='utf-8'):
    ch, pg, t = line.rstrip('\n').split('|')
    m = re.match(r'Worked example (\d[A-E])–(\d+) (.+)', t)
    WE.append(dict(sec=m.group(1), n=f'{m.group(1)}–{m.group(2)}', label=m.group(3), page=CH[int(ch)][1] + int(pg) - 1))

# ---- file paths (relative to resourceRoot) ----
SQ_NUM = {'1A': 1, '1B': 2, '1C': 3, 'Ch1': 4, '2A': 5, '2B': 6, 'Ch2': 7, '3A': 8, '3B': 9, '3C': 10, '3D': 11, '3E': 12, 'Ch3': 13,
          '4A': 14, '4B': 15, '4C': 16, 'Ch4': 17, '5A': 18, '5B': 19, '5C': 20, '5D': 21, '5E': 22, 'Ch5': 23, '6A': 24, '6B': 25, '6C': 26, 'Ch6': 27}
WS = {'1A': 'The properties of waves', '1B': 'Electromagnetic radiation', '1C': 'Reflection, refraction and dispersion', '2A': 'Thermal energy',
      '2B': 'Thermal energy and electromagnetic radiation', '3A': 'Nuclear stability- forces', '3B': 'Alpha, beta and gamma radiation', '3C': 'Modelling radioactive decay',
      '3D': 'Analysing decay series diagrams', '3E': 'The effect of radiation on humans', '4A': 'Nuclear energy & energy–mass equivalence', '4B': 'Comparing fusion and fission',
      '4C': 'Nuclear energy for Australia', '5A': 'Charge (Q) and current (I)', '5B': 'Electrical energy and potential difference', '5C': 'Modelling resistance in series',
      '5D': 'Modelling resistance in parallel', '5E': 'Electric power', '6A': 'Useful electronic components', '6B': 'Electricity at home', '6C': 'Electrical safety'}
CHECKINS = list(json.load(open(os.path.join(ROOT, 'tools', 'cambridge_checkins_unit1.json'), encoding='utf-8')))  # file order 01..63
CHECKIN_Q = json.load(open(os.path.join(ROOT, 'tools', 'cambridge_checkins_unit1.json'), encoding='utf-8'))
POOL = json.load(open(os.path.join(ROOT, 'tools', 'cambridge_exit_pool.json'), encoding='utf-8'))

def sq_file(k):
    n = SQ_NUM[k]
    name = f'Section {k} questions' if len(k) == 2 else f'Chapter {k[2]} Review questions'
    return {'label': f'Cambridge {name}', 'path': f'{T}01 Section and review questions/{n:02d} {name}.docx'}
def ws_file(s):
    n = ORDER.index(s) + 1
    return {'label': f'Worksheet {s}–1 {WS[s]}', 'path': f'{PC}15 Worksheets and additional downloads/{n:02d} Worksheet {s}–1 {WS[s]}.docx'}
def ws_ans(s):
    n = ORDER.index(s) + 1
    return {'label': f'Worksheet {s}–1 answers', 'path': f'{T}09 Worksheet answers/{n:02d} Worksheet {s}–1 Answers.docx'}
def sugg(ch):
    ext = 'pdf' if ch == 2 else 'docx'
    return {'label': f'Chapter {ch} suggested responses (all section, review and check-in answers)', 'path': f'{T}05 Suggested responses/{ch:02d} Chapter {ch} Suggested responses.{ext}'}
def checkin_file(k):
    n = CHECKINS.index(k) + 1
    s, st = k.split('-')
    return f'{PB}12 Check-in questions/{n:02d} {s} Check-in questions – Set {st}.docx'
def textbook(ch):
    return {'label': f'Textbook Chapter {ch} (PDF)', 'path': f'Textbook/Physics12_Ch{ch:02d}.pdf'}
def chtest(ch):
    return {'label': f'Chapter {ch} Test (teacher only)', 'path': f'{T}02 Chapter tests/{ch:02d} Chapter {ch} Test.docx'}
def curated(ch):
    return {'label': f'Chapter {ch} curated internet resources', 'path': f'{PB}11 Curated internet resources/{ch:02d} Chapter {ch} Curated internet resources.docx'}

PRACS = {  # code: (file number, title, sections it needs)
 '1C–1': (1, 'Finding the refractive index of an unknown material'), '2A–1': (2, 'Convection in water'), '2A–2': (3, 'Specific heat capacity of water'),
 '3B–1': (4, 'Alpha decay simulation'), '3B–2': (5, 'Beta decay simulation'), '3C–1': (6, 'Calculating half-life from a simulation'),
 '3E–1': (7, 'Protection against radiation'), '4A–1': (8, 'Nuclear fission simulation'), '5B–1': (9, 'Using an ammeter and voltmeter in electrical circuits'),
 '5C–1': (10, 'Using resistors in series'), '5D–1': (11, 'Using resistors in parallel'), '6A–1': (12, 'Non-ohmic resistor (a light bulb)'),
 '6A–2': (13, 'A light dependent resistor (LDR)'), '6A–3': (14, 'Voltage across a thermistor')}

# ---- exit-ticket pool helpers (same cleaning rules as the old exit_cam.py) ----
TXT = {'5D7': "Lamps of resistance 300 Ω, 400 Ω and 600 Ω are connected in parallel to a 12 V battery.\na What is the total resistance in the circuit?\nb What is the current in each lamp?"}
def clean(q):
    q = re.sub(r'\n?\s*(Short[- ]answer questions|Multiple-choice questions|Use c = .*)\s*$', '', q.strip())
    q = re.sub(r'\[[^\]]*\]', '', q); q = re.sub(r'\s*\(\d+ marks?\)', '', q)
    return '\n'.join(l.strip() for l in q.splitlines() if l.strip())
def exitq(ref, goal_i):
    fig = ref.endswith('*'); ref = ref.rstrip('*')
    m = re.match(r'(Ch\d)-(\d+)$', ref) or re.match(r'(\d[A-E])(\d+)$', ref)
    sec, n = m.group(1), m.group(2)
    q = TXT.get(ref) or clean(POOL[sec][n])
    src = f'Cambridge Chapter {sec[2]} review Q{n}' if sec.startswith('Ch') else f'Cambridge Section {sec} Q{n}'
    if ref in TXT: src += ' (trimmed)'
    if fig: q += ' [figure in Cambridge doc]'
    return {'q': q, 'note': f'Goal {goal_i} · {src}'}

# ---- THE UNIT 1 PLAN: 16 weeks x 3 lessons; lesson 3 of each week is a prac where one is ready ----
# theory: (key, sections, title, success-criteria codes, goal codes (max 3), worked examples, exit refs, part note)
TH = {
 '1A':  (['1A'], 'The properties of waves', ['1A.1','1A.2','1A.3','1A.4','1A.5','1A.6'], ['1A.3','1A.4','1A.6'], None, ['1A1','Ch1-18','1A7']),
 '1B':  (['1B'], 'Electromagnetic waves', ['1B.1','1B.2','1B.3','1B.4'], ['1B.1','1B.3','1B.4'], None, ['Ch1-4','Ch1-3','Ch1-27']),
 '1C1': (['1C'], 'Reflection, refraction and Snell’s law', ['1C.1','1C.2','1C.3','1C.4','1C.5'], ['1C.1','1C.3','1C.5'], ['1C–1','1C–2'], ['1C2','1C3','1C4*']),
 '1C2': (['1C'], 'Total internal reflection and optical fibres', ['1C.6','1C.7','1C.8','1C.12'], ['1C.7','1C.8','1C.12'], ['1C–3','1C–4','1C–5'], ['1C5','1C6','1C7*']),
 '1C3': (['1C'], 'Dispersion, rainbows and mirages', ['1C.9','1C.10','1C.11'], ['1C.9','1C.10','1C.11'], None, ['1C1','1C9','Ch1-11']),
 '2A1': (['2A'], 'Thermal energy, temperature and heat transfer', ['2A.1','2A.2','2A.3','2A.4'], ['2A.1','2A.3','2A.4'], None, ['Ch2-2','2A1','2A4']),
 '2A2': (['2A'], 'Specific heat capacity and latent heat', ['2A.5','2A.6','2A.7','2A.8','2A.9','2A.10'], ['2A.5','2A.9','2A.10'], ['2A–1','2A–2','2A–3'], ['2A11','2A7','2A8']),
 '2B':  (['2B'], 'Blackbody radiation, Wien’s law and global warming', ['2B.1','2B.2','2B.3','2B.4'], ['2B.1','2B.2','2B.4'], ['2B–1','2B–2'], ['2B3','2B5','Ch2-20']),
 '3A':  (['3A'], 'Nuclear stability: forces in the nucleus', ['3A.1','3A.2','3A.3','3A.4','3A.5','3A.6'], ['3A.1','3A.2','3A.6'], ['3A–1'], ['3A1','3A8','3A10']),
 '3B1': (['3B'], 'Properties of alpha, beta and gamma radiation', ['3B.1'], ['3B.1'], ['3B–1'], ['3B1','3B2','3B4']),
 '3B2': (['3B'], 'Nuclear decay equations', ['3B.2'], ['3B.2'], None, ['3B6','3B8','3B9']),
 '3C':  (['3C'], 'Modelling radioactive decay: half-life', ['3C.1','3C.2'], ['3C.1','3C.2'], ['3C–1','3C–2'], ['3C2','3C1','3C6']),
 '3D':  (['3D'], 'Analysing decay series diagrams', ['3D.1'], ['3D.1'], None, ['3D2','3D4','3D5']),
 '3E':  (['3E'], 'The effect of radiation on humans', ['3E.1','3E.2','3E.3','3E.4','3E.5','3E.6'], ['3E.2','3E.5','3E.6'], ['3E–1'], ['3E11','3E9','3E12']),
 '4A':  (['4A'], 'Nuclear energy and energy–mass equivalence', ['4A.1','4A.2','4A.3','4A.4'], ['4A.1','4A.3','4A.4'], ['4A–1','4A–2'], ['4A5','4A8','4A7']),
 '4B':  (['4B'], 'Comparing fusion and fission', ['4B.1','4B.2'], ['4B.1','4B.2'], ['4B–1','4B–2'], ['4B1','4B10','4B7']),
 '4C':  (['4C'], 'Nuclear energy for Australia', ['4C.1','4C.2'], ['4C.1','4C.2'], None, ['4C8','4C9','4C10']),
 '5A':  (['5A'], 'Charge and current', ['5A.1','5A.2','5A.3','5A.4','5A.5','5A.6'], ['5A.2','5A.4','5A.6'], ['5A–1','5A–2'], ['5A4','5A10','5A11']),
 '5B':  (['5B'], 'Electrical energy and potential difference', ['5B.1','5B.2','5B.3','5B.4','5B.5'], ['5B.1','5B.2','5B.5'], ['5B–1','5B–2'], ['5B1','5B6','5D2']),
 '5C':  (['5C'], 'Resistance and series circuits', ['5C.1','5C.2','5C.3','5C.4','5C.5','5C.6'], ['5C.2','5C.5','5C.6'], ['5C–1','5C–2','5C–3','5C–4','5C–5'], ['5C1','Ch5-9','5C8']),
 '5D':  (['5D'], 'Parallel circuits', ['5D.1','5D.2','5D.3','5D.4','5D.5'], ['5D.2','5D.3','5D.4'], ['5D–1','5D–2','5D–3','5D–4'], ['5D3','5D8','5D7']),
 '5E':  (['5E'], 'Electric power', ['5E.1','5E.2','5E.3','5E.4'], ['5E.1','5E.2','5E.3'], ['5E–1','5E–2','5E–3','5E–4','5E–5','5E–6','5E–7'], ['5E1','5E8','5E12']),
 '6A':  (['6A'], 'Useful electronic components', ['6A.1','6A.2','6A.3','6A.4','6A.5','6A.6','6A.7','6A.8'], ['6A.2','6A.5','6A.7'], ['6A–1','6A–2','6A–3','6A–4'], ['6A6','6A4','6A7']),
 '6B':  (['6B'], 'Electricity at home', ['6B.1','6B.2','6B.3','6B.4','6B.5'], ['6B.2','6B.3','6B.5'], ['6B–1','6B–2','6B–3'], ['6B4','6B6','6B3']),
 '6C':  (['6C'], 'Electrical safety', ['6C.1','6C.2','6C.3','6C.4','6C.5','6C.6'], ['6C.2','6C.5','6C.6'], None, ['6C9','6C3','6C11']),
}
PART = {'1C1': '1C part 1 of 3', '1C2': '1C part 2 of 3', '1C3': '1C part 3 of 3', '2A1': '2A part 1 of 2', '2A2': '2A part 2 of 2', '3B1': '3B part 1 of 2', '3B2': '3B part 2 of 2'}
CHECKIN_SETS = {}  # lesson key -> check-in set keys whose content it covers (do-now pool)
for sec in SEC:
    sets = [k for k in CHECKIN_Q if k.split('-')[0] == sec]
    parts = [x for x in TH if TH[x][0][0] == sec]
    for i, k in enumerate(sets):  # spread a section's check-in sets across its lesson parts, in order
        CHECKIN_SETS.setdefault(parts[min(i * len(parts) // len(sets), len(parts) - 1)], []).append(k)

CFATS = {  # chapter -> lesson key where the CFAT is sat (start of lesson)
 1: '2A1', 2: 'R1', 3: '4A', 4: 'R2', 5: '6A', 6: 'R3'}

WEEKS = [
 ['1A', '1B', '1C1'],
 ['1C2', '1C3', 'P:1C–1'],
 ['2A1', '2A2', 'P:2A–1'],
 ['2B', 'R1', 'P:2A–2'],
 ['SAC1', '3A', '3B1'],
 ['3B2', '3C', 'P:3B–1'],
 ['3D', '3E', 'P:3B–2'],
 ['4A', '4B', 'P:3C–1'],
 ['4C', 'R2', 'P:3E–1'],
 ['SAC2', '5A', 'P:4A–1'],
 ['5B', '5C', 'P:5B–1'],
 ['5D', '5E', 'P:5C–1'],
 ['6A', '6B', 'P:5D–1'],
 ['6C', 'R3', 'P:6A–1'],
 ['SAC3', 'X1', 'P:6A–2'],
 ['X2', 'EXAM', 'P:6A–3'],
]

def kk_for(secs):
    out = []
    for s in secs:
        for x in KK.get(s, []):
            if x not in out: out.append(x)
    return out

def steps_theory(key, cfat):
    secs, title, scs, goals, wes, ex = TH[key]
    s = secs[0]
    first = key == '1A'
    st = []
    if cfat:
        st.append(dict(min=20, phase='CFAT', title=f'{cfat["id"]}: {cfat["title"]}', detail='Individual, closed book. Collect, then mark against the Chapter test answers. Results go into the CFAT tracker.', resource=cfat['source']))
    elif first:
        st.append(dict(min=8, phase='Course intro', title='Welcome to VCE Physics', detail='Course structure, the logbook (why it matters for an S), how CFATs and SACs work, where the Cambridge textbook and digital resources live.'))
    else:
        st.append(dict(min=8, phase='Do-now', title='Retrieval practice', detail='Students answer the three do-now questions as they arrive, then self-mark as you reveal answers.'))
    st.append(dict(min=2, phase='Learning goals', title='Share the goals', detail='Read the “I can” statements (Cambridge success criteria); students copy them onto the guided sheet.'))
    nk = 18 if cfat else 20
    if not cfat:
        st.append(dict(min=6, phase='APK', title='Activate prior knowledge', detail='Quick prompt on the prerequisite ideas for this section (different from the do-now).'))
    st.append(dict(min=nk, phase='New knowledge', title=title, detail=f'Teach the key ideas of {s} {SEC[s][0]}' + (f' ({PART[key]})' if key in PART else '') + '.', resource=f'Cambridge textbook {s}, pp. {SEC[s][1]}–{SEC[s][2]}'))
    if wes:
        st.append(dict(min=12 if cfat else 15, phase='Guided practice', title='Cambridge worked examples', detail='Model each worked example step by step, then students try a parallel question on the guided sheet.'))
        ind = 79 - sum(x['min'] for x in st) - 8
    else:
        ind = 79 - sum(x['min'] for x in st) - 8
    st.append(dict(min=ind, phase='Independent practice', title=f'Section {s} questions', detail=f'Cambridge Section {s} questions' + ('' if key not in PART else ' (the ones on today’s content)') + '; early finishers: Worksheet ' + s + '–1.', resource=f'Cambridge Section {s} questions; Worksheet {s}–1'))
    st.append(dict(min=8, phase='Exit ticket', title='Goals revisited', detail='One question per learning goal (below), done individually and handed in. Then red/amber/green on each goal.'))
    assert sum(x['min'] for x in st) == 79, key
    return st

def main():
    lessons, cfats_out = [], []
    taught = []  # (lesson index, lesson key) for do-nows
    used_ci = set()
    n = 0
    for w, wk in enumerate(WEEKS, 1):
        for li, key in enumerate(wk, 1):
            n += 1
            base = dict(unit=1, week=w, lesson=n, id=f'p11-u1-l{n:02d}', tasks=[], experiments=[], questions=[], keyKnowledge=[], section='', read='')
            if key in TH:
                secs, title, scs, goals, wes, ex = TH[key]
                s = secs[0]; ch = int(s[0]); a = CH[ch][2]
                cf = None
                for c, at in CFATS.items():
                    if at == key: cf = c
                cfat = None
                if cf:
                    cfat = cfat_obj(cf)
                l = dict(base, type='lesson', section=s, title=title, aos=AOS[a][0], aosTitle=AOS[a][1], chapter=ch,
                         part=PART.get(key, ''), keyKnowledge=kk_for(secs),
                         read=f'Cambridge textbook {s} {SEC[s][0]}, pp. {SEC[s][1]}–{SEC[s][2]}' + (f' ({PART[key]})' if key in PART else ''),
                         questions=[f'Section {s} questions' + (' (today’s content)' if key in PART else ''), f'Worksheet {s}–1 (extension / homework)'],
                         successCriteria=[{'sub': s, 'items': [f'{c} {SC[c]}' for c in scs]}],
                         resources=[textbook(ch), sq_file(s), ws_file(s)],
                         teacher=[sugg(ch), ws_ans(s)],
                         videos=[], solutions=sugg(ch))
                l['tasks'] = [{'text': 'Slides ready', 'done': False}, {'text': 'Guided sheet ready', 'done': False}, {'text': 'Exit ticket', 'done': False}]
                if cfat:
                    l['cfat'] = cfat; l['tasks'] += [{'text': f'{cfat["id"]} printed', 'done': False}, {'text': f'{cfat["id"]} marked and data entered', 'done': False}]
                    cfats_out.append(dict(cfat, lesson=l['id'], week=w))
                seq = dict(length=79, goals=[SC[c] for c in goals], vocab=[], doNow=[],
                           steps=steps_theory(key, cfat),
                           weRefs=[dict(n=x['n'], label=x['label'], page=x['page']) for x in WE if wes and x['n'] in wes],
                           exitQs=[exitq(r, i) for i, r in enumerate(ex[:len(goals)] if len(goals) >= 3 else ex[:3], 1)])
                if len(goals) < 3:
                    for q in seq['exitQs']: q['note'] = q['note'].replace('Goal ', 'Q ')
                if not cfat and key != '1A':
                    seq['doNow'] = donow(n, taught, used_ci)
                l['sequence'] = seq
                taught.append((n, key))
                lessons.append(l)
            elif key.startswith('P:'):
                code = key[2:]; num, ptitle = PRACS[code]
                s = code[:2]; ch = int(s[0]); a = CH[ch][2]
                fn = f'{num:02d} Practical {code} {ptitle}.docx'
                l = dict(base, type='prac', section=s, title=ptitle, aos=AOS[a][0], aosTitle=AOS[a][1], chapter=ch, keyKnowledge=kk_for([s]),
                         prac=dict(kind='Cambridge practical', code=code, title=ptitle,
                                   student={'label': f'Practical {code} {ptitle} (Word, edit and print)', 'path': f'{T}08 Practicals/{fn}'},
                                   teacher=[sugg(ch)], sec=s))
                l['tasks'] = [{'text': 'Book lab and tech', 'done': False}, {'text': 'Risk assessment', 'done': False}, {'text': 'Prac sheet printed', 'done': False}, {'text': 'Logbooks sighted', 'done': False}]
                l['sequence'] = dict(length=79, goals=[f'Carry out Practical {code}: {ptitle}', 'Record raw data and observations accurately in my logbook', 'Analyse my results and evaluate the method'], vocab=[], doNow=[], steps=[
                    dict(min=8, phase='Briefing', title='Aim, safety and logbook setup', detail='Read the aim and risk assessment; students write the date, aim and hypothesis in their logbooks.'),
                    dict(min=5, phase='Prediction', title='Predict', detail='Students predict the result and justify it using this week’s theory.'),
                    dict(min=45, phase='Practical', title=ptitle, detail='Students follow the Cambridge practical method in pairs or small groups, recording raw data in a table.', resource=f'Cambridge Practical {code}'),
                    dict(min=13, phase='Analysis', title='Process the data', detail='Graph or calculate as the practical requires; answer the practical’s discussion questions.'),
                    dict(min=8, phase='Reflection', title='Logbook reflection', detail='Sources of error, one improvement, and a conclusion linked to the aim. Pack up.')])
                lessons.append(l)
            elif key.startswith('R'):
                a = int(key[1]); chs = [c for c in CH if CH[c][2] == a]
                cfat = cfat_obj(CFATS_REV[key])
                l = dict(base, type='review', title=f'U1 AoS{a} review', aos=AOS[a][0], aosTitle=AOS[a][1],
                         read='Chapter reviews: ' + ', '.join(f'Ch{c} p. {REVIEW_PAGES[c]}' for c in chs),
                         questions=[f'Chapter {c} review questions' for c in chs],
                         resources=[sq_file(f'Ch{c}') for c in chs] + [{'label': f'Chapter {c} checklist (success criteria)', 'path': f'{T}06 Checklists/{c:02d} Chapter {c} Checklist.docx'} for c in chs],
                         teacher=[sugg(c) for c in chs], solutions=sugg(chs[-1]), cfat=cfat)
                l['tasks'] = [{'text': 'Review set', 'done': False}, {'text': f'{cfat["id"]} printed', 'done': False}, {'text': f'{cfat["id"]} marked and data entered', 'done': False}]
                cfats_out.append(dict(cfat, lesson=l['id'], week=w))
                l['sequence'] = dict(length=79, goals=[f'Recall and apply the AoS {a} key knowledge', f'Identify my own gaps before SAC {a}'], vocab=[], doNow=[], steps=[
                    dict(min=20, phase='CFAT', title=f'{cfat["id"]}: {cfat["title"]}', detail='SAC readiness check. Individual, closed book.', resource=cfat['source']),
                    dict(min=8, phase='Self-check', title='Checklist traffic lights', detail='Students rate every success criterion on the Cambridge chapter checklists red/amber/green.'),
                    dict(min=43, phase='Independent practice', title='Chapter review questions', detail='Students work on their red and amber criteria first, using the “linked questions” column of the checklist to choose chapter review questions.', resource=', '.join(f'Chapter {c} review questions' for c in chs)),
                    dict(min=8, phase='Exit ticket', title='SAC plan', detail='Each student writes the two criteria they will revise before the SAC.')])
                lessons.append(l)
            elif key.startswith('SAC'):
                a = int(key[3])
                lessons.append(dict(base, type='sac', title=f'SAC {a}', aos=AOS[a][0], aosTitle=AOS[a][1], note=f'Return SAC {a} with feedback at the start of the next lesson (15 min).',
                    tasks=[{'text': 'Task written', 'done': False}, {'text': 'Printed', 'done': False}, {'text': 'Marked', 'done': False}],
                    sequence=dict(length=79, goals=[f'Demonstrate Outcome {a} under SAC conditions'], vocab=[], doNow=[], steps=[
                        dict(min=5, phase='Setup', title='SAC conditions', detail='Seat students, hand out the SAC and formula sheet; read the instructions and permitted materials.'),
                        dict(min=65, phase='SAC', title=f'SAC {a}: {AOS[a][1]}', detail=f'Students complete SAC {a} under test conditions.', resource=f'SAC {a} (to be written: see Assessment plan)'),
                        dict(min=9, phase='Wrap-up', title='Collect and reflect', detail='Collect all materials. Students note in one sentence how they think it went.')])))
            elif key.startswith('X'):
                i = int(key[1]); half = [1, 2, 3] if i == 1 else [4, 5, 6]
                lessons.append(dict(base, type='review', title=f'Unit 1 exam revision ({"Chapters 1–3" if i == 1 else "Chapters 4–6"})', aos='U1', aosTitle='Unit 1 revision',
                    read='Unit 1 Revision exercise, textbook p. 346', questions=['Unit 1 Revision exercise'],
                    resources=[{'label': 'Cambridge Unit 1 Revision exercise', 'path': f'{T}01 Section and review questions/28 Unit 1 Revision exercise.docx'}],
                    teacher=[{'label': 'Unit 1 Revision exercise suggested responses', 'path': f'{T}05 Suggested responses/07 Unit 1 Revision exercise Suggested responses.docx'}],
                    tasks=[{'text': 'Revision set', 'done': False}],
                    sequence=dict(length=79, goals=['Retrieve and apply Unit 1 key knowledge under exam-style conditions'], vocab=[], doNow=[], steps=[
                        dict(min=8, phase='Do-now', title='Mixed retrieval', detail='Three questions from earlier in the unit.'),
                        dict(min=55, phase='Independent practice', title='Unit 1 Revision exercise', detail=f'Questions on Chapters {half[0]}–{half[-1]}; self-mark against the suggested responses.', resource='Cambridge Unit 1 Revision exercise'),
                        dict(min=16, phase='Exit ticket', title='Gap list', detail='Students list their three weakest topics and one action for each.')])))
            elif key == 'EXAM':
                lessons.append(dict(base, type='sac', title='Practice exam (Unit 1 questions)', aos='U1', aosTitle='Unit 1 revision',
                    resources=[{'label': 'Cambridge Exam Generator Practice Paper (Word)', 'path': f'{PC}14 Practice exams and SACs/02 VCE Physics Units 1&2 Exam Generator Practice Paper (Word version).docx'}],
                    teacher=[{'label': 'Practice Paper answers (Word)', 'path': f'{PC}14 Practice exams and SACs/04 VCE Physics Units 1&2 Exam Generator Practice Paper Answers (Word version).docx'}],
                    note='Trim the Units 1&2 paper to its Unit 1 questions before printing.',
                    tasks=[{'text': 'Unit 1 questions selected', 'done': False}, {'text': 'Printed', 'done': False}],
                    sequence=dict(length=79, goals=['Complete Unit 1 exam questions under timed conditions'], vocab=[], doNow=[], steps=[
                        dict(min=5, phase='Setup', title='Exam conditions', detail='Formula sheet and calculator only.'),
                        dict(min=65, phase='SAC', title='Practice exam', detail='Unit 1 questions from the Cambridge practice paper, timed.', resource='Cambridge Exam Generator Practice Paper'),
                        dict(min=9, phase='Wrap-up', title='Collect', detail='Collect papers; answers returned next lesson.')])))
    assert n == 48, n
    return lessons, cfats_out

CFATS_REV = {'R1': 2, 'R2': 4, 'R3': 6}
def cfat_obj(ch):
    i = list(CH).index(ch) + 1
    secs = [s for s in SEC if int(s[0]) == ch]
    ready = ch in (2, 4, 6)
    return {'id': f'CFAT {i}', 'title': f'Ch {ch} {CH[ch][0]}' + (' (SAC readiness check)' if ready else ''), 'chapter': ch, 'covers': secs,
            'format': '20 min, start of lesson, individual, closed book',
            'plan': f'Trim the Cambridge Chapter {ch} Test to about 20 minutes: keep a spread of multiple-choice and short-answer questions that covers every section ({", ".join(secs)}). Students have not seen the chapter tests, so questions are used as written. Mark with the test’s answers.',
            'source': f'Cambridge Chapter {ch} Test', 'sources': [chtest(ch)['label'], f'Chapter {ch} checklist (success criteria)'], 'file': chtest(ch)}

def donow(idx, taught, used):
    def pick(keys):
        for k in keys:
            for st in CHECKIN_SETS.get(k, []):
                for qi, q in enumerate(CHECKIN_Q[st], 1):
                    if (st, qi) in used or re.search(r'Figure|Table|\[\]|Diagram|shown|below|above|following|Copy and complete|Match the', q, re.I) or len(q) > 260: continue
                    used.add((st, qi))
                    s, setn = st.split('-')
                    return dict(q=q, note=f'Cambridge {s} Check-in Set {setn}, Q{qi}')
        return None
    last = [k for _, k in reversed(taught)]
    week = [k for i, k in reversed(taught) if idx - i >= 3]
    term = [k for i, k in taught if idx - i >= 8]
    out = []
    a = pick(last[:2]); b = pick(week) or pick(last[1:]); c = pick(term) or pick(week[2:]) or pick(last)
    for when, x in zip(['Last lesson', 'Last week' if week else 'Earlier', 'Last term' if term else 'Earlier'], [a, b, c]):
        if x: out.append(dict(when=when, **x))
    return out

if __name__ == '__main__':
    lessons, cfats = main()
    old = json.load(open(os.path.join(ROOT, 'classes', 'physics-11.json'), encoding='utf-8'))
    A = old['assessment']
    for x, (k, a) in zip(A['aos'], [('SAC1', 1), ('SAC2', 2), ('SAC3', 3)]):
        l = next(l for l in lessons if l['title'] == f'SAC {a}')
        x['when'] = dict(week=l['week'], lesson=l['lesson'], id=l['id'])
        x.pop('pearsonNote', None)
        x['sourceNote'] = 'Cambridge has no ready-made Unit 1 SACs (only the Exam Generator practice paper), so each SAC is written by us.'
        chs = [c for c in CH if CH[c][2] == a]
        x['practice'] = [dict(label=f'Chapter {c} review questions', source='Cambridge', path=sq_file(f'Ch{c}')['path'], solutions=sugg(c)) for c in chs]
        x['models'] = [dict(label=f'Chapter {c} Test (style and difficulty model; also used for CFAT {list(CH).index(c)+1})', source='Cambridge', path=chtest(c)['path']) for c in chs]
        x['gaps'] = ['Write the SAC (not started: deferred).', 'Write a redemption version at the same time.']
    A['exams'] = [dict(name='Semester 1 exam', covers='Unit 1 (AoS 1–3)', when='Semester 1 exam period, after Week 16',
        practice=[dict(label='Cambridge Exam Generator Practice Paper: Unit 1 questions', source='Cambridge', path=f'{PC}14 Practice exams and SACs/02 VCE Physics Units 1&2 Exam Generator Practice Paper (Word version).docx',
                       solutions={'label': 'Answers', 'path': f'{PC}14 Practice exams and SACs/04 VCE Physics Units 1&2 Exam Generator Practice Paper Answers (Word version).docx'}),
                  dict(label='Unit 1 Revision exercise', source='Cambridge', path=f'{T}01 Section and review questions/28 Unit 1 Revision exercise.docx', solutions={'label': 'Suggested responses', 'path': f'{T}05 Suggested responses/07 Unit 1 Revision exercise Suggested responses.docx'})],
        actual=[])]
    out = dict(id='physics-11', name='Year 11 Physics', scope='Unit 1 only, Cambridge resources',
               textbook='Cambridge VCE Physics Units 1&2 (2023 Study Design)', resourceRoot='Year 11 Physics/CambridgeGO Resources',
               weeksPerUnit=16, lessonsPerWeek=3, lessonMinutes=79,
               chapters=[dict(n=c, title=CH[c][0], aos=AOS[CH[c][2]][0], sections=[dict(code=s, title=SEC[s][0], pages=f'{SEC[s][1]}–{SEC[s][2]}') for s in SEC if int(s[0]) == c]) for c in CH],
               aosList=[dict(code=AOS[a][0], title=AOS[a][1], outcome=AOS[a][2]) for a in AOS],
               cfats=cfats, lessons=lessons, assessment=A)
    json.dump(out, open(os.path.join(ROOT, 'classes', 'physics-11.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    pr = [l for l in lessons if l['type'] == 'prac']
    print(len(lessons), 'lessons;', len(pr), 'pracs =', round(len(pr) * 79 / 60, 1), 'h;', len(cfats), 'CFATs')
