# Assumptions and Limitations

## Input Data Note
- Sample/practice inputs (`practice-data.csv` and validation fixtures) are synthetic or supplied for workflow verification; no PII should be committed.

## Key Assumptions
- Timestamps are normalized to UTC ISO-8601.
- Missing optional notes do not block schema validation.

## Out of Scope (Tasks 2-4)
- Live ATS/HRIS API integrations and webhook retries.
- Automated email/calendar notifications to candidates.
- Role-based auth enforcement outside workflow transition rules.
