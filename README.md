# Kütüphane Kitap Takip Sistemi

Küçük bir kütüphanede kitapları, ödünç verme ve iade işlemlerini kâğıt defter yerine dosyaya kaydeden basit bir konsol uygulamasıdır.

## Problem

Küçük kütüphanelerde kitaplar genelde defterle takip edilir. Hangi kitabın kimde olduğu, teslim tarihinin geçip geçmediği kolay kaybolur. Bu program kitapları CSV dosyasında tutar, ödünç/iade kaydı yapar ve geciken kitapları gösterir.

## Ne yapar / ne yapmaz

Yapar:

- Kitap ekleme, listeleme, arama
- Ödünç verme ve iade alma (14 gün süre)
- Geciken kitapları listeleme
- İstatistik (toplam, rafta, ödünç, geciken)
- Türe göre raftaki kitap önerisi
- Veriyi `data/kitaplar.csv` dosyasına kaydetme

Yapmaz:

- İnternet, üye şifresi, grafik arayüz
- Para cezası hesabı

## Kurulum ve çalıştırma

1. Python 3.10+ yüklü olsun.
2. Proje klasörüne girin.
3. Çalıştırın:

```text
python main.py
```

Harici kütüphane gerekmez.

## Klasör yapısı

- `main.py` — programın başlangıcı
- `src/kitap.py` — `Kitap` sınıfı
- `src/veri.py` — CSV okuma/yazma
- `src/islemler.py` — ekleme, arama, ödünç, iade
- `src/analiz.py` — istatistik, gecikme, öneri
- `src/arayuz.py` — konsol menüsü
- `data/kitaplar.csv` — örnek veri
- `docs/` — rapor ve sunum dosyaları

## Ekip ve görevler

Tek kişilik projede tüm modüller aynı öğrenciye aittir. Grup olursa görevler rapordaki tabloya yazılmalıdır.

## Örnek çıktı

```text
=== Kütüphane Kitap Takip ===
1. Kitap ekle
2. Kitapları listele
3. Kitap ara
4. Ödünç ver
5. İade al
6. Geciken kitaplar
7. İstatistikler
8. Türe göre öneri
0. Çıkış
```
