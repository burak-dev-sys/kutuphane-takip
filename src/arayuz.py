"""Konsol menüsü ve kullanıcı girdi işlemleri."""

from src.kitap import Kitap, ODUNC_GUN
from src import islemler
from src import analiz
from src import veri


def bos_mu(metin):
    """Girdi boşsa True döner."""
    return metin.strip() == ""


def kitap_yazdir(kitap):
    """Tek bir kitabı ekrana yazar."""
    print("ISBN:", kitap.isbn)
    print("Ad:", kitap.ad)
    print("Yazar:", kitap.yazar)
    print("Tür:", kitap.tur)
    print("Durum:", kitap.durum)
    if kitap.durum == "odunc":
        print("Ödünç alan:", kitap.odunc_alan)
        print("Teslim tarihi:", kitap.teslim_tarihi)
        if kitap.gecikti_mi():
            print("Uyarı: Teslim tarihi geçti!")
    print("-" * 30)


def listeyi_yazdir(kitaplar):
    """Kitap listesini ekrana yazar."""
    if len(kitaplar) == 0:
        print("Gösterilecek kitap yok.")
        return
    for kitap in kitaplar:
        kitap_yazdir(kitap)


def menu_goster():
    """Ana menüyü ekrana basar."""
    print()
    print("=== Kütüphane Kitap Takip ===")
    print("1. Kitap ekle")
    print("2. Kitapları listele")
    print("3. Kitap ara")
    print("4. Ödünç ver")
    print("5. İade al")
    print("6. Geciken kitaplar")
    print("7. İstatistikler")
    print("8. Türe göre öneri")
    print("0. Çıkış")


def kitap_ekle_ekrani(kitaplar):
    """Kullanıcıdan kitap bilgisi alıp ekler."""
    isbn = input("ISBN: ").strip()
    ad = input("Kitap adı: ").strip()
    yazar = input("Yazar: ").strip()
    tur = input("Tür (ör. roman): ").strip()

    if bos_mu(isbn) or bos_mu(ad) or bos_mu(yazar) or bos_mu(tur):
        print("Hiçbir alan boş bırakılamaz.")
        return

    yeni = Kitap(isbn, ad, yazar, tur)
    if islemler.kitap_ekle(kitaplar, yeni):
        veri.kitaplari_kaydet(kitaplar)
        print("Kitap eklendi.")
    else:
        print("Bu ISBN zaten kayıtlı.")


def ara_ekrani(kitaplar):
    """Kelimeye göre kitap arar."""
    kelime = input("Aranacak kelime (ad/yazar/ISBN): ").strip()
    if bos_mu(kelime):
        print("Arama kelimesi boş olamaz.")
        return
    sonuclar = islemler.kitap_ara(kitaplar, kelime)
    listeyi_yazdir(sonuclar)


def odunc_ekrani(kitaplar):
    """Kitabı ödünç verir."""
    isbn = input("ISBN: ").strip()
    kisi = input("Ödünç alan kişi: ").strip()
    if bos_mu(isbn) or bos_mu(kisi):
        print("ISBN ve kişi adı boş olamaz.")
        return

    kitap = islemler.isbn_ile_bul(kitaplar, isbn)
    if kitap is None:
        print("Bu ISBN ile kitap bulunamadı.")
        return

    if islemler.odunc_ver(kitaplar, isbn, kisi):
        veri.kitaplari_kaydet(kitaplar)
        print("Ödünç verildi. Süre:", ODUNC_GUN, "gün")
        print("Teslim tarihi:", kitap.teslim_tarihi)
    else:
        print("Kitap zaten ödünçte.")


def iade_ekrani(kitaplar):
    """Kitabı iade alır."""
    isbn = input("ISBN: ").strip()
    if bos_mu(isbn):
        print("ISBN boş olamaz.")
        return

    if islemler.iade_al(kitaplar, isbn):
        veri.kitaplari_kaydet(kitaplar)
        print("Kitap iade alındı.")
    else:
        print("İade yapılamadı. Kitap yok veya ödünçte değil.")


def istatistik_ekrani(kitaplar):
    """Sayısal özeti gösterir."""
    ozet = analiz.istatistik_hesapla(kitaplar)
    print("Toplam kitap:", ozet["toplam"])
    print("Rafta:", ozet["rafta"])
    print("Ödünçte:", ozet["odunc"])
    print("Geciken:", ozet["geciken"])


def oneri_ekrani(kitaplar):
    """Seçilen türde raftaki kitapları önerir."""
    tur = input("Tür (ör. roman, bilim, tarih): ").strip()
    if bos_mu(tur):
        print("Tür boş olamaz.")
        return
    oneriler = analiz.tur_oneri(kitaplar, tur)
    print(tur, "türünde raftaki kitaplar:")
    listeyi_yazdir(oneriler)


def calistir(kitaplar):
    """Menü döngüsünü çalıştırır."""
    while True:
        menu_goster()
        try:
            secim = input("Seçiminiz: ").strip()
        except Exception:
            print("Girdi okunamadı.")
            continue

        if secim == "1":
            kitap_ekle_ekrani(kitaplar)
        elif secim == "2":
            listeyi_yazdir(kitaplar)
        elif secim == "3":
            ara_ekrani(kitaplar)
        elif secim == "4":
            odunc_ekrani(kitaplar)
        elif secim == "5":
            iade_ekrani(kitaplar)
        elif secim == "6":
            listeyi_yazdir(analiz.gecikenleri_bul(kitaplar))
        elif secim == "7":
            istatistik_ekrani(kitaplar)
        elif secim == "8":
            oneri_ekrani(kitaplar)
        elif secim == "0":
            veri.kitaplari_kaydet(kitaplar)
            print("Kayıt edildi. Çıkılıyor...")
            break
        else:
            print("Geçersiz seçim. 0-8 arası bir sayı girin.")
