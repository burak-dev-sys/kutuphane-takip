"""CSV dosyasından kitap okuma ve kaydetme işlemleri."""

import csv
import os

from src.kitap import Kitap

ALANLAR = [
    "isbn",
    "ad",
    "yazar",
    "tur",
    "durum",
    "odunc_alan",
    "teslim_tarihi",
]


def dosya_yolu_al():
    """data/kitaplar.csv yolunu döndürür."""
    kok = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    return os.path.join(kok, "data", "kitaplar.csv")


def kitaplari_oku(dosya_yolu=None):
    """CSV dosyasındaki kitapları liste olarak döndürür."""
    if dosya_yolu is None:
        dosya_yolu = dosya_yolu_al()

    kitaplar = []
    try:
        with open(dosya_yolu, "r", encoding="utf-8", newline="") as dosya:
            okuyucu = csv.DictReader(dosya)
            for satir in okuyucu:
                if satir.get("isbn", "").strip() == "":
                    continue
                kitap = Kitap(
                    satir["isbn"].strip(),
                    satir["ad"].strip(),
                    satir["yazar"].strip(),
                    satir["tur"].strip(),
                    satir.get("durum", "rafta").strip() or "rafta",
                    satir.get("odunc_alan", "").strip(),
                    satir.get("teslim_tarihi", "").strip(),
                )
                kitaplar.append(kitap)
    except FileNotFoundError:
        print("Veri dosyası bulunamadı. Yeni dosya oluşturulacak.")
    except Exception as hata:
        print("Dosya okunurken hata oluştu:", hata)

    return kitaplar


def kitaplari_kaydet(kitaplar, dosya_yolu=None):
    """Kitap listesini CSV dosyasına yazar."""
    if dosya_yolu is None:
        dosya_yolu = dosya_yolu_al()

    klasor = os.path.dirname(dosya_yolu)
    if klasor != "" and not os.path.exists(klasor):
        os.makedirs(klasor)

    try:
        with open(dosya_yolu, "w", encoding="utf-8", newline="") as dosya:
            yazici = csv.DictWriter(dosya, fieldnames=ALANLAR)
            yazici.writeheader()
            for kitap in kitaplar:
                yazici.writerow(kitap.sozluge_cevir())
        return True
    except Exception as hata:
        print("Dosya kaydedilirken hata oluştu:", hata)
        return False
