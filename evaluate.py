"""Check reviewer labels and summarize the supplied annotations."""
import csv
from pathlib import Path
from collections import Counter

def summarize(rows):
    seen = set()
    counts = {}
    for row in rows:
        if set(row) != set("id category evidence question candidate verdict reference reason".split()) or not all(v and v.strip() for v in row.values()):
            raise ValueError("Missing or malformed field")
        key = row["id"]
        if key in seen or row["verdict"] not in {"Pass", "Fail"}:
            raise ValueError(f"Duplicate ID or invalid verdict at {key}")
        seen.add(key)
        if row["category"] == "Format":
            matches = row["candidate"] == row["reference"]
            if matches != (row["verdict"] == "Pass"):
                raise ValueError(f"Exact match disagrees with label at {key}")
        counts.setdefault(row["category"], Counter())[row["verdict"]] += 1
    if not seen:
        raise ValueError("No cases")
    lines = ["| Category | Pass | Fail |", "|---|---:|---:|"]
    for name, c in counts.items():
        lines.append(f"| {name} | {c['Pass']} | {c['Fail']} |")
    passed = sum(c["Pass"] for c in counts.values())
    lines.append(f"| Total | {passed} | {len(seen)-passed} |")
    return "\n".join(lines)

if __name__ == "__main__":
    with Path(__file__).with_name("cases.csv").open(encoding="utf-8", newline="") as f:
        print(summarize(csv.DictReader(f)))
