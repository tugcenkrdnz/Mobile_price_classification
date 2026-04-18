# 📱 Mobil Fiyat Segmenti Tahmini (Classification)

Bu proje, bir akıllı telefonun donanımsal özelliklerini (RAM, Batarya, Kamera çözünürlüğü vb.) analiz ederek o telefonun hangi fiyat segmentinde yer aldığını tahmin eden bir **Makine Öğrenmesi** uygulamasıdır.

## 🎯 Projenin Amacı
Piyasadaki mobil cihazların teknik özellikleriyle fiyatları arasındaki ilişkiyi modellemek ve yeni bir cihazın teknik verilerine dayanarak pazar konumlandırmasını (Ekonomik, Orta, Üst, Lüks segment) otomatik olarak belirlemektir.

## 🧠 Teknik Detaylar
- **Algoritma:** Model, özellikler arasındaki karmaşık ilişkileri yakalamak için optimize edilmiş bir sınıflandırma algoritması kullanır.
- **Pipeline Mimarisi:** Veri ön işleme, özellik mühendisliği (Feature Engineering) ve modelleme adımları `Scikit-Learn Pipeline` yapısı içinde birleştirilmiştir. 
- **Özellik Mühendisliği:** Ham veriden; toplam piksel sayısı, ekran alanı ve batarya/ağırlık oranı gibi yeni ve anlamlı değişkenler üretilmiştir.



## 🛠️ Kullanılan Teknolojiler
- **Python:** Temel programlama.
- **Scikit-Learn:** Model eğitimi ve Pipeline oluşturma.
- **Pandas & Numpy:** Veri manipülasyonu ve mühendisliği.
- **Streamlit:** Tahminlerin anlık olarak test edilebildiği interaktif web dashboard.

## 🚀 Kurulum ve Çalıştırma

1. **Kütüphaneleri Yükleyin:**
   ```bash
   pip install -r requirements.txt

2. **Uygulamayı Başlatın**

streamlit run app.py

### 📈 Tahmin Edilen Segmentler
Uygulama, girilen verilere göre telefonu şu 4 sınıftan birine yerleştirir:

Düşük Maliyet (Low Cost): Giriş seviyesi cihazlar.

Orta Maliyet (Medium Cost): Fiyat/Performans odaklı cihazlar.

Yüksek Maliyet (High Cost): Üst segment cihazlar.

Çok Yüksek Maliyet (Very High Cost): Amiral gemisi/Lüks cihazlar.