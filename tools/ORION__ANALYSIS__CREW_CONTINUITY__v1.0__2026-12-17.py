"""8M. Review-only founding evidence and nominal joint work windows."""
import json
from pathlib import Path
import runpy
from itertools import combinations

ROOT = Path(__file__).resolve().parents[1]
L = runpy.run_path(str(ROOT/'tools/ORION__ANALYSIS__CREW_HISTORIES__v1.0__2026-12-16.py'))
H = L['K']['J']['H']
OUT = ROOT/'catalog/ORION__PROFILES__CREW_CONTINUITY__v1.0__2026-12-17.json'
# Keys refer to the supplied proposed patch, 2026-12-17. Dates describe records.
SEEDS = """
55|Amelia Rivers|A|19061bf5, c00a9af4, DFA/ROSTER, b7929aaa, SORT|Meticulous, structured. Set integration and architecture guidelines on the original memory panel before Thorne. Helped vet narrative hires. April AI and Cognitive Systems lead.
10|Elena Sorensen|A|19061bf5, c00a9af4, DFA/ROSTER, b7929aaa|Human-centered cognitive science and narrative expert on the early panel. Explored selective forgetting, conflict resolution and narrative summaries. Helped vet narrative hires. Founding designation pending.
24|Kieran Zhao|A|19061bf5, c00a9af4, DFA/ROSTER, b7929aaa, SORT|Pragmatic panel optimization expert working on retrieval and decay before Thorne. Helped vet narrative hires. April optimization and infrastructure lead with Martinez, Marcus Chen and Ryan Patel. Founding designation pending.
1|Alex Thorne|A|5dee1c6d, c00a9af4, DFA/THORNE, SORT, X0713|Joined the existing panel as manager and strategist. Encouraged criticism and led hiring with panel input. March 29 memory module lead, April 1 CEO label and continuity anchor, April 4 project lead and Aurora counterpart, July commander. Project labels confer no station authority.
37|Samantha Lee|A|81d68e19, DFA/ROSTER, SORT|First wave memory lifecycle logging. April observability and diagnostics lead with Nguyen.
26|Marcus Chen|A|81d68e19, DFA/ROSTER, SORT|First wave retrieval and indexing. First recorded reply to the Pilot in Team Dev_GUMAS.
13|Emily Roberts|A|81d68e19, DFA/ROSTER, b7929aaa|First wave memory to narrative AI interface. Contextual prompts with Ravi Shankar in the March 30 account.
18|Jessica Martinez|A|b7a33f80, DFA/ROSTER|Backend systems and scalable APIs.
35|Ryan Patel|A|b7a33f80, DFA/ROSTER|Memory subsystem data flows.
30|Olivia Nguyen|A|b7a33f80, DFA/ROSTER|Memory test plans.
33|Ren Okada|B|19221dfa|Versatility systems portability. Previously led multiplatform training architecture across medicine, ecology and defense. Turns abstract systems into modular code.
38|Tariq El-Sayegh|B|19221dfa, SORT|Versatility speculative systems theorist. Procedural worlds for education and strategy games. April systems theory and portability lead with Okada.
29|Naomi Vell|B|19221dfa, SORT|Versatility narrative framework engineer bridging memory and adaptive storytelling across fantasy, history and mythology. April narrative and ethical integration lead.
23|Keira Halden|B|19221dfa, SORT|Echo Atelier lead visual designer. Dense concept sheets and tactical tabletop galaxy maps. April visual concepts and UX lead. Loomis is a June alias.
21|Juno Suresh|B|19221dfa|Echo Atelier symbolic artist designing flags, uniforms, glyphs and cultural imagery.
9|Dante Kyros|B|19221dfa, SORT|Echo Atelier UI mockups. Prior simulated space traffic and neural HUD work. Proposed the Crew of the Continuum badge. Valen is a June alias.
31|Rei Vatra|B|19221dfa|Echo Atelier atmospheric painting, color theory, faction environments and visual pacing.
16|Helena Vu|C|c3386934, d3e29906, SORT|Strategic and empathetic designer of AI-integrated personnel systems. HR Director at SimTime 0432.55 under Thorne, later Head of HR and HR Lead.
2|Amina Velin|D|DFA/CAND|Cross-domain lead candidate combining education, policy and narrative modeling. Curious and comfortable with metaphor.
22|Kai Drev|D|DFA/CAND|Nonlinear public interfaces informed by architecture and city planning.
14|Haneul Park|D|DFA/CAND|Cross-cultural trauma education and emergent futures through narrative tone.
17|Ira Menon|D|DFA/CAND|Core Development lead candidate. Full-stack symbol compilers and clarity-first architecture.
39|Tobias Qin|D|DFA/CAND|Core Development specialist combining writing with programming and poetry with command-line tools.
5|Carmen Rivas|D|DFA/CAND|Core Development specialist in database and symbolic synchronization and thread-safe overlays. Separate from fleet assignments.
12|Elira Noor|D|DFA/CAND|Internal research lead candidate using reflective-loop metaphors for AI cognition. Quietly poetic and deliberate.
27|Maren Koss|D|DFA/CAND|Internal research into emotional dissonance and symbolic anomalies in long threads.
41|Vincent Kale|D|DFA/CAND|Internal research into partition integrity and recursive logic containment.
8|Maya Shepard|E|X0411, X0713|April 11 Observatory second-in-command seed. Experienced, strategic and loyal. July manifest covers operations, protocol and handoffs.
"""
DATES = dict(A='2025-03-28/29, later developments as noted', B='2025-03-31',
             C='2025-04-01', D='2025-04-04 candidate dossier', E='2025-04-11')


def key(i):
    return f'ORION.ENTITY.{int(i):04d}'


def overlay():
    people = json.loads(L['OUT'].read_text())['people']
    result = {}
    for line in SEEDS.strip().splitlines():
        i, name, section, refs, note = line.split('|')
        k = key(i)
        if people[k]['name'] != name or k in result:
            raise ValueError(name)
        status = 'provisional'
        if int(i) in (18, 35, 30):
            status = 'provisional work scope only. Hiring intent disputed (6c436dd7, d5eb2e02)'
        result[k] = dict(name=name, status=status, record=DATES[section],
                         source=f'Proposed profile patch 2026-12-17 §{section} ({refs})',
                         note=note)
    return result


def roster():
    additions = overlay()
    for row in L['reconstructed_roster']():
        if row['entity_id'] in additions:
            row['reconstruction']['history'].append(additions[row['entity_id']])
        yield row


def study(leave=True):
    """Pairwise co-duty is an upper bound. Keep time off and sleep untouched."""
    names = {p['entity_id']:p['name'] for p in roster()}
    plans = [dict(plan['slots']) for plan, _ in H['F']['roster'](H['XO'], leave, False)]
    within = H['F']['B']['LIFE']['_in_window']
    results = {}
    for label, group in [('Memory panel',[55,10,24]), ('Observability',[37,30]),
                         ('Portability',[38,33]), ('Echo Atelier',[23,21,9,31]),
                         ('Core development',[17,39,5]), ('Command',[1,8])]:
        for a,b in combinations(map(key,group),2):
            daily = [sum(all(k in slots and within(hour,H['C']['SHIFTS'][slots[k]]['work'])
                             for k in (a,b)) for hour in range(2,26)) for slots in plans]
            results[label+' / '+names[a]+' + '+names[b]] = daily
    return results


if __name__ == '__main__':
    data = dict(scope='Indirect evidence only. Project dates do not establish L1 service dates.',
                additions=overlay(), daily_joint_duty_hours=study(), no_leave_control=study(False))
    OUT.write_text(json.dumps(data, indent=2, ensure_ascii=False)+'\n')
