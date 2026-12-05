import os
import sqlite3


class BaglantiYoneticisi:

    def __init__(self, db_adi="tarot_kozmik.db", sql_dosyasi="veritabani.sql"):
        proje_dizini = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        self.db_yolu = os.path.join(proje_dizini, db_adi)
        self.sql_yolu = os.path.join(proje_dizini, sql_dosyasi)
        self.veritabani_hazirla()

    def baglan(self):
        baglanti = sqlite3.connect(self.db_yolu)
        baglanti.row_factory = sqlite3.Row
        baglanti.execute("PRAGMA foreign_keys = ON;")
        return baglanti

    def veritabani_hazirla(self):
        baglanti = self.baglan()
        try:
            tablo_var = baglanti.execute(
                "SELECT name FROM sqlite_master WHERE type='table' AND name='kartlar';"
            ).fetchone()

            if not tablo_var:
                if not os.path.exists(self.sql_yolu):
                    raise FileNotFoundError(f"SQL şema dosyası bulunamadı: {self.sql_yolu}")
                with open(self.sql_yolu, "r", encoding="utf-8") as dosya:
                    baglanti.executescript(dosya.read())
                baglanti.commit()
        except sqlite3.Error as hata:
            raise RuntimeError(f"Veri tabanı hazırlanırken hata oluştu: {hata}")
        finally:
            baglanti.close()

    def hepsini_getir(self, sorgu, parametreler=()):
        baglanti = self.baglan()
        try:
            imlec = baglanti.execute(sorgu, parametreler)
            return [dict(satir) for satir in imlec.fetchall()]
        finally:
            baglanti.close()

    def tek_getir(self, sorgu, parametreler=()):
        baglanti = self.baglan()
        try:
            satir = baglanti.execute(sorgu, parametreler).fetchone()
            return dict(satir) if satir else None
        finally:
            baglanti.close()

    def calistir(self, sorgu, parametreler=()):
        baglanti = self.baglan()
        try:
            imlec = baglanti.execute(sorgu, parametreler)
            baglanti.commit()
            return imlec.lastrowid
        finally:
            baglanti.close()