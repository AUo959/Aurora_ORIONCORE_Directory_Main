# CloudBank owner compatibility review

26 December 2026 · OCP-009 / PR #428 · Proposed rebaseline for review

The first registry-only candidate was correctly rejected by ACE. The [previous decision](../ORION__ADR_LITE__ORION_V013_CLOUDBANK_REBASELINE__v1.0__2026-08-20.md) requires reviewing helper behavior as well as the four named methods. No production run was advanced or modified. No authorizations, gates or expected test outcomes were relaxed.

| Evidence | Previously registered | Proposed |
|---|---|---|
| CloudBank | 33b781029be0aa300065d9befb6940d83b4606b5 | f5ea15bcaea26bb702be75a6a53103989abac0fb |
| Runtime owner blob | 5b6d93515fb219cb26d267db6c6df6c052413ae1 | 0fab41fb98c9dd43333a85d805748db2735fd8b3 |
| ACE helper blob | 061a5aa3355f48d4e897615cfc318e43d9d8872c | 42663afff4aee58abfcd96b8637aa14e701fac6d |

The root comparison tool ran against both source blobs obtained at exact revisions. Of 92 existing methods, none were removed. Preflight, load, advance and export were unchanged. Two additions identify existing background personnel and report coverage. Neither becomes an ACE operation. The changed helper, _staffing_counter_payload, adds background_crew_identified only for a nonzero number of identifications. This affects saved staffing validation as well as projection. Counting an existing crewmember does not increase the human complement.

## Isolated probes

- Initialize the old runtime with seeds 1, 2 and 3. Retain an initial state, a queued message with a recipient belief, and an advanced one-minute state respectively. The proposed runtime loaded all three from isolated temporary roots. Source state files remained byte-identical.
- With the new owner, use a synthetic unit-test receipt to identify one existing employee in a temporary fixture. Reload preserved one identification and zero change to the complement. Removing the identification counter from a copy caused the expected preflight rejection for inconsistent staffing counters.
- CloudBank #1920 separately compares repeated reloads with uninterrupted operation using direct testimony, review and delayed correction.

These probes do not cover every historical save, external dependency or private live state. Before adoption, the owner should review representative operational saves, especially those with nonempty staffing histories. Keep the prior binding if that check fails. Apply or revert the registry, policy, helper and test pins together. This proposal does not authorize any simulation command.

## Follow-up, 27 December 2026

- **Operational saves:** the four saved Orion runs on the owner's machine were checked read-only against 33b78102, f5ea15bc and e7d607c3. Two load and two are refused, with the same result on all three revisions.
- **Pin moved to CloudBank 0b015a6e5f0a73e3fcb0584a61cd7182f792f692.** `simulation/l1_runtime.py` is the same blob as at f5ea15bc (0fab41fb), so the owner and helper blobs above still apply.
- **Pin moved to CloudBank e53537997cbd0cc3921b90259b94b89aff8b4d56** (#1937, #1938, #1939). The runtime blob is still 0fab41fb.
- **Pin moved to CloudBank cf978f32790bbcfe042a9264d54eeff53d88f470** (#1936). The runtime blob is still 0fab41fb.
