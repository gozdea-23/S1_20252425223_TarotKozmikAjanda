from backend.astroloji_motoru import AstrolojiMotoru


# Konu etiketine ve baskin elemente gore ozel odak yorumlari
KONU_MERCEGI = {
    "Aşk": {
        "Ateş": "İlişkide tutku, çekim ve net adım atma isteği öne çıkıyor; acele tepkiler yerine açık iletişim dengeyi korur.",
        "Su": "Duygusal bağ, empati ve içtenlik ön planda; söylenmeyen hisleri yumuşakça ifade etmek yakınlığı artırır.",
        "Hava": "İlişkide zihinsel uyum ve konuşulması gereken başlıklar belirleyici; varsayım yerine net soru sormak rahatlatır.",
        "Toprak": "Güven, sadakat ve somut emek teması baskın; sözlerden çok tutarlı davranışlara odaklanmak doğru olur.",
    },
    "Kariyer": {
        "Ateş": "Girişim, görünürlük ve hızlı ivme enerjisi var; inisiyatif almak seni bir adım öne taşıyabilir.",
        "Su": "İş ortamında sezgi ve ekip içi uyum kritik; seni duygusal olarak besleyen projelere yönelmen verimini artırır.",
        "Hava": "Strateji, planlama ve iletişim becerileri kazandırıyor; yazılı anlaşmalarda ve detaylarda netlik önemli.",
        "Toprak": "Disiplin, uzun vadeli emek ve somut sonuç dönemi; sabırla kurduğun düzen karşılığını vermeye yakın.",
    },
    "Karar": {
        "Ateş": "İçgüdülerin net bir yöne çağırıyor; korkudan değil, heyecan ve cesaret duyduğun seçenekten yana tart.",
        "Su": "Mantık tek başına yetmeyebilir; hangi seçeneğin sana içsel huzur verdiğini dinlemek doğru pusula olur.",
        "Hava": "Artı-eksi analizi ve objektif mesafe gerekiyor; duygusal gürültüyü kısıp verilere baktığında yol açılır.",
        "Toprak": "En sürdürülebilir ve gerçekçi seçenek öne çıkıyor; kısa vadeli parıltı yerine kalıcı faydaya odaklan.",
    },
    "İç Dünya": {
        "Ateş": "İçindeki yaşam enerjisini ve yaratıcı kıvılcımı yeniden uyandırma zamanı; ertelediğin bir isteğe alan aç.",
        "Su": "Derin bir arınma ve sezgisel farkındalık dönemindesin; rüyalarını ve iç sesini bastırmadan gözlemle.",
        "Hava": "Zihinsel döngüleri fark edip eski inanç kalıplarını yenileme çağrısı var; yazmak zihnini berraklaştırır.",
        "Toprak": "Topraklanma, bedenine özen gösterme ve günlük rutinleri sadeleştirme dönemi sana güç verecek.",
    },
}

# Guclu ikili kart eslesmeleri: (1. kart adlari, 2. kart adlari, ozel yorum)
IKILI_KOMBINASYONLAR = [
    (("kule", "yıkılan kule"), ("yıldız",), "Ani bir sarsıntının hemen ardından gelen ferahlama, umut ve yenilenme."),
    (("ölüm",), ("güneş",), "Eski bir dönemin kesin kapanışıyla birlikte çok daha parlak ve canlı bir başlangıç."),
    (("ölüm",), ("deli", "aptal"), "Geçmiş yükleri tamamen bırakıp sıfırdan, özgür bir sayfa açma cesareti."),
    (("aşıklar",), ("kılıç ikilisi",), "Kalp ile mantık arasında sıkışmış kritik bir seçim; kararsızlığı uzatmamak gerekiyor."),
    (("aşıklar",), ("kupa ikilisi",), "Karşılıklı çekim, güçlü gönül bağı ve uyumlu bir ortaklık enerjisi."),
    (("ay",), ("azize", "başrahibe"), "Çok yüksek sezgi ve rüya derinliği; henüz görünmeyen gerçekler yakında netleşecek."),
    (("ay",), ("güneş",), "Belirsizlik ve kaygı sisinin dağılıp her şeyin açıkça ortaya çıkması."),
    (("şeytan",), ("kule", "yıkılan kule"), "Seni bağlayan toksik bir alışkanlık veya bağımlılıktan ani ve özgürleştirici kopuş."),
    (("şeytan",), ("aşıklar",), "Yoğun çekim ve tutku kadar sınır koyma, sağlıklı bağ kurma sınavı."),
    (("ermiş",), ("yıldız",), "Kendi içine çekilip sessizleştiğinde aradığın rehberliği ve huzuru bulma süreci."),
    (("büyücü",), ("savaş arabası",), "Güçlü irade ile hızlı eylemin birleşimi; hedefe doğrudan ve kararlı ilerleyiş."),
    (("büyücü",), ("dünya",), "Başlatılan bir girişimin ustalıkla ve tam başarıyla sonuca ulaşması."),
    (("kader çarkı",), ("adalet",), "Karmik denge ve hak edilen sonucun zamanlamayla birlikte görünür olması."),
    (("asılan adam",), ("ölüm",), "Bekleyiş döneminin sonu; bakış açını değiştirdiğin anda dönüşüm hızlanıyor."),
    (("denge",), ("yıldız",), "Sabırlı bir iyileşme, içsel uyum ve uzun vadeli dinginlik."),
    (("güç",), ("savaş arabası",), "Zorlayıcı bir engeli özgüven, soğukkanlılık ve kararlılıkla aşma."),
    (("kupa ası",), ("güneş",), "Duygusal olarak çok besleyici, içten ve neşeli bir yeni başlangıç."),
    (("değnek ası",), ("savaş arabası",), "Yüksek motivasyonla gelen yeni bir fikir veya projede hızlı yol alma."),
]


class YorumMotoru:
    @classmethod
    def sentez_olustur(cls, acilim, natal_harita=None, kozmik_gunluk=None):
        if len(acilim) == 0:
            return "Yorum üretebilmek için açılımda en az bir kart bulunmalıdır."

        bolumler = [
            f"✦ {acilim.baslik.upper()} — ÇOK KATMANLI SENTEZ",
            cls._hikaye_ozeti(acilim),
            cls._arkana_ve_ters_analizi(acilim),
            cls._element_ve_konu_analizi(acilim),
            cls._kombinasyon_analizi(acilim),
            cls._numeroloji_analizi(acilim),
            cls._gorsel_ve_sembol_analizi(acilim),
            cls._kozmik_sentez(acilim, natal_harita, kozmik_gunluk),
            cls._kart_akisi(acilim),
        ]
        return "\n\n".join(b for b in bolumler if b)

    @staticmethod
    def _kisa_anlam(kart, ters_mi):
        metin = kart.anlam_getir(ters_mi).strip()
        if not metin:
            return "belirgin bir tema"
        ilk_parca = metin.split(".")[0].strip()
        return ilk_parca[0].lower() + ilk_parca[1:] if len(ilk_parca) > 1 else ilk_parca.lower()

    @classmethod
    def _hikaye_ozeti(cls, acilim):
        ana_kartlar = [item for item in acilim if item["kart_rolu"] == "Ana Kart"]
        if not ana_kartlar:
            ana_kartlar = list(acilim)

        soru_ek = f"'{acilim.soru}' odağında " if acilim.soru else f"#{acilim.konu_etiketi} temasında "

        if len(ana_kartlar) == 1:
            ilk = ana_kartlar[0]
            anlam = cls._kisa_anlam(ilk["kart"], ilk["ters_mi"])
            ozet = (
                f"{soru_ek}merkezde {ilk['kart'].ad} ({'Ters' if ilk['ters_mi'] else 'Düz'}) duruyor; "
                f"bu kart şu an {anlam} temasını doğrudan öne çıkarıyor."
            )
        elif len(ana_kartlar) == 2:
            k1, k2 = ana_kartlar[0], ana_kartlar[1]
            a1 = cls._kisa_anlam(k1["kart"], k1["ters_mi"])
            a2 = cls._kisa_anlam(k2["kart"], k2["ters_mi"])
            ozet = (
                f"{soru_ek}süreç {k1['kart'].ad} ile ({a1}) başlayıp, "
                f"{k2['kart'].ad} üzerinden ({a2}) yön kazanıyor."
            )
        else:
            ilk, orta, son = ana_kartlar[0], ana_kartlar[len(ana_kartlar) // 2], ana_kartlar[-1]
            a1 = cls._kisa_anlam(ilk["kart"], ilk["ters_mi"])
            a2 = cls._kisa_anlam(orta["kart"], orta["ters_mi"])
            a3 = cls._kisa_anlam(son["kart"], son["ters_mi"])
            ozet = (
                f"{soru_ek}temelde {ilk['kart'].ad} ({a1}) yatarken, "
                f"sürecin kalbinde {orta['kart'].ad} ({a2}) belirleyici oluyor; "
                f"bu akış korunduğunda tablo {son['kart'].ad} ({a3}) yönüne açılıyor."
            )

        ek_kartlar = [item["kart"].ad for item in acilim if item["kart_rolu"] != "Ana Kart"]
        if ek_kartlar:
            ozet += f" Ayrıca {', '.join(ek_kartlar)} kartları bu ana hikâyeye önemli bir alt vurgu ekliyor."

        return f"✦ GENEL AKIŞ ÖZETİ\n{ozet}"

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
    def _element_ve_konu_analizi(acilim):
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

        if acilim.konu_etiketi in KONU_MERCEGI and baskin in KONU_MERCEGI[acilim.konu_etiketi]:
            notlar.append(f"• #{acilim.konu_etiketi} Merceği: {KONU_MERCEGI[acilim.konu_etiketi][baskin]}")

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

        return "2. ELEMENT DENGESİ & KONU ODAĞI\n" + "\n".join(notlar)

    @staticmethod
    def _kombinasyon_analizi(acilim):
        ad_haritasi = {}
        for item in acilim:
            ad_haritasi[item["kart"].ad.strip().lower()] = item["kart"].ad

        bulunanlar = []
        for grup1, grup2, aciklama in IKILI_KOMBINASYONLAR:
            ad1 = None
            for a in grup1:
                if a in ad_haritasi:
                    ad1 = ad_haritasi[a]
                    break
            ad2 = None
            for a in grup2:
                if a in ad_haritasi:
                    ad2 = ad_haritasi[a]
                    break
            if ad1 and ad2:
                bulunanlar.append(f"• {ad1} + {ad2}: {aciklama}")

        if not bulunanlar:
            return ""
        return "3. ÖZEL KART KOMBİNASYONLARI\n" + "\n".join(bulunanlar)

    @staticmethod
    def _numeroloji_analizi(acilim):
        sayilar = acilim.numeroloji_akisi()
        akis_str = " → ".join(str(s) for s in sayilar)
        notlar = [f"• Sayı Akışı: {akis_str}"]

        sayac = {}
        for sayi in sayilar:
            sayac[sayi] = sayac.get(sayi, 0) + 1
        tekrar = [str(s) for s, adet in sayac.items() if adet >= 2]
        if tekrar:
            notlar.append(f"• Tekrar Eden Sayı(lar): {', '.join(tekrar)} — aynı dersin veya frekansın altını çizen güçlü bir vurgu.")

        if len(sayilar) >= 2:
            if sayilar[-1] > sayilar[0]:
                notlar.append("• İvme: Sayılar yükseliyor; süreç başlangıçtan olgunlaşma ve genişleme evresine doğru ilerliyor.")
            elif sayilar[-1] < sayilar[0]:
                notlar.append("• İvme: Sayılar geriye/kökene dönüyor; ilerlemeden önce temeli sadeleştirme ve içe dönme çağrısı var.")
            else:
                notlar.append("• İvme: Başlangıç ve sonuç aynı frekansta; döngü tamamlanıp dengeleniyor.")

        return "4. NUMEROLOJİ AKIŞI\n" + "\n".join(notlar)

    @staticmethod
    def _gorsel_ve_sembol_analizi(acilim):
        notlar = []
        enerjiler = [item["kart"].enerji_yonu for item in acilim if item["kart"].enerji_yonu]
        if enerjiler:
            notlar.append(f"• Enerji Yönü: {' → '.join(enerjiler)}")

        for i in range(len(acilim) - 1):
            k1, k2 = acilim[i]["kart"], acilim[i + 1]["kart"]
            b1, b2 = k1.bakis_yonu.lower(), k2.bakis_yonu.lower()
            if "sağ" in b1 and "sol" in b2:
                notlar.append(f"• Görsel Temas: {k1.ad} ile {k2.ad} birbirine bakıyor — doğrudan yüzleşme veya güçlü etkileşim.")
            elif "sol" in b1 and "sağ" in b2:
                notlar.append(f"• Görsel Ayrışma: {k1.ad} ile {k2.ad} zıt yönlere bakıyor — bir sayfayı kapatıp yeni yöne dönme eğilimi.")

        sembol_sayac = {}
        for item in acilim:
            for sembol in set(item["kart"].sembol_listesi()):
                sembol_sayac[sembol] = sembol_sayac.get(sembol, 0) + 1
        ortak_semboller = [s for s, adet in sembol_sayac.items() if adet >= 2]
        if ortak_semboller:
            notlar.append(f"• Ortak Semboller: {', '.join(ortak_semboller[:5])} — açılım boyunca tekrar eden ana motifler.")

        return ("5. GÖRSEL OKUMA & SEMBOLİZM\n" + "\n".join(notlar)) if notlar else ""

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

        return "6. KOZMİK GÖKYÜZÜ SENTEZİ\n" + "\n".join(satirlar)

    @staticmethod
    def _kart_akisi(acilim):
        satirlar = ["7. KART KART OKUMA"]
        for item in acilim:
            kart = item["kart"]
            yon = "Ters" if item["ters_mi"] else "Düz"
            rol_ek = f" [{item['kart_rolu']}]" if item["kart_rolu"] != "Ana Kart" else ""
            satirlar.append(
                f"• {item['pozisyon']}{rol_ek} — {kart.ad} ({yon}): {kart.anlam_getir(item['ters_mi'])}"
            )
        return "\n".join(satirlar)