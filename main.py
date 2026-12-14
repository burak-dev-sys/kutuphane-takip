"""Kütüphane kitap takip sistemi - programın başlangıç noktası."""

from src import veri
from src import arayuz


def main():
    """Veriyi yükler ve menüyü başlatır."""
    kitaplar = veri.kitaplari_oku()
    print("Yüklenen kitap sayısı:", len(kitaplar))
    arayuz.calistir(kitaplar)


if __name__ == "__main__":
    main()
