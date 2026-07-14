class Urun:
    """
    Sistemdeki her bir ürünü temsil eden nesne modelidir.
    Ürün özelliklerini saklar ve iş kurallarını (stok kontrolü gibi) barındırır.
    """
    def __init__(self, barkod, urun_adi, fiyat, stok):
        """
        Ürün nesnesini başlatır ve veri tiplerini (float/int) standardize eder.
        """
        self.barkod = barkod
        self.urun_adi = urun_adi
        self.fiyat = float(fiyat)
        self.stok = int(stok)

    def stok_yeterli_mi(self, miktar):
        """Satış için yeterli stok var mı kontrol eder."""
        return self.stok >= miktar