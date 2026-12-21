"""ASM-002 epistemic bridge: real QSFE belief traces for the GUMAS world adapter."""

# Replaces the stubbed EpistemicPart of asm_world_adapter with a QSFE run per turn,
# following reports/analysis/aurora_llm/ASM_ADAPTER_DISCOVERY_RECEIPT__2026-12-07.md
# sections 3, 4.2 and 6 against catalog/schemas/aurora_epistemic_trace_v2.schema.json.
#
# Per turn: the adapter's masked visible_state -> CloudBank evidence rule
# qsfe.evidence_rule.v1 -> QGIAForecastEngine.run_forecast_with_trace under the same
# observation mask -> build_epistemic_trace (v2 record) -> EpistemicPart
# (belief_delta_summary per D3, probability_targets qsfe.tier<k>.<scenario_id>).
#
# Decisions: D1 records stay in memory or a git-ignored output path; D2 QSFE only sees
# evidence built from visible_state and every fragment is re-checked against the
# hidden paths (G2); D3 aggregate-only beliefs. No model is trained here.
#
# CloudBank is a sibling checkout, passed by path (the status tool's --cloudbank
# pattern). CI provisions it at the catalog/repo_registry.yaml pin.

from __future__ import annotations

import argparse
import importlib
import json
import shutil
import subprocess  # nosec B404 - runs git with a fixed argv on local checkouts
import sys
from dataclasses import dataclass, replace
from pathlib import Path
from types import ModuleType
from typing import Any, Callable, Dict, Iterable, List, Optional, Sequence, Tuple

import asm_world_adapter as adapter
from models import EventType

BRIDGE_VERSION = "asm-002-qsfe-bridge/0.1.0"
REQUIRED_QSFE_MAJOR = "1"
BELIEF_DP = 4
REPO_ROOT = Path(__file__).resolve().parents[2]
REGISTRY_CLOUDBANK_PATH = Path("GUMAS_SIM_2.5/Aurora_Sim_Architecture/aurora-cloudbank-symbolic-main")

# QSFE scenario frame for GUMAS turns. GUMAS has no mapping onto QSFE's Earth regions,
# so the frame uses the cross-domain region (the IID cell plus the SRD analysts for the
# domain's themes) and the military domain. A generator choice, not a canon claim.
QSFE_FRAME = {
    "title": "GUMAS canonical world turn",
    "description": "ASM-001 teacher forecast over the masked GUMAS world slice",
    "region": "Cross-domain",
    "domain": "military",
}

# ASM-001 evidence masks (contract first_slice.evidence_mask_count = 3).
ASM_001_MASKS = (
    adapter.EvidenceMask("mask-full", ("/conflicts", "/factions", "/treaties")),
    adapter.EvidenceMask("mask-factions", ("/factions",)),
    adapter.EvidenceMask("mask-conflicts-treaties", ("/conflicts", "/treaties")),
)

# ASM-001 single intervention family (mediation offer), as in the ASM-002 adapter tests.
ASM_001_INTERVENTION = adapter.InterventionSpec(
    intervention_id="asm-001.mediation.t05",
    turn=5,
    event_type=EventType.MEDIATION_OFFER,
    source_faction="zyphari_compact",
    target_faction="velar_imperium",
    severity=0.6,
    parameters={"conflict_id": "union_imperium_border"},
)


# --------------------------------------------------------------------------- CloudBank access


@dataclass(frozen=True)
class QsfeApi:
    """The CloudBank QSFE surface the bridge calls, loaded from one checkout."""

    root: Path
    revision: str
    version: str
    engine_cls: Any
    scenario_cls: Any
    mask_cls: Any
    evidence_fragments: Callable[[str, Dict[str, Any]], List[Dict[str, Any]]]
    build_trace: Callable[..., Dict[str, Any]]


def _git(root: Path, *args: str) -> str:
    """Run git with a fixed argv against a local checkout and return stdout."""
    executable = shutil.which("git")
    if executable is None:
        raise FileNotFoundError("git is not on PATH")
    # Absolute git path, fixed arguments, no shell.
    result = subprocess.run(  # nosemgrep  # noqa: S603  # nosec B603, B607
        [executable, "-C", str(root), *args], check=True, capture_output=True, text=True
    )
    return result.stdout


def git_revision(checkout: Path) -> str:
    """Return the 40-character HEAD SHA of a git checkout."""
    return _git(checkout, "rev-parse", "HEAD").strip()


def _check_under(module: ModuleType, root: Path) -> ModuleType:
    if not Path(module.__file__).resolve().is_relative_to(root):
        raise ImportError(f"{module.__name__} resolved to {module.__file__}, not under {root}")
    return module


def _import_qsfe_modules(root: Path) -> Tuple[ModuleType, ModuleType, ModuleType]:
    """Import the QSFE modules with the CloudBank root on sys.path only for the import itself."""
    # CloudBank ships a regular `tools` package; ORIONCORE's `tools` is a namespace package, which loses
    # to a regular package anywhere on sys.path. Leaving the CloudBank root there made later fresh
    # `import tools.*` calls (spawned l1_pat_deliberation workers) resolve to CloudBank's package.
    added = str(root) not in sys.path
    if added:
        sys.path.append(str(root))
    try:
        trace_mod = _check_under(importlib.import_module("modules.qgia.asm_trace"), root)
        engine_mod = _check_under(importlib.import_module("modules.qgia.forecast_engine"), root)
        schemas = _check_under(importlib.import_module("modules.qgia.schemas"), root)
    finally:
        if added:
            sys.path.remove(str(root))
    return trace_mod, engine_mod, schemas


def load_qsfe(cloudbank: Path, revision: Optional[str] = None) -> QsfeApi:
    """Import the QSFE export (modules.qgia) from a CloudBank checkout and check its version."""
    root = Path(cloudbank).resolve()
    if not (root / "modules/qgia/asm_trace.py").is_file():
        raise FileNotFoundError(f"{root} has no modules/qgia/asm_trace.py (needs CloudBank 33b78102 or later)")
    trace_mod, engine_mod, schemas = _import_qsfe_modules(root)
    if engine_mod.QSFE_VERSION.split(".")[0] != REQUIRED_QSFE_MAJOR:
        raise ImportError(f"QSFE {engine_mod.QSFE_VERSION} is not major version {REQUIRED_QSFE_MAJOR}")
    return QsfeApi(
        root=root,
        revision=revision or git_revision(root),
        version=engine_mod.QSFE_VERSION,
        engine_cls=engine_mod.QGIAForecastEngine,
        scenario_cls=schemas.ScenarioInput,
        mask_cls=schemas.ObservationMask,
        evidence_fragments=trace_mod.evidence_fragments_from_visible_state,
        build_trace=trace_mod.build_epistemic_trace,
    )


# --------------------------------------------------------------------------- D3 targets


def _pooled(groups: Sequence[Dict[str, Any]]) -> Tuple[float, float]:
    total = sum(group["member_count"] for group in groups)
    mean = sum(group["member_count"] * group["belief_mean"] for group in groups) / total
    variance = sum(
        group["member_count"] * (group["belief_variance"] + (group["belief_mean"] - mean) ** 2) for group in groups
    )
    return mean, variance / total


def _delta(first: float, last: float) -> float:
    rounded = round(last - first, BELIEF_DP)
    return 0.0 if rounded == 0 else rounded


def belief_delta_summary(trace_record: Dict[str, Any]) -> Dict[str, float]:
    """Return the D3 belief delta summary: first vs last snapshot, member-weighted, 4 dp, sorted keys."""
    snapshots = sorted(trace_record["snapshots"], key=lambda snapshot: snapshot["round"])
    first = {group["group_id"]: group for group in snapshots[0]["aggregate_beliefs"]}
    last = {group["group_id"]: group for group in snapshots[-1]["aggregate_beliefs"]}
    if set(first) != set(last):
        raise ValueError("first and last snapshots cover different groups")
    summary: Dict[str, float] = {}
    for group_id in sorted(first):
        for field_name in ("belief_mean", "belief_variance"):
            summary[f"{group_id}.{field_name}_delta"] = _delta(first[group_id][field_name], last[group_id][field_name])
    (mean0, var0), (mean1, var1) = _pooled(list(first.values())), _pooled(list(last.values()))
    summary["all.belief_mean_delta"] = _delta(mean0, mean1)
    summary["all.belief_variance_delta"] = _delta(var0, var1)
    return dict(sorted(summary.items()))


def probability_targets(trace_record: Dict[str, Any], scenario_id: str) -> Tuple[Dict[str, Any], ...]:
    """Return qsfe.tier<k>.<scenario_id> targets from the trace's tier outcomes, in tier order."""
    targets = []
    for outcome in trace_record["forecast"]["outcomes"]:
        tier = outcome["label"].split(":", 1)[0]
        rank = tier.replace("tier", "", 1)
        if not tier.startswith("tier") or not rank.isdigit():
            raise ValueError(f"outcome label {outcome['label']!r} does not start with tier<k>:")
        probability = adapter.round_floats(float(outcome["probability"]))
        targets.append((int(rank), {"target_id": f"qsfe.{tier}.{scenario_id}", "probability": probability}))
    return tuple(target for _, target in sorted(targets, key=lambda item: item[0]))


# --------------------------------------------------------------------------- G2 evidence check


def _under(path: str, hidden: str) -> bool:
    return path == hidden or path.startswith(hidden + "/") or hidden.startswith(path + "/")


def hidden_path_leaks(fragments: Iterable[Dict[str, Any]], hidden_paths: Sequence[str]) -> List[str]:
    """Return fragment paths that equal, contain or sit under a hidden path (must be empty, D2/G2)."""
    leaks = []
    for fragment in fragments:
        for path in fragment.get("paths", []):
            leaks += [f"{fragment.get('fragment_id', '?')}:{path}" for hidden in hidden_paths if _under(path, hidden)]
    return sorted(set(leaks))


# --------------------------------------------------------------------------- teacher


@dataclass
class QsfeTurn:
    """One turn's real epistemic output: the adapter part and the v2 trace record."""

    epistemic: adapter.EpistemicPart
    trace: Dict[str, Any]
    evidence_fragments: List[Dict[str, Any]]


class QsfeTeacher:
    """QSFE epistemic teacher for one world stream: one engine, one isolated noise RNG per call."""

    def __init__(self, api: QsfeApi, config: adapter.WorldRunConfig) -> None:
        """Build the QSFE population and trust network from the requested epistemic seed."""
        self.api = api
        self.config = config
        self.engine = api.engine_cls(seed=config.epistemic_seed)

    def _scenario(self, fragments: List[Dict[str, Any]]) -> Any:
        return self.api.scenario_cls(scenario_id=self.config.scenario_id, evidence_fragments=fragments, **QSFE_FRAME)

    def _mask(self, observation: Dict[str, Any]) -> Any:
        return self.api.mask_cls(
            mask_id=observation["mask_id"],
            evidence_refs=tuple(observation["evidence_refs"]),
            hidden_state_paths=tuple(observation["hidden_state_paths"]),
        )

    def _forecast(self, turn: adapter.WorldTurn) -> Tuple[Any, Any, List[Dict[str, Any]]]:
        observation = turn.observation
        fragments = self.api.evidence_fragments(observation["mask_id"], observation["visible_state"])
        leaks = hidden_path_leaks(fragments, observation["hidden_state_paths"])
        if leaks:
            raise ValueError(f"evidence names hidden paths (G2): {leaks[:3]}")
        forecast, trace = self.engine.run_forecast_with_trace(
            self._scenario(fragments),
            epistemic_seed=self.config.epistemic_seed,
            observation_mask=self._mask(observation),
        )
        if trace.epistemic_seed != self.config.epistemic_seed:
            raise ValueError("QSFE ran with a different epistemic seed than requested")
        return forecast, trace, fragments

    def turn(
        self,
        turn: adapter.WorldTurn,
        *,
        created_at: str,
        schema_validator: Optional[Callable[[Dict[str, Any]], bool]] = None,
    ) -> QsfeTurn:
        """Run QSFE on the turn's masked evidence and return the epistemic part plus its v2 trace."""
        forecast, trace, fragments = self._forecast(turn)
        record = self.api.build_trace(
            forecast,
            trace,
            episode_key=turn.episode_key,
            repository_revision=self.api.revision,
            created_at=created_at,
            schema_validator=schema_validator,
        )
        part = adapter.EpistemicPart(
            trace_id=record["trace_id"],
            belief_delta_summary=belief_delta_summary(record),
            probability_targets=probability_targets(record, self.config.scenario_id),
            realized_epistemic_seed=trace.network_seed,
            qsfe_rng_state=trace.initial_rng_fingerprint,
            qsfe_version=trace.qsfe_version,
        )
        return QsfeTurn(part, record, fragments)


# --------------------------------------------------------------------------- streams and replay


@dataclass(frozen=True)
class StreamOptions:
    """Write-time inputs shared by every record of a stream."""

    source_revisions: Dict[str, str]
    created_at: str
    episode_validator: Optional[Callable[[Dict[str, Any]], bool]] = None
    trace_validator: Optional[Callable[[Dict[str, Any]], bool]] = None


def generate_stream(
    config: adapter.WorldRunConfig, api: QsfeApi, options: StreamOptions, replay_classification: str = "not_run"
) -> List[Tuple[Dict[str, Any], Dict[str, Any]]]:
    """Return (episode, trace) pairs for every turn of a world stream with real QSFE traces."""
    stream = adapter.start_world(config)
    teacher = QsfeTeacher(api, config)
    pairs = []
    for turn in adapter.iter_world_turns(stream):
        qsfe = teacher.turn(turn, created_at=options.created_at)
        episode = adapter.build_episode(
            stream,
            turn,
            qsfe.epistemic,
            source_revisions=options.source_revisions,
            created_at=options.created_at,
            replay_classification=replay_classification,
            schema_validator=options.episode_validator,
        )
        pairs.append((episode, _finish_trace(qsfe.trace, replay_classification, options.trace_validator)))
    return pairs


def _finish_trace(
    record: Dict[str, Any], replay_classification: str, validator: Optional[Callable[[Dict[str, Any]], bool]]
) -> Dict[str, Any]:
    validation = dict(record["validation"], replay_classification=replay_classification, schema_valid=False)
    finished = dict(record, validation=validation)
    if validator is not None and validator(finished):
        finished["validation"]["schema_valid"] = True
    return finished


def _digest_episode(episode: Dict[str, Any]) -> Dict[str, Any]:
    # The root revision changes with every commit, including the one that records the
    # digests, so source_revisions is recorded in the receipt and left out of the digest.
    body = {key: value for key, value in episode.items() if key not in ("created_at", "content_hash")}
    provenance = {key: value for key, value in body["provenance"].items() if key != "source_revisions"}
    return dict(body, provenance=provenance)


def stream_digest(pairs: Sequence[Tuple[Dict[str, Any], Dict[str, Any]]]) -> List[str]:
    """Return per-turn canonical hashes of episode and trace, without created_at, content_hash or revisions."""
    digests = []
    for episode, trace in pairs:
        body = {
            "episode": _digest_episode(episode),
            "trace": {key: value for key, value in trace.items() if key != "created_at"},
        }
        digests.append(adapter.sha256_ref(body))
    return digests


def classify_stream_replay(config: adapter.WorldRunConfig, api: QsfeApi, options: StreamOptions) -> str:
    """Generate the stream twice (fresh GUMAS and QSFE engines) and return byte_stable or nondeterministic."""
    bare = replace(options, episode_validator=None, trace_validator=None)
    first = stream_digest(generate_stream(config, api, bare))
    second = stream_digest(generate_stream(config, api, bare))
    return "byte_stable" if first == second else "nondeterministic"


def generate_classified_stream(
    config: adapter.WorldRunConfig, api: QsfeApi, options: StreamOptions
) -> Tuple[str, List[Tuple[Dict[str, Any], Dict[str, Any]]]]:
    """Return the replay classification and the stream's records stamped with it."""
    classification = classify_stream_replay(config, api, options)
    return classification, generate_stream(config, api, options, replay_classification=classification)


# --------------------------------------------------------------------------- run receipt


def _probability_range(pairs: Sequence[Tuple[Dict[str, Any], Dict[str, Any]]]) -> Dict[str, List[float]]:
    ranges: Dict[str, List[float]] = {}
    for episode, _ in pairs:
        for target in episode["targets"]["probability_targets"]:
            low, high = ranges.get(target["target_id"], [1.0, 0.0])
            ranges[target["target_id"]] = [min(low, target["probability"]), max(high, target["probability"])]
    return dict(sorted(ranges.items()))


def mask_receipt(
    config: adapter.WorldRunConfig, classification: str, pairs: Sequence[Tuple[Dict[str, Any], Dict[str, Any]]]
) -> Dict[str, Any]:
    """Summarize one classified stream: validity, mask size, target ranges and per-turn digests."""
    first_trace = pairs[0][1]
    return {
        "mask_id": config.mask.mask_id,
        "visible_prefixes": list(config.mask.visible_prefixes),
        "hidden_state_path_count": len(first_trace["observation_mask"]["hidden_state_paths"]),
        "turns": len(pairs),
        "replay_classification": classification,
        "episodes_schema_valid": sum(1 for episode, _ in pairs if episode["validation"]["schema_valid"]),
        "traces_schema_valid": sum(1 for _, trace in pairs if trace["validation"]["schema_valid"]),
        "cell_size": first_trace["network"]["cell_size"],
        "probability_target_ranges": _probability_range(pairs),
        "turn_digests": stream_digest(pairs),
    }


def schema_validator(schema_name: str) -> Callable[[Dict[str, Any]], bool]:
    """Return a Draft 2020-12 validity check for a root catalog/schemas file (needs jsonschema)."""
    import jsonschema  # local import: the adapter itself does not need jsonschema

    schema = json.loads((REPO_ROOT / "catalog/schemas" / schema_name).read_text(encoding="utf-8"))
    validator = jsonschema.Draft202012Validator(schema, format_checker=jsonschema.FormatChecker())
    return lambda record: not any(True for _ in validator.iter_errors(record))


def asm_001_config(mask: adapter.EvidenceMask, epistemic_seed: int = 2201) -> adapter.WorldRunConfig:
    """Return the receipt stream config: world seed 42, one mediation intervention, 20 turns."""
    return adapter.WorldRunConfig(
        world_seed=42,
        epistemic_seed=epistemic_seed,
        intervention_seed=3301,
        serialization_seed=4401,
        mask=mask,
        interventions=(ASM_001_INTERVENTION,),
    )


ROOT_REPOSITORY = "Aurora_ORIONCORE_Directory_Main"
CLOUDBANK_REPOSITORY = "aurora-cloudbank-symbolic-main"
GENERATOR_PATHS = ("GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS", "GUMAS_SIM_2.5/FORGE__GUMAS_v3.0__2026-02-19")


def source_revisions(api: QsfeApi, root: Path = REPO_ROOT) -> Dict[str, str]:
    """Return the root (GUMAS engine and adapter) and CloudBank (QSFE) revisions (ASM-INV-005)."""
    return {ROOT_REPOSITORY: git_revision(root), CLOUDBANK_REPOSITORY: api.revision}


def generator_paths_clean(root: Path = REPO_ROOT) -> bool:
    """Return True when the GUMAS engine, Forge and adapter paths have no uncommitted change."""
    return _git(root, "status", "--porcelain", "--", *GENERATOR_PATHS).strip() == ""


def build_receipt(api: QsfeApi, created_at: str) -> Dict[str, Any]:
    """Generate the classified stream for each ASM-001 mask and return the run receipt."""
    revisions = source_revisions(api)
    options = StreamOptions(
        source_revisions=revisions,
        created_at=created_at,
        episode_validator=schema_validator("aurora_state_episode_v2.schema.json"),
        trace_validator=schema_validator("aurora_epistemic_trace_v2.schema.json"),
    )
    masks = []
    for mask in ASM_001_MASKS:
        config = asm_001_config(mask)
        masks.append(mask_receipt(config, *generate_classified_stream(config, api, options)))
    return {
        "record_type": "asm_002_qsfe_bridge_receipt",
        "bridge_version": BRIDGE_VERSION,
        "adapter_version": adapter.ADAPTER_VERSION,
        "cloudbank_revision": api.revision,
        "source_revisions": revisions,
        "generator_paths_clean": generator_paths_clean(),
        "qsfe_version": api.version,
        "seed_bundle": asm_001_config(ASM_001_MASKS[0]).seed_bundle(),
        "intervention": ASM_001_INTERVENTION.as_record(),
        "qsfe_frame": dict(QSFE_FRAME),
        "training_authorized": False,
        "masks": masks,
    }


def main(argv: Optional[Sequence[str]] = None) -> int:
    """Write the bridge run receipt for a CloudBank checkout."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cloudbank", type=Path, default=REPO_ROOT / REGISTRY_CLOUDBANK_PATH)
    parser.add_argument("--created-at", required=True, help="UTC timestamp recorded on every record")
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args(argv)
    receipt = build_receipt(load_qsfe(args.cloudbank), args.created_at)
    args.out.write_text(json.dumps(receipt, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    return 0 if all(item["replay_classification"] == "byte_stable" for item in receipt["masks"]) else 1


if __name__ == "__main__":
    sys.exit(main())
