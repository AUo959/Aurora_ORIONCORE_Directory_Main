# CONFLICT_MATRIX — GitHub Snapshot Intake (2026-02-06)

## Version Pairs / Canon Candidates
- **modules/nexus/gumas/README.md** ↔ **modules/nexus/gumas/README_v2.md** — Same module doc; v2 supersedes v1 for OSCILLATING entropy + enhanced CLI.
- **modules/nexus/gumas/manifest.yaml** ↔ **modules/nexus/gumas/manifest_v2.yaml** — Parallel manifests; need to define canonical manifest.
- **.pre-commit-config.yaml** ↔ **.pre-commit-config-optimized.yaml** — Two pre-commit configurations; determine which is enforced in CI.

## Missing/Unresolved References
- **ORION_STATION_CANONICAL_STAFF_REGISTRY.json** referenced by `simulation/L1_CANON_CHARACTER_ROSTER.md` — Roster claims authority file exists, but it's absent in this snapshot.

## Duplicate Artifacts (by exact hash)
- 12× files share sha256 `2afe85285094f438189c64eb3709fa0fad28c1e0ab9c8043741c0cc550e6b176` (e.g., .aurora/seals/FILE_test_t71_tools_20251103T230635_backup.zip, .aurora/seals/FILE_test_t71_tools_20251104T000306_backup.zip, .aurora/seals/FILE_test_t71_tools_20251104T004408_backup.zip, .aurora/seals/FILE_test_t71_tools_20251104T010305_backup.zip, .aurora/seals/FILE_test_t71_tools_20251104T011236_backup.zip, .aurora/seals/FILE_test_t71_tools_20251104T012227_backup.zip)
- 11× files share sha256 `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` (e.g., .aurora/ORION_STATION_CREW_MANIFEST.md, docs/operational/archived/PUSH_OPERATION_SUMMARY.md, docs/operational/archived/requirements-test.txt, docs/operational/completed/COMMIT_OPERATION_COMPLETE.md, src/__init__.py, src/aurora/__init__.py)
- 7× files share sha256 `8449cab79eaac92e6b7d5d7616d74481dda4299cc3ad6f3baf568856588f31f5` (e.g., .aurora/seals/FILE_test_t71_tools_20251108T034840_backup.zip, .aurora/seals/FILE_test_t71_tools_20251108T035130_backup.zip, .aurora/seals/FILE_test_t71_tools_20251108T064837_backup.zip, .aurora/seals/FILE_test_t71_tools_20251110T023927_backup.zip, .aurora/seals/FILE_test_t71_tools_20251110T054955_backup.zip, .aurora/seals/FILE_test_t71_tools_20251110T064922_backup.zip)
- 3× files share sha256 `5d1d179cc15f8c2e82f429e058b99dad978d0f7296e8d4b9bda6f63dd2547e49` (e.g., aurora_venv/bin/pip, aurora_venv/bin/pip3, aurora_venv/bin/pip3.12)
- 2× files share sha256 `d5a75d7e9da84dac761f92e36c7a57ba61f81e60ec121a8e027067141281ef33` (e.g., .aurora/quicksaves/CURRENT_SESSION.json, .aurora/quicksaves/archive/quicksave_20251025_063213.json)
- 2× files share sha256 `8448c3b70bee27f3402ea3419d02048024bcfd1f0b8ccc13dbe77bf9cb7569bc` (e.g., .github/chatmodes/aurora-persona.md, .github/copilot/modes/aurora-persona.md)
- 2× files share sha256 `bafcfb4b66d6d6d3b449dd93c968671948066066fafdcfca4642a5374315a2b9` (e.g., .github/chatmodes/code-quality-auditor.md, .github/copilot/modes/code-quality-auditor.md)
- 2× files share sha256 `fd7c15f765a8e81d2111a2bc1935df074be91f7aa5e4462f7df41fb9e7cde838` (e.g., .github/chatmodes/docs-specialist.md, .github/copilot/modes/docs-specialist.md)
- 2× files share sha256 `1cb23f100edaffb866db531dfd14d7eade4f8ecda3af9c504d04d23b048dc81e` (e.g., .github/chatmodes/meta-agent-coordinator.md, .github/copilot/modes/meta-agent-coordinator.md)
- 2× files share sha256 `4be274beea6f9acbdde041a187ccbf86d81c39bee4dfd9d0720cfbce698a678a` (e.g., .github/chatmodes/quantum-specialist.md, .github/copilot/modes/quantum-specialist.md)

## Notes
- Hash-duplicate Copilot chatmodes are expected (mirrored under `.github/chatmodes/` and `.github/copilot/modes/`).
- `.aurora/seals/*backup.zip` duplicates likely represent repeated sealed backups; safe to compress into a single canonical archive if desired.

*Built for consistency, clarity, and care.*
