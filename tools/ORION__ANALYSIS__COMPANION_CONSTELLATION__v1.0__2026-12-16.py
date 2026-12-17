"""8G. Offline handoff using only synthetic, typed L1 operational facts."""
from dataclasses import dataclass
import json
from pathlib import Path
import runpy

ROOT = Path(__file__).resolve().parents[1]
F = runpy.run_path(str(ROOT/'tools/ORION__ANALYSIS__STATION_WEEK__v1.0__2026-12-16.py'))
atom = runpy.run_path(str(ROOT/'tools/station_chronicle.py'))['atom']
RESULT = ROOT/'catalog/ORION__RESULTS__COMPANION_CONSTELLATION__v1.0__2026-12-16.json'
ROLES = (*F['ROLES'], 'liora')


@dataclass(frozen=True)
class Receipt:
    hour: int
    aligned: bool | None
    link: bool | None
    relief_confirmed: bool = True

    def __post_init__(self):
        if (type(self.hour) is not int or not 0 <= self.hour < 168 or
                (self.aligned is not None and type(self.aligned) is not bool)
                or (self.link is not None and type(self.link) is not bool)
                or type(self.relief_confirmed) is not bool):
            raise ValueError('expected operational facts only')


def source(hour, offline=()):
    # 8F faults. These are simulated instrument inputs, never a mesh reply.
    _, flags = F['check'](hour,15 if hour==52 else 12,12,hour!=76,True,hour-1)
    return Receipt(hour,None if 'oppy' in offline else flags['oppy'],
                   None if 'starling_au' in offline else flags['starling_au'],hour!=76)


def archive(records, incoming, expected):
    """Archy. Compare to separately retained fixture evidence before intake."""
    if type(incoming) is not Receipt or incoming != expected:
        raise ValueError('unverified receipt')
    prior = records.get(incoming.hour)
    if prior is not None and prior != incoming:
        raise ValueError('conflicting receipt')
    return {**records,incoming.hour:incoming}


def through(records):
    """RiverThread. A later receipt cannot bridge an absent predecessor."""
    return next((t-1 for t in range(168) if t not in records),167)


def draft(records, verified):
    """Starling. Include unresolved and adverse facts, even after a gap."""
    issues = []
    for t in range(168):
        r = records.get(t)
        if r is None:
            issues.append((t,'receipt missing'))
            continue
        if r.aligned is not True:
            issues.append((t,'bearing unchecked' if r.aligned is None else 'bearing mismatch'))
        if not r.relief_confirmed:
            issues.append((t,'human relief unresolved'))
        if r.link is None:
            issues.append((t,'relay unchecked'))
        elif not r.link:
            issues.append((t,'relay unconfirmed'))
    return dict(verified_through=verified,exceptions=issues)


def handoff(offline=(), recover=True):
    if not set(offline)<=set(ROLES):
        raise ValueError('unknown role')
    records = {}
    evidence = tuple(source(t,offline) for t in range(168))
    # A separate, scoped copy is an explicit recovery fixture.
    backup = Receipt(100, None if 'oppy' in offline else True,
                     None if 'starling_au' in offline else True)
    if 'archy' not in offline:
        for r in evidence:
            if r.hour!=100:
                records = archive(records,r,evidence[r.hour])

    def view(book):
        end = None if 'riverthread_808' in offline else through(book)
        return dict(receipts=len(book),through=end,
                    draft=None if 'starling_au' in offline else draft(book,end))

    before = view(records)
    recovery = None
    if recover and 'archy' not in offline:
        records = archive(records,backup,evidence[100])
        recovery = atom('trial-hour-168','STAGING','simulation','receipt_recovered',
                        'Recovered operational receipt for hour 100.',[],'8G')
    return dict(before=before,after=view(records),recovery=recovery,
                station_note=None if 'liora' in offline else F['morale'](90))


def study():
    out = {}
    for role in (None,*ROLES):
        case = handoff(() if role is None else (role,))
        if role is None:
            out['replay'] = case
        else:
            state = case['after']
            out[role+'_unavailable'] = dict(receipts=state['receipts'],through=state['through'],
                exceptions=None if state['draft'] is None else len(state['draft']['exceptions']),
                note_available=case['station_note'] is not None)
    return out


if __name__=='__main__':
    RESULT.write_text(json.dumps(study(),sort_keys=True,indent=2)+'\n')
