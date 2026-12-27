# Recovery Record: HR Department Home Node and Team Culture Charter

Date: 2026-12-27
Requested by: the Pilot, 2026-12-27 ("recover, develop, and implement the HR department on Orion Station")
Follows: `RECOVERY_RECORD__2026-11-27.md`, which left the home node out.

## Status

Not canon. These are recovered source files, copied byte for byte. What they support is recorded in CanonRec at
`canon/L1/station/HUMAN_RESOURCES.md` (CanonRec PR 46).

## What these are

| File | Holds |
| --- | --- |
| `HR_Department_Home_Node.json` | HR's mission, leader, five anchor modules, `aurora.hr.query` routing, fallback contact and timeline anchor SimTime 0432.55 |
| `GUMAS_Team_Culture_Charter.html` | The charter that HR onboards new crew with: values, communication norms, titles and symbols |

## Provenance

| File | Local source under `archives/` (git-ignored, left in place) | SHA-256 |
| --- | --- | --- |
| Home node | `session_archives/Au_Archive_323_41/HR_Department_Home_Node.json` (mtime 2025-04-02; a second copy is identical) | `aa5f117873ed7b46f8b8d5799aa063185a5b36523c1b27585c0c3b5b07984b9c` |
| Culture Charter | `unzipped/Complete Archive 4_19 copy/GUMAS_Team_Culture_Charter.html` (mtime 2025-04-01; other copies exist and were not compared) | `1313761b3778608228c8c2353c562a28ed4af83837578edd359066454d0809e3` |

## Public-repo screening

Both files were read in full. They contain no email addresses, credentials, personal data or local paths. The home node's
`authority_token` value, `HR-Prime`, is a role label and not a secret.

## Verification

```bash
cd archives/recovered_records/hr_staff_registry
sha256sum -c MANIFEST_SHA256.txt
```
