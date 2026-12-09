import unittest
from covering_lab import greedy, verify, lower_bound

class CoverageTests(unittest.TestCase):
    def test_known_trivial(self):
        self.assertEqual(greedy(5, 5)["design"], [[1, 2, 3, 4, 5]])
        self.assertEqual(lower_bound(5, 5), 1)

    def test_pairs(self):
        self.assertEqual(greedy(5, 2)["blocks"], 10)
        self.assertEqual(lower_bound(5, 2), 10)

    def test_fano_plane(self):
        b = [[1,2,3],[1,4,5],[1,6,7],[2,4,6],[2,5,7],[3,4,7],[3,5,6]]
        self.assertTrue(verify(7,3,b)["complete"])
        self.assertEqual(lower_bound(7,3), 7)

    def test_incomplete(self):
        r = verify(4, 3, [[1, 2, 3]])
        self.assertEqual(r["uncovered_pairs"], [[1,4],[2,4],[3,4]])

    def test_bad_blocks(self):
        for blocks in ([[1,1,2]], [[1,2,5]], [[1,2]], [[1,2,3],[3,2,1]], [[True,2,3]]):
            with self.subTest(blocks=blocks), self.assertRaises(ValueError):
                verify(4,3,blocks)

    def test_small_grid(self):
        for v in range(2,11):
            for k in range(2,v+1):
                r = greedy(v,k)
                self.assertTrue(r["complete"])
                self.assertGreaterEqual(r["blocks"], r["lower_bound"])
                self.assertEqual(r, greedy(v,k))

    def test_limit(self):
        with self.assertRaises(ValueError):
            greedy(27,8)

    def test_invalid_parameters(self):
        with self.assertRaises(ValueError):
            verify(3,4,[])

if __name__ == "__main__":
    unittest.main()
