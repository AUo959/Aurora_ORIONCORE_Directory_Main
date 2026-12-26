"""Offline P4 conditional material and passenger ledgers. No flight authority."""
import argparse
import json
import math
import random
import runpy
from pathlib import Path

P2 = runpy.run_path(str(Path(__file__).with_name("ORION__ANALYSIS__ORBITAL_GEOGRAPHY__v1.0__2026-12-12.py")))
P1 = P2["P1"]
REG = P1["ROOT"] / "catalog/ORION__EVIDENCE__MATERIAL_ECONOMY_AND_CREW_TRANSIT__v1.0__2026-12-12.json"
FOOD, OXYGEN, CO2 = .62, .84, 1.0
DAYS = 1825


def inputs(canon, cloud):
    roots = {"CanonRec": canon, "aurora-cloudbank-symbolic": cloud,
             "Aurora_ORIONCORE_Directory_Main": P1["ROOT"]}
    data = json.loads(REG.read_text())
    base = json.loads(P1["REGISTER"].read_text())
    if data["pins"] != base["pins"]:
        raise ValueError("pin mismatch")
    v = {k: row["value"] for k, row in P1["verify"](data, roots).items()}
    v["cargo"] = P1["verify"](base, roots)["earth"]["value"]
    for name in ("flag", "pioneer", "lace"):
        v[name] = json.loads((cloud / data["sources"][name]["path"]).read_text())["specifications"]
    v["pins"] = data["pins"]
    return v


def rotation(v, leg=60, delay=0, seats=4, overlap=3, cadence=180, service=14):
    """Earth-origin round trip, two one-day local allocations. Delay at Orion."""
    craft = v["flag"]
    core = craft["crew"]["core_complement"]
    endurance = craft["endurance"]
    if not (0 < seats <= min(craft["crew"]["guest_berths"], v["pioneer"]["mass"]["max_passengers"])
            and leg > 0 and min(delay, overlap, service) >= 0 and cadence > 0):
        raise ValueError("invalid transfer")
    arrive = leg + 1
    depart = arrive + overlap + delay
    home = depart + 1 + leg
    person_days = (core + seats)*home  # conservative on-board provisioning through layover
    remaining = endurance["autonomous_days"] - home
    return dict(inbound=seats, outbound=seats, station_arrival=arrive, station_departure=depart,
                earth_orbit_return=home, margin_days=remaining, next_slot_slack=cadence-home-service,
                schedule_fits=remaining >= 0 and home+service <= cadence,
                protected_reserve_days=endurance["emergency_reserve_days"],
                person_days_ceiling=person_days, dry_food_kg=person_days*FOOD,
                o2_throughput_kg=person_days*OXYGEN, co2_load_kg=person_days*CO2,
                drinking_only_makeup_l=person_days*v["ration"]["drink"]*(1-craft["life_support"]["water_reclamation"]),
                conditional_only=True)


def seats_per_year(residents, tour_days, places):
    if min(residents, tour_days, places) <= 0:
        raise ValueError("invalid rotation")
    return dict(people_each_way=365*residents/tour_days, max_interval_days=places*tour_days/residents,
                departures_per_tour=math.ceil(residents/places))


def stock(opening):
    return dict(opening=opening, remaining=opening, received=0., used=0., unmet=0., first_gap=None)


def debit(account, day, arrival, need):
    if min(arrival, need) < 0:
        raise ValueError("negative flow")
    account["received"] += arrival
    available = account["remaining"] + arrival
    issued = min(available, need)
    account["remaining"] = available - issued
    account["used"] += issued
    account["unmet"] += need - issued
    if need-issued > 1e-8 and account["first_gap"] is None:
        account["first_gap"] = day


def watch(v, residents=48, buffer=210, recovery=None, seed=42, slip=0, missed=None,
          protected=False, rotation_delay=0, days=DAYS, crew_interval=180, makeup_cap=None):
    """Day 0 follows receipt. Fixed replenishment manifests, no automatic rescue."""
    recovery = v["loop"] if recovery is None else recovery
    if residents <= 0 or not 0 <= recovery <= 1 or min(slip, buffer, days) < 0:
        raise ValueError("invalid resource case")
    trip = rotation(v, delay=rotation_delay)
    if not trip["schedule_fits"]:
        raise ValueError("reschedule carrier first")
    interval = v["cargo"]["interval_days"]
    if crew_interval < trip["station_departure"]-trip["station_arrival"] or interval % crew_interval:
        raise ValueError("require aligned exchange schedule")
    draw = v["ration"]["drink"] + v["ration"]["hygiene"]
    crew_days = residents*interval + (interval//crew_interval)*trip["inbound"]*(trip["station_departure"]-trip["station_arrival"])
    pack = dict(food_kg=crew_days*FOOD, water_l=crew_days*draw*(1-recovery), titanium_kg=v["titanium"]*interval/30)
    if makeup_cap is not None:
        pack["water_l"] = min(makeup_cap, pack["water_l"])
    allowance = v["cargo"]["typical_t"]*1000
    # 1 L of water approximated as 1 kg. No credit for unmanifested tonnage.
    slack = allowance - sum(pack.values())
    if slack < 0:
        return dict(infeasible_manifest_kg=-slack, residents=residents, recovery=recovery)
    accounts = {k: stock(value*buffer/interval) for k, value in pack.items()}
    if protected:
        accounts["water_l"] = stock(v["stores"]["water_l"][1]-v["ration"]["reserve"])
    rng = random.Random(seed)
    low, high = v["cargo"]["transit_days"]
    anchor = rng.randint(low, high)
    receipts = {}
    for n in range(1, 2 + (days+high-low)//interval):
        arrival = n*interval + rng.randint(low, high) - anchor + (slip if n == 1 else 0)
        if n != missed and arrival < days:
            receipts[arrival] = receipts.get(arrival, 0) + 1
    peak_water = accounts["water_l"]["opening"]
    person_days = 0
    peak = residents
    for day in range(days):
        in_overlap = day >= trip["station_arrival"] and (day-trip["station_arrival"]) % crew_interval < trip["station_departure"]-trip["station_arrival"]
        people = residents + trip["inbound"]*in_overlap
        person_days += people
        peak = max(peak, people)
        needs = dict(food_kg=people*FOOD, water_l=people*draw*(1-recovery), titanium_kg=v["titanium"]/30)
        peak_water = max(peak_water, accounts["water_l"]["remaining"] + receipts.get(day, 0)*pack["water_l"])
        for key, need in needs.items():
            debit(accounts[key], day, receipts.get(day, 0)*pack[key], need)
    return dict(residents=residents, recovery=recovery, person_days=person_days, peak=peak, fits_reference_capacity=peak <= v["capacity"], peak_working_water_l=peak_water,
                receipts=receipts, manifest=pack, unallocated_kg=slack, accounts=accounts,
                nominal_draw_l=person_days*draw, nominal_recovered_l=person_days*draw*recovery,
                o2_load_kg=person_days*OXYGEN, co2_load_kg=person_days*CO2,
                o2_nameplate_margin_kg_day=(residents*v["stores"]["oxygen_ratio"]-peak)*OXYGEN,
                separate_fresh_kg=days*v["plants"]/7,
                modeled_stocks_cover=all(a["first_gap"] is None for a in accounts.values()))


def unresolved_flows(v, days=DAYS):
    # Unit-preserving bounds. Unknown flows cannot silently become zero.
    return {
        "pharmacy": {"expiry_dated_lots": None, "consumption_by_item": None},
        "spares": {"critical_units": v["stores"]["parts"], "electronics_by_type": None,
                   "pooled_units_per_day_no_replacement": v["stores"]["parts"]/days},
        "reactor": {"opening_fraction": v["stores"]["fuel_fraction"], "capacity_kg": None,
                    "max_fraction_per_day_no_reserve_or_refill": v["stores"]["fuel_fraction"]/days},
        "propulsion": {"station_keeping_kg": None, "flight_refills_kg": None},
        "waste": {"dry_kg_per_person_day": None, "disposition": None},
        "feedstock": {"titanium_example_kg_per_180_days": v["titanium"]*6,
                      "other_materials": None},
    }


def report(canon, cloud):
    v = inputs(canon, cloud)
    orbital = P2["experiment"](canon, cloud)
    fleet = {}
    for name in ("pioneer", "lace"):
        spec = v[name]
        fleet[name] = dict(seats=spec["mass"]["max_passengers"],
                           max_days_full_food=spec["life_support"]["food_storage_person_days"]
                           / spec["mass"]["total_max_capacity"], range_km=spec["performance"]["max_range_km"])
    flag = v["flag"]["mass"]
    ratio = math.log1p(flag["fuel_capacity_tons"]/flag["dry_metric_tons"])
    sites = {}
    for name, s in orbital["hypothetical_sites"].items():
        dv = s["cargo"][1]["median_kms"]
        sites[name] = dict(radial_floor_km=s["range_km"]-P2["PARK"],
                           ideal_flagship_isp_floor_s=2*dv*1000/(9.80665*ratio))
    cases = dict(monthly_exchange=dict(crew_interval=30), limited_water=dict(protected=True, makeup_cap=2000),
                 reference_food=dict(buffer=v["food"]), protected=dict(protected=True), buffered={},
                 late=dict(slip=60), cancelled=dict(missed=1), reduced_recovery=dict(recovery=.95),
                 severe_loss=dict(recovery=.80), return_hold=dict(rotation_delay=30),
                 fleet_stress=dict(residents=v["counts"][1]), capacity_stress=dict(residents=v["capacity"]))
    trials = {}
    for buffer in (90, 180, 200, 210):
        # Earliest inventory shortfall follows from cumulative receipts vs demand.
        successes = 0
        for seed in range(100):
            successes += watch(v, buffer=buffer, seed=seed)["modeled_stocks_cover"]
        trials[buffer] = successes
    cycle = rotation(v)
    tour = seats_per_year(v["counts"][0], 360, cycle["inbound"])
    tour["concurrent_hulls"] = math.ceil((cycle["earth_orbit_return"]+14)/tour["max_interval_days"])
    tour["dedicated_flight_posts"] = tour["concurrent_hulls"]*v["flag"]["crew"]["core_complement"]
    return dict(pins=v["pins"], open_accounts=unresolved_flows(v), sites=sites, local=fleet, annual_example=tour,
                trips={f"{leg}+{delay}": rotation(v, leg, delay)
                       for leg, delay in ((45, 0), (60, 0), (70, 0), (70, 30), (70, 40))},
                turnover={n: seats_per_year(n, 360, 4) for n in v["counts"]},
                cases={k: watch(v, **args) for k, args in cases.items()}, covered_of_100=trials,
                unknown=["current occupancy", "food packaging", "medical lots", "electronics and spares",
                         "fuel mass and burn", "waste capacity", "oxygen regeneration inputs",
                         "Earth access and recovery", "passenger qualification"],
                self_sufficiency=None, station_survival=None, canon_change=False)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("canon", type=Path)
    parser.add_argument("cloud", type=Path)
    print(json.dumps(report(**vars(parser.parse_args())), indent=2, allow_nan=False))
