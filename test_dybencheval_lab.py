import unittest
from fractions import Fraction

import dybencheval_lab as d


class TestDyBenchEval(unittest.TestCase):
    def test_abstract_numbers(self):
        self.assertEqual((d.DOMAINS, d.TASKS, d.METRICS, d.MODELS),
                         (4, 7, 3, 11))
        self.assertEqual(d.PERFORMANCE_NUMBERS, 0)

    def test_grid_full_cross(self):
        g = d.grid()
        self.assertEqual(g["cells_full_cross"], 28)
        self.assertEqual(g["model_cells"], 308)
        self.assertEqual(g["score_cells"], 924)
        self.assertEqual(g["subscore_cells"], 2772)

    def test_partition_reading(self):
        self.assertEqual(d.grid()["tasks_per_domain_if_partition"],
                         Fraction(7, 4))
        self.assertEqual(d.partition_types(),
                         [(1, 1, 1, 4), (1, 1, 2, 3), (1, 2, 2, 2)])

    def test_pairwise(self):
        p = d.pairwise_verdicts()
        self.assertEqual(p["pairs"], 55)
        self.assertEqual(p["per_metric"], 1540)
        self.assertEqual(p["all_metrics"], 4620)
        self.assertEqual(p["possible_rankings"], 39916800)

    def test_deficiency_range(self):
        r = d.deficiency_range()
        self.assertEqual(r["min_deficient_model_cells"], 11)
        self.assertEqual(r["max_deficient_model_cells"], 308)
        self.assertEqual(r["min_share"], Fraction(1, 28))
        self.assertEqual(r["max_share"], Fraction(1))

    def test_closed_open_splits(self):
        splits = d.closed_open_splits()
        self.assertEqual(len(splits), 10)
        self.assertEqual(splits[0][2], Fraction(1, 11))
        self.assertEqual(max(s[2] for s in splits), Fraction(5, 11))

    def test_multiple_comparisons(self):
        m = d.multiple_comparisons()
        self.assertEqual(m["cells"], 924)
        self.assertEqual(m["expected_false_positives"], Fraction(231, 5))
        self.assertEqual(m["bonferroni_alpha"], Fraction(1, 18480))

    def test_margin_shrinks_with_n(self):
        self.assertAlmostEqual(d.margin_of_error_pp(100), 9.8, places=6)
        self.assertGreater(d.margin_of_error_pp(50),
                           d.margin_of_error_pp(500))
        self.assertAlmostEqual(d.margin_of_error_pp(1000), 3.10, places=2)

    def test_effective_sample_size(self):
        # 5 bản sao tương quan 0,5: hệ số phồng 3
        self.assertEqual(
            d.effective_sample_size(300, 5, Fraction(1, 2)),
            Fraction(100))
        # không tương quan thì không mất mẫu hiệu dụng
        self.assertEqual(
            d.effective_sample_size(300, 5, Fraction(0)), Fraction(300))

    def test_novelty_cap(self):
        self.assertEqual(d.novelty_cap(Fraction(1, 2)), Fraction(1, 2))
        self.assertEqual(d.novelty_cap(Fraction(0)), Fraction(1))


if __name__ == "__main__":
    unittest.main()
