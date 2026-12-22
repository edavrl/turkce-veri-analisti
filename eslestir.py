"""Yerel Ollama embedding modeliyle kategori adaylarını sıralar."""
import argparse
import json
import math
import urllib.request
from pathlib import Path

def kategorileri_oku(satirlar, aciklama_yolu=None):
    """Kategori adlarını CSV'den, isteğe bağlı açıklamaları JSON'dan al."""
    adlar = set()
    for satir in satirlar:
        for alan in ("mevcut_kategori", "alternatif_kategori"):
            ad = (satir.get(alan) or "").strip()
            if ad:
                adlar.add(ad)
    aciklamalar = {}
    if aciklama_yolu:
        with open(aciklama_yolu, encoding="utf-8") as dosya:
            aciklamalar = json.load(dosya)
        if not isinstance(aciklamalar, dict) or not all(
            isinstance(k, str) and k.strip() and isinstance(v, str) and v.strip()
            for k, v in aciklamalar.items()
        ):
            raise ValueError("Kategori JSON dosyası ad ve açıklama çiftleri içermeli.")
        adlar.update(aciklamalar)
    if len(adlar) < 2:
        raise ValueError("En az iki kategori gerekli.")
    return {ad: aciklamalar.get(ad, ad) for ad in sorted(adlar)}


def embedding_al(metinler, model="embeddinggemma"):
    veri = json.dumps({"model": model, "input": metinler}).encode("utf-8")
    istek = urllib.request.Request(
        "http://127.0.0.1:11434/api/embed", data=veri,
        headers={"Content-Type": "application/json"}, method="POST")
    # Yerel istekler için sistem proxy ayarlarını kullanma.
    istemci = urllib.request.build_opener(urllib.request.ProxyHandler({}))
    with istemci.open(istek, timeout=180) as yanit:
        vektorler = json.load(yanit)["embeddings"]
    if len(vektorler) != len(metinler):
        raise ValueError("Beklenen sayıda vektör dönmedi.")
    return vektorler


def kosinus(a, b):
    if len(a) != len(b):
        raise ValueError("Vektör boyutları farklı.")
    payda = math.sqrt(sum(x*x for x in a) * sum(x*x for x in b))
    if not payda:
        raise ValueError("Sıfır vektör karşılaştırılamaz.")
    return sum(x*y for x, y in zip(a, b)) / payda


def adaylari_sirala(urun_vektoru, kategori_vektorleri):
    return sorted(((ad, kosinus(urun_vektoru, vektor))
                   for ad, vektor in kategori_vektorleri.items()),
                  key=lambda cift: cift[1], reverse=True)


def main():
    import csv
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--model", default="embeddinggemma")
    parser.add_argument("--kategoriler", help="İsteğe bağlı kategori açıklamaları JSON dosyası")
    parser.add_argument("--csv", default=str(Path(__file__).with_name("ornek.csv")))
    args = parser.parse_args()
    with open(args.csv, encoding="utf-8-sig", newline="") as dosya:
        satirlar = list(csv.DictReader(dosya))
    if not satirlar:
        print("CSV boş.")
        return
    kategoriler = kategorileri_oku(satirlar, args.kategoriler)
    metinler = list(kategoriler.values()) + [s["urun"] for s in satirlar]
    try:
        vektorler = embedding_al(metinler, args.model)
    except (OSError, ValueError, KeyError) as hata:
        raise SystemExit("Ollama/model erişimi başarısız: " + str(hata))
    kategori_vektorleri = dict(zip(kategoriler, vektorler[:len(kategoriler)]))
    for satir, vektor in zip(satirlar, vektorler[len(kategoriler):]):
        adaylar = adaylari_sirala(vektor, kategori_vektorleri)
        print(satir["id"], satir["urun"], " | ".join(
            f"{ad}: {puan:.3f}" for ad, puan in adaylar))
    print("Puanlar benzerliktir; doğruluk olasılığı değildir. Kararlar otomatik uygulanmadı.")


if __name__ == "__main__":
    main()
