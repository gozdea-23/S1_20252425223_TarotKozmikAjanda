from backend.kayit import Kayit
from backend.tarot_karti import TarotKarti


class TarotAcilimi(Kayit):
    GECERLI_DURUMLAR = ("Beklemede", "Gerçekleşti", "Farklı Gelişti")

    def __init__(
        self, kayit_id, tarih, baslik, konu_etiketi="Genel",
        acilim_turu="Serbest", soru="", notlar="", durum="Beklemede"
    ):
        super().__init__(kayit_id, tarih, notlar)
        self.baslik = baslik.strip() if baslik and baslik.strip() else f"{acilim_turu} ({tarih})"
        self.konu_etiketi = konu_etiketi or "Genel"
        self.acilim_turu = acilim_turu
        self.soru = soru.strip() if soru else ""
        self.durum = durum
        self.kart_kayitlari = []  # [{"kart": TarotKarti, "pozisyon": str, "ters_mi": bool, "kart_rolu": str}]

    @property
    def durum(self):
        return self._durum

    @durum.setter
    def durum(self, yeni_durum):
        if yeni_durum not in self.GECERLI_DURUMLAR:
            raise ValueError(f"Geçersiz açılım durumu: {yeni_durum}")
        self._durum = yeni_durum

    def kart_ekle(self, kart, pozisyon, ters_mi=False, kart_rolu="Ana Kart"):
        if kart in self:
            raise ValueError(f"'{kart.ad}' kartı bu açılımda zaten mevcut.")
        if not isinstance(kart, TarotKarti):
            raise TypeError("Açılıma yalnızca TarotKarti nesnesi eklenebilir.")
        self.kart_kayitlari.append({
            "kart": kart,
            "pozisyon": pozisyon,
            "ters_mi": bool(ters_mi),
            "kart_rolu": kart_rolu,
        })

    def element_dagilimi(self):
        sayac = {"Ateş": 0, "Su": 0, "Hava": 0, "Toprak": 0}
        for item in self.kart_kayitlari:
            sayac[item["kart"].element] += 1
        return sayac

    def baskin_element(self):
        if not self.kart_kayitlari:
            return None
        dagilim = self.element_dagilimi()
        return max(dagilim, key=dagilim.get)

    def eksik_elementler(self):
        return [el for el, sayi in self.element_dagilimi().items() if sayi == 0]

    def numeroloji_akisi(self):
        return [item["kart"].sayi for item in self.kart_kayitlari]

    def ters_kart_sayisi(self):
        return sum(1 for item in self.kart_kayitlari if item["ters_mi"])

    def buyuk_arkana_sayisi(self):
        return sum(1 for item in self.kart_kayitlari if item["kart"].buyuk_arkana_mi())

    def kiyasla(self, diger):
        if not isinstance(diger, TarotAcilimi):
            raise TypeError("Yalnızca başka bir TarotAcilimi ile kıyaslanabilir.")
        adlar_1 = {item["kart"].ad for item in self.kart_kayitlari}
        adlar_2 = {item["kart"].ad for item in diger.kart_kayitlari}
        return {
            "ortak_kartlar": sorted(adlar_1 & adlar_2),
            "element_degisimi": (self.baskin_element(), diger.baskin_element()),
            "ters_degisimi": (self.ters_kart_sayisi(), diger.ters_kart_sayisi()),
            "buyuk_arkana_degisimi": (self.buyuk_arkana_sayisi(), diger.buyuk_arkana_sayisi()),
        }

    def ozet_getir(self):
        kart_ozet = ", ".join(item["kart"].ad for item in self.kart_kayitlari) or "Kart yok"
        return f"[{self.tarih}] #{self.konu_etiketi} {self.baslik} ({len(self)} kart: {kart_ozet})"

    def __len__(self):
        return len(self.kart_kayitlari)

    def __getitem__(self, indeks):
        return self.kart_kayitlari[indeks]

    def __contains__(self, kart):
        return any(item["kart"] == kart for item in self.kart_kayitlari)