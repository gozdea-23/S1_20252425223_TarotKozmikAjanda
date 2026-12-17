# Arcana — Tarot Günlüğü & Kozmik Ajanda

Python, SQLite ve PySide6 ile geliştirilmiş, katmanlı mimariye ve saf Python astronomi hesaplamalarına sahip masaüstü Tarot Günlüğü ve Kozmik Ajanda uygulaması.

## Öne Çıkan Özellikler

* **Güvenli Kullanıcı Girişi:** `hashlib` (`pbkdf2_hmac`) ile tuzlanarak saklanan parola doğrulama ve günün Ay fazını canlı çizen atmosferik karşılama ekranı.
* **Tarot Stüdyosu:** Dijital (uzun ritüelli karıştırma animasyonu + tıklanabilir kart yelpazesi) ve Fiziksel deste modu, açılım şablonuna göre kart sınırı, Jumper/Açıklayıcı ek kart desteği ve tek tıkla masa sıfırlama.
* **6 Katmanlı Otomatik Yorum Motoru:** Büyük/Küçük Arkana dengesi, element gerilimi ve uyumu, numeroloji akışı, kartların görsel bakış yönü ve ortak sembolleri, canlı gökyüzü sentezi ve pozisyon bazlı okuma.
* **Geçmiş Açılımlar & Kıyaslama:** Konu etiketi ve metinle filtreleme, sonradan açıklayıcı/jumper kart ekleme, durum güncelleme (`Beklemede`, `Gerçekleşti`, `Farklı Gelişti`) ve iki açılımı karşılaştırma raporu.
* **78 Kart Kütüphanesi:** Büyük ve Küçük Arkana kartları için canlı arama, element/arkana filtreleme ve sembolizm detayları.
* **Saf Python Astroloji Motoru & Kozmik Ajanda:** 81 il enlem/boylam verisi ve J2000 yörünge formülleriyle otomatik doğum haritası (Güneş, Ay, Yükselen, Merkür, Venüs, Mars), retro tespiti, natal transit açıları ve günün gökyüzüne özel tarot açılım önerisi.
* **Özelleştirme:** 4 göz dostu tema (*Kozmik Mor*, *Obsidyen & Altın*, *Gece Zümrüdü*, *Kızıl Kadife*), özel deste/şablon yönetimi ve birleşik Astroloji Takvimi zaman çizelgesi.

## Mimari & OOP Yapısı

Proje üç bağımsız katman olarak tasarlanmıştır:

```text
├── main.py                  # Uygulama giriş noktası
├── veritabani.sql           # İlişkisel SQLite veritabanı şeması
├── backend/                 # OOP domain sınıfları, astroloji ve yorum motorları
│   ├── kayit.py             # Temel kayıt sınıfı (@property doğrulama, __lt__, __str__)
│   ├── tarot_karti.py       # 78 tarot kartı modeli (__eq__, anlam & sembol metotları)
│   ├── kozmik_gunluk.py     # Kayit alt sınıfı (polimorfik ozet_getir, element uyumu)
│   ├── tarot_acilimi.py     # Kayit alt sınıfı + kompozisyon (__len__, __getitem__, kiyasla)
│   ├── astroloji_motoru.py  # J2000 yörünge, açı analizi ve günlük tarot öneri motoru
│   ├── yorum_motoru.py      # Çok katmanlı sentez motoru
│   └── sehirler.py          # 81 il enlem/boylam sözlüğü
├── veritabani/              # SQLite bağlantı ve Repository sınıfları
└── gui/                     # PySide6 (Qt 6) arayüz bileşenleri ve dinamik QSS temaları
## Yapay Zeka Kullanım Beyanı

Bu projenin geliştirilme sürecinde yapay zekâ araçlarından aşağıdaki başlıklarda destek alınmıştır:

* **Arayüz (GUI) & Görsel Tasarım:** PySide6 bileşen yerleşimleri, çoklu tema desteği sağlayan QSS stil şablonları, canlı Ay fazı illüstrasyonu (`KozmikTuval`) ve deste karıştırma animasyonu (`DesteTuvali`) tasarımında destek alınmıştır.
* **Astronomi Hesaplamaları:** Harici kütüphane kullanmadan doğum haritası ve transit hesaplayabilmek amacıyla Jean Meeus ve Paul Schlyter'ın standart J2000 yörünge denklemlerinin saf Python (`math`) koduna uyarlanmasında ve 81 il koordinat listesinin hazırlanmasında destek alınmıştır. 

## Github repo link: https://github.com/gozdea-23/S1_20252425223_TarotKozmikAjanda