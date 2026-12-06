import hashlib
import secrets
from datetime import datetime


class KullaniciDepo:

    def __init__(self, db):
        self.db = db
        self.db.calistir(
            """
            CREATE TABLE IF NOT EXISTS kullanicilar (
                kullanici_id INTEGER PRIMARY KEY AUTOINCREMENT,
                kullanici_adi TEXT NOT NULL UNIQUE,
                parola_hash TEXT NOT NULL,
                olusturma_tarihi TEXT NOT NULL
            );
            """
        )

    @staticmethod
    def _parola_hashle(parola, tuz=None):
        tuz = tuz or secrets.token_hex(16)
        ozet = hashlib.pbkdf2_hmac("sha256", parola.encode("utf-8"), tuz.encode("utf-8"), 100_000)
        return f"{tuz}${ozet.hex()}"

    @classmethod
    def _parola_dogrula(cls, parola, kayitli_hash):
        tuz = kayitli_hash.split("$")[0]
        return secrets.compare_digest(cls._parola_hashle(parola, tuz), kayitli_hash)

    def kayit_ol(self, kullanici_adi, parola):
        ad = kullanici_adi.strip()
        if len(ad) < 3:
            raise ValueError("Kullanıcı adı en az 3 karakter olmalı.")
        if len(parola) < 6:
            raise ValueError("Parola en az 6 karakter olmalı.")
        if self.db.tek_getir("SELECT 1 FROM kullanicilar WHERE LOWER(kullanici_adi) = LOWER(?);", (ad,)):
            raise ValueError("Bu kullanıcı adı zaten alınmış.")

        return self.db.calistir(
            "INSERT INTO kullanicilar (kullanici_adi, parola_hash, olusturma_tarihi) VALUES (?, ?, ?);",
            (ad, self._parola_hashle(parola), datetime.now().strftime("%Y-%m-%d %H:%M")),
        )

    def giris_yap(self, kullanici_adi, parola):
        satir = self.db.tek_getir(
            "SELECT * FROM kullanicilar WHERE LOWER(kullanici_adi) = LOWER(?);",
            (kullanici_adi.strip(),),
        )
        if not satir or not self._parola_dogrula(parola, satir["parola_hash"]):
            return None
        return {"kullanici_id": satir["kullanici_id"], "kullanici_adi": satir["kullanici_adi"]}