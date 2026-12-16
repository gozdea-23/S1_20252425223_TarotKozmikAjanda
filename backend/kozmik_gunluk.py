from backend.kayit import Kayit
from backend.astroloji_motoru import AstrolojiMotoru, BURCLAR


class KozmikGunluk(Kayit):
    def __init__(
        self, kayit_id, tarih, ay_burcu, ay_fazi,
        gokyuzu_olayi="", niyet="", notlar=""
    ):
        super().__init__(kayit_id, tarih, notlar)
        self.ay_burcu = ay_burcu
        self.ay_fazi = ay_fazi
        self.gokyuzu_olayi = gokyuzu_olayi.strip() if gokyuzu_olayi else ""
        self.niyet = niyet.strip() if niyet else ""

    @property
    def ay_burcu(self):
        return self._ay_burcu

    @ay_burcu.setter
    def ay_burcu(self, yeni_burc):
        if yeni_burc not in BURCLAR:
            raise ValueError(f"Geçersiz Ay burcu: {yeni_burc}")
        self._ay_burcu = yeni_burc

    @property
    def ay_elementi(self):
        return AstrolojiMotoru.element_bul(self.ay_burcu)

    def element_uyumlu_mu(self, tarot_elementi):
        if self.ay_elementi == tarot_elementi:
            return "Aynı Element (Güçlü Eşzamanlılık)"
        uyumlu_ciftler = {("Ateş", "Hava"), ("Hava", "Ateş"), ("Su", "Toprak"), ("Toprak", "Su")}
        if (self.ay_elementi, tarot_elementi) in uyumlu_ciftler:
            return "Destekleyici Uyum"
        return "Zıt / Gerilimli Etkileşim"

    def ozet_getir(self):
        niyet_ek = f" — Niyet: {self.niyet[:32]}" if self.niyet else ""
        return f"[{self.tarih}] ☾ {self.ay_burcu} ({self.ay_fazi}){niyet_ek}"

    @classmethod
    def sozlukten_olustur(cls, veri):
        return cls(
            kayit_id=veri.get("ajanda_id"),
            tarih=veri["tarih"],
            ay_burcu=veri["ay_burcu"],
            ay_fazi=veri["ay_fazi"],
            gokyuzu_olayi=veri.get("gokyuzu_olayi", ""),
            niyet=veri.get("niyet", ""),
            notlar=veri.get("gunluk_not", ""),
        )