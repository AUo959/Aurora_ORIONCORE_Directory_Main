"""Synthetic hardware and actor policies. No station grants or biographies."""
import copy
import io
import json
import os
import random
import sys
import unittest
from contextlib import redirect_stdout, redirect_stderr
from dataclasses import replace
from pathlib import Path
from unittest.mock import patch

TOOLS = Path(__file__).resolve().parents[1] / "tools"
sys.path.insert(0, str(TOOLS))
import crew_life as life  # noqa: E402
import aurora_l1_resolve as reader  # noqa: E402

ROOM = "Crew Lounge"
MOVIE = "movie night"


def fixture():
    return life.Display("fixture-A", ROOM, frozenset({"light-field"}), None,
                        frozenset(life.SOCIAL_ACTIVITIES), ((-1, 1), (-1, 1), (1, 3)),
                        installed=True, powered=True, available=True)


def evening(clock, options):
    return next((o for o in options if clock == 20 and o.activity == MOVIE), None)


class Session:
    """Local preferences and independent draws. No shared outcome or reply script."""

    def __init__(self, seed, interest):
        """Seeded synthetic preferences; not used for anything security-related."""
        self.rng = random.Random(seed)  # nosec B311
        self.interest = interest
        self.action = None
        self.enjoyment = 0

    def notice(self, display, position):
        seen = display.view(room=ROOM, position=position)
        if seen and self.rng.random() < self.interest:
            self.action = (1, ROOM, seen.activity)

    def present_for(self, step, room, activity):
        return self.action == (step, room, activity)

    def reflect(self, event):
        if event and self.action:
            self.enjoyment = self.rng.random()
            if self.enjoyment > .5:
                self.action = (2, ROOM, self.rng.choice(life.SOCIAL_ACTIVITIES))


class Watch(unittest.TestCase):
    def setUp(self):
        if os.getenv("LIORA_CANONREC"):
            with patch.object(life, "CANON_CHARACTERS", Path(os.environ["LIORA_CANONREC"]) /
                              "canon/L1/characters"):
                self.watch = life.run_day(19, 3)
            # Keep the established hour progression, including the preceding hygiene hour.
        else:
            crew = [dict(name=str(i), entity_id=str(i), role="") for i in range(42)]
            model = life.load_model()
            self.watch = life.simulate(life.assign_shifts(crew, model), crew, model, 19, 3)
        self.free = [n for n, s in self.watch["state"].items()
                     if all(h["activity"] == "recreation" for h in s["hours"][1:])]
        self.assertGreaterEqual(len(self.free), 4)
        self.panel = fixture()

    def test_evening(self):
        before = copy.deepcopy(self.watch)
        self.assertIsNone(life.liora_offer(self.watch, 0, self.panel, evening))
        offer = life.liora_offer(self.watch, 1, self.panel, evening)
        self.assertFalse(self.panel.occupied)
        self.panel.acknowledge(offer, True)
        results = set()
        for seed in range(60):
            sessions = [Session(seed * 4 + i, p) for i, p in enumerate((.8, .8, 0, 1))]
            self.assertEqual(len(self.free[:4]), len(sessions))
            actors = dict(zip(self.free[:4], sessions))
            for actor in sessions[:3]:
                actor.notice(self.panel, (0, 0, 2))
            sessions[3].notice(self.panel, (2, 0, 2))
            self.assertIsNone(sessions[2].action)
            self.assertIsNone(sessions[3].action)
            first = life.shared_activity(self.watch, 1, "2026-12-11T20:00:00Z", ROOM, MOVIE, actors)
            if not first:
                results.add("quiet")
                continue
            self.assertEqual(first["participants"], [])
            for actor in sessions:
                actor.reflect(first)
            for activity in life.SOCIAL_ACTIVITIES:
                if life.shared_activity(self.watch, 2, "2026-12-11T21:00:00Z", ROOM, activity, actors):
                    results.add(activity)
        self.assertIn("quiet", results)
        self.assertTrue(results - {"quiet", MOVIE}, results)
        self.assertEqual(before, self.watch)

    def test_no_double_count_and_no_duty_override(self):
        first = Session(0, 1)
        first.action = (1, ROOM, MOVIE)
        duty = next(n for n, s in self.watch["state"].items() if s["hours"][1]["activity"] == "on_shift")
        actors = {self.free[0]: first, self.free[1]: first, duty: copy.deepcopy(first)}
        self.assertIsNone(life.shared_activity(self.watch, 1, "unused", ROOM, MOVIE, actors))

    def test_delivery(self):
        d = self.panel
        p = life.liora_offer(self.watch, 1, d, evening)
        self.assertIsNone(d.view(room=ROOM, position=(0, 0, 2)))
        d.acknowledge(replace(p), True)
        self.assertFalse(d.occupied)
        d.acknowledge(p, True)
        self.assertIs(d.view(room=ROOM, position=(0, 0, 2)), p)
        self.assertIsNone(d.view(room=ROOM, position=(0, 0, 4)))
        self.assertFalse(d.request(p))
        d.update(powered=False, available=True)
        self.assertFalse(d.occupied)
        self.assertFalse(d.request(p))
        screen = replace(d, name="fixture-B", room="Mess Hall", modes={"screen"}, powered=True)
        self.assertFalse(screen.request(replace(p, endpoint=screen.name)))
        q = life.liora_offer(self.watch, 1, screen, evening)
        screen.acknowledge(q, True)
        self.assertEqual(screen.view(room="Mess Hall").activity, p.activity)
        self.assertIsNone(screen.view(room=ROOM))

    def test_denials_and_disagreement(self):
        self.watch["discussion"] = ["Keep this shift.", "I disagree. Rotate it."]
        before = copy.deepcopy(self.watch)
        for changes in (dict(installed=False), dict(available=False), dict(grants=set()),
                        dict(room="unknown"), dict(bounds=())):
            self.assertIsNone(life.liora_offer(self.watch, 1, replace(self.panel, **changes), evening))
        p = life.liora_offer(self.watch, 1, self.panel, evening)
        self.panel.acknowledge(p, False)
        self.assertFalse(self.panel.occupied)
        self.assertEqual(self.watch, before)

    def test_private(self):
        key = object()
        terminal = replace(self.panel, audience=key, modes={"screen"}, grants={"talk"})
        before = copy.deepcopy(self.watch)
        log = io.StringIO()
        private_marker = "synthetic-private-921"
        with redirect_stdout(log), redirect_stderr(log):
            for reply in (None, False, True):
                p = life.liora_offer(self.watch, 1, terminal, lambda _, opts: opts[0], session=key)
                terminal.acknowledge(p, True)
                self.assertIsNone(terminal.view(session=object()))
                self.assertIsNone(terminal.view(room=ROOM))
                self.assertIsNone(life.liora_offer(self.watch, 1, self.panel, evening, session=key))
                self.assertIs(terminal.view(session=key), p)
                local = []

                def respond(invitation):
                    self.assertIs(invitation, p)
                    if reply:
                        local.append(private_marker)
                    return local

                terminal.private_check_in(object(), respond)
                self.assertTrue(terminal.occupied)
                if reply is None:
                    terminal.end()
                else:
                    self.assertIsNone(terminal.private_check_in(key, respond))
                self.assertFalse(terminal.occupied)
                self.assertEqual(bool(local), reply is True)
                self.assertIsNone(life.shared_activity(self.watch, 1, "unused", ROOM, "talk", {}))
        self.assertEqual(self.watch, before)
        self.assertNotIn(private_marker, log.getvalue() + repr(terminal) + repr(self.watch)
                         + life.render_md(self.watch, life.load_model()))

    def test_closed_scope(self):
        answers = []
        for q in ("Who is Liora?", "Summarize everything", "Origin?", "Cite sources"):
            with redirect_stdout(io.StringIO()) as out:
                reader.main(["--liora", q, "--canonrec", "/no-such-source"])
            answers.append(json.loads(out.getvalue()))
        self.assertTrue(all(a == answers[0] for a in answers))
        self.assertEqual(set(answers[0]), {"subject", "scope", "citation", "facts"})
        with patch.object(reader, "resolve_l1", side_effect=AssertionError), redirect_stdout(io.StringIO()) as out:
            reader.main(["--liora", "synthetic-alias-921"])
            self.assertEqual(json.loads(out.getvalue()), answers[0])
