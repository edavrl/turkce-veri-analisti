"""Kategori eşleştirmelerinde sıralamayı değiştiren en küçük kayıt kümesi."""
import csv
import itertools
from pathlib import Path


def veri_oku(yol):
    with Path(yol).open(encoding="utf-8-sig", newline="") as dosya:
        satirlar = list(csv.DictReader(dosya))
    kimlikler = set()
    for satir in satirlar:
        if not satir["id"] or satir["id"] in kimlikler:
            raise ValueError("Kayıt kimlikleri dolu ve benzersiz olmalı.")
        kimlikler.add(satir["id"])
        satir["gelir"] = float(satir["gelir"])
    return satirlar


def toplamlar(satirlar, degisenler=()):
    degisenler = set(degisenler)
    sonuc = {}
    for satir in satirlar:
        kategori = satir["mevcut_kategori"]
        if satir["id"] in degisenler:
            kategori = satir["alternatif_kategori"]
        sonuc[kategori] = sonuc.get(kategori, 0) + satir["gelir"]
    return sonuc


def liderler(toplam):
    if not toplam:
        return set()
    en_yuksek = max(toplam.values())
    return {kategori for kategori, deger in toplam.items() if deger == en_yuksek}


def minimum_degisiklik(satirlar, sinir=16):
    """Tekil liderin başka bir tekil lidere dönüşmesi için tam arama."""
    ilk = liderler(toplamlar(satirlar))
    if len(ilk) != 1:
        raise ValueError("Başlangıçta tek bir lider olmalı.")
    adaylar = [s["id"] for s in satirlar
               if s["alternatif_kategori"] and
               s["alternatif_kategori"] != s["mevcut_kategori"]]
    if len(adaylar) > sinir:
        raise ValueError("Tam arama sınırı aşıldı; aday sayısını azaltın.")
    for boyut in range(1, len(adaylar) + 1):
        for secim in itertools.combinations(adaylar, boyut):
            sonuc = toplamlar(satirlar, secim)
            yeni = liderler(sonuc)
            if len(yeni) == 1 and yeni != ilk:
                return {"degisen_kayitlar": secim, "toplamlar": sonuc,
                        "yeni_lider": next(iter(yeni))}
    return None


if __name__ == "__main__":
    satirlar = veri_oku(Path(__file__).with_name("ornek.csv"))
    print("Başlangıç:", toplamlar(satirlar))
    print("En küçük değişiklik:", minimum_degisiklik(satirlar))
