import unittest
from genel_analiz import tablo_oku, analiz_et, senaryo_ara, plan_dogrula


class GenelAnalizTest(unittest.TestCase):
    def setUp(self):
        self.s = tablo_oku("bolum;puan;tarih\nA;10;2025-01-01\nB;9;2025-02-01\nA;3;2025-02-04")
        self.p = dict(operation="sum", value_column="puan", group_column="bolum",
                      sort="desc", date_grain="none", filters=[])

    def test_toplam(self):
        self.assertEqual(analiz_et(self.s, self.p), [("A", 13), ("B", 9)])

    def test_minimum(self):
        ilk, yeni, secim = senaryo_ara(self.s, self.p, "bolum", [{"row": 1, "old": "B", "new": "A"}])
        self.assertIsNone(yeni)
        ilk, yeni, secim = senaryo_ara(self.s, self.p, "bolum", [{"row": 0, "old": "A", "new": "B"}])
        self.assertEqual(yeni[0][0], "B")
        self.assertEqual(len(secim), 1)

    def test_filtre(self):
        p = dict(self.p, operation="mean", filters=[dict(column="puan", operator="gt", value="5")])
        self.assertEqual(analiz_et(self.s, p)[0], ("A", 10))

    def test_tarih(self):
        p = dict(self.p, group_column="tarih", date_grain="month")
        self.assertEqual(dict(analiz_et(self.s, p))["2025-02"], 12)

    def test_gecersiz(self):
        with self.assertRaises(ValueError):
            plan_dogrula(self.s, dict(self.p, value_column="yok"))

    def test_sayim(self):
        p = dict(self.p, operation="count", value_column=None)
        self.assertEqual(analiz_et(self.s, p)[0], ("A", 2))


if __name__ == "__main__":
    unittest.main()
