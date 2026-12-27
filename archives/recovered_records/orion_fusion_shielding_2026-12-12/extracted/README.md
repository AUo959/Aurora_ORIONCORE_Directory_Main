# Orion L1: fusion-era shielding development
**2026-12-12 • reproducible research handoff for Codex • candidate, not canon**

## What this is
An executed deterministic development and operations trade study. Assume useful fusion power exists somewhere in the constellation. Ask what follows if industrial power can improve manufacturing without automatically improving transport, local power, material performance, or crew safety. Radiation protection is a founding condition for the observatory, not a retrofit introduced after Orion is already habitable.

This is **an institutional and engineering decision simulation**, not a radiation-transport solver, plasma simulation, dose certification, published canon, or live activation. All non-geometric numerical inputs are illustrative study assumptions. The reported totals are outputs of those assumptions, not measured or validated dosimetry. Desks are deterministic handoff roles; no independent actor deliberation or human behavior was validated. L1 time is a modeled founding-to-opening timeline, not the calendar of this project. No real orbit or commissioning date is selected.

## Start here
1. **Codex:** [CODEX_HANDOFF.md](CODEX_HANDOFF.md) explains the task, how to use this evidence, what not to change, and the next acceptance gate.
2. **Design and result:** [notes/01_findings.md](notes/01_findings.md), [notes/02_model_and_limits.md](notes/02_model_and_limits.md), [notes/03_qualification_and_l1_contract.md](notes/03_qualification_and_l1_contract.md).
3. **Provenance:** [provenance/SOURCES.md](provenance/SOURCES.md) and the original, unchanged pre-fusion study ZIP.
4. **Data:** inputs/config.json, results/summary.json, results/named_traces.json, results/scenario_grid.jsonl, results/opening_decisions.csv, results/test_receipt.txt.
5. **Model:** model/run.py and model/test_model.py. Python 3.9+; standard library only; no network, no dependency install. Run in an extracted copy.

```sh
sha256sum -c SHA256SUMS
python3 -B model/run.py --out /tmp/orion-fusion-replay
python3 -B -m unittest discover -s model -v
for f in summary.json named_traces.json scenario_grid.jsonl opening_decisions.csv; do
  cmp "results/$f" "/tmp/orion-fusion-replay/$f" || exit 1
done
```

The sweep covers 486 branch inputs and 1,944 design evaluations. Of those branches, 324 are fusion scenarios and 162 are a no-fusion counterfactual. Twelve named replays include monthly yard logistics and evidence receipts. Counts are coverage of a factorial grid, not odds. Four concepts are evaluated as independent design counterfactuals, not four simultaneous procurement projects. The later-review records are opportunities conditional on developing the alternative, not retroactive crew release or automatic installation.

**Read the result before changing the inputs:** In the matched reference case, fusion at the yard brings both the heavier passive Keel and the lighter active breakwater into the opening window. Which is selected depends on whether the institution prioritizes delivered mass, earliest qualification, or independence from operating power. Cargo, thermal rejection, transport dose, shelter proof, and relief staffing can each defeat an apparent win.
