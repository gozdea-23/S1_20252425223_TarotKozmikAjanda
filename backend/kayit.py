from datetime import datetime

class Kayit:
    def __init__(self, kayit_id, tarih, notlar =""):
        self.kayit_id = kayit_id
        self.tarih = tarih
        self.notlar = notlar.strip() if notlar else ""

    @property
    def tarih(self):
        return self._tarih

    @tarih.setter
    def tarih(self, yeni_tarih):
        if not yeni_tarih or not str(yeni_tarih).strip():
            raise ValueError("Tarih boş bırakılamaz.")

        dogru_tarih = str(yeni_tarih).strip()
        try:
            datetime.strptime(dogru_tarih, "%Y-%m-%d")
        except ValueError:
            raise ValueError("Tarih yıl, ay, gün şeklinde olmalıdır.")
        self._tarih = dogru_tarih

    def ozet_getir(self):
        if not self.notlar:
            kisa_not = "Not eklenmemiş."
        elif len(self.notlar) > 40:
            kisa_not = self.notlar[:40] + "..."
        else:
            kisa_not = self.notlar

        return f"[{self.tarih}] {kisa_not}"

    def __str__(self):
        return self.ozet_getir()

    def __lt__(self, other):
        if not isinstance(other, Kayit):
            return NotImplemented
        return self.tarih < other.tarih