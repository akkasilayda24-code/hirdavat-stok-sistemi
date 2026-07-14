import sqlite3

DB = "stok.db" #veritabanı dosyasının adı

def baglanti_olustur(): #veri tabanına bağlanır
    conn = sqlite3.connect(DB,timeout=5) 
    conn.row_factory = sqlite3.Row
    return conn
