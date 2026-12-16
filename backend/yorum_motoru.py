from collections import Counter
from backend.astroloji_motoru import AstrolojiMotoru



class YorumMotoru:
    @classmethod
    def sentez_olustur(cls, acilim, natal_harita=None, kozmik_gunluk=None):
        if len(acilim) == 0:
            return "Yorum üretebilmek için açılımda en az bir kart bulunmalıdır."

        bolumler = [
            f"✦ {acilim.baslik.upper()} — ÇOK KATMANLI SENTEZ",
            cls._arkana_ve_ters_analizi(acilim),
            cls._element_analizi(acilim),
            cls._numeroloji_analizi(acilim),
            cls._gorsel_ve_sembol_analizi(acilim),
            cls._kozmik_sentez(acilim, natal_harita, kozmik_gunluk),
            cls._kart_akisi(acilim),
        ]
        return "\n\n".join(b for b in bolumler if b)

    @staticmethod
    def _arkana_ve_ters_analizi(acilim):
        toplam = len(acilim)
        buyuk = acilim.buyuk_arkana_sayisi()
        ters = acilim.ters_kart_sayisi()

        if buyuk >= max(2, toplam / 2):
            arkana_yorum = "Büyük Arkana baskın; gündelik ayrıntılardan çok kadersel bir dönüm noktası ve büyük ders vurgulanıyor."
        elif buyuk == 0:
            arkana_yorum = "Tamamı Küçük Arkana; süreç tamamen senin günlük seçimlerin ve anlık aksiyonlarınla şekillenebilir."
        else:
            arkana_yorum = "Büyük ve Küçük Arkana dengede; büyük bir tema günlük adımlarla destekleniyor."

        if ters == 0:
            ters_yorum = "Tüm kartlar düz; enerji akışı açık ve görünür durumda."
        elif ters >= toplam / 2:
            ters_yorum = f"{ters}/{toplam} ters kart var; enerji dışarıdan çok içe dönük, ertelenen bir karar veya içsel direnç mevcut."
        else:
            ters_yorum = f"{ters}/{toplam} ters kart; genel akış açık olsa da tek bir noktada içsel düzeltme gerekiyor."

        return f"1. ARKANA & ENERJİ DENGESİ\n• {arkana_yorum}\n• {ters_yorum}"

    @staticmethod
    def _element_analizi(acilim):
        dagilim = acilim.element_dagilimi()
        baskin = acilim.baskin_element()
        eksikler = acilim.eksik_elementler()

        element_anlam = {
            "Ateş": "tutku, cesaret, hız ve doğrudan harekete geçme ihtiyacı",
            "Su": "duygular, sezgi, ilişkisel derinlik ve içsel şifa",
            "Hava": "zihin, iletişim, analiz ve net karar alma süreci",
            "Toprak": "somut adımlar, sabır, maddi güvenlik ve istikrar",
        }
        notlar = [f"• Baskın Element ({baskin}): Açılıma {element_anlam[baskin]} hakim."]

        if dagilim["Ateş"] > 0 and dagilim["Su"] > 0:
            notlar.append("• Ateş–Su Gerilimi: Hızlı hareket etme isteği ile duygusal hassasiyet arasında denge kurmalısın.")
        if dagilim["Hava"] > 0 and dagilim["Toprak"] > 0:
            notlar.append("• Hava–Toprak Gerilimi: Zihindeki planları somut ve uygulanabilir adımlara indirgeme zamanı.")
        if dagilim["Ateş"] > 0 and dagilim["Hava"] > 0 and dagilim["Su"] == 0:
            notlar.append("• Ateş–Hava İvmesi: Fikirler hızla eyleme dönüşüyor; duygusal tarafı ihmal etmemeye dikkat et.")
        if dagilim["Su"] > 0 and dagilim["Toprak"] > 0 and dagilim["Ateş"] == 0:
            notlar.append("• Su–Toprak Uyumu: Besleyici, sakin ve kalıcı sonuç veren bir zemin oluşuyor.")

        if eksikler and len(acilim) >= 3:
            notlar.append(f"• Eksik Element(ler): {', '.join(eksikler)} — bu alandaki nitelikleri bilinçli olarak desteklemen faydalı olur.")

        return "2. ELEMENT DENGESİ & ETKİLEŞİM\n" + "\n".join(notlar)

    @staticmethod
    def _numeroloji_analizi(acilim):
        sayilar = acilim.numeroloji_akisi()
        akis_str = " → ".join(str(s) for s in sayilar)
        notlar = [f"• Sayı Akışı: {akis_str}"]

        tekrar = [str(s) for s, adet in Counter(sayilar).items() if adet >= 2]
        if tekrar:
            notlar.append(f"• Tekrar Eden Sayı(lar): {', '.join(tekrar)} — aynı dersin veya frekansın altını çizen güçlü bir vurgu.")

        if len(sayilar) >= 2:
            if sayilar[-1] > sayilar[0]:
                notlar.append("• İvme: Sayılar yükseliyor; süreç başlangıçtan olgunlaşma ve genişleme evresine doğru ilerliyor.")
            elif sayilar[-1] < sayilar[0]:
                notlar.append("• İvme: Sayılar geriye/kökene dönüyor; ilerlemeden önce temeli sadeleştirme ve içe dönme çağrısı var.")
            else:
                notlar.append("• İvme: Başlangıç ve sonuç aynı frekansta; döngü tamamlanıp dengeleniyor.")

        return "3. NUMEROLOJİ AKIŞI\n" + "\n".join(notlar)

    @staticmethod
    def _gorsel_ve_sembol_analizi(acilim):
        notlar = []
        enerjiler = [item["kart"].enerji_yonu for item in acilim if item["kart"].enerji_yonu]
        if enerjiler:
            notlar.append(f"• Enerji Yönü: {' → '.join(enerjiler)}")

        # Yan yana kartların görsel bakış yönü etkileşimi
        for i in range(len(acilim) - 1):
            k1, k2 = acilim[i]["kart"], acilim[i + 1]["kart"]
            b1, b2 = k1.bakis_yonu.lower(), k2.bakis_yonu.lower()
            if "sağ" in b1 and "sol" in b2:
                notlar.append(f"• Görsel Temas: {k1.ad} ile {k2.ad} birbirine bakıyor — doğrudan yüzleşme veya güçlü etkileşim.")
            elif "sol" in b1 and "sağ" in b2:
                notlar.append(f"• Görsel Ayrışma: {k1.ad} ile {k2.ad} zıt yönlere bakıyor — bir sayfayı kapatıp yeni yöne dönme eğilimi.")

        # Birden fazla kartta tekrar eden semboller
        sembol_sayac = Counter()
        for item in acilim:
            sembol_sayac.update(set(item["kart"].sembol_listesi()))
        ortak_semboller = [s for s, adet in sembol_sayac.items() if adet >= 2]
        if ortak_semboller:
            notlar.append(f"• Ortak Semboller: {', '.join(ortak_semboller[:5])} — açılım boyunca tekrar eden ana motifler.")

        return ("4. GÖRSEL OKUMA & SEMBOLİZM\n" + "\n".join(notlar)) if notlar else ""

    @staticmethod
    def _kozmik_sentez(acilim, natal_harita, kozmik_gunluk):
        baskin = acilim.baskin_element()
        rapor = AstrolojiMotoru.gunluk_tarot_onerisi(natal_harita)
        ay_veri = rapor["gokyuzu"]["transitler"]["Ay"]
        ay_fazi = rapor["gokyuzu"]["ay_fazi"]

        if kozmik_gunluk:
            uyum = kozmik_gunluk.element_uyumlu_mu(baskin)
            ay_bilgi = f"Kayıtlı Ajanda Ay: {kozmik_gunluk.ay_burcu} ({kozmik_gunluk.ay_elementi}) — {uyum}."
        else:
            ay_el = rapor["ay_element"]
            uyum = "Aynı Element" if ay_el == baskin else "Tamamlayıcı / Karşıt Akış"
            ay_bilgi = f"Canlı Gökyüzü: Ay {ay_veri['metin']} ({ay_el}, {ay_fazi}) — Açılımın {baskin} elementiyle {uyum}."

        satirlar = [f"• {ay_bilgi}"]
        if rapor["gokyuzu"]["retrolar"]:
            satirlar.append(f"• Aktif Retro: {', '.join(rapor['gokyuzu']['retrolar'])} — acele karar yerine gözden geçirme önerilir.")
        if rapor["acilar"]:
            satirlar.append(f"• Kişisel Transit: {rapor['acilar'][0]['metin']}")

        return "5. KOZMİK GÖKYÜZÜ SENTEZİ\n" + "\n".join(satirlar)

    @staticmethod
    def _kart_akisi(acilim):
        satirlar = ["6. KART KART OKUMA"]
        for item in acilim:
            kart = item["kart"]
            yon = "Ters" if item["ters_mi"] else "Düz"
            rol_ek = f" [{item['kart_rolu']}]" if item["kart_rolu"] != "Ana Kart" else ""
            satirlar.append(
                f"• {item['pozisyon']}{rol_ek} — {kart.ad} ({yon}): {kart.anlam_getir(item['ters_mi'])}"
            )
        return "\n".join(satirlar)