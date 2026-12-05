import sqlite3
class AcilimDepo:
    def __init__(self, db):
        self.db = db

    def ekle(
        self, tarih, baslik, konu_etiketi, acilim_turu, deste_id,
        soru, genel_yorum, durum, kart_kayitlari, ajanda_id=None
    ):
        baglanti = self.db.baglan()
        try:
            if ajanda_id is None:
                ajanda = baglanti.execute(
                    "SELECT ajanda_id FROM kozmik_ajanda WHERE tarih = ?;", (tarih,)
                ).fetchone()
                if ajanda:
                    ajanda_id = ajanda["ajanda_id"]

            imlec = baglanti.execute(
                """
                INSERT INTO acilimlar
                (tarih, baslik, konu_etiketi, acilim_turu, deste_id,
                 soru, genel_yorum, durum, ajanda_id)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?);
                """,
                (
                    tarih, baslik, konu_etiketi or "Genel", acilim_turu,
                    deste_id, soru, genel_yorum, durum, ajanda_id,
                ),
            )
            acilim_id = imlec.lastrowid

            for kart in kart_kayitlari:
                baglanti.execute(
                    """
                    INSERT INTO acilim_kartlari
                    (acilim_id, kart_id, sira, pozisyon, ters_mi, kart_rolu)
                    VALUES (?, ?, ?, ?, ?, ?);
                    """,
                    (
                        acilim_id, kart["kart_id"], kart["sira"], kart["pozisyon"],
                        int(bool(kart.get("ters_mi", 0))), kart.get("kart_rolu", "Ana Kart"),
                    ),
                )

            baglanti.commit()
            return acilim_id
        except sqlite3.Error:
            baglanti.rollback()
            raise
        finally:
            baglanti.close()

    def kart_ekle(self, acilim_id, kart_id, pozisyon, ters_mi=0, kart_rolu="Açıklayıcı"):
        son = self.db.tek_getir(
            "SELECT COALESCE(MAX(sira), 0) AS max_sira FROM acilim_kartlari WHERE acilim_id = ?;",
            (acilim_id,),
        )
        return self.db.calistir(
            """
            INSERT INTO acilim_kartlari (acilim_id, kart_id, sira, pozisyon, ters_mi, kart_rolu)
            VALUES (?, ?, ?, ?, ?, ?);
            """,
            (acilim_id, kart_id, son["max_sira"] + 1, pozisyon, int(bool(ters_mi)), kart_rolu),
        )

    def hepsini_getir(self, konu_etiketi="Tümü", arama=""):
        sorgu = """
            SELECT a.*, d.ad AS deste_adi, d.tur AS deste_turu,
                   ka.ay_burcu AS gunun_ay_burcu, ka.ay_fazi AS gunun_ay_fazi
            FROM acilimlar a
            LEFT JOIN desteler d ON a.deste_id = d.deste_id
            LEFT JOIN kozmik_ajanda ka ON a.ajanda_id = ka.ajanda_id
            WHERE 1=1
        """
        params = []

        if konu_etiketi and konu_etiketi != "Tümü":
            sorgu += " AND a.konu_etiketi = ?"
            params.append(konu_etiketi)

        if arama and arama.strip():
            sorgu += " AND (LOWER(a.baslik) LIKE LOWER(?) OR LOWER(a.soru) LIKE LOWER(?))"
            desen = f"%{arama.strip()}%"
            params.extend([desen, desen])

        sorgu += " ORDER BY a.tarih DESC, a.acilim_id DESC;"
        return self.db.hepsini_getir(sorgu, params)

    def kartlarini_getir(self, acilim_id):
        return self.db.hepsini_getir(
            """
            SELECT ak.id, ak.acilim_id, ak.sira, ak.pozisyon, ak.ters_mi, ak.kart_rolu, k.*
            FROM acilim_kartlari ak
            INNER JOIN kartlar k ON ak.kart_id = k.kart_id
            WHERE ak.acilim_id = ?
            ORDER BY ak.sira ASC;
            """,
            (acilim_id,),
        )

    def guncelle(self, acilim_id, baslik, konu_etiketi, soru, genel_yorum, durum):
        self.db.calistir(
            """
            UPDATE acilimlar
            SET baslik = ?, konu_etiketi = ?, soru = ?, genel_yorum = ?, durum = ?
            WHERE acilim_id = ?;
            """,
            (baslik, konu_etiketi, soru, genel_yorum, durum, acilim_id),
        )

    def sil(self, acilim_id):
        self.db.calistir("DELETE FROM acilimlar WHERE acilim_id = ?;", (acilim_id,))