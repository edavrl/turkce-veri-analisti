"""Yerel eşleştirme önerilerini gelir sıralaması analiziyle birleştirir."""
import argparse
import math
from pathlib import Path
from analiz import veri_oku, toplamlar, minimum_degisiklik
from eslestir import kategorileri_oku, embedding_al, adaylari_sirala


def adaylari_belirle(satirlar, kategori_vektorleri, urun_vektorleri, esik):
    """Mevcut kategoriye alternatif önerir. Öneriler kesin doğrular değildir."""
    if not 0 <= esik <= 2:
        raise ValueError("Benzerlik farkı eşiği 0 ile 2 arasında olmalı.")
    if len(satirlar) != len(urun_vektorleri):
        raise ValueError("Ürün ve vektör sayıları uyuşmuyor.")
    sonuc, notlar = [], []
    for satir, vektor in zip(satirlar, urun_vektorleri):
        mevcut = satir["mevcut_kategori"]
        if mevcut not in kategori_vektorleri:
            raise ValueError("Bilinmeyen mevcut kategori: " + mevcut)
        adaylar = adaylari_sirala(vektor, kategori_vektorleri)
        puanlar = dict(adaylar)
        alternatif = next(ad for ad, _ in adaylar if ad != mevcut)
        fark = abs(puanlar[mevcut] - puanlar[alternatif])
        incele = adaylar[0][0] != mevcut or fark <= esik
        yeni = dict(satir, alternatif_kategori=alternatif if incele else "")
        sonuc.append(yeni)
        if incele:
            notlar.append((satir["id"], mevcut, alternatif, fark))
    return sonuc, notlar


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--csv", default=str(Path(__file__).with_name("ornek.csv")))
    parser.add_argument("--kategoriler", help="Kategori açıklamaları JSON dosyası")
    parser.add_argument("--model", default="embeddinggemma")
    parser.add_argument("--esik", type=float, default=0.10,
                        help="İnceleme için benzerlik farkı eşiği")
    args = parser.parse_args()
    try:
        satirlar = veri_oku(args.csv)
        if not satirlar or any(not math.isfinite(s["gelir"]) or not s["urun"].strip()
                               or not s["mevcut_kategori"].strip() for s in satirlar):
            raise ValueError("Ürün ve kategori dolu, gelir sonlu bir sayı olmalı.")
        kategoriler = kategorileri_oku(satirlar, args.kategoriler)
        vektorler = embedding_al(list(kategoriler.values()) + [s["urun"] for s in satirlar], args.model)
        n = len(kategoriler)
        kategori_vektorleri = dict(zip(kategoriler, vektorler[:n]))
        adaylar, notlar = adaylari_belirle(satirlar, kategori_vektorleri, vektorler[n:], args.esik)
        print("Başlangıç toplamları:", toplamlar(adaylar))
        print("İnceleme önerileri (id, mevcut, alternatif, puan farkı):", notlar)
        print("Senaryo sonucu:", minimum_degisiklik(adaylar))
        print("Öneriler varsayımsaldır. Gerçek kategori değişikliği için doğrulama gerekir.")
    except (OSError, ValueError, KeyError, StopIteration) as hata:
        raise SystemExit("Analiz yapılamadı: " + str(hata))


if __name__ == "__main__":
    main()
