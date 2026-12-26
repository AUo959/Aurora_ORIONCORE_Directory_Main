"""COG-001 acceptance oracle for synthetic public event traces, not a learner."""
import unittest


def check_trace(events):
    sources, available, beliefs, pending, accepted = {}, set(), {}, {}, set()
    last = -1
    for tick, actor, kind, ref, value in events:
        if tick < last:
            raise ValueError("time reversed")
        last = tick
        if kind == "publish":
            if ref in sources:
                raise ValueError("source overwritten")
            sources[ref] = value
        elif kind == "receive":
            if ref not in sources or sources[ref] != value:
                raise ValueError("unattributed delivery")
            available.add((actor, ref))
        elif kind == "interpret":
            if (actor, ref) not in available:
                raise ValueError("belief before exposure")
            beliefs.setdefault(actor, []).append((tick, ref, value))
        elif kind == "offer":
            if ref in pending or actor == value:
                raise ValueError("invalid transfer")
            pending[ref] = value
        elif kind == "ack":
            if pending.get(ref) != actor or ref in accepted:
                raise ValueError("wrong recipient or duplicate acknowledgment")
            accepted.add(ref)
        elif kind == "resume":
            if ref not in accepted or pending[ref] != actor:
                raise ValueError("handoff incomplete")
        else:
            raise ValueError("unknown event")
    return sources, beliefs, accepted


def example():
    return [
        (0, "instrument", "publish", "R1", "late signal"),
        (1, "a", "receive", "R1", "late signal"),
        (1, "b", "receive", "R1", "late signal"),
        (2, "a", "interpret", "R1", "check clock"),
        (2, "b", "interpret", "R1", "check queue"),
        (3, "instrument", "publish", "R2", "clock offset"),
        (4, "a", "receive", "R2", "clock offset"),
        (5, "a", "interpret", "R2", "correct timing"),
        (6, "a", "offer", "watch7", "b"),
        (7, "b", "ack", "watch7", None),
        (8, "b", "resume", "watch7", None),
        (9, "b", "receive", "R2", "clock offset"),
        (10, "b", "interpret", "R2", "retest queue"),
    ]


class IndividualContinuity(unittest.TestCase):
    def test_delayed_correction_and_history(self):
        sources, before, accepted = check_trace(example()[:11])
        self.assertEqual(accepted, {"watch7"})
        self.assertEqual(sources["R1"], "late signal")
        self.assertEqual(before["b"], [(2, "R1", "check queue")])
        _, delivered, _ = check_trace(example()[:12])
        self.assertEqual(delivered, before)
        _, revised, _ = check_trace(example())
        self.assertEqual(revised["b"][:-1], before["b"])
        self.assertEqual(revised["a"], before["a"])

    def test_leak_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "exposure"):
            check_trace(example()[:11] + example()[12:])

    def test_no_implicit_watch_transfer(self):
        with self.assertRaisesRegex(ValueError, "incomplete"):
            check_trace(example()[:9] + example()[10:])

    def test_names_alone_have_no_effect(self):
        labels = {"a": "reviewer", "b": "lead"}
        renamed = [(t, labels.get(a, a), k, r, labels.get(v, v) if k == "offer" else v)
                   for t, a, k, r, v in example()]
        _, before, _ = check_trace(example())
        _, after, _ = check_trace(renamed)
        self.assertEqual({labels[k]: v for k, v in before.items()}, after)

    def test_agreement_is_valid(self):
        events = example()
        events[4] = (2, "b", "interpret", "R1", "check clock")
        _, beliefs, _ = check_trace(events[:5])
        self.assertEqual(beliefs["a"], beliefs["b"])

    def test_prior_evidence_is_immutable(self):
        with self.assertRaisesRegex(ValueError, "overwritten"):
            check_trace(example() + [(11, "instrument", "publish", "R1", "revised")])
