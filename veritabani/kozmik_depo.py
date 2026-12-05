class KozmikDepo:

    def __init__(self, db):
        self.db = db

    def profil_getir(self):
        return self.db.tek_getir(
            "SELECT * FROM kullanici_profili ORDER BY profil_id ASC LIMIT 1;"
        )

    def profil_kaydet(
        self, ad, dogum_tarihi, dogum_saati, dogum_yeri, gunes_burcu,
        ay_burcu, yukselen_burc="", merkur_burcu="", venus_burcu="", mars_burcu=""
    ):
        mevcut = self.profil_getir()
        degerler = (
            ad, dogum_tarihi, dogum_saati, dogum_yeri, gunes_burcu,
            ay_burcu, yukselen_burc, merkur_burcu, venus_burcu, mars_burcu,
        )

        if mevcut:
            self.db.calistir(
                """
                UPDATE kullanici_profili
                SET ad = ?, dogum_tarihi = ?, dogum_saati = ?, dogum_yeri = ?,
                    gunes_burcu = ?, ay_burcu = ?, yukselen_burc = ?,
                    merkur_burcu = ?, venus_burcu = ?, mars_burcu = ?
                WHERE profil_id = ?;
                """,
                degerler + (mevcut["profil_id"],),
            )
        else:
            self.db.calistir(
                """
                INSERT INTO kullanici_profili
                (ad, dogum_tarihi, dogum_saati, dogum_yeri, gunes_burcu,
                 ay_burcu, yukselen_burc, merkur_burcu, venus_burcu, mars_burcu)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?);
                """,
                degerler,
            )

    def ajandalari_getir(self):
        return self.db.hepsini_getir("SELECT * FROM kozmik_ajanda ORDER BY tarih DESC;")

    def ajanda_getir_tarih(self, tarih):
        return self.db.tek_getir("SELECT * FROM kozmik_ajanda WHERE tarih = ?;", (tarih,))

    def ajanda_ekle(self, tarih, ay_burcu, ay_fazi, gokyuzu_olayi="", niyet="", gunluk_not=""):
        return self.db.calistir(
            """
            INSERT INTO kozmik_ajanda
            (tarih, ay_burcu, ay_fazi, gokyuzu_olayi, niyet, gunluk_not)
            VALUES (?, ?, ?, ?, ?, ?);
            """,
            (tarih, ay_burcu, ay_fazi, gokyuzu_olayi, niyet, gunluk_not),
        )

    def ajanda_guncelle(
        self, ajanda_id, tarih, ay_burcu, ay_fazi, gokyuzu_olayi="", niyet="", gunluk_not=""
    ):
        self.db.calistir(
            """
            UPDATE kozmik_ajanda
            SET tarih = ?, ay_burcu = ?, ay_fazi = ?,
                gokyuzu_olayi = ?, niyet = ?, gunluk_not = ?
            WHERE ajanda_id = ?;
            """,
            (tarih, ay_burcu, ay_fazi, gokyuzu_olayi, niyet, gunluk_not, ajanda_id),
        )

    def ajanda_sil(self, ajanda_id):
        self.db.calistir("DELETE FROM kozmik_ajanda WHERE ajanda_id = ?;", (ajanda_id,))

    def takvim_getir(self):
        return self.db.hepsini_getir("SELECT * FROM astroloji_takvimi ORDER BY tarih ASC;")

    def takvim_olayi_ekle(self, tarih, baslik, tur, burc, gezegen="", aciklama=""):
        return self.db.calistir(
            """
            INSERT INTO astroloji_takvimi (tarih, baslik, tur, burc, gezegen, aciklama)
            VALUES (?, ?, ?, ?, ?, ?);
            """,
            (tarih, baslik, tur, burc, gezegen, aciklama),
        )