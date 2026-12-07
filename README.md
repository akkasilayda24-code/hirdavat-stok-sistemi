# 🛠️ Hırdavat Stok Yönetim Sistemi

Bu uygulama, bir hırdavat deposundaki ürünleri takip etmek, satış yapmak ve stok verilerini analiz etmek için geliştirilmiştir.

## 📋 Proje Özellikleri
* **Ürün Takibi:** Yeni ürün ekleme, fiyat/stok güncelleme ve silme işlemleri yapılabilir.
* **Akıllı Sorgulama:** Barkod numarası ile ürün bilgileri anında görüntülenebilir.
* **Satış Kaydı:** Satış yapıldığında stok miktarı otomatik düşer ve satışlar tablosuna kaydedilir.
* **Veri Analizi (Bonus):** * **Pandas** ile veritabanı analizi.
    * **Numpy** ile finansal hesaplamalar.
    * **Matplotlib** ile stok dağılım grafiği.

## 🚀 Kurulum ve Çalıştırma

1. **Kütüphaneleri Yükleyin:**
   Bilgisayarınızda terminali (CMD) açın ve şu komutu yazın:
   ```bash
   pip install flask pandas numpy matplotlib
2. **Uygulamayı Başlatın:**
Proje klasöründeyken şu komutla sunucuyu çalıştırın:

python app.py

3. **Tarayıcıdan Erişin:**
Tarayıcınıza şu adresi yazın: http://127.0.0.1:5000

📁 Proje Dosya Yapısı
Uygulamanın düzgün çalışması için dosyaların şu hiyerarşide olması gerekmektedir:

**app.py:** Flask uygulamasının ana dosyası; rotaları, veri analizini ve grafik oluşturma mantığını içerir.

**database.py:** SQLite veritabanına bağlantı sağlayan yardımcı fonksiyondur.

**models.py:** OOP prensiplerine göre oluşturulmuş, stok kontrolü yapan Urun sınıfını içerir.

**stok.db:** Uygulamanın verilerinin saklandığı SQLite veritabanı dosyasıdır.

**schema.sql:** Veritabanı tablolarını (ürünler, satışlar, hareketler) sıfırdan oluşturmak için gereken SQL komutlarıdır.

**requirements.txt:** Uygulamanın çalışması için gerekli kütüphanelerin (flask, pandas, numpy, matplotlib) listesidir.

**templates/:** HTML arayüz dosyalarının bulunduğu klasördür.

    *index.html: Ana yönetim paneli.

    *istatistik.html: Grafik ve analiz sayfası.

**README.md:** Proje tanıtım ve kurulum kılavuzudur.