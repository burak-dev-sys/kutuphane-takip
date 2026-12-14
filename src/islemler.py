"""Kitap ekleme, arama, ödünç verme ve iade işlemleri."""


def isbn_ile_bul(kitaplar, isbn):
    """ISBN numarasına göre kitabı bulur. Yoksa None döner."""
    for kitap in kitaplar:
        if kitap.isbn == isbn:
            return kitap
    return None


def kitap_ekle(kitaplar, yeni_kitap):
    """Aynı ISBN yoksa kitabı listeye ekler."""
    if isbn_ile_bul(kitaplar, yeni_kitap.isbn) is not None:
        return False
    kitaplar.append(yeni_kitap)
    return True


def kitap_ara(kitaplar, kelime):
    """Ad, yazar veya ISBN içinde kelime geçen kitapları döndürür."""
    kelime = kelime.lower().strip()
    sonuclar = []
    for kitap in kitaplar:
        ad = kitap.ad.lower()
        yazar = kitap.yazar.lower()
        isbn = kitap.isbn.lower()
        if kelime in ad or kelime in yazar or kelime in isbn:
            sonuclar.append(kitap)
    return sonuclar


def odunc_ver(kitaplar, isbn, kisi_adi):
    """Kitabı ödünç verir. Başarılıysa True döner."""
    kitap = isbn_ile_bul(kitaplar, isbn)
    if kitap is None:
        return False
    return kitap.odunc_ver(kisi_adi)


def iade_al(kitaplar, isbn):
    """Kitabı iade alır. Başarılıysa True döner."""
    kitap = isbn_ile_bul(kitaplar, isbn)
    if kitap is None:
        return False
    if kitap.durum != "odunc":
        return False
    kitap.iade_et()
    return True
