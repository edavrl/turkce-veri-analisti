import unittest
from eslestir import kosinus, adaylari_sirala


class EslestirmeTesti(unittest.TestCase):
    def test_kosinus(self):
        self.assertAlmostEqual(kosinus([1, 0], [2, 0]), 1)
        self.assertAlmostEqual(kosinus([1, 0], [0, 1]), 0)

    def test_siralama(self):
        self.assertEqual(adaylari_sirala([1, 0], {"B": [0, 1], "A": [1, 0]})[0][0], "A")

    def test_gecersiz(self):
        with self.assertRaises(ValueError):
            kosinus([0], [1])
        with self.assertRaises(ValueError):
            kosinus([1], [1, 2])


if __name__ == "__main__":
    unittest.main()
