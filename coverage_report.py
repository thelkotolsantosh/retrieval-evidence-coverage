"""Measure character-level coverage of annotated evidence by retrieved chunks."""
import argparse
import json
from pathlib import Path


def merged(spans):
    if not isinstance(spans, list):
        raise ValueError("spans must be arrays")
    for span in spans:
        if (not isinstance(span, list) or len(span) != 2
                or any(type(n) is not int for n in span)
                or not 0 <= span[0] < span[1]):
            raise ValueError("expected [start, end] with 0 <= start < end")
    result = []
    for start, end in sorted(spans):
        if result and start <= result[-1][1]:
            result[-1][1] = max(end, result[-1][1])
        else:
            result.append([start, end])
    return result


def score(evidence, retrieved):
    reference, chunks = merged(evidence), merged(retrieved)
    if not reference:
        raise ValueError("at least one evidence span required")
    total = sum(end - start for start, end in reference)
    i = j = covered = 0
    while i < len(reference) and j < len(chunks):
        a, b = reference[i]
        c, d = chunks[j]
        covered += max(0, min(b, d) - max(a, c))
        if b <= d:
            i += 1
        else:
            j += 1
    return {"covered": covered, "required": total, "coverage": covered / total}


def report(records):
    if not isinstance(records, list) or not records:
        raise ValueError("expected a nonempty array of cases")
    results = {}
    for row in records:
        if not isinstance(row, dict) or not isinstance(row.get("id"), str) or not row["id"].strip():
            raise ValueError("each case needs a nonempty string id")
        key = row["id"]
        if key in results:
            raise ValueError(f"duplicate case {key}")
        results[key] = score(row.get("evidence"), row.get("retrieved"))
    return results


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("cases", type=Path)
    args = parser.parse_args()
    try:
        result = report(json.loads(args.cases.read_text(encoding="utf-8")))
    except (ValueError, OSError) as exc:
        parser.exit(2, f"coverage: {exc}\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
