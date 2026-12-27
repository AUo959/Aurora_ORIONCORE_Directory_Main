#!/usr/bin/env python3
"""
crew_life.py — the human layer of Orion Station.

High fidelity means the crew are people, not task-executors: they sleep, eat,
shower, use the head, take recreation, and tire. This models each L1 crew
member's circadian and physiological state on the canonical Alpha/Bravo/
Charlie/Delta shift rotation (canon: orion_station_life_infrastructure.md),
tracks their needs and the station's life-support load, and exposes the
on-shift-awake set + per-crew fatigue so a watch only works the crew who are
actually on duty and rested.

Per crew, per station-hour, exactly one activity:
    on_shift | asleep | meal | hygiene | recreation | personal

Needs tracked: sleep_debt, hunger, hygiene, morale, bathroom events.
Fatigue derives from sleep_debt (real circadian fatigue, not just work).
Consumables: water (showers + head into the 98% loop), galley portions,
O2/CO2 (scrubber load).

Usage:
    python3 tools/crew_life.py day                 # one 24h station day, all crew
    python3 tools/crew_life.py day --start 6 --hours 24
    python3 tools/crew_life.py shifts              # show shift assignments
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from collections import defaultdict
from dataclasses import dataclass, field
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
MODEL_PATH = REPO_ROOT / "catalog" / "crew_life_model.json"

# Resolve the canon L1 roster the SAME way the hour_aboard harness does, so the
# two tools cannot drift apart: the canonical layout nests CanonRec under
# GUMAS_SIM_2.5/, but a flat multi-repo checkout keeps it as a sibling of this
# repo. hour_aboard owns the layout-flexible marker lookup (see its
# CANON_CHARACTERS); reuse it. Fall back to the nested default if hour_aboard is
# not importable, preserving the original behaviour.
sys.path.insert(0, str(REPO_ROOT / "tools"))
try:
    import hour_aboard as _hour_aboard

    CANON_CHARACTERS = _hour_aboard.CANON_CHARACTERS
except Exception:  # pragma: no cover - defensive fallback to the canonical nested layout
    CANON_CHARACTERS = REPO_ROOT / "GUMAS_SIM_2.5" / "CanonRec" / "canon" / "L1" / "characters"

# Command/senior roles we guarantee across all four shifts for coverage.
COMMAND_HINTS = ("Commander", "Executive Officer", "XO", "Chief", "Officer", "Lt", "Lieutenant")


def load_model() -> dict:
    return json.loads(MODEL_PATH.read_text())


def load_crew() -> list[dict]:
    crew = []
    for path in sorted(CANON_CHARACTERS.glob("ORION.ENTITY.*.md")):
        front = path.read_text().split("---", 2)[1]
        f = dict(re.findall(r'^(\w+):\s*"(.*)"\s*$', front, re.MULTILINE))
        crew.append({"entity_id": f.get("entity_id", path.stem),
                     "name": f.get("display_name") or f.get("name", path.stem),
                     "role": f.get("role", ""), "division": f.get("division", "")})
    return crew


def assign_shifts(crew: list[dict], model: dict) -> dict[str, str]:
    """Deterministic shift assignment, weighted per canon manning, with at
    least one command/senior officer guaranteed on every shift."""
    shifts = list(model["shifts"])
    order = sorted(crew, key=lambda c: c["entity_id"])
    assignment: dict[str, str] = {}

    # Seed each shift with one senior officer for coverage.
    seniors = [c for c in order if any(h in c["role"] for h in COMMAND_HINTS)]
    for i, shift in enumerate(shifts):
        if i < len(seniors):
            assignment[seniors[i]["name"]] = shift

    # Weighted round-robin for the rest (stable by entity_id).
    weights = [(s, model["shifts"][s]["weight"]) for s in shifts]
    cumulative, acc = [], 0.0
    for s, w in weights:
        acc += w
        cumulative.append((acc, s))
    total = acc
    for idx, c in enumerate(order):
        if c["name"] in assignment:
            continue
        point = ((idx * 0.6180339887) % 1.0) * total  # golden-ratio low-discrepancy
        assignment[c["name"]] = next(s for cum, s in cumulative if point <= cum)
    return assignment


def _in_window(hour: int, window: list[int]) -> bool:
    """Window may wrap past 24 (e.g. sleep [22, 29] == 22:00–05:00)."""
    start, end = window
    h = hour % 24
    if end <= 24:
        return start <= h < end
    return h >= start or h < (end - 24)


def simulate(crew_shifts: dict[str, str], crew: list[dict], model: dict,
             start_hour: int, hours: int) -> dict:
    sh = model["shifts"]
    meals = model["meal_services"]
    rhythm = model["rhythm"]
    n = model["needs"]
    cons = model["consumables"]
    fat = model["fatigue"]
    by_name = {c["name"]: c for c in crew}

    # Deterministic per-crew shower hour within their off-awake time.
    state = {}
    for name, shift in crew_shifts.items():
        state[name] = {"sleep_debt": 4.0, "hunger": 2.0, "hygiene": 6.0, "morale": 6.0,
                       "meals_taken": set(), "showered_today": False, "bathroom_events": 0,
                       "meals_eaten": 0, "peak_sleep_debt": 4.0, "hours": []}

    consumables = {"water_drawn_l": 0.0, "water_recycled_l": 0.0,
                   "galley_portions": 0.0, "co2_kg": 0.0, "o2_kg": 0.0}
    occupancy = defaultdict(lambda: defaultdict(int))  # hour -> activity -> count

    for step in range(hours):
        clock = (start_hour + step) % 24
        day_boundary = clock == 0
        for name, shift in crew_shifts.items():
            st = state[name]
            if day_boundary:
                st["meals_taken"].clear(); st["showered_today"] = False
            work_w, sleep_w = sh[shift]["work"], sh[shift]["sleep"]
            asleep = _in_window(clock, sleep_w)
            on_shift = _in_window(clock, work_w)

            activity = None
            if asleep:
                activity = "asleep"
                st["sleep_debt"] = max(0.0, st["sleep_debt"] - n["sleep_recovery_per_sleep_hour"])
                consumables["co2_kg"] += cons["co2_kg_per_asleep_hour"]
            else:
                st["sleep_debt"] = min(n["sleep_debt_max"], st["sleep_debt"] + n["sleep_debt_per_awake_hour"])
                st["hunger"] += n["hunger_per_awake_hour"]
                st["hygiene"] += n["hygiene_per_hour"]
                consumables["co2_kg"] += cons["co2_kg_per_awake_hour"]
                consumables["o2_kg"] += cons["o2_kg_per_awake_hour"]
                # bathroom: ~even across waking hours
                if (step + hash(name)) % max(2, 16 // max(1, n["bathroom_uses_per_day"])) == 0:
                    st["bathroom_events"] += 1
                    drawn = cons["bathroom_water_liters"]
                    consumables["water_drawn_l"] += drawn
                    consumables["water_recycled_l"] += drawn * cons["water_recycle_efficiency"]

                # Eating is independent of duty: a crew grabs a meal at a meal
                # service whether on or off shift (canon: lunch is shift
                # overlap). This is what stops on-shift crew starving.
                meal_now = next((m for m, w in meals.items() if _in_window(clock, w)), None)
                rec_now = _in_window(clock, rhythm["recreation"])
                ate = False
                if meal_now and meal_now not in st["meals_taken"]:
                    st["meals_taken"].add(meal_now)
                    st["hunger"] = 0.0
                    st["meals_eaten"] += 1
                    consumables["galley_portions"] += cons["meal_portions_per_serving"]
                    ate = True
                st["peak_sleep_debt"] = max(st["peak_sleep_debt"], st["sleep_debt"])

                if on_shift:
                    activity = "on_shift"
                    st["morale"] = max(0.0, st["morale"] - n["morale_work_drain"])
                elif ate:
                    activity = "meal"
                elif not st["showered_today"] and st["hygiene"] >= 6.0:
                    activity = "hygiene"
                    st["showered_today"] = True
                    st["hygiene"] = 0.0
                    drawn = cons["shower_water_liters"]
                    consumables["water_drawn_l"] += drawn
                    consumables["water_recycled_l"] += drawn * cons["water_recycle_efficiency"]
                elif rec_now:
                    activity = "recreation"
                    st["morale"] = min(10.0, st["morale"] + n["morale_recreation_gain"])
                else:
                    activity = "personal"

            fatigue = min(fat["max_fatigue"], st["sleep_debt"] * fat["sleep_debt_to_fatigue"])
            st["hours"].append({"clock": clock, "activity": activity,
                                "sleep_debt": round(st["sleep_debt"], 1),
                                "hunger": round(st["hunger"], 1),
                                "fatigue": round(fatigue, 1)})
            occupancy[step][activity] += 1

    # deficits: chronic deprivation, not a transient pre-meal dip. Flag crew
    # who peaked at near-max sleep debt, or were genuinely underfed for the
    # window length (< 1 meal per ~8 waking hours).
    deficits = []
    # ~1 meal per 10 waking-ish hours; a shift worker who sleeps through one
    # service and eats the other two is fed, not underfed.
    expected_meals = max(1, hours // 10)
    debt_cap = n["sleep_debt_max"] * 0.9
    for name, st in state.items():
        chronic_tired = st["peak_sleep_debt"] >= debt_cap
        underfed = st["meals_eaten"] < expected_meals and hours >= 10
        if chronic_tired or underfed:
            deficits.append({"name": name, "peak_sleep_debt": round(st["peak_sleep_debt"], 1),
                             "meals_eaten": st["meals_eaten"],
                             "reason": "chronic fatigue" if chronic_tired else "underfed"})

    return {"start_hour": start_hour, "hours": hours, "crew_count": len(crew_shifts),
            "shifts": crew_shifts, "state": state, "occupancy": dict(occupancy),
            "consumables": {k: round(v, 2) for k, v in consumables.items()},
            "deficits": deficits, "by_name": by_name}


def norm_name(name: str) -> str:
    """Normalize a crew name to bridge canon display names and sim-loader
    names (titles differ: 'Commander Alex Thorne' vs 'Alex Thorne')."""
    n = name.lower()
    for t in ("dr.", "prof.", "lt.", "cmdr.", "commander", "chief", "cadet",
              "ensign", "captain", "lieutenant"):
        n = n.replace(t, "")
    return re.sub(r"[^a-z]", "", n)


def on_shift_awake(sim: dict, step: int) -> set[str]:
    """The crew eligible to work at a given simulated step (on shift, awake)."""
    return {name for name, st in sim["state"].items()
            if step < len(st["hours"]) and st["hours"][step]["activity"] == "on_shift"}


def on_shift_awake_norm(sim: dict, step: int) -> list[str]:
    return sorted(norm_name(n) for n in on_shift_awake(sim, step))


def fatigue_norm_map(sim: dict, step: int) -> dict[str, float]:
    return {norm_name(name): st["hours"][step]["fatigue"]
            for name, st in sim["state"].items() if step < len(st["hours"])}


def render_md(sim: dict, model: dict) -> str:
    sh = model["shifts"]
    lines = [f"# Crew Life — {sim['hours']}h from station hour {sim['start_hour']:02d}:00",
             "", f"**Crew:** {sim['crew_count']} | shifts: " +
             ", ".join(f"{s} {sum(1 for v in sim['shifts'].values() if v == s)}" for s in sh),
             ""]
    lines.append("## Occupancy by hour (who is doing what)")
    acts = ["on_shift", "asleep", "meal", "hygiene", "recreation", "personal"]
    lines.append("| hour | " + " | ".join(acts) + " |")
    lines.append("|" + "---|" * (len(acts) + 1))
    for step in range(sim["hours"]):
        clock = (sim["start_hour"] + step) % 24
        row = sim["occupancy"].get(step, {})
        lines.append(f"| {clock:02d}:00 | " + " | ".join(str(row.get(a, 0)) for a in acts) + " |")
    c = sim["consumables"]
    lines += ["", "## Life-support load (the station must sustain them)",
              f"- Water drawn: {c['water_drawn_l']} L | recycled (98% loop): {c['water_recycled_l']} L "
              f"| net make-up: {round(c['water_drawn_l'] - c['water_recycled_l'], 2)} L",
              f"- Galley portions served: {c['galley_portions']}",
              f"- CO2 produced (scrubber load): {c['co2_kg']} kg | O2 consumed: {c['o2_kg']} kg", ""]
    if sim["deficits"]:
        lines.append("## ⚠ Crew in deficit (chronic over the window)")
        for d in sim["deficits"]:
            lines.append(f"- {d['name']}: {d['reason']} "
                         f"(peak sleep-debt {d['peak_sleep_debt']}, meals {d['meals_eaten']})")
    else:
        lines.append("## Crew status: all adequately rested and fed across the window ✅")
    return "\n".join(lines) + "\n"


def run_day(start_hour: int, hours: int) -> dict:
    model = load_model()
    crew = load_crew()
    shifts = assign_shifts(crew, model)
    return simulate(shifts, crew, model, start_hour, hours)


# Review-only station actions. No installed endpoints or grants are assumed.
# Room vocabulary: CloudBank simulation/ORION_STATION_ARCHITECTURE.md
# blob c0daafca6324b3ae277afd048a81fdb13e38b8c1.
SOCIAL_ROOMS = frozenset({"Crew Lounge", "Mess Hall"})
SOCIAL_ACTIVITIES = ("movie night", "coffee", "story swap")
AVATARS = ("Liora the comet", "Liora the starling")


@dataclass(frozen=True, eq=False)
class Appearance:
    """One proposed Liora appearance on one display endpoint."""

    endpoint: str
    mode: str
    avatar: str
    activity: str
    audience: object = field(repr=False)


@dataclass
class Display:
    """Proposed port. The station adapter owns grants, state changes and render ACKs."""

    # A light field is a fixed optical panel bank. Bounds are local viewing
    # coordinates, not avatar travel limits. No audio or tracking by default.
    name: str
    room: str
    modes: frozenset[str]
    audience: object = field(repr=False)  # None = room, otherwise opaque session capability
    grants: frozenset[str]
    bounds: tuple[tuple[float, float], ...] = ()
    installed: bool = False
    powered: bool = False
    available: bool = False
    _pending: Appearance | None = field(default=None, init=False, repr=False)
    _active: Appearance | None = field(default=None, init=False, repr=False)

    def _ready_for(self, request: Appearance) -> bool:
        """The named endpoint is installed, powered, available and for this audience."""
        live = self.installed and self.powered and self.available
        return bool(self.name) and self.name == request.endpoint and live and request.audience is self.audience

    def _activity_allowed(self, request: Appearance) -> bool:
        """A granted activity and avatar: talk in private, a social activity in a social room."""
        if request.activity not in self.grants or request.avatar not in AVATARS:
            return False
        if self.audience is not None:
            return request.activity == "talk"
        return self.room in SOCIAL_ROOMS and request.activity in SOCIAL_ACTIVITIES

    def _valid_light_field(self) -> bool:
        """A public light field needs three ordered viewing bounds."""
        return (self.audience is None and len(self.bounds) == 3
                and all(low < high for low, high in self.bounds))

    def _mode_allowed(self, request: Appearance) -> bool:
        """A supported mode: any screen, or a light field that passes its own checks."""
        if request.mode not in self.modes:
            return False
        return request.mode == "screen" or (request.mode == "light-field" and self._valid_light_field())

    def supports(self, request: Appearance) -> bool:
        """True only when this display may show exactly this appearance now."""
        return (self._ready_for(request) and self._activity_allowed(request)
                and self._mode_allowed(request))

    def request(self, proposal: Appearance) -> bool:
        """Hold one supported proposal until the adapter acknowledges a render."""
        if self._active or self._pending or not self.supports(proposal):
            return False
        self._pending = proposal
        return True

    def acknowledge(self, proposal: Appearance, showing: bool) -> None:
        """Activate the pending proposal only on a matching render acknowledgement."""
        if self._pending is proposal:
            self._pending = None
            if showing and self.supports(proposal):
                self._active = proposal

    def update(self, *, powered: bool, available: bool) -> None:
        """Record power and availability; losing either ends any appearance."""
        self.powered, self.available = powered, available
        if not powered or not available:
            self.end()

    def end(self) -> None:
        """Clear any pending or active appearance."""
        self._active = self._pending = None

    @property
    def occupied(self) -> bool:
        """True while an appearance is active and still supported."""
        if self._active and not self.supports(self._active):
            self.end()
        return self._active is not None

    def view(self, *, session=None, room=None, position=()) -> Appearance | None:
        """Called locally by the viewer. Never persist the viewpoint or viewer."""
        if not self.occupied:
            return None
        if self.audience is not None:
            return self._active if session is self.audience else None
        if room != self.room:
            return None
        if self._active.mode == "light-field" and not self._within_bounds(position):
            return None
        return self._active

    def _within_bounds(self, position) -> bool:
        """The viewer stands inside all three viewing bounds."""
        if len(position) != len(self.bounds) or len(position) != 3:
            return False
        return all(lo <= x <= hi for (lo, hi), x in zip(self.bounds, position))  # noqa: B905 (lengths checked; py3.9)

    def private_check_in(self, session, respond) -> None:
        """Session owns all dialogue and response handling. Consume the offer once."""
        if session is None or self.view(session=session) is None:
            return
        invitation = self._active
        self.end()
        respond(invitation)


def _offer_options(display, session):
    """Every appearance this display supports for this audience, in a fixed order."""
    activities = ("talk",) if session is not None else SOCIAL_ACTIVITIES
    candidates = (Appearance(display.name, mode, avatar, activity, session)
                  for activity in activities for avatar in AVATARS
                  for mode in ("screen", "light-field"))
    return tuple(proposal for proposal in candidates if display.supports(proposal))


def _in_watch(watch, step):
    """The step falls inside the watch."""
    return 0 <= step < watch["hours"]


def liora_offer(watch, step, display, choose, *, session=None):
    """Liora's chooser may pass. Only public watch time, never crew assessments."""
    if session is not display.audience or display.occupied:
        return None
    options = _offer_options(display, session)
    if not options or not _in_watch(watch, step):
        return None
    proposal = choose((watch["start_hour"] + step) % 24, options)
    return proposal if proposal in options and display.request(proposal) else None


def _joined(watch, step, room, activity, actors):
    """Entity ids of off-duty crew whose own session attests being present."""
    joined = set()
    seen_sessions = set()
    for name, actor in actors.items():
        if name not in watch["state"] or id(actor) in seen_sessions:
            continue
        seen_sessions.add(id(actor))
        off_duty = watch["state"][name]["hours"][step]["activity"] in ("personal", "recreation")
        if off_duty and actor.present_for(step, room, activity) is True:
            joined.add(watch["by_name"][name]["entity_id"])
    return joined


def shared_activity(watch, step, occurred_at, room, activity, actors):
    """Collect concurrent, voluntary actions from station-bound crew sessions."""
    # An invitation is neither necessary nor sufficient. Sessions attest actual
    # participation here and now, including crew-initiated follow-ons. No RSVP
    # ledger, observer list, assessment or private channel reaches the chronicle.
    if room not in SOCIAL_ROOMS or activity not in SOCIAL_ACTIVITIES or not _in_watch(watch, step):
        return None
    if len(_joined(watch, step, room, activity, actors)) < 2:
        return None
    from station_chronicle import atom

    return atom(occurred_at, "STAGING", "simulation", "shared_activity",
                f"{activity} in {room}", [], "crew_life")


def cmd_day(args) -> int:
    model = load_model()
    sim = run_day(args.start, args.hours)
    print(render_md(sim, model))
    return 0


def cmd_shifts(args) -> int:
    model = load_model()
    crew = load_crew()
    shifts = assign_shifts(crew, model)
    by_shift = defaultdict(list)
    for name, s in shifts.items():
        by_shift[s].append(name)
    for s in model["shifts"]:
        members = sorted(by_shift[s])
        print(f"{s} ({model['shifts'][s]['manning']}, {len(members)}): {', '.join(members)}")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="command", required=True)
    d = sub.add_parser("day"); d.add_argument("--start", type=int, default=6); d.add_argument("--hours", type=int, default=24)
    sub.add_parser("shifts")
    args = parser.parse_args()
    return {"day": cmd_day, "shifts": cmd_shifts}[args.command](args)


if __name__ == "__main__":
    raise SystemExit(main())
