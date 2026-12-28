import csv
import json
import sys
from pathlib import Path

ALLOWED_CANDIDATE_STATES = {
    "draft",
    "submitted",
    "under_review",
    "interview_scheduled",
    "offer_extended",
    "accepted",
    "rejected",
    "withdrawn",
}

ALLOWED_RECRUITER_STATES = {
    "new",
    "screening",
    "shortlisted",
    "interviewing",
    "decision_pending",
    "closed_hired",
    "closed_rejected",
}

REQUIRED_COLUMNS = {"candidate_id", "candidate_state", "recruiter_state", "updated_at"}


def validate_csv(csv_path: Path) -> list[str]:
    errors: list[str] = []
    if not csv_path.exists():
        return [f"Missing file: {csv_path}"]

    with csv_path.open(newline="", encoding="utf-8") as handle:
        reader = csv.DictReader(handle)
        headers = set(reader.fieldnames or [])
        missing = REQUIRED_COLUMNS - headers
        if missing:
            errors.append(f"{csv_path}: missing columns {sorted(missing)}")
            return errors

        for idx, row in enumerate(reader, start=2):
            cid = (row.get("candidate_id") or "").strip()
            c_state = (row.get("candidate_state") or "").strip()
            r_state = (row.get("recruiter_state") or "").strip()
            updated = (row.get("updated_at") or "").strip()

            if not cid:
                errors.append(f"{csv_path}:{idx}: missing candidate_id")
            if c_state not in ALLOWED_CANDIDATE_STATES:
                errors.append(f"{csv_path}:{idx}: invalid candidate_state '{c_state}'")
            if r_state not in ALLOWED_RECRUITER_STATES:
                errors.append(f"{csv_path}:{idx}: invalid recruiter_state '{r_state}'")
            if not updated:
                errors.append(f"{csv_path}:{idx}: missing updated_at")

    return errors


def main() -> int:
    schema_path = Path("schemas/candidate-workflow.schema.json")
    if not schema_path.exists():
        print(f"ERROR: Missing schema at {schema_path}", file=sys.stderr)
        return 1
    json.loads(schema_path.read_text(encoding="utf-8"))

    targets = [Path(arg) for arg in sys.argv[1:]] or [
        Path("practice-data.csv"),
        Path("validation-data.csv"),
    ]

    all_errors: list[str] = []
    for target in targets:
        all_errors.extend(validate_csv(target))

    if all_errors:
        for err in all_errors:
            print(f"FAIL: {err}", file=sys.stderr)
        return 1

    print("PASS: All workflow records valid.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
