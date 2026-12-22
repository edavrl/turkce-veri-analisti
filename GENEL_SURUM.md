# Genel tablo analizi

Bu sürüm ürün ve gelir sütunlarına bağlı değildir. Eski örnekler ayrı durur.

## Kurulum

Proje klasöründe terminal açın.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
streamlit run uygulama.py
```

Ollama çalışmalı ve qwen2.5:7b ile embeddinggemma kurulu olmalı. İlk kurulum internet gerektirir. Model adını arayüzden değiştirebilirsiniz. Model indirmeleri uygulama dışında yapılır.

## Kullanım

1. UTF-8 CSV veya XLSX yükleyin. Excel'in ilk sayfası okunur.
2. Sorunuzu yazıp analiz planını oluşturun.
3. Planı kontrol edin. Model sütunları veya filtreleri yanlış yorumlayabilir.
4. Başlangıç analizini görüntüleyin.
5. Alternatif anlam taşıyabilecek metin sütununu seçin ve aday önerilerini alın.
6. Geçerli bulduğunuz alternatifleri işaretleyip minimum grubu arayın.

Desteklenen işlemler sum, mean, count, min ve max. Tek gruplama sütunu, AND ile birleştirilen basit filtreler ve ISO tarihleri için ay/yıl gruplaması desteklenir. Karmaşık birleşimler, regresyon, nedensel analiz ve serbest biçimli tüm sorular henüz desteklenmez. Planın soruyu doğru temsil ettiğini kullanıcı doğrular.

Embedding önerisi yalnızca seçilen sütundaki farklı etiketlerin benzerliğine dayanır. Benzerlik eşik değeri doğruluk olasılığı değildir. Her kayıt için tek alternatif önerilir. Tam arama seçilen en fazla 12 kayıt içinde yapılır. Gruplu analizde değişim ölçütü tekil ilk sıranın değişmesidir. Gruplamasız analizde sayısal değerin değişmesidir. Bunlar farklı değişim ölçütleridir.

Rapor JSON biçiminde indirilebilir. Çevrimdışı kullanım için kurulum ve modeller önceden indirilmiş olmalıdır. Arayüz yerel adrese bağlanır ve Streamlit kullanım istatistikleri kapalıdır.

## Test

```bash
python -m unittest test_genel_analiz -v
```
