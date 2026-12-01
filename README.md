# Retrieval evidence coverage
Compare chunking strategies for retrieval-augmented generation (RAG) using annotated evidence offsets. A chunk can retrieve the right document and still miss part of the passage needed to answer a question. This tool measures that gap.

## Run locally
Download the repository, open its root directory and run with Python 3.10+.

```sh
python coverage_report.py examples/cases.json
python -m unittest discover -s tests -v
```

The sample reports 15 of 20 evidence characters covered for payment-terms (75%) and 8 of 8 for invoice-date (100%).

## Prepare cases
Use a JSON array with one unique id per question-document pair. Both evidence and retrieved are arrays of [start, end] offsets in the same text. Start is inclusive and end is exclusive. Use Unicode character offsets from one consistently normalized source. Supply the retrieved spans at the cutoff you want to evaluate. Use an empty retrieved array for a miss.

Within each case the tool merges overlapping intervals on each side, sums their intersection, and divides by the length of the evidence union. Output is JSON. Missing required evidence reduces coverage. Extra irrelevant text carries no penalty, so interpret this alongside retrieval precision. Source text is optional and bounds against document length are not checked.

## Technical FAQ

See [FAQ.md](FAQ.md) for 13 questions covering evidence coverage, offset conventions, algorithm complexity, evaluation trade-offs, and production limitations.
