"""7B. Offline interval on the existing L1 ledgers and watch interfaces."""
from collections import Counter
from pathlib import Path
import hashlib
import json
import os
import random
import runpy
import sys

TOOLS = Path(__file__).resolve().parent
ROOT = TOOLS.parent
A = runpy.run_path(str(TOOLS / "ORION__ANALYSIS__INTEGRATED_STATION__v1.0__2026-12-13.py"))
L = A["LIFE"]
P = A["P4"]
HOURS = 180*24
PORT_HASH = "3ccaa698271c0f631b35d744a7c4183eeae2f24d61e592eb513691cc6a8eb684"
STATE = json.loads((ROOT / "catalog/ORION__REFERENCE__INTEGRATED_STATION__v1.0__2026-12-13.json").read_text())


def roster():
    shifts = {f"fixture-{s}-{i}": s for s, n in
              (("Alpha", 19), ("Bravo", 16), ("Charlie", 7), ("Delta", 6)) for i in range(n)}
    crew = [dict(name=k, entity_id=k) for k in shifts]
    return L["simulate"](shifts, crew, L["load_model"](), 0, HOURS)


def inputs():
    v, _ = A["RES"]["reconcile"](Path(os.environ.get("CANONREC", "../canon")),
                                  Path(os.environ.get("CLOUDBANK", "../aurora-cloudbank-symbolic")))
    if A["registers"]() != STATE["registers"] or A["E"]["basis"]() != STATE["evidence"]:
        raise ValueError("rebuild 7A before continuing")
    return v


def supply(v, arrival, buffer, seats, prior, high=False):
    if arrival < 0 or buffer < 0 or seats not in (0, 8):
        raise ValueError("invalid interval")
    b = STATE["evidence"]
    load = A["service"](b, v, seats, prior)
    manifest = load["routine"]
    # Same opening inventory across both passenger cases. No protected stock.
    base = A["service"](b, v, 0)["routine"]
    accounts = {k: P["stock"](value*buffer/180) for k, value in base.items()}
    draw = (v["ration"]["drink"]+v["ration"]["hygiene"])*(1-v["loop"])
    people_days = 0
    for day in range(180):
        people = 48 + (seats if 61 <= day < 64 else 0)
        people_days += people
        need = dict(food_kg=people*P["FOOD"], water_l=people*draw, titanium_kg=v["titanium"]/30)
        for k, amount in need.items():
            P["debit"](accounts[k], day, manifest[k] if day == arrival else 0, amount)
    required = load["high_demand_t" if high else "required_t"]
    routine = sum(manifest.values())/1000
    if routine > b["lot"]:
        raise ValueError("routine manifest exceeds slot")
    return dict(arrival=arrival, buffer=buffer, seats=seats, overdue=8-seats, prior=prior,
                high=high, person_days=people_days, receipt=arrival < 180,
                first_gap={k: x["first_gap"] for k, x in accounts.items()},
                unmet={k: round(x["unmet"], 4) for k, x in accounts.items()},
                closing={k: round(x["remaining"], 4) for k, x in accounts.items()},
                unmanifested_t=round(max(0., required-b["lot"]), 4),
                maintenance_awaited_t=round(required-routine if arrival >= 180 else max(required-b["lot"], 0), 4))


def station_types():
    folder = Path(os.environ.get("CLOUDBANK", "../aurora-cloudbank-symbolic")).resolve()/"simulation"
    source = folder/"orion_station_simulation_v2.py"
    if hashlib.sha256(source.read_bytes()).hexdigest() != "3b0eb8f4e0c573b7db8344b26f58cd8acd2f1f0d4bbfdc89425da4c43be2cdbc":
        raise ValueError("station revision mismatch")
    sys.path.insert(0, str(folder))
    try:
        return runpy.run_path(str(source))
    finally:
        sys.path.pop(0)


def watch(sim, supply_row, station, split=True, cooling=18., supply_mw=18., workers=1, receipt_hour=6):
    """One constrained specialist pool per shift. Pause work across shift changes."""
    if workers not in (1, 2) or receipt_hour not in range(24):
        raise ValueError("unknown staffing")
    coord = station["AssignmentCoordinator"](random.Random(808))
    staff = {name: station["Agent"](name, "fixture", name, 1., focus_keywords={"systems"})
             for name in sim["state"] if int(name.rsplit("-", 1)[1]) < workers}
    ops = STATE["operations"]["engine"]
    tasks, done, counts = {}, set(), Counter()
    receipt_finished = None
    hourly = []
    gaps = [x for x in supply_row["first_gap"].values() if x is not None]
    for h in range(HOURS):
        day, clock = divmod(h, 24)
        if gaps and day >= min(gaps):
            break
        handover = clock in (2, 6, 14, 22)
        if handover:
            tasks[f"watch-{h}"] = station["Task"](f"watch-{h}", "watch", 1, 1, semantic_tags={"systems"})
        if day == supply_row["arrival"] and clock == receipt_hour:
            tasks["receipt"] = station["Task"]("receipt", "receipt", 6, 6, semantic_tags={"logistics"})
        if clock == 6 and day % 7 == 0:
            tasks[f"care-{h}"] = station["Task"](f"care-{h}", "care", 4, 4, semantic_tags={"maintenance"})
        # Keep freight in transit only while handling the delivered load.
        active = "receipt" in tasks and not tasks["receipt"].completed
        access = A["routes"](split)["paths"]["replacement"][1]
        check = A["screen"](split, [access] if active else (), supply=supply_mw, cooling=cooling)
        blocked = handover and not check["routes"]["available"]["handover"]
        counts["blocked_handovers"] += int(blocked)
        eligible = L["on_shift_awake"](sim, h)
        team = {k: agent for k, agent in staff.items() if k in eligible}
        for agent in team.values():
            agent.assigned_task = None
        pending = {k: task for k, task in tasks.items() if not task.completed and
                   (task.name != "watch" or check["routes"]["available"]["handover"])}
        for task in pending.values():
            task.assignees.clear()
        coord.assign(team, pending, done)
        bonus = 0
        for agent in team.values():
            task = pending.get(agent.assigned_task)
            if task is None or task.completed:
                continue
            task.work(1)
            counts["worker_hours"] += 1
            if task.completed:
                if task.name == "receipt":
                    receipt_finished = h+1-(supply_row["arrival"]*24+receipt_hour)
                done.add(task.id)
                counts[task.name] += 1
                if task.semantic_tags.intersection(ops["service_tags"]):
                    bonus += 1
                    counts["late_services"] += int(int(task.id.split("-")[1]) < h)
        # Handover block affects turnover only. A utility deficit is a hold.
        utility = any(g != "handover" for g in check["watch_gaps"])
        overdue = any(t.name == "watch" and not t.completed for t in tasks.values())
        turns = 0 if utility or overdue or not team else min(ops["ceiling"], ops["base"]+bonus)
        hourly.append(turns)
        counts["held_hours"] += int(not turns)
        tasks = {k: v for k, v in tasks.items() if not v.completed}
    return dict(handling_elapsed_h=receipt_finished, hours=len(hourly), turns=sum(hourly), pending=len(tasks),
                counts=dict(counts), uninterrupted_days=sum(all(hourly[i:i+24])
                for i in range(0, len(hourly)-23, 24))), hourly


def engine_replay(hourly):
    sys.path.insert(0, str(ROOT/"GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS"))
    try:
        from engine_advanced import GUMASAdvancedEngine
        engine = GUMASAdvancedEngine(seed=808)
        engine.init_scenario()
        checkpoints = []
        for h, turns in enumerate(hourly, 1):
            if turns:
                last = engine.run(turns)[-1].turn
            if h % 720 == 0:
                checkpoints.append(last if sum(hourly[:h]) else 0)
        return dict(executed=len(engine.get_advanced_history()), checkpoints=checkpoints)
    finally:
        sys.path.pop(0)


def optional_port():
    path = os.getenv("LIORA_PORT")
    if not path:
        return None
    if hashlib.sha256(Path(path).read_bytes()).hexdigest() != PORT_HASH:
        raise ValueError("unreviewed display interface")
    return runpy.run_path(path)


class Session:
    """Synthetic private local preference, independent of the invitation policy."""
    def __init__(self, seed, choices):
        self.rng = random.Random(seed)
        self.favorite = self.rng.choice(choices)
        self.choices = choices
        self.action = self.next_action = None

    def choose(self, step, room, offer, free):
        self.action = None
        if free and self.next_action and self.next_action[0] == step:
            self.action = self.next_action
        elif free and offer and self.rng.random() < (.55 if offer.activity == self.favorite else .1):
            self.action = (step, room, offer.activity)
        self.next_action = None

    def present_for(self, step, room, activity):
        return self.action == (step, room, activity)

    def reflect(self, step, room, activity):
        if self.present_for(step, room, activity) and self.rng.random() < .5:
            self.next_action = (step+1, room, self.rng.choice((activity, self.favorite)))


def social(sim, port, installed=False, seed=808):
    if port is None:
        return None
    choices = port["SOCIAL_ACTIVITIES"]
    room = "Crew Lounge"
    panel = port["Display"]("7B-test", room, frozenset({"screen"}), None, frozenset(choices),
                            installed=installed, powered=True, available=True)
    rng = random.Random(seed)
    actors = {name: Session(seed+1+i, choices) for i, name in enumerate(sim["state"])}
    events = []
    offered = delivered = 0

    def initiate(clock, options):
        return rng.choice(options) if clock in (19, 20, 21) and rng.random() < .06 else None

    sys.path.insert(0, str(TOOLS))
    try:
        for h in range(HOURS):
            proposal = port["liora_offer"](sim, h, panel, initiate)
            if proposal:
                offered += 1
                panel.acknowledge(proposal, True)
            shown = panel.view(room=room)
            delivered += int(shown is not None)
            for name, actor in actors.items():
                free = sim["state"][name]["hours"][h]["activity"] in ("personal", "recreation")
                actor.choose(h, room, shown if free else None, free)
            for activity in choices:
                atom = port["shared_activity"](sim, h, f"fixture-hour-{h}", room, activity, actors)
                if atom:
                    events.append(dict(hour=h, activity=activity, fresh_display=shown is not None))
                    for actor in actors.values():
                        actor.reflect(h, room, activity)
            panel.end()
    finally:
        sys.path.pop(0)
    return dict(proposed=offered, delivered=delivered, events=events)


def proposals(holds, available=6):
    """Independent dispatch objectives. Leave differences unresolved."""
    possible = range(available, 24)
    earliest = min(possible)
    continuity = min(possible, key=lambda h: (holds[h], h))
    return dict(logistics=earliest, watch=continuity, agreement=earliest == continuity)


def report(engine=False):
    v = inputs()
    sim = roster()
    station = station_types()
    days = [x["first_receipt"] for x in STATE["evidence"]["calendar"].values()]
    grid = [supply(v, day, buffer, seats, prior, high) for day in days
            for buffer in (90, 180, 210) for seats in (0, 8) for prior in (False, True)
            for high in (False, True)]
    plans = {}
    for label, opts, changes in (
            ("reference", {}, {}), ("shared", {}, dict(split=False)),
            ("two_workers", {}, dict(workers=2)), ("unverified_cooling", {}, dict(cooling=None)),
            ("derated", {}, dict(supply_mw=16.2)), ("delayed", dict(arrival=223), {}),
            ("missed", dict(arrival=340), {}), ("no_relief", dict(seats=0), {}),
            ("limited", dict(buffer=90), {}), ("tight", dict(buffer=180, arrival=223), {})):
        params = dict(arrival=163, buffer=210, seats=8, prior=True)
        params.update(opts)
        row = supply(v, **params)
        result, schedule = watch(sim, row, station, **changes)
        plans[label] = dict(stock=row, operations=result)
        if label == "reference":
            nominal = schedule
    # Same manifest, day and labor. Change only the start of the service movement.
    timing = {}
    for split in (False, True):
        timing["split" if split else "shared"] = [
            watch(sim, plans["reference"]["stock"], station, split=split,
                  receipt_hour=h)[0]["counts"]["held_hours"] for h in range(24)]
    port = optional_port()
    return dict(phase="7B", live=False, proposals={k: proposals(v) for k, v in timing.items()},
                receipt_hour_sweep=timing, windows=grid, plans=plans,
                activity_hours=dict(sum((Counter(x) for x in sim["occupancy"].values()), Counter())),
                engine=engine_replay(nominal) if engine else None,
                no_display=social(sim, port), fixture=social(sim, port, True))


if __name__ == "__main__":
    print(json.dumps(report(os.getenv("ORION_7B_ENGINE") == "1"), indent=2, allow_nan=False))
