import unittest
from coverage_report import score, report


class EvidenceTests(unittest.TestCase):
    def test_overlaps(self):
        self.assertEqual(score([[4,10],[2,8]], [[0,6],[4,7]]),
                         {"covered": 5, "required": 8, "coverage": 0.625})

    def test_adjacent(self):
        self.assertEqual(score([[2,8]], [[2,4],[4,8]])["coverage"], 1)

    def test_misses(self):
        for chunks in ([], [[0,2],[8,9]]):
            self.assertEqual(score([[2,8]], chunks)["covered"], 0)

    def test_invalid_spans(self):
        for spans in ([], [[True,2]], [[4,4]], [[-1,3]], [[0,1.5]]):
            with self.subTest(spans=spans), self.assertRaises(ValueError):
                score(spans, [])

    def test_duplicate_case(self):
        case = {"id": "same", "evidence": [[2,3]], "retrieved": []}
        with self.assertRaisesRegex(ValueError, "duplicate"):
            report([case, case])
