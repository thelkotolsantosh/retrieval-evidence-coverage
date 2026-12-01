# FAQ — Retrieval evidence coverage

## 1. What problem does this project solve?

A retrieval system can find the correct document without retrieving the specific passage required to answer a question. This tool measures how much annotated evidence is present in the retrieved text spans.

## 2. How is coverage calculated?

Coverage = length of the intersection of the retrieved union and the evidence union / length of the evidence union. The result ranges from 0 to 1.

For example, evidence spans [10, 20] and [30, 40] contain 20 characters in total. Retrieved spans [5, 16], [14, 22] and [32, 37] cover 10 characters of the first evidence span and 5 of the second. Coverage is 15 / 20 = 0.75 (75%).

## 3. Why merge overlapping spans?

Overlapping retrieved chunks often contain the same characters. Merging avoids double-counting them, so adding duplicate chunks cannot inflate coverage. Overlapping evidence annotations are merged for the same reason.

## 4. What do the offsets mean?

Offsets are zero-based, half-open Unicode character positions: [start, end) includes start but excludes end. Both evidence and retrieved offsets must refer to the same consistently normalized text. Do not mix byte offsets, token indices and character offsets.

## 5. What happens if retrieval returns nothing?

Use an empty retrieved array. The coverage is zero as long as at least one valid evidence span exists. Empty evidence annotations are rejected because coverage would have an undefined denominator.

## 6. Does 100% coverage mean the generated answer is correct?

No. It means all annotated evidence characters are included in the supplied retrieved spans. A language model can still misinterpret, ignore or contradict that evidence. Answer correctness, faithfulness and citation accuracy need separate evaluation.

## 7. Does the metric penalize irrelevant retrieval?

No. Retrieving the entire document can achieve full coverage even if most of it is irrelevant. Compare coverage with retrieval precision, context size and latency at the same retrieval cutoff.

## 8. Does the tool require an LLM, API key or GPU?

No. The implementation uses Python's standard library and works on supplied JSON annotations. It does not perform retrieval, generate embeddings, call a language model or require a vector database.

## 9. How can I compare two chunking strategies fairly?

Keep the source text, question IDs, evidence annotations and evaluation set fixed. Generate retrieved spans separately for each strategy at comparable retrieval or context budgets, run the report for each, and compare per-case coverage alongside precision and cost. Aggregate scores externally if needed; the CLI emits per-case results only.

## 10. What invalid inputs are rejected?

The report rejects empty case lists, blank or duplicate case IDs, empty evidence, and malformed intervals. Offsets must be integers with 0 <= start < end; booleans are not accepted as integers. Document bounds are not validated, so callers must check offsets against the source text themselves.

## 11. What is the algorithmic complexity?

For E evidence intervals and R retrieved intervals, sorting and merging costs O(E log E + R log R) time. After merging, a two-pointer scan calculates the intersection in O(E + R) time. The merged interval lists use O(E + R) space in the worst case.

## 12. How do I reproduce the example and run tests?

From the repository root using Python 3.10+:

```sh
python coverage_report.py examples/cases.json
python -m unittest discover -s tests -v
```

The expected sample coverage is 0.75 for payment-terms and 1.0 for invoice-date. These are illustrative examples, not benchmark results from a production retrieval system.

## 13. What would make this useful in a production RAG evaluation?

Add versioned source documents, bounds validation, reviewed evidence annotations, fixed retrieval budgets, and an evaluation dataset representative of real queries. Track coverage together with answer quality, precision, latency and regression thresholds. Those are potential extensions, not features implemented in this repository.
