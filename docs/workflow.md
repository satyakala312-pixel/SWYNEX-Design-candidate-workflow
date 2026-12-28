# Candidate Workflow

## States
- **Candidate states:** `draft`, `submitted`, `under_review`, `interview_scheduled`, `offer_extended`, `accepted`, `rejected`, `withdrawn`
- **Recruiter states:** `new`, `screening`, `shortlisted`, `interviewing`, `decision_pending`, `closed_hired`, `closed_rejected`

## Transition Permissions
| From State | To State | Allowed Role | Notes |
| --- | --- | --- | --- |
| `draft` | `submitted` | Candidate | Requires required profile fields |
| `submitted` | `under_review` | Recruiter / System | Moves to `screening` |
| `under_review` | `interview_scheduled` | Recruiter | Requires interviewer assignment |
| `interview_scheduled` | `offer_extended` | Recruiter | Requires feedback sign-off |
| `offer_extended` | `accepted` / `rejected` | Candidate | Terminal candidate decision |

## Raw-to-Output Mapping
- `raw_candidate_id` -> `candidate.id`
- `raw_stage` -> `workflow.status` (normalized via status map)
- `raw_updated_at` -> `workflow.updated_at` (ISO-8601)
