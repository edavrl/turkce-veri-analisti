import unittest
from pathlib import Path
from analiz import veri_oku, toplamlar, minimum_degisiklik, liderler


class AnalizTesti(unittest.TestCase):
    def setUp(self):
        self.satirlar = veri_oku(Path(__file__).with_name("ornek.csv"))

    def test_baslangic(self):
        self.assertEqual(toplamlar(self.satirlar), {"Elektronik": 230, "Ev Aletleri": 165})

    def test_minimum(self):
        sonuc = minimum_degisiklik(self.satirlar)
        self.assertEqual(len(sonuc["degisen_kayitlar"]), 2)
        self.assertEqual(sonuc["yeni_lider"], "Ev Aletleri")
        self.assertEqual(liderler(sonuc["toplamlar"]), {"Ev Aletleri"})

    def test_degisiklik_yok(self):
        self.assertIsNone(minimum_degisiklik(self.satirlar[:2]))

    def test_esitlik(self):
        self.satirlar = self.satirlar[:2]
        self.satirlar[1]["gelir"] = 190
        with self.assertRaises(ValueError):
            minimum_degisiklik(self.satirlar)


if __name__ == "__main__":
    unittest.main()
