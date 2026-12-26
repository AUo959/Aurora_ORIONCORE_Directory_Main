"""Optional harness speedups that leave every engine output byte-identical (see METHODS.md)."""
import copy
import functools
import json
import marshal
import subprocess
import sys
from pathlib import Path

SETUP = (
    "from setuptools import setup\n"
    "from Cython.Build import cythonize\n"
    "setup(ext_modules=cythonize(['fc_geometry.py', 'fc_kernel.py'], language_level=3,\n"
    "      compiler_directives={'boundscheck': False, 'annotation_typing': False}))\n"
)
PREFIRE_MS = 1_700_000
JSON_KEYS = {"sort_keys", "separators", "ensure_ascii", "allow_nan"}
_deepcopy = copy.deepcopy
_dumps = json.dumps


def build(root, work):
    """Compile copies of the unmodified Phase-5 geometry and kernel modules into the work directory."""
    source = Path(root) / "simulation/runtime/gumas_movement_geometry"
    work = Path(work)
    work.mkdir(parents=True, exist_ok=True)
    for name in ("constants", "geometry", "kernel"):
        text = (source / f"{name}.py").read_text(encoding="utf-8")
        for module in ("constants", "geometry"):
            text = text.replace(f"from .{module}", f"from fc_{module}")
        (work / f"fc_{name}.py").write_text(text, encoding="utf-8")
    (work / "setup.py").write_text(SETUP, encoding="utf-8")
    subprocess.run([sys.executable, "setup.py", "-q", "build_ext", "--inplace"], cwd=work, check=True)


def _fast_copy(value, memo=None, _nil=()):
    """Copy plain JSON-like values with marshal and everything else with the standard deepcopy."""
    if memo is None:
        try:
            return marshal.loads(marshal.dumps(value))
        except ValueError:
            pass
    return _deepcopy(value, memo)


def _fast_dumps(orjson, value, **kwargs):
    """Serialize canonical JSON with orjson when its bytes match the standard encoder."""
    canonical = kwargs.get("sort_keys") and kwargs.get("separators") == (",", ":") and set(kwargs) <= JSON_KEYS
    if canonical:
        try:
            data = orjson.dumps(value, option=orjson.OPT_SORT_KEYS | orjson.OPT_PASSTHROUGH_SUBCLASS)
        except TypeError:
            data = b"\\u"
        if data.isascii() and b"\\u" not in data and (b"null" not in data or kwargs.get("allow_nan") is False):
            return data.decode()
    return _dumps(value, **kwargs)


def _motion_key(fast, vessel, order, reference, start):
    """Return a key over every input that the vessel integrator reads."""
    physical = vessel["physical"]
    track = reference and [reference.get(k) for k in ("position_um", "velocity_um_s", "standoff_um")]
    return marshal.dumps((
        [vessel.get(k) for k in ("ship_id", "position_um", "velocity_um_s", "motion_status", "disposition",
                                 fast.DELTA_V_SPENT_FIELD)],
        (vessel.get("readiness_q1000") or {}).get("propulsion", 1000),
        [physical.get(k) for k in ("max_accel_mm_s2", fast.DELTA_V_BUDGET_FIELD)],
        [order[k] for k in ("strategic_posture", "navigation_intent", "engineering_intent")],
        track, start), 2)


def install(work):
    """Patch the loaded engine; call after the CloudBank root is on sys.path."""
    import orjson

    copy.deepcopy = _fast_copy
    json.dumps = functools.partial(_fast_dumps, orjson)
    sys.path.insert(0, str(work))
    import fc_geometry
    import fc_kernel

    from simulation.runtime.gumas_movement_geometry import geometry, kernel

    if not fc_kernel.__file__.endswith(".so"):
        raise RuntimeError("the compiled Phase-5 kernel is missing; run accel.build first")
    for module in (fc_geometry, geometry):
        module.cordic_sin_cos_q12 = functools.lru_cache(4096)(module.cordic_sin_cos_q12)
    cache = {}
    moved = ("position_um", "velocity_um_s", "motion_status", fc_kernel.DELTA_V_SPENT_FIELD)

    def advance(vessel, order, reference, start):
        """Integrate one vessel, reusing pre-fire motion that is the same across seeds."""
        key = _motion_key(fc_kernel, vessel, order, reference, start)
        if key not in cache:
            current, summary = fc_kernel._advance_vessel(vessel, order, reference, start)
            if start < PREFIRE_MS:
                cache[key] = marshal.dumps(({k: current[k] for k in moved if k in current}, summary))
            return current, summary
        delta, summary = marshal.loads(cache[key])
        current = _fast_copy(vessel)
        current.update(delta)
        return current, summary

    kernel._advance_vessel = advance
