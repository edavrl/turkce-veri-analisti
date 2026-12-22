"""Tek soruluk yerel veri analisti arayüzü."""
import hashlib
import json
import pandas as pd
import streamlit as st
from genel_analiz import tablo_oku, plan_iste, analiz_et, otomatik_senaryo, rapor_ozeti

st.set_page_config(page_title="Yerel Veri Analisti", layout="wide")
st.title("Yerel Veri Analisti")
st.write("Dosyanı yükle, sorunu yaz ve analizi başlat.")
dosya = st.file_uploader("1 · CSV veya Excel dosyanı yükle", type=["csv", "xlsx"])
soru = st.text_input("2 · Veriye ne sormak istiyorsun?",
                    placeholder="Örneğin: Şehirlere göre toplam yolcu sayısı nedir?")
if dosya is None:
    st.stop()
try:
    if dosya.name.lower().endswith(".xlsx"):
        df = pd.read_excel(dosya, dtype=str, keep_default_na=False)
        satirlar = tablo_oku(df.to_csv(index=False))
    else:
        satirlar = tablo_oku(dosya.getvalue().decode("utf-8-sig"))
except (ValueError, UnicodeError, OSError) as hata:
    st.error("Dosya okunamadı: " + str(hata))
    st.stop()
st.caption(f"{len(satirlar)} kayıt · {len(satirlar[0])} sütun")
with st.expander("Veri önizlemesi"):
    st.dataframe(pd.DataFrame(satirlar).head(20))
if st.button("3 · Analizi başlat", type="primary", disabled=not soru.strip()):
    st.session_state.pop("analiz_sonucu", None)
    try:
        with st.spinner("Soru yorumlanıyor ve alternatif senaryolar hesaplanıyor..."):
            plan = plan_iste(satirlar, soru)
            ilk = analiz_et(satirlar, plan)
            if not ilk:
                raise ValueError("Bu plana göre sonuç bulunamadı.")
            try:
                sutun, adaylar, ilk, yeni, degisen = otomatik_senaryo(satirlar, plan)
                uyari = None
            except (ValueError, OSError, KeyError, TypeError) as hata:
                sutun, adaylar, yeni, degisen = None, [], None, []
                uyari = str(hata)
        st.session_state["analiz_sonucu"] = (plan, ilk, yeni, degisen, sutun, adaylar, uyari)
        st.session_state["analiz_anahtari"] = (hashlib.sha256(dosya.getvalue()).hexdigest(), soru)
    except (ValueError, OSError, KeyError, TypeError) as hata:
        st.error("Analiz tamamlanamadı. Soruyu daha açık yazmayı veya Ollama bağlantısını kontrol etmeyi dene. " + str(hata))

anahtar = (hashlib.sha256(dosya.getvalue()).hexdigest(), soru)
if st.session_state.get("analiz_anahtari") != anahtar or "analiz_sonucu" not in st.session_state:
    st.stop()
plan, ilk, yeni, degisen, sutun, adaylar, uyari = st.session_state["analiz_sonucu"]
st.subheader("Analiz sonucu")
islem = {"sum": "Toplam", "mean": "Ortalama", "count": "Kayıt sayısı",
         "min": "En düşük", "max": "En yüksek"}[plan["operation"]]
st.write(f"{islem} · {plan.get('value_column') or 'satır sayısı'} · {plan.get('group_column') or 'tüm veri'}")
if plan.get("filters"):
    st.caption("Filtreler uygulandı. Ayrıntıları aşağıda görebilirsin.")
sol, sag = st.columns(2)
for panel, baslik, sonuc in ((sol, "Mevcut veri", ilk), (sag, "Alternatif senaryo", yeni)):
    with panel:
        st.markdown("#### " + baslik)
        if sonuc is None:
            st.info("İncelenen alternatiflerde sonucu değiştiren bir senaryo bulunamadı.")
        else:
            tablo = pd.DataFrame(sonuc, columns=["Grup", "Değer"])
            if len(tablo) > 1:
                if plan.get("date_grain", "none") != "none":
                    st.line_chart(tablo.set_index("Grup"))
                else:
                    st.bar_chart(tablo.set_index("Grup"))
            st.dataframe(tablo, hide_index=True)
if yeni:
    st.write(f"Alternatif senaryoda {len(degisen)} kaydın etiketi değişirse sonuç değişiyor.")
st.caption(f"İncelenen aday sayısı {len(adaylar)}. Arama bu adaylarla sınırlıdır. Alternatif etiketler varsayımsaldır ve doğrulanmalıdır.")
if uyari:
    st.warning("Alternatif taraması tamamlanamadı. " + uyari)
with st.expander("Ayrıntılar ve hesaplama raporu"):
    st.write("Analiz planı")
    st.json(plan)
    if sutun:
        st.write("İncelenen sütun:", sutun)
    if adaylar:
        st.dataframe(pd.DataFrame(adaylar).rename(columns={"row": "Satır (0 tabanlı)",
            "old": "Mevcut", "new": "Alternatif", "similarity": "Benzerlik"}), hide_index=True)
    if degisen:
        st.write("Sonucu değiştiren kayıtlar")
        st.dataframe(pd.DataFrame(degisen), hide_index=True)
    st.text(rapor_ozeti(plan, ilk, yeni, degisen))
    st.download_button("Raporu indir", json.dumps({"plan": plan, "once": ilk, "sonra": yeni,
                       "degisen_kayitlar": degisen}, ensure_ascii=False, indent=2),
                       file_name="rapor.json", mime="application/json")
