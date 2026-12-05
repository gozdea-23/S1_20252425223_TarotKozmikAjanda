class TarotDepo:
    
    def __init__(self, db):
        self.db = db

    def kartlari_getir(self, arama="", arkana_turu="Tümü", element="Tümü"):
        sorgu = "SELECT * FROM kartlar WHERE 1=1"
        params = []

        if arama and arama.strip():
            sorgu += " AND (LOWER(ad) LIKE LOWER(?) OR LOWER(semboller) LIKE LOWER(?))"
            desen = f"%{arama.strip()}%"
            params.extend([desen, desen])

        if arkana_turu and arkana_turu != "Tümü":
            sorgu += " AND arkana_turu = ?"
            params.append(arkana_turu)

        if element and element != "Tümü":
            sorgu += " AND element = ?"
            params.append(element)

        sorgu += " ORDER BY kart_id ASC;"
        return self.db.hepsini_getir(sorgu, params)

    def kart_getir_id(self, kart_id):
        return self.db.tek_getir("SELECT * FROM kartlar WHERE kart_id = ?;", (kart_id,))

    def desteleri_getir(self):
        return self.db.hepsini_getir("SELECT * FROM desteler ORDER BY deste_id ASC;")

    def deste_ekle(self, ad, tur, ters_kart_aktif=1, aciklama=""):
        return self.db.calistir(
            "INSERT INTO desteler (ad, tur, ters_kart_aktif, aciklama) VALUES (?, ?, ?, ?);",
            (ad.strip(), tur, int(bool(ters_kart_aktif)), aciklama.strip()),
        )

    def deste_ters_kart_guncelle(self, deste_id, ters_kart_aktif):
        self.db.calistir(
            "UPDATE desteler SET ters_kart_aktif = ? WHERE deste_id = ?;",
            (int(bool(ters_kart_aktif)), deste_id),
        )

    def deste_sil(self, deste_id):
        self.db.calistir("DELETE FROM desteler WHERE deste_id = ?;", (deste_id,))

    def sablonlari_getir(self):
        return self.db.hepsini_getir("SELECT * FROM acilim_sablonlari ORDER BY sablon_id ASC;")

    def sablon_ekle(self, ad, pozisyon_listesi):
        temiz = [p.strip() for p in pozisyon_listesi if p.strip()]
        return self.db.calistir(
            "INSERT INTO acilim_sablonlari (ad, kart_sayisi, pozisyonlar) VALUES (?, ?, ?);",
            (ad.strip(), len(temiz), ",".join(temiz)),
        )

    def sablon_sil(self, sablon_id):
        self.db.calistir("DELETE FROM acilim_sablonlari WHERE sablon_id = ?;", (sablon_id,))