import math
from datetime import datetime
from backend.sehirler import koordinat_bul

BURCLAR = [
    "Koç", "Boğa", "İkizler", "Yengeç", "Aslan", "Başak",
    "Terazi", "Akrep", "Yay", "Oğlak", "Kova", "Balık",
]
BURC_ELEMENTLERI = {
    "Koç": "Ateş", "Aslan": "Ateş", "Yay": "Ateş",
    "Boğa": "Toprak", "Başak": "Toprak", "Oğlak": "Toprak",
    "İkizler": "Hava", "Terazi": "Hava", "Kova": "Hava",
    "Yengeç": "Su", "Akrep": "Su", "Balık": "Su",
}

YORUNGE = {
    "Merkür": (0.387099, 0.205636, 0.000019, 7.00498, -0.00595, 252.25032, 149472.67411, 77.45780, 0.16048, 48.33077, -0.12534),
    "Venüs":  (0.723336, 0.006777, -0.000041, 3.39468, -0.00079, 181.97910, 58517.81539, 131.60247, 0.00268, 76.67984, -0.27769),
    "Dünya":  (1.000003, 0.016711, -0.000044, 0.0, 0.0, 100.46457, 35999.37245, 102.93768, 0.32327, 0.0, 0.0),
    "Mars":   (1.523710, 0.093394, 0.000079, 1.84969, -0.00813, -4.55343, 19140.30268, -23.94363, 0.44441, 49.55954, -0.29257),
}

ACILAR = [
    (0, "Kavuşum", "yoğun odak ve yeni döngü tetiklenmesi"),
    (60, "Sekstil", "destekleyici fırsat ve akıcı iletişim"),
    (90, "Kare", "harekete geçiren gerilim ve karar eşiği"),
    (120, "Üçgen", "doğal akış, kolaylık ve içsel uyum"),
    (180, "Karşıt", "yüzleşme, netlik ve denge arayışı"),
]


class AstrolojiMotoru:

    @staticmethod
    def _tr_utc_farki(dt):
        if dt.year >= 2017 or (dt.year == 2016 and dt.month >= 4):
            return 3.0
        return 3.0 if 4 <= dt.month <= 10 else 2.0

    @classmethod
    def _j2000_gun(cls, dt):
        saat_utc = dt.hour + dt.minute / 60.0 - cls._tr_utc_farki(dt)
        y, m, g = dt.year, dt.month, dt.day
        if m <= 2:
            y -= 1
            m += 12
        a = y // 100
        b = 2 - a + a // 4
        jd = int(365.25 * (y + 4716)) + int(30.6001 * (m + 1)) + g + saat_utc / 24.0 + b - 1524.5
        return jd - 2451545.0

    @staticmethod
    def _gunes_boylam(d):
        l0 = (280.46646 + 0.98564736 * d) % 360
        m = math.radians((357.52911 + 0.98560028 * d) % 360)
        c = 1.914602 * math.sin(m) + 0.019993 * math.sin(2 * m) + 0.000289 * math.sin(3 * m)
        return (l0 + c) % 360

    @staticmethod
    def _ay_boylam(d):
        lp = (218.31645 + 13.17639648 * d) % 360
        dd = math.radians((297.85019 + 12.19074912 * d) % 360)
        m = math.radians((357.52911 + 0.98560028 * d) % 360)
        mp = math.radians((134.96340 + 13.06499295 * d) % 360)
        f = math.radians((93.27210 + 13.22935024 * d) % 360)
        duzeltme = (
            6.288774 * math.sin(mp)
            + 1.274027 * math.sin(2 * dd - mp)
            + 0.658314 * math.sin(2 * dd)
            + 0.213618 * math.sin(2 * mp)
            - 0.185116 * math.sin(m)
            - 0.114332 * math.sin(2 * f)
            + 0.058793 * math.sin(2 * dd - 2 * mp)
            + 0.057066 * math.sin(2 * dd - m - mp)
            + 0.053322 * math.sin(2 * dd + mp)
        )
        return (lp + duzeltme) % 360

    @staticmethod
    def _heliosentrik_xy(ad, d):
        t = d / 36525.0
        a, e0, e1, i0, i1, l0, l1, w0, w1, o0, o1 = YORUNGE[ad]
        e = e0 + e1 * t
        inc = math.radians(i0 + i1 * t)
        lon_m = (l0 + l1 * t) % 360
        w_bar = (w0 + w1 * t) % 360
        omega = math.radians((o0 + o1 * t) % 360)
        arg_p = math.radians((w_bar - (o0 + o1 * t)) % 360)

        m_rad = math.radians((lon_m - w_bar) % 360)
        ecc = m_rad
        for _ in range(5):
            ecc -= (ecc - e * math.sin(ecc) - m_rad) / (1.0 - e * math.cos(ecc))

        xp = a * (math.cos(ecc) - e)
        yp = a * math.sqrt(1.0 - e * e) * math.sin(ecc)

        cw, sw = math.cos(arg_p), math.sin(arg_p)
        co, so = math.cos(omega), math.sin(omega)
        ci = math.cos(inc)

        xe = (cw * co - sw * so * ci) * xp + (-sw * co - cw * so * ci) * yp
        ye = (cw * so + sw * co * ci) * xp + (-sw * so + cw * co * ci) * yp
        return xe, ye

    @classmethod
    def _gezegen_boylam(cls, ad, d):
        px, py = cls._heliosentrik_xy(ad, d)
        dx, dy = cls._heliosentrik_xy("Dünya", d)
        return math.degrees(math.atan2(py - dy, px - dx)) % 360

    @staticmethod
    def _yukselen_boylam(d, enlem, boylam):
        eps = math.radians(23.439291 - 0.000000356 * d)
        gmst = (280.46061837 + 360.98564736629 * d) % 360
        lst = math.radians((gmst + boylam) % 360)
        lat = math.radians(enlem)
        y = math.cos(lst)
        x = -(math.sin(lst) * math.cos(eps) + math.tan(lat) * math.sin(eps))
        return math.degrees(math.atan2(y, x)) % 360

    @staticmethod
    def _paketle(boylam, retro=False):
        burc = BURCLAR[int(boylam // 30) % 12]
        derece = int(boylam % 30)
        ek = " (R)" if retro else ""
        return {
            "burc": burc,
            "derece": derece,
            "boylam": round(boylam, 2),
            "retro": retro,
            "metin": f"{burc} {derece}°{ek}",
        }

    @classmethod
    def harita_hesapla(cls, tarih_str, saat_str="12:00", sehir_adi="Ankara"):
        saat = saat_str.strip() if saat_str and ":" in saat_str else "12:00"
        dt = datetime.strptime(f"{tarih_str.strip()} {saat}", "%Y-%m-%d %H:%M")
        d = cls._j2000_gun(dt)
        enlem, boylam = koordinat_bul(sehir_adi)

        sonuc = {
            "Güneş": cls._paketle(cls._gunes_boylam(d)),
            "Ay": cls._paketle(cls._ay_boylam(d)),
            "Yükselen": cls._paketle(cls._yukselen_boylam(d, enlem, boylam)),
        }
        for gezegen in ("Merkür", "Venüs", "Mars"):
            bugun = cls._gezegen_boylam(gezegen, d)
            dun = cls._gezegen_boylam(gezegen, d - 1.0)
            retro = ((bugun - dun + 180) % 360 - 180) < 0
            sonuc[gezegen] = cls._paketle(bugun, retro=retro)
        return sonuc

    @classmethod
    def bugunun_gokyuzu(cls, simdi=None):
        simdi = simdi or datetime.now()
        d = cls._j2000_gun(simdi)
        gunes = cls._gunes_boylam(d)
        ay = cls._ay_boylam(d)
        fark = (ay - gunes) % 360

        fazlar = [
            (22, "Yeniay"), (75, "Hilal (Büyüyen)"), (105, "İlk Dördün"),
            (165, "Şişkin Ay (Büyüyen)"), (195, "Dolunay"), (255, "Şişkin Ay (Küçülen)"),
            (285, "Son Dördün"), (338, "Küçülen Hilal"), (361, "Yeniay"),
        ]
        ay_fazi = next(ad for sinir, ad in fazlar if fark < sinir)

        transitler = {"Güneş": cls._paketle(gunes), "Ay": cls._paketle(ay)}
        retrolar = []
        for gezegen in ("Merkür", "Venüs", "Mars"):
            bugun = cls._gezegen_boylam(gezegen, d)
            dun = cls._gezegen_boylam(gezegen, d - 1.0)
            retro = ((bugun - dun + 180) % 360 - 180) < 0
            transitler[gezegen] = cls._paketle(bugun, retro=retro)
            if retro:
                retrolar.append(gezegen)

        return {"tarih": simdi.strftime("%Y-%m-%d"), "ay_fazi": ay_fazi, "transitler": transitler, "retrolar": retrolar}

    @staticmethod
    def aci_analizi(transitler, natal_harita, orb=6.0):

        bulunanlar = []
        for t_ad, t_veri in transitler.items():
            for n_ad in ("Güneş", "Ay", "Yükselen", "Venüs", "Mars"):
                if n_ad not in natal_harita:
                    continue
                fark = abs(t_veri["boylam"] - natal_harita[n_ad]["boylam"]) % 360
                if fark > 180:
                    fark = 360 - fark
                for aci_deg, aci_ad, anlam in ACILAR:
                    sapma = abs(fark - aci_deg)
                    if sapma <= orb:
                        bulunanlar.append({
                            "transit": t_ad,
                            "natal": n_ad,
                            "aci": aci_ad,
                            "sapma": round(sapma, 1),
                            "metin": f"Transit {t_ad} {aci_ad} Natal {n_ad} — {anlam}.",
                        })
                        break
        bulunanlar.sort(key=lambda x: x["sapma"])
        return bulunanlar

    @staticmethod
    def element_bul(burc):
        return BURC_ELEMENTLERI.get(burc, "Toprak")

    @classmethod
    def gunluk_tarot_onerisi(cls, natal_harita=None):
        gok = cls.bugunun_gokyuzu()
        ay_burcu = gok["transitler"]["Ay"]["burc"]
        ay_element = cls.element_bul(ay_burcu)
        ay_fazi = gok["ay_fazi"]
        retrolar = gok["retrolar"]
        acilar = cls.aci_analizi(gok["transitler"], natal_harita) if natal_harita else []

        gerilimli = [a for a in acilar if a["aci"] in ("Kare", "Karşıt")]
        uyumlu = [a for a in acilar if a["aci"] in ("Üçgen", "Sekstil")]

        if "Merkür" in retrolar or (len(gerilimli) >= 1 and not uyumlu and ay_element != "Su"):
            oneri = "Tek Kart (Günün Mesajı) çekmek için en uygun gün!"
            neden = (
                f"Ay {ay_burcu} burcunda ({ay_element} elementi, {ay_fazi}). "
                "Gökyüzünde retro veya gerilimli açı var; çok kart yerine tek bir net odak mesajı daha berrak olur."
            )
        elif ay_fazi in ("Dolunay", "Yeniay") or ay_element == "Su":
            oneri = "Beş Kart Derin Analiz için çok güçlü bir gün!"
            neden = (
                f"Ay {ay_burcu} burcunda ({ay_element} elementi, {ay_fazi}). "
                "Sezgi ve bilinçaltı akışı yüksek; yüzeydeki sorudan çok arka plandaki dinamikleri görmek kazandırır."
            )
        elif ay_element == "Hava":
            oneri = "Üç Kart (Zihin – Kalp – Eylem) açılımı için ideal gün!"
            neden = (
                f"Ay {ay_burcu} burcunda ({ay_element} elementi, {ay_fazi}). "
                "Zihinsel berraklık ve iletişim temaları ön planda; ikilemde kaldığın kararları masaya yatırmak için uygun."
            )
        elif ay_element == "Ateş":
            oneri = "Üç Kart Zaman Akışı açılımı için dinamik bir gün!"
            neden = (
                f"Ay {ay_burcu} burcunda ({ay_element} elementi, {ay_fazi}). "
                "İvme ve hareket enerjisi yüksek; sürecin nasıl hızlanacağını ve sonraki adımı görmek için elverişli."
            )
        else:
            oneri = "Tek Kart (Günün Mesajı) ile somut odaklanma günü!"
            neden = (
                f"Ay {ay_burcu} burcunda ({ay_element} elementi, {ay_fazi}). "
                "Toprak enerjisi sakin ve gerçekçi; bugün dağılmadan tek bir net rehberlikle ilerlemek iyi gelir."
            )

        return {"gokyuzu": gok, "ay_element": ay_element, "acilar": acilar[:4], "oneri": oneri, "neden": neden}