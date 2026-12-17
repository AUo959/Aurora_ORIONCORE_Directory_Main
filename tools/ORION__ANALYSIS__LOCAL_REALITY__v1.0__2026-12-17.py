"""8Q. Read-only trace queries and a separate 7X edge-refinement experiment."""
from functools import lru_cache
from hashlib import sha256
import json
from pathlib import Path
import runpy

ROOT = Path(__file__).resolve().parents[1]
P = runpy.run_path(str(ROOT/'tools/ORION__ANALYSIS__EXPEDITION__v1.0__2026-12-17.py'))
X = P['O']['N']['X']
OUT = ROOT/'catalog/ORION__RESULTS__LOCAL_REALITY__v1.0__2026-12-17.json'
VIEW = ROOT/'docs/ORION__MODEL__LOCAL_REALITY__v1.0__2026-12-17.html'
PIN = 'd137a2e2bc526433017f50e1552ad5efdf9fd218ca6ac3d8678f2e4360148232'
SIDE = 64
REGION = range(-SIDE//2,SIDE//2)
RULE = '7X-independent-marker-field-v1'
ALL = frozenset((x,z) for x in REGION for z in REGION)


def digest(obj):
    return sha256(json.dumps(obj,sort_keys=True).encode()).hexdigest()


def inspect(data, turn, event_id=None):
    """Open the pinned 8P record at a time cut. No citation via ambient names."""
    evidence = {k:data[k] for k in ('seed','scenario','category','faction','track','events')}
    if digest(evidence)!=PIN or data['trace_sha256']!=PIN:
        raise ValueError('different trace')
    if type(turn) is not int or not 1<=turn<=len(data['track']):
        raise ValueError('turn outside replay')
    events = [r for r in data['events'] if r['turn']<=turn]
    if event_id is not None:
        events = [r for r in events if r['event_id']==event_id]
        if len(events)!=1:
            raise LookupError('no verified event in this interval')
    return dict(turn=turn,series=data['track'][turn-1],events=events,
                site=None,participants=None,geometry=None)


def branch(seed):
    if type(seed) is not int:
        raise ValueError('fixture seed required')
    return digest([RULE, SIDE, X['REV'], seed])


def allocation(key,x,z,size):
    """Initial aggregate count for a dyadic square in the fixture."""
    if size not in (1,2,4,8,16,32,64) or (x+32)%size or (z+32)%size or (x,z) not in ALL:
        raise ValueError('unaligned subdivision')
    if size>1:
        return size*size//4
    return initial(key,x,z)


def initial(key,x,z):
    # Equal aggregate allocations down to 2x2. One occupied cell in each
    # terminal block, fixed by address even if no observer ever visits.
    i = sha256(f'{key}/{x//2}/{z//2}'.encode()).digest()[0] % 4
    return int(i == 2*(x%2)+z%2)


def block(t,x,z):
    a,b = x-(x-t)%2,z-(z-t)%2
    return ((a,b),(a+1,b),(a+1,b+1),(a,b+1))


def turn_block(values):
    # Cyclic permutation by local count. Each step conserves occupancy.
    n = sum(values)
    return values[-n:]+values[:-n]


def eager(seed,end):
    """Reference updates every block, including unwatched ones."""
    key = branch(seed)
    state = {p:initial(key,*p) for p in ALL}
    yield state
    for t in range(1,end+1):
        nxt = state.copy()
        for a in range(REGION.start+t%2,REGION.stop-1,2):
            for b in range(REGION.start+t%2,REGION.stop-1,2):
                cells = block(t,a,b)
                values = [state[p] for p in cells]
                nxt.update(zip(cells,turn_block(values)))
        state = nxt
        yield state


class Detail:
    """Branch-local cache. No identity or viewer order enters the rule."""
    def __init__(self,seed,checkpoint=None,trusted=None):
        key = self.key = branch(seed)

        self.start = 0
        if checkpoint is not None:
            if digest(checkpoint)!=trusted or checkpoint['branch']!=key:
                raise ValueError('checkpoint mismatch')
            self.start = checkpoint['tick']
            bits = checkpoint['bits']
            if (type(self.start) is not int or not 0<=self.start<=64 or
                    len(bits)!=len(ALL) or set(bits)!={'0','1'} or bits.count('1')!=1024):
                raise ValueError('invalid checkpoint')
            prior_state = dict(zip(sorted(ALL),map(int,bits)))
        start = self.start

        @lru_cache(maxsize=None)
        def cell(t,x,z):
            if t==start:
                return prior_state[x,z] if start else allocation(key,x,z,1)
            cells = block(t,x,z)
            if any(p not in ALL for p in cells):
                return cell(t-1,x,z)
            prior = [cell(t-1,*p) for p in cells]
            return turn_block(prior)[cells.index((x,z))]
        self.cell = cell

    def region(self,t,points):
        if type(t) is not int or not self.start<=t<=64 or not set(points)<=ALL:
            raise ValueError('outside experiment')
        return {p:self.cell(t,*p) for p in sorted(points)}

    def view(self,t,pose):
        points = X['window'](pose)
        known = {p for p in points if X['read'](X['REV'],p) is not None}
        return self.region(t,known),points-known


def fingerprint(state):
    return digest(sorted(state.items()))


def run(kind='split',end=30,seed=42):
    local = Detail(seed)
    raw = unique = checks = masked = 0
    frames = []
    path = X['path'](kind,end)
    for t,state in enumerate(eager(seed,end)):
        frame = path[t]
        if frame['stop']:
            raise ValueError('physical route blocked')
        if sum(state.values())!=SIDE**2//4:
            raise ValueError('conservation failure')
        joint, gaps = {}, set()
        for pose in frame['p']:
            visible,missing = local.view(t,pose)
            raw += len(visible)
            gaps.update(missing)
            for p,v in visible.items():
                if p in joint:
                    checks += 1
                    if joint[p]!=v:
                        raise ValueError('observer conflict')
                if state[p]!=v:
                    raise ValueError('late evaluation differs from eager')
                joint[p] = v
        unique += len(joint)
        masked += len(gaps)
        frames.append(dict(t=t,poses=frame['p'],visible=len(joint),masked=len(gaps),
                           occupied=sum(joint.values()),evaluated=local.cell.cache_info().misses,
                           checksum=fingerprint(joint)))
    return dict(route=kind,branch=local.key,raw=raw,unique=unique,shared=checks,masked=masked,
                eager=(end+1)*SIDE**2,local=local.cell.cache_info().misses,frames=frames)


def checkpoint_trial():
    # Charge all 49 global frames once, even if another user already paid for them.
    reference = eager(42,64)
    for t,state in enumerate(reference):
        if t==48:
            checkpoint = dict(tick=t,branch=branch(42),bits=''.join(str(state[p]) for p in sorted(ALL)))
            expected = digest(checkpoint)
            saved = json.dumps(checkpoint)
    points = X['window']((0,0))
    restored = Detail(42,json.loads(saved),expected)
    got = restored.region(64,points)
    if any(got[p]!=state[p] for p in points):
        raise ValueError('restart mismatch')
    return dict(tick=48,build=49*len(ALL),restart=restored.cell.cache_info().misses,
                bytes_utf8=len(saved.encode()),checksum=fingerprint(got))


def study():
    data = json.loads(P['OUT'].read_text())
    cuts = {}
    for t in (2,3,140,172,173):
        at = inspect(data,t)
        cuts[str(t)] = dict(events=len(at['events']),level=at['series']['level'],site=at['site'])
    cold = []
    points = X['window']((0,0))
    for t,state in enumerate(eager(42,64)):
        if t in (0,8,16,32,64):
            replay = Detail(42)
            part = replay.region(t,points)
            if any(state[p]!=v for p,v in part.items()):
                raise ValueError('cold revisit diverged')
            cold.append(dict(t=t,local=replay.cell.cache_info().misses,eager=(t+1)*SIDE**2,
                             checksum=fingerprint(part)))
    return dict(trace=PIN,cuts=cuts,rule=RULE,seed=42,revision=list(X['REV']),
                checkpoint=checkpoint_trial(),split=run(),apart=run('apart',16),loop=run('loop',60),cold=cold)


def review(data):
    """Export only the shared requested footprint and its masked cells."""
    routes = {}
    for k in ('split','apart','loop'):
        world = Detail(data['seed'])
        routes[k] = []
        for f in data[k]['frames']:
            union, gaps = {}, set()
            for pose in f['poses']:
                sample, missing = world.view(f['t'],pose)
                union.update(sample)
                gaps.update(missing)
            if fingerprint(union)!=f['checksum']:
                raise ValueError('display differs from checked footprint')
            routes[k].append([f['poses'],[p for p,v in sorted(union.items()) if v],
                              sorted(gaps),f['visible'],f['evaluated']])
    return r"""<!doctype html>
<html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Orion 8Q · Shared horizons</title>
<style>
*{box-sizing:border-box}body{background:#07151e;color:#edf6ef;font:16px/1.45 system-ui;margin:0}
main{max-width:1150px;margin:auto;padding:3vw}header,nav,.line{display:flex;align-items:center;justify-content:space-between;gap:8px;flex-wrap:wrap}
header{padding-bottom:14px;border-bottom:1px solid #34505b}header,small,output{font:13px/1.5 monospace;color:#a7c4cc;letter-spacing:.06em}
h1{font:normal clamp(34px,4vw,58px)/1.1 Georgia;margin:22px 0 10px}p{color:#b6cdd4;margin:8px 0 20px}
.grid{display:grid;grid-template-columns:1.25fr 1fr;gap:24px;align-items:start}section{background:#0d2430;border:1px solid #254553;border-radius:16px;padding:18px}
canvas{display:block;width:100%;aspect-ratio:1}button{font:inherit;border:1px solid #52717d;background:#102832;color:white;padding:8px 12px;border-radius:8px;cursor:pointer}
button[aria-pressed=true],button:hover{background:#8ce1d1;color:#081820}input{width:100%;accent-color:#8ce1d1;margin:20px 0}h2{font-size:18px;margin:14px 0 7px}
strong{font-size:26px;color:#8ce1d1;font-weight:500}aside{border-left:3px solid #ffba7a;padding:0 12px;color:#ffcf95;margin:16px 0}
progress{width:100%;height:12px;accent-color:#8ce1d1}footer{margin-top:18px;color:#95b4c0}
@media(max-width:760px){.grid{grid-template-columns:1fr;gap:10px}section{padding:12px}button{font-size:14px;padding:8px}header{margin-top:10px}}
</style><main>
<header><span>ORION &nbsp; / &nbsp; OBSERVATORY &nbsp; · &nbsp; 8Q</span><span>OFFLINE EXPERIMENT &nbsp; / &nbsp; 7X FLOOR</span></header>
<h1>One field, several viewpoints</h1>
<p>Move through the experiment. Each observer requests a circular patch. Where patches overlap, the same marks must appear to everyone.</p>
<div class="grid"><section><canvas id="map" width="768" height="768" aria-label="Overhead view of shared marker field"></canvas>
<div class="line"><small>WHITE · MARKER</small><small>RED × · MISSING</small><small>DARK · OUT OF VIEW</small></div></section>
<section><nav><button data-k="split">Split and return</button><button data-k="apart">Separate</button><button data-k="loop">Orbit × 3</button></nav>
<h2 class="line"><label for="step">Fixture step</label><output id="tick"></output></h2>
<input type="range" min="0" value="0" id="step">
<div class="line"><button id="back">← Previous</button><button id="next">Next →</button><button id="end">Last step</button></div>
<h2>Shared view</h2><div id="visible" aria-live="polite"></div>
<aside id="gap" hidden>One source tile is missing. Its marker stays hidden.</aside>
<h2>Work through this step</h2><strong id="fraction"></strong><progress id="bar" max="100"></progress>
<p id="counts"></p><small>Counts include earlier states needed to reconstruct each view. Scrubbing selects a precomputed prefix of the route.</small>
<h2>Why the boundary matters</h2><p>An area can keep changing after everyone leaves. A later visit must account for what could have reached it in the meantime.</p>
</section></div><footer>Anonymous markers in a bounded 64 × 64 test field. The circles show requests for detail, not physical sight lines. The test does not locate the Separatist breakthrough or simulate residents.</footer>
</main><script>
const routes=ROUTES_HERE, $=id=>document.getElementById(id), step=$('step'), c=$('map').getContext('2d');
let route='split';
const colors=['#61e0c8','#ffc279','#b59cff'],px=x=>390+12*x;
function circle(x,y,r){c.beginPath();c.arc(px(x),px(y),r,0,Math.PI*2)}
function draw(){
 const t=+step.value,[poses,marks,gaps,visible,work]=routes[route][t],full=(t+1)*4096;
 c.fillStyle='#081922';c.fillRect(0,0,768,768);
 c.strokeStyle='#19323e';c.lineWidth=1;
 for(let i=0;i<768;i+=48){c.beginPath();c.moveTo(i,0);c.lineTo(i,768);c.moveTo(0,i);c.lineTo(768,i);c.stroke()}
 c.lineWidth=2;c.strokeStyle='#466370';circle(0,0,240);c.stroke();
 poses.forEach(([x,y],i)=>{circle(x,y,96);c.fillStyle=colors[i]+'24';c.fill();c.strokeStyle=colors[i];c.stroke()});
 c.fillStyle='#fff';for(let [x,y] of marks){circle(x,y,3.6);c.fill()}
 poses.forEach(([x,y],i)=>{circle(x,y,9);c.strokeStyle=colors[i];c.lineWidth=4;c.stroke();c.fillStyle=colors[i];c.font='bold 18px monospace';c.fillText('ABC'[i],px(x)+10,px(y)-10)});
 for(let [x,y] of gaps){c.strokeStyle='#ff6464';c.beginPath();for(let d of [-1,1]){c.moveTo(px(x)-9,px(y)+9*d);c.lineTo(px(x)+9,px(y)-9*d)}c.stroke()}
 $('gap').hidden=!gaps.length;$('tick').textContent=t+' / '+step.max;
 $('visible').textContent=visible+' resolved cells · '+marks.length+' markers · '+gaps.length+' missing';
 $('fraction').textContent=(100*work/full).toFixed(1)+'% of full evaluation';
 $('bar').value=100*work/full;$('counts').textContent=work.toLocaleString('en-US')+' cell states evaluated on demand vs '+full.toLocaleString('en-US')+' for the full field.';
 $('back').disabled=t===0;$('next').disabled=t===+step.max
}
function select(k){route=k;step.max=routes[k].length-1;step.value=0;document.querySelectorAll('[data-k]').forEach(b=>b.setAttribute('aria-pressed',b.dataset.k===k));draw()}
document.querySelectorAll('[data-k]').forEach(b=>b.onclick=()=>select(b.dataset.k));
step.oninput=draw;$('back').onclick=()=>{step.stepDown();draw()};$('next').onclick=()=>{step.stepUp();draw()};$('end').onclick=()=>{step.value=step.max;draw()};select('split')
</script></html>
""".replace('ROUTES_HERE',json.dumps(routes,separators=(',',':')))


if __name__=='__main__':
    data = study()
    OUT.write_text(json.dumps(data,indent=2)+'\n')
    VIEW.write_text(review(data))
