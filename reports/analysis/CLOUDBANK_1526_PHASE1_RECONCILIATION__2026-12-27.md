# CloudBank #1526 (corpus archaeology) Phase 1: acceptance list against merged work, 2026-12-27

- Checked against CloudBank main `dffcbbd`.
- Merged slices:
  - #1533 (2026-08-19): deterministic corpus archaeology core, schemas and 29 tests across five files.
  - #1536 (2026-09-01): the read-only custody-release adapter from #1382 inventory to prepared corpus input.
- Not rebuilt here. As the queue item says, custody release is not treated as authorship, authority or implementation evidence.

| # | Phase 1 criterion | State | Evidence |
| --- | --- | --- | --- |
| 1 | Neutral schema with no Aurora terms | Met | `test_relationship_hint_contract_is_domain_neutral`; input schema |
| 2 | Aurora/THREADCORE semantics as an additive profile | **Not met** | Only `analysis_profile: explicit_markers_v1` exists; nothing names THREADCORE |
| 3 | Resolvable provenance on every claim | Met | `test_claims_retain_exact_line_span_and_creator_evidence_type` |
| 4 | Human decisions distinct from model proposals | Met | `test_model_approval_rejection_and_requirements_do_not_create_human_authority`, `test_lower_authority_human_markers_remain_evidence_not_decision_authority` |
| 5 | Missing implementation is not rejection | Met | `test_explicit_implementation_and_rejection_are_not_treated_as_missing`; `dormant` candidate state |
| 6 | Parallel histories preserved | Met | `test_relationship_hints_preserve_parallel_history_without_adjudication` |
| 7 | Intent, implementation, capability and intent preservation as independent fields | Partly | The report schema has `capability_preserved`, `implementation_preserved` and `intent_preserved`. No separate design-intent versus implementation-state field. |
| 8 | Relevance shows component contributions | Met | `corpus_archaeology_candidates.py` emits `components` beside `relevance_score` |
| 9 | Unrealized work extracted from fixtures | Met | Candidate extraction in `test_corpus_archaeology.py` |
| 10 | Exact, likely and semantic duplication kept apart | **Not met** | No duplication classes in the archaeology layer. #1382 custody detects only exact byte duplicates. |
| 11 | Full, partial and uncertain successors | Met | `test_successor_grade_round_trips`, `test_graded_successor_requires_evidence_in_report` |
| 12 | Deterministic order and identifiers | Met | `test_report_is_deterministic_schema_valid_and_read_only` |
| 13 | Read-only | Met | Same test; the #1536 adapter takes no paths and writes nothing |
| 14 | Tests for conflicts, parallel histories, dormant intent, rejection, partial successors and missing implementation | Partly | All covered except a test that names dormant intent; it appears only as a schema state |
| 15 | Reuse #1375/#1382 custody boundaries | Met | #1536 consumes the #1382 inventory and a separate release manifest |

## Remaining work, as separately scoped candidates

1. An Aurora/THREADCORE profile adapter on the neutral core (criterion 2).
2. Duplication classes: exact, likely (normalized text) and semantic (proposal only, never merged automatically) (criterion 10).
3. A dormant-intent fixture and test, plus a field that separates design intent from implementation state (criteria 7 and 14).
