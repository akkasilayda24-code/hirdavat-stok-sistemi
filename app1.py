from flask import Flask, request,render_template,redirect, url_for
import database
from models import Urun
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import io
import base64

app = Flask(__name__)

def stok_hareketi_kaydet(barkod, miktar,tur="EKLENDİ"):
    """
    Veritabanındaki stok_hareketleri tablosuna yeni bir kayıt ekler.
    Bu fonksiyon; ekleme, güncelleme ve satış işlemlerinin geçmişini tutmak için kullanılır.
    """
    try:
        conn = database.baglanti_olustur()
        cursor = conn.cursor()
        cursor.execute("INSERT INTO stok_hareketleri (barkod, miktar,tur) VALUES (?, ?, ?)", (barkod, miktar,tur))
        conn.commit()
        conn.close()
    except Exception as e:
        print(f"Stok hareketi kaydedilemedi: {e}")

@app.route("/")
def ana_sayfa():
    """
    Uygulamanın ana sayfasını yükler. 
    Veritabanındaki tüm ürünleri listeleyerek index.html şablonuna gönderir.
    """
    try:
        conn = database.baglanti_olustur()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM urunler")
        veriler = cursor.fetchall()
        liste = []
        for urun in veriler:
            liste.append(dict(urun))
        conn.close()
        return render_template("index.html", urunler=liste, sorgulanan=None, bulunamadi=False, satis_hata=None)  # ← burası değişti
    except Exception as e:
        return f"Veritabanı hatası: {e}", 500

@app.route("/urun-ekle", methods=["POST"])
def urun_ekle():
    """
    Formdan gelen verilerle sisteme yeni bir ürün kaydeder.
    Eğer barkod zaten mevcutsa kullanıcıya hata mesajı döner.
    """
    try:
        barkod = request.form.get("barkod")
        urun_adi = request.form.get("urun_adi")
        fiyat = request.form.get("fiyat")
        stok = request.form.get("stok")

        conn = database.baglanti_olustur()
        cursor = conn.cursor()

        # Önce bu barkod var mı kontrol et
        cursor.execute("SELECT * FROM urunler WHERE barkod = ?", (barkod,))
        mevcut = cursor.fetchone()

        if mevcut:
            conn.close()
            return render_template("index.html", urunler=[], hata="Bu ürün zaten mevcut!")

        cursor.execute("""
            INSERT INTO urunler (barkod, urun_adi, fiyat, stok)
            VALUES (?, ?, ?, ?)
        """, (barkod, urun_adi, fiyat, stok))

        conn.commit()
        conn.close()
        stok_hareketi_kaydet(barkod, stok, "EKLEME")
        return redirect(url_for("ana_sayfa"))
    except Exception as e:
        return f"Hata oluştu: {e}", 500

@app.route("/urun-sil/<barkod>", methods=["POST"])
def urun_sil(barkod):
    """Verilen barkod numarasına sahip ürünü veritabanından siler.
    Foreign key kısıtlamalarını PRAGMA ile aktif eder."""
    try:
        conn = database.baglanti_olustur()
        cursor = conn.cursor()
        conn.execute("PRAGMA foreign_keys = ON")
        cursor.execute("DELETE FROM urunler WHERE barkod = ?", (barkod,))
        conn.commit()
        conn.close()
        return redirect(url_for("ana_sayfa"))
    except Exception as e:
        return f"Silme hatası: {e}", 500
    
@app.route("/urun-guncelle", methods=["POST"])
def urun_guncelle():
    """
    Mevcut bir ürünün fiyat ve stok bilgilerini formdan gelen verilerle günceller.
    İşlem sonrası stok hareket tablosuna kayıt atar.
    """
    try:
        barkod = request.form.get("barkod")
        fiyat = request.form.get("fiyat")
        stok = request.form.get("stok")

        conn = database.baglanti_olustur()
        cursor = conn.cursor()
        cursor.execute("""
            UPDATE urunler 
            SET fiyat = ?, stok = ? 
            WHERE barkod = ?
        """, (fiyat, stok, barkod))
        
        conn.commit()
        conn.close()
        
        stok_hareketi_kaydet(barkod, stok, "GUNCELLEME")
        
        return redirect(url_for("ana_sayfa"))
    except Exception as e:
        return f"Güncelleme hatası: {e}", 500

@app.route("/urun-satis", methods=["POST"])
def urun_satis():
    """
    Ürün satış işlemini gerçekleştirir. 
    Stok kontrolü yapar, stok düşer ve hem satislar hem de stok_hareketleri tablosuna kayıt ekler.
    """
    try:
        barkod = request.form.get("barkod")
        miktar = int(request.form.get("miktar"))

        conn = database.baglanti_olustur()
        cursor = conn.cursor()

        cursor.execute("SELECT * FROM urunler WHERE barkod = ?", (barkod,))
        urun = cursor.fetchone()

        cursor.execute("SELECT * FROM urunler")
        veriler = [dict(u) for u in cursor.fetchall()]

        if not urun:
            conn.close()
            return render_template("index.html", urunler=veriler, sorgulanan=None, bulunamadi=False, satis_hata="Bu barkoda ait ürün bulunamadı!", satis_bilgi=None)

        mevcut_stok = urun["stok"]

        urun_obj = Urun(urun["barkod"], "", urun["fiyat"], urun["stok"])
        if not urun_obj.stok_yeterli_mi(miktar):
            conn.close()
            return render_template("index.html", urunler=veriler, sorgulanan=None, bulunamadi=False, satis_hata="Yetersiz stok!", satis_bilgi=None)

        yeni_stok = mevcut_stok - miktar
        cursor.execute("UPDATE urunler SET stok = ? WHERE barkod = ?", (yeni_stok, barkod))
        cursor.execute("INSERT INTO stok_hareketleri (barkod, miktar, tur) VALUES (?, ?, ?)", (barkod, -miktar, "SATIS"))
        cursor.execute(
    "INSERT INTO satislar (barkod, adet, tarih) VALUES (?, ?, date('now'))",
    (barkod, miktar))
        conn.commit()

        cursor.execute("SELECT * FROM urunler WHERE barkod = ?", (barkod,))
        satilan = dict(cursor.fetchone())
        cursor.execute("SELECT * FROM urunler")
        veriler = [dict(u) for u in cursor.fetchall()]
        conn.close()

        toplam = satilan["fiyat"] * miktar

        return render_template("index.html", urunler=veriler, sorgulanan=None, bulunamadi=False, satis_hata=None, satis_bilgi={
            "urun_adi": satilan["urun_adi"],
            "miktar": miktar,
            "toplam": toplam
        })

    except Exception as e:
        return f"Satış hatası: {e}", 500


@app.route("/urun-sorgula", methods=["POST"])
def urun_sorgula():
    """
    Belirli bir barkod numarasını aratır ve sonucunu ekranda vurgular.
    """
    try:
        barkod = request.form.get("barkod")
        conn = database.baglanti_olustur()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM urunler WHERE barkod = ?", (barkod,))
        urun = cursor.fetchone()
        cursor.execute("SELECT * FROM urunler")
        veriler = [dict(u) for u in cursor.fetchall()]
        conn.close()

        urun_dict = dict(urun) if urun else None
        bulunamadi = True if not urun else False   # ← yeni değişken

        return render_template("index.html", urunler=veriler, sorgulanan=urun_dict, bulunamadi=bulunamadi)
    except Exception as e:
        return f"Sorgu hatası: {e}", 500

@app.route("/istatistikler")
def istatistikler():
    """
    Pandas ile veri analizi, Numpy ile hesaplama ve Matplotlib ile görselleştirme yaparak 
    işletme istatistiklerini bir rapor sayfasında sunar.
    """
    try:
        conn = database.baglanti_olustur()
        
        # 1. PANDAS ENTEGRASYONU: Verileri DataFrame'e aktaralım
        df_urunler = pd.read_sql_query("SELECT * FROM urunler", conn)
        
        conn.close()

        if df_urunler.empty:
            return "İstatistik için yeterli veri bulunmuyor."

        # 2. NUMPY ENTEGRASYONU: Sayısal hesaplamalar
        # Tüm ürünlerin toplam stok değerini hesaplayalım (Fiyat * Stok)
        fiyatlar = df_urunler['fiyat'].values
        stoklar = df_urunler['stok'].values
        toplam_deger = np.sum(fiyatlar * stoklar) 
        ortalama_fiyat = np.mean(fiyatlar)
        max_stok = np.max(stoklar)
    

        # 3. MATPLOTLOB ENTEGRASYONU: Grafik Oluşturma
        plt.figure(figsize=(10, 6))
        plt.bar(df_urunler['urun_adi'], df_urunler['stok'], color='skyblue')
        plt.title('Ürünlerin Stok Dağılımı')
        plt.xlabel('Ürün Adı')
        plt.ylabel('Stok Miktarı')
        plt.xticks(rotation=45)
        plt.tight_layout()

        # Grafiği PNG olarak belleğe kaydetme (Flask'ta göstermek için en temiz yol)
        img = io.BytesIO()
        plt.savefig(img, format='png')
        img.seek(0)
        grafik_url = base64.b64encode(img.getvalue()).decode('utf8')
        plt.close() # Belleği temizle

        # Verileri rapora gönderelim
        rapor_verileri = {
            "toplam_deger": round(toplam_deger, 2),
            "ortalama_fiyat": round(ortalama_fiyat, 2),
            "max_stok": max_stok,
            "toplam_urun": len(df_urunler)
        }

        return render_template("istatistik.html", rapor=rapor_verileri, grafik=grafik_url)

    except Exception as e:
        return f"İstatistik hatası: {e}"

if __name__ == "__main__":
    app.run(debug=True, use_reloader=False)

