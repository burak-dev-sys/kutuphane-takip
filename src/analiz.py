"""İstatistik, geciken kitaplar ve basit tür önerisi."""


def istatistik_hesapla(kitaplar):
    """Toplam, raftaki, ödünçteki ve geciken kitap sayılarını döndürür."""
    toplam = len(kitaplar)
    rafta = 0
    odunc = 0
    geciken = 0

    for kitap in kitaplar:
        if kitap.durum == "rafta":
            rafta = rafta + 1
        elif kitap.durum == "odunc":
            odunc = odunc + 1
            if kitap.gecikti_mi():
                geciken = geciken + 1

    return {
        "toplam": toplam,
        "rafta": rafta,
        "odunc": odunc,
        "geciken": geciken,
    }


def gecikenleri_bul(kitaplar):
    """Teslim tarihi geçmiş kitapların listesini döndürür."""
    liste = []
    for kitap in kitaplar:
        if kitap.gecikti_mi():
            liste.append(kitap)
    return liste


def tur_oneri(kitaplar, tur):
    """Seçilen türde rafta olan kitapları önerir."""
    tur = tur.lower().strip()
    oneriler = []
    for kitap in kitaplar:
        if kitap.tur.lower() == tur and kitap.durum == "rafta":
            oneriler.append(kitap)
    return oneriler
