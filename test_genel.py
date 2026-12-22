import unittest
from eslestir import kategorileri_oku
from bagla import adaylari_belirle


class GenelTest(unittest.TestCase):
    def test_kategoriler_veriden(self):
        veri = [{"mevcut_kategori": "Roman", "alternatif_kategori": "Şiir"},
                {"mevcut_kategori": "Tarih"}]
        self.assertEqual(set(kategorileri_oku(veri)), {"Roman", "Şiir", "Tarih"})

    def test_oneri(self):
        veri = [{"id": "1", "mevcut_kategori": "Roman"}]
        sonuc, notlar = adaylari_belirle(veri, {"Roman": [1, 0], "Şiir": [0, 1]},
                                         [[1, 1]], 0.1)
        self.assertEqual(sonuc[0]["alternatif_kategori"], "Şiir")
        self.assertEqual(len(notlar), 1)

    def test_guclu_eslesme(self):
        veri = [{"id": "1", "mevcut_kategori": "Roman"}]
        sonuc, notlar = adaylari_belirle(veri, {"Roman": [1, 0], "Şiir": [0, 1]},
                                         [[1, 0]], 0.1)
        self.assertEqual(sonuc[0]["alternatif_kategori"], "")
        self.assertFalse(notlar)
