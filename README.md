# Türkçe Yerel Veri Analisti

CSV ve Excel tablolarını Türkçe doğal dille sorgulayan, yerel modellerle alternatif etiket senaryolarını inceleyen ders projesi.

## Özellikler

- Qwen ile soruyu analiz planına dönüştürme
- Toplam, ortalama, sayım, minimum ve maksimum hesaplama
- Gruplama, basit filtreler ve tarih gruplaması
- EmbeddingGemma ile benzer etiket önerileri
- Sınırlı aday kümesinde sonucu değiştiren en küçük kayıt grubunu arama
- Grafikler ve indirilebilir hesaplama raporu

## Kurulum

Python 3.9+ ve Ollama gerekir. Ollama uygulamasını çalıştırın. İlk model indirmeleri internet gerektirir.

```bash
ollama pull qwen2.5:7b
ollama pull embeddinggemma
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
streamlit run uygulama.py
```

CSV veya XLSX dosyasını yükleyin, sorunuzu yazın ve **Analizi başlat** düğmesine basın.

## Örnek veri

`test veriseti/ulasim_test.csv` sentetik ulaşım verisidir. Örnek soru: Ulaşım türlerine göre toplam bilet geliri nedir?

## Ekran görüntüleri

![Ekran 1](g%C3%B6rseller/1-%20giri%C5%9F%20ekran%C4%B1.png)

![Ekran 2](g%C3%B6rseller/2-%20veri%20y%C3%BCkleyip%20soru%20yazma%20ekran%C4%B1.png)

![Ekran 3](g%C3%B6rseller/2.1-%20analiz%20%C3%B6ncesi%20veri%20%C3%B6nizleme.png)

![Ekran 4](g%C3%B6rseller/3-Analiz%20Sonucu%20Ekran%C4%B1.png)

![Ekran 5](g%C3%B6rseller/3.1-Ayr%C4%B1nt%C4%B1l%C4%B1%20Analiz%20Sonucu.png)

## Sınırlar

Alternatif etiketler varsayımsaldır. Benzerlik eşdeğerliği kanıtlamaz. Minimum arama en fazla 10 aday kayıtla sınırlıdır. Model planı hatalı yorumlayabilir.

## Ders bağlantısı

Hands-On Large Language Models kitabındaki embedding, istem tasarımı ve metin üretimi konuları yerel olarak uygulanır.

## Testler

```bash
python -m unittest test_genel_analiz -v
```
