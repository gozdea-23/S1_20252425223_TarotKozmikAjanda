class TarotKarti:
    valid_elements = ("Ateş", "Su", "Hava", "Toprak")

    def __init__(
        self, kart_id, ad, arkana_turu, seri, element, duz_anlam, ters_anlam,
        sayi=0, enerji_yonu="", bakis_yonu="", semboller=""
    ):
        if not ad or not ad.strip():
            raise ValueError("Kart adı boş bırakılamaz.")
        if element not in self.valid_elements:
            raise ValueError("Geçersiz element.")

        self.kart_id = kart_id
        self.ad = ad.strip()
        self.arkana_turu = arkana_turu
        self.seri = seri
        self.element = element
        self.duz_anlam = duz_anlam
        self.ters_anlam = ters_anlam
        self.sayi = int(sayi) if str(sayi).isdigit() else 0
        self.enerji_yonu = enerji_yonu or ""
        self.bakis_yonu = bakis_yonu or ""
        self.semboller = semboller or ""

    @classmethod
    def sozlukten_olustur(cls, veri):
        """SQLite satır sözlüğünden TarotKarti nesnesi üretir."""
        return cls(
            kart_id=veri["kart_id"],
            ad=veri["ad"],
            arkana_turu=veri["arkana_turu"],
            seri=veri.get("seri") or "",
            element=veri["element"],
            duz_anlam=veri["duz_anlam"],
            ters_anlam=veri["ters_anlam"],
            sayi=veri.get("sayi", 0),
            enerji_yonu=veri.get("enerji_yonu", ""),
            bakis_yonu=veri.get("bakis_yonu", ""),
            semboller=veri.get("semboller", ""),
        )

    def anlam_getir(self, ters_mi=False):
        return self.ters_anlam if ters_mi else self.duz_anlam

    def buyuk_arkana_mi(self):
        return self.arkana_turu.strip().lower() == "büyük arkana"

    def sembol_listesi(self):
        return [s.strip().lower() for s in self.semboller.split(",") if s.strip()]

    def sozluge_cevir(self):
        return {
            "kart_id": self.kart_id,
            "ad": self.ad,
            "arkana_turu": self.arkana_turu,
            "seri": self.seri,
            "element": self.element,
            "sayi": self.sayi,
            "enerji_yonu": self.enerji_yonu,
            "bakis_yonu": self.bakis_yonu,
            "duz_anlam": self.duz_anlam,
            "ters_anlam": self.ters_anlam,
            "semboller": self.semboller,
        }

    def __str__(self):
        if self.seri:
            return f"{self.ad} ({self.arkana_turu} - {self.seri} / {self.element})"
        return f"{self.ad} ({self.arkana_turu} / {self.element})"

    def __eq__(self, other):
        if not isinstance(other, TarotKarti):
            return False
        return self.kart_id == other.kart_id