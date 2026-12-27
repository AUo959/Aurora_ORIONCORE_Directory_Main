"""9C. Proposed routes, elapsed seconds, no live dispatch."""
import heapq
import json
import math
from pathlib import Path
import runpy

ROOT = Path(__file__).resolve().parents[1]
B = runpy.run_path(str(ROOT/'tools/ORION__ANALYSIS__WATCH_RELIEF__v1.0__2026-12-15.py'))
X = B['X']
T = X['transfer'](B['R'], B['G']['rpm'])
OUT = ROOT/'catalog/ORION__RESULTS__STATION_CIRCULATION__v1.0__2026-12-17.json'
VIEW = ROOT/'docs/ORION__MODEL__STATION_CIRCULATION__v1.0__2026-12-17.html'
RING = ['Transfer 0','Quarters 1','Galley and lounge','Quarters 3',
        'Transfer 4','Quarters 5','Exercise and pickup','Quarters 7']


def network(closed=(), signals=(True,)*5, access=(), queue=0):
    if type(queue)!=int or queue<0:
        raise ValueError('invalid queue')
    graph = {}
    def edge(a,b,length,kind='walk',extra=0):
        graph.setdefault(a,[])
        graph.setdefault(b,[])
        if kind in closed or a in closed or b in closed:
            return
        seconds = math.ceil(length)+extra
        for src,dst in ((a,b),(b,a)):
            graph[src].append((dst,seconds,kind,round(length,2)))
    for i,node in enumerate(RING):
        edge(node,RING[(i+1)%8],B['arc'](0,1))
    for i in (0,4):
        if X['release'](*signals) and 'bearing' not in closed:
            edge(RING[i],'Hub',B['R']-2,'spoke '+str(i),240-math.ceil(B['R']-2)+queue)
    edge('Hub','Medical',25)
    edge('Medical','Reception',12.5)
    edge('Hub','Station command',10)
    edge('Station command','Watch lobby',12.5)
    edge('Hub','Crossover',8,'crossing',10)
    edge('Crossover','Operations',10)
    edge('Operations','Engineering',12.5,'service')
    edge('Crossover','Core threshold',12.5,'service')
    edge('Core threshold','Refuge',12.5,'service')
    edge('Watch lobby','Upper collar',7.5,'crew tube',15)
    edge('Refuge','Upper collar',5,'reserve tube',15)
    if 'deck' in access:
        edge('Upper collar','Observatory deck',12+B['V']['routes'](8)['bridge'],'deck gate',15)
    if 'floor' in access:
        edge('Upper collar','Lower collar',66*math.asin(54/60),'shell lift',34)
        edge('Lower collar','Walking floor',6+B['V']['routes'](8)['floor'],'floor gate',15)
    if 'bay' in access:
        edge('Reception','MCP crew lock',30,'bay link',30)
    return graph


def route(graph,start,end):
    if start not in graph or end not in graph:
        return None
    todo=[(0,start,[])]
    seen=set()
    while todo:
        elapsed,node,path=heapq.heappop(todo)
        if node in seen:
            continue
        seen.add(node)
        if node==end:
            return dict(seconds=elapsed,legs=path)
        for dst,cost,mode,length in graph[node]:
            if dst not in seen:
                heapq.heappush(todo,(elapsed+cost,dst,path+[[dst,mode,length,cost]]))
    return None


def dispatch(count, lanes=2):
    """One dedicated car per spoke, staged at the wheel, empty returns."""
    if lanes not in (1,2) or type(count)!=int or count<0:
        raise ValueError('invalid batch')
    free=[(0,i) for i in range(lanes)]
    trips=[]
    for offset in range(0,count,6):
        start,car=heapq.heappop(free)
        trips.append(dict(car=car,seats=min(6,count-offset),hub=start+240))
        heapq.heappush(free,(start+480,car))
    return trips


def study():
    cases={'Restricted':{},'Design trial':{},'One spoke':dict(closed=['spoke 0']),
           'Bearing offline':dict(closed=['bearing']), 'Crew tube closed':dict(closed=['crew tube']),
           'Cargo window':dict(closed=['service']), 'Next car':dict(queue=480)}
    graphs={k:network(access=() if k=='Restricted' else ('deck','floor','bay'),**v)
            for k,v in cases.items()}
    return dict(graphs=graphs,batches={str(n):dispatch(16,n) for n in (1,2)})


def render(data):
    return """<!doctype html><meta charset=utf-8><meta name=viewport content="width=device-width">
<title>Orion · Meridian</title><style>body{background:#0d2033;color:#edf5ff;font:17px system-ui;margin:5% auto;width:92%;max-width:930px}
select,td,th{padding:.6em}select,h1,th{background:#10283b;color:#6ce6cc}td,th{text-align:left;border-bottom:1px solid #456}
label{display:inline-block;margin:6px}h2{color:#ffce83}section{overflow:auto}</style>
ORION / 9C · PROPOSED NETWORK<h1>Meridian · route planner</h1>
<label>Trial <select id="trial"></select></label><label>From <select id="origin"></select></label>
<label>To <select id="dest"></select></label><h2 id="result"></h2>
<section><table><thead><tr><th>Next stop<th>Connection<th>Metres<th>Seconds</thead><tbody id="legs"></tbody></table></section>
<p>Design allowances only. Restricted excludes the deck, floor and bay gates. The bay ends at the crew lock. Times begin at a sector centre or designated stop.</p>
<script>const graphs="""+json.dumps(data['graphs'])+""";
for(const k of Object.keys(graphs))trial.add(new Option(k,k));
for(const s of [originSelect(),dest])for(const k of Object.keys(graphs['Design trial']))s.add(new Option(k,k));
function originSelect(){return document.getElementById('origin')}
trial.value='Design trial';originSelect().value='Quarters 1';dest.value='Observatory deck';
function draw(){const g=graphs[trial.value],q=[[0,originSelect().value,[]]],seen=new Set();
legs.replaceChildren();result.textContent='No available route';
while(q.length){q.sort((a,b)=>a[0]-b[0]);const [t,k,path]=q.shift();if(seen.has(k)||!g[k])continue;seen.add(k);
if(k===dest.value){result.textContent=Math.floor(t/60)+' min '+t%60+' s';for(const a of path){const tr=legs.insertRow();for(const v of a)tr.insertCell().textContent=v}return}
for(const [n,c,m,l] of g[k])q.push([t+c,n,[...path,[n,m,l,c]]])}}
for(const s of document.querySelectorAll('select'))s.onchange=draw;draw()</script>"""


if __name__=='__main__':
    data=study()
    OUT.write_text(json.dumps(data,indent=2)+'\n')
    VIEW.write_text(render(data)+'\n')
