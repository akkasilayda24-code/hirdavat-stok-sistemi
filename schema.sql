-- satislar tablosu: Satış kayıtlarını tutar
CREATE TABLE satislar (
    satis_id INTEGER PRIMARY KEY AUTOINCREMENT,
    barkod TEXT NOT NULL,
    adet INTEGER NOT NULL,
    tarih TEXT NOT NULL
);

-- stok_hareketleri tablosu: Stok değişim geçmişini tutar
CREATE TABLE stok_hareketleri (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    barkod TEXT NOT NULL,
    miktar INTEGER NOT NULL,
    tarih TEXT NOT NULL DEFAULT (datetime('now')),
    tur TEXT DEFAULT 'EKLEME',
    FOREIGN KEY (barkod) REFERENCES urunler(barkod) ON DELETE CASCADE
);

-- urunler tablosu: Mevcut ürün listesini tutar
CREATE TABLE urunler (
    barkod TEXT PRIMARY KEY,
    urun_adi TEXT NOT NULL,
    fiyat REAL NOT NULL,
    stok INTEGER NOT NULL
);