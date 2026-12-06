from veritabani.baglanti import BaglantiYoneticisi
from veritabani.tarot_depo import TarotDepo
from veritabani.acilim_depo import AcilimDepo
from veritabani.kozmik_depo import KozmikDepo
from veritabani.kullanici_depo import KullaniciDepo


class VeriTabani:

    def __init__(self, db_adi="tarot_kozmik.db", sql_dosyasi="veritabani.sql"):
        self.baglanti = BaglantiYoneticisi(db_adi, sql_dosyasi)
        self.tarot = TarotDepo(self.baglanti)
        self.acilim = AcilimDepo(self.baglanti)
        self.kozmik = KozmikDepo(self.baglanti)
        self.kullanici = KullaniciDepo(self.baglanti)