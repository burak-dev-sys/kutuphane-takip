"""Kitap sınıfı: bir kitabın bilgilerini tutar ve ödünç işlemlerini yapar."""

from datetime import datetime, timedelta

ODUNC_GUN = 14
TARIH_FORMATI = "%Y-%m-%d"


class Kitap:
    """Kütüphanedeki tek bir kitabı temsil eder."""

    def __init__(
        self,
        isbn,
        ad,
        yazar,
        tur,
        durum="rafta",
        odunc_alan="",
        teslim_tarihi="",
    ):
        self.isbn = isbn
        self.ad = ad
        self.yazar = yazar
        self.tur = tur
        self.durum = durum
        self.odunc_alan = odunc_alan
        self.teslim_tarihi = teslim_tarihi

    def odunc_ver(self, kisi_adi):
        """Kitabı ödünç verir. Zaten ödünçteyse False döner."""
        if self.durum == "odunc":
            return False

        teslim = datetime.now() + timedelta(days=ODUNC_GUN)
        self.durum = "odunc"
        self.odunc_alan = kisi_adi
        self.teslim_tarihi = teslim.strftime(TARIH_FORMATI)
        return True

    def iade_et(self):
        """Kitabı rafa geri koyar."""
        self.durum = "rafta"
        self.odunc_alan = ""
        self.teslim_tarihi = ""

    def gecikti_mi(self):
        """Teslim tarihi bugünü geçtiyse True döner."""
        if self.durum != "odunc" or self.teslim_tarihi == "":
            return False

        teslim = datetime.strptime(self.teslim_tarihi, TARIH_FORMATI)
        return datetime.now() > teslim

    def sozluge_cevir(self):
        """CSV kaydı için sözlük döndürür."""
        return {
            "isbn": self.isbn,
            "ad": self.ad,
            "yazar": self.yazar,
            "tur": self.tur,
            "durum": self.durum,
            "odunc_alan": self.odunc_alan,
            "teslim_tarihi": self.teslim_tarihi,
        }
