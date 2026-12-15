import itertools
import random
import unittest
from color_sums import build


class Test(unittest.TestCase):
    def compare(self, data):
        expected = {x + y for c, x in data for d, y in data if c != d}
        table = build(iter(data))
        self.assertEqual(sorted(expected), list(table.totals()))
        for t in range(1 + max(expected, default=0) + 2):
            pair = table.witness(t)
            if t not in expected:
                self.assertIsNone(pair)
            else:
                a, b = pair
                self.assertIn(a, data)
                self.assertIn(b, data)
                self.assertNotEqual(a[0], b[0])
                self.assertEqual(a[1] + b[1], t)

    def test_subsets(self):
        choices = list(itertools.product("abc", range(4)))
        for n in range(len(choices)+1):
            for data in itertools.combinations(choices, n):
                self.compare(data)

    def test_random(self):
        rng = random.Random(7284)
        for _ in range(400):
            self.compare([(rng.randrange(7), rng.randrange(32))
                          for _ in range(rng.randrange(40))])

    def test_validation(self):
        for x in (-3, 1.2, None, True):
            with self.assertRaises(ValueError):
                build([("blue", x)])
            with self.assertRaises(ValueError):
                build([]).witness(x)

    def test_large(self):
        table = build([("a", 100000), ("b", 100000), ("a", 7)])
        self.assertEqual(list(table.totals()), [100007, 200000])
        self.assertIsNone(table.witness(10**20))


if __name__ == "__main__":
    unittest.main()
