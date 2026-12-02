class TarotKarti:
    valid_elements = ("Ateş", "Su", "Hava", "Toprak")
    def __init__(self, kart_id, ad, arkana_turu, seri, element, duz_anlam, ters_anlam):
        if not ad or not ad.strip():
            raise ValueError("Kart adı boş bırakılamaz.")
        if element not in self.valid_elements:
            raise ValueError("Geçersiz element.")
        self.kart_id = kart_id
        self.ad = ad
        self.arkana_turu = arkana_turu
        self.seri = seri
        self.element = element
        self.duz_anlam = duz_anlam
        self.ters_anlam = ters_anlam

    def anlam_getir (self, ters_mi = False):
        if ters_mi:
            return self.ters_anlam
        else:
            return self.duz_anlam
    def buyuk_arkana_mi(self):
        return self.arkana_turu == "Büyük arkana"
    def sozluge_cevir(self):
        return {
            "kart_id": self.kart_id,
            "ad": self.ad,
            "arkana_turu": self.arkana_turu,
            "seri": self.seri,
            "element": self.element,
            "duz_anlam": self.duz_anlam,
            "ters_anlam": self.ters_anlam,
        }
    def __str__(self):
        if self.seri:
            return f"{self.ad} ({self.arkana_turu} - {self.seri} / {self.element})"
        return f"{self.ad} ({self.arkana_turu} / {self.element})"
    def __eq__(self, other):
        if not isinstance(other, TarotCards):
            return False
        return self.kart_id == other.kart_id
