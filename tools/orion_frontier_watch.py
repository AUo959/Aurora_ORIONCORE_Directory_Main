"""Project scoped Orion work views from the root queue and a portable journal."""

import argparse
import json
import re
import sys
from datetime import datetime
from pathlib import Path


ROLES = {"engineering", "records", "command"}
DRIVES = {"ready", "waiting", "in_progress", "blocked"}
PLATFORMS = {"codex", "claude-code", "operator"}
FIELDS = {
    "observe": {"case", "kind", "id", "at", "by", "platform", "ref", "revision", "note"},
    "deliver": {"case", "kind", "id", "at", "by", "platform", "evidence", "to"},
    "revision": {"case", "kind", "id", "at", "by", "platform", "revision", "ref"},
    "hold": {"case", "kind", "id", "at", "by", "platform", "note", "next_review"},
    "resume": {"case", "kind", "id", "at", "by", "platform", "note"},
}
SHA = re.compile(r"[0-9a-f]{40}")
TOKEN = re.compile(r"[A-Za-z0-9][A-Za-z0-9._:-]{0,95}")
SOURCE = re.compile(r"https://github\.com/[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+/[^\s?#]+(?:#[^\s]+)?")


def instant(value):
    if not isinstance(value, str) or not value.endswith("Z"):
        raise ValueError("timestamps must use UTC and end in Z")
    return datetime.fromisoformat(value[:-1] + "+00:00")


def unique_object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"duplicate JSON key: {key}")
        result[key] = value
    return result


def parse(source):
    return json.loads(source, object_pairs_hook=unique_object)


def load_journal(path):
    records = []
    if path is None:
        return records
    with path.open(encoding="utf-8") as stream:
        for number, line in enumerate(stream, 1):
            if number > 5000 or len(line) > 4096:
                raise ValueError("journal exceeds line or record budget")
            if not line.strip():
                continue
            try:
                records.append(parse(line))
            except ValueError as exc:
                raise ValueError(f"journal line {number}: {exc}") from exc
    return records


def queue_cases(queue):
    items = {}
    rows = queue.get("task_queue") if isinstance(queue, dict) else None
    if not isinstance(rows, list):
        raise ValueError("expected root session state with task_queue")
    for item in rows:
        if not isinstance(item, dict) or not isinstance(item.get("id"), str):
            raise ValueError("invalid queue item")
        key = item["id"]
        if key in items:
            raise ValueError(f"duplicate queue case: {key}")
        if not isinstance(item.get("approval_required"), bool):
            raise ValueError(f"invalid approval boundary: {key}")
        for field in ("status", "assigned_to", "next_action", "repo"):
            if not isinstance(item.get(field), str):
                raise ValueError(f"invalid queue field: {key}/{field}")
        items[key] = item
    return items


def validate_event(event, index, seen, last, cases):
    if not isinstance(event, dict) or not all(isinstance(x, str) for x in event.values()):
        raise ValueError(f"journal event {index}: expected an object of strings")
    kind = event.get("kind")
    if kind not in FIELDS or event.keys() != FIELDS[kind]:
        raise ValueError(f"journal event {index}: invalid shape or type")
    eid, key, role = event["id"], event["case"], event["by"]
    if (
        not TOKEN.fullmatch(eid) or eid in seen or not TOKEN.fullmatch(key)
        or role not in ROLES or event["platform"] not in PLATFORMS
    ):
        raise ValueError(f"journal event {index}: invalid identity or duplicate event")
    if key not in cases:
        raise ValueError(f"journal event {index}: no active root queue case: {key}")
    at = instant(event["at"])
    if last is not None and at < last:
        raise ValueError(f"journal event {index}: timestamps move backward")
    if "ref" in event and not SOURCE.fullmatch(event["ref"]):
        raise ValueError(f"journal event {index}: expected a GitHub evidence reference")
    if "revision" in event and not SHA.fullmatch(event["revision"]):
        raise ValueError(f"journal event {index}: expected a full revision")
    if "note" in event and (
        not event["note"].strip() or len(event["note"]) > 500
        or any(not c.isprintable() for c in event["note"])
    ):
        raise ValueError(f"journal event {index}: expected a short printable note")
    return at


def project(queue, journal, role, cutoff=None, case_ids=()):
    if role not in ROLES:
        raise ValueError("unknown watch")
    cases = queue_cases(queue)
    if set(case_ids) - cases.keys():
        raise ValueError("requested case is not in the active root queue")
    before = instant(cutoff) if cutoff is not None else None
    seen = set()
    current = {}
    last = None
    for index, event in enumerate(journal, 1):
        last = validate_event(event, index, seen, last, cases)
        seen.add(event["id"])
        # Validate all records and transitions, including beyond a historical look.
        state = current.setdefault(event["case"], {"full": state_for_case(), "visible": state_for_case()})
        apply(state["full"], event)
        if before is None or last <= before:
            apply(state["visible"], event)

    chosen = sorted(set(case_ids) if case_ids else {
        key for key in cases if cases[key]["status"] in DRIVES or key in current
    })
    views = []
    for key in chosen:
        item = cases[key]
        st = current[key]["visible"] if key in current else state_for_case()
        visible = [
            record for record in st["observations"].values()
            if role in {"records", record["by"]} or role in st["deliveries"].get(record["id"], {})
        ]
        known_revision = next(
            (record["revision"] for record in reversed(visible) if record["kind"] == "revision"),
            None,
        )
        rows = []
        for record in visible:
            receipts = st["deliveries"].get(record["id"], {})
            rows.append({
                **{field: record[field] for field in ("id", "kind", "at", "by", "platform", "ref", "revision")},
                **({"note": record["note"]} if "note" in record else {}),
                "available_at": (
                    record["at"] if role in {"records", record["by"]} else receipts[role]
                ),
                "matches_visible_revision": None if known_revision is None else (
                    record["revision"] == known_revision
                ),
            })
        views.append({
            "case": key,
            "queue": {field: item[field] for field in (
                "status", "repo", "assigned_to", "next_action", "approval_required"
            )},
            "observations": rows,
            "stillness": st["hold"],
        })
    return {
        "watch": role, "journal_through_utc": cutoff, "queue_snapshot_is_current_input": True,
        "authority": "read_only_unverified_input", "cases": views,
    }


def state_for_case():
    return {"observations": {}, "deliveries": {}, "hold": None}


def apply(state, event):
    kind, role = event["kind"], event["by"]
    if kind in {"observe", "revision"}:
        if kind == "revision":
            if role != "records":
                raise ValueError("only Records can register a revision for the watch")
        state["observations"][event["id"]] = event
    elif kind == "deliver":
        eid, to = event["evidence"], event["to"]
        if role != "records" or eid not in state["observations"] or to not in ROLES:
            raise ValueError("delivery requires Records, a prior case observation and a known watch")
        receipts = state["deliveries"].setdefault(eid, {})
        if to in receipts:
            raise ValueError("duplicate delivery")
        receipts[to] = event["at"]
    elif kind == "hold":
        if role != "command" or state["hold"] is not None:
            raise ValueError("only Command can open one stillness record per case")
        if instant(event["next_review"]) < instant(event["at"]):
            raise ValueError("review date predates the hold")
        state["hold"] = {
            "id": event["id"], "at": event["at"], "platform": event["platform"],
            "note": event["note"], "next_review": event["next_review"],
        }
    elif kind == "resume":
        if role != "command" or state["hold"] is None:
            raise ValueError("resume requires Command and a prior stillness record")
        state["hold"] = None


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--queue", type=Path, default=Path("catalog/session_state.json"))
    parser.add_argument("--journal", type=Path)
    parser.add_argument("--role", choices=sorted(ROLES), required=True)
    parser.add_argument("--through", help="Project journal events through this UTC time")
    parser.add_argument("--case", action="append", default=[])
    args = parser.parse_args(argv)
    try:
        result = project(
            parse(args.queue.read_text(encoding="utf-8")), load_journal(args.journal),
            args.role, args.through, args.case,
        )
    except (OSError, ValueError) as exc:
        print(f"orion-frontier-watch: {exc}", file=sys.stderr)
        return 2
    print(json.dumps(result, indent=2, sort_keys=True, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
