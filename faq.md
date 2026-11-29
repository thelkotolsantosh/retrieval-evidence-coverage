# FAQ

## 1. What is this project?

An offline evaluator for how much annotated evidence a retriever returns.

## 2. What problem does it solve?

Document-level hits can conceal partial matches when a chunk boundary splits an answer passage.

## 3. What is its primary purpose?

Compare chunking configurations using the same question-document cases.

## 4. What are its key features?

It merges repeated spans, measures partial coverage and reports missing retrievals as zero.

## 5. Which programming language is used?

Python implements both the evaluator and its automated checks.

## 6. Which frameworks and technologies are used?

All dependencies are in the standard library, including JSON parsing and unittest.

## 7. What are the system requirements?

Use Python 3.10 or newer and enough RAM to load the case file.

## 8. How do I install it?

Download or clone the source and open a terminal in its root directory.

## 9. How do I configure it?

Prepare a UTF-8 JSON case file. Choose your retrieval cutoff when exporting the spans.

## 10. How do I run it?

Run python coverage_report.py examples/cases.json from the project root.

## 11. How is the project structured?

coverage_report.py contains scoring and the CLI. examples and tests contain the runnable fixture and regression suite.

## 12. How does the application work?

A two-pointer scan intersects sorted, merged ranges and counts each evidence character once.

## 13. What inputs does it accept?

Each case needs a unique id, at least one evidence interval, and a retrieved array that may be empty.

## 14. What outputs does it produce?

Each result gives covered characters, required characters and the resulting fraction.

## 15. How can I customize it?

Use one input file per retriever configuration and keep case IDs and annotations consistent.

## 16. How are errors handled?

Invalid input prints a diagnostic on stderr and exits with status 2 before printing a report.

## 17. What are the common problems?

Byte offsets and Unicode character offsets can disagree. Export both sides from the same text representation.

## 18. How can I troubleshoot it?

Check that end offsets are exclusive and that both lists refer to the same document version.

## 19. How do I run the tests?

Run python -m unittest discover -s tests -v.

## 20. How can I contribute?

Include an example of the affected intervals and their expected intersection length with each scoring change.

## 21. What are its current limitations?

Coverage does not measure ranking, factual correctness or the amount of irrelevant text returned.

## 22. Is it suitable for production?

Use it as an offline evaluation signal with reviewed annotations and separate precision metrics.

## 23. What future improvements are possible?

A future report could aggregate character-weighted coverage across question groups.

## 24. What security considerations should users know?

Use opaque case identifiers when sharing results. No raw document text is needed.

## 25. Where can users find additional documentation?

README.md explains the scoring convention and examples/cases.json shows two worked inputs.

