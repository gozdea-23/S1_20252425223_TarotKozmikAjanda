from datetime import date, datetime
import sqlite3
from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QComboBox,
    QFrame,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QListWidget,
    QPushButton,
    QTabWidget,
    QTextEdit,
    QVBoxLayout,
    QWidget,
)
from backend.astroloji_motoru import AstrolojiMotoru, BURCLAR
from gui.profil_sekmesi import ProfilSekmesi

AY_FAZLARI = [
    "Yeniay", "Hilal (Büyüyen)", "İlk Dördün", "Şişkin Ay (Büyüyen)",
    "Dolunay", "Şişkin Ay (Küçülen)", "Son Dördün", "Küçülen Hilal",
]


class AjandaEkrani(QWidget):
    """Canlı gökyüzü/transit önerili Kozmik Ajanda ve Doğum Haritası Profili."""

    def __init__(self, vt):
        super().__init__()
        self.vt = vt
        self.kayitlar = []
        self.secili_id = None
        self._arayuz_kur()
        self.listeyi_yenile()
        self.kozmik_raporu_yenile()

    def _arayuz_kur(self):
        ana = QVBoxLayout(self)
        ana.setContentsMargins(24, 18, 24, 18)

        self.profil_sekmesi = ProfilSekmesi(self.vt)
        self.profil_sekmesi.profil_guncellendi.connect(self.kozmik_raporu_yenile)

        sekmeler = QTabWidget()
        sekmeler.addTab(self._ajanda_sekmesi_kur(), "☾  Günlük Kozmik Ajanda")
        sekmeler.addTab(self.profil_sekmesi, "✦  Doğum Haritası Profili")
        ana.addWidget(sekmeler)

    def _ajanda_sekmesi_kur(self):
        sayfa = QWidget()
        dis = QVBoxLayout(sayfa)
        dis.setContentsMargins(14, 14, 14, 14)
        dis.setSpacing(12)

        # Üst: Akıllı Kozmik Rapor & Günlük Tarot Tavsiyesi Kartı
        rapor_kutu = QFrame()
        rapor_kutu.setObjectName("KozmikKutu")
        r_duzen = QVBoxLayout(rapor_kutu)
        r_duzen.setContentsMargins(16, 12, 16, 12)
        r_duzen.setSpacing(4)

        self.oneri_baslik = QLabel("✦  Bugünün Kozmik Tavsiyesi")
        self.oneri_baslik.setStyleSheet(
            "background: transparent; color: #DFC286; font-family: Georgia; font-size: 15px; font-weight: bold;"
        )
        r_duzen.addWidget(self.oneri_baslik)

        self.gokyuzu_lbl = QLabel("")
        self.gokyuzu_lbl.setWordWrap(True)
        self.gokyuzu_lbl.setStyleSheet("background: transparent; color: #D8CCE8; font-size: 12px;")
        r_duzen.addWidget(self.gokyuzu_lbl)

        self.aci_lbl = QLabel("")
        self.aci_lbl.setWordWrap(True)
        self.aci_lbl.setStyleSheet("background: transparent; color: #A496BD; font-size: 11px;")
        r_duzen.addWidget(self.aci_lbl)
        dis.addWidget(rapor_kutu)

        # Alt: Sol Günlük Listesi + Sağ Form
        govde = QHBoxLayout()
        govde.setSpacing(14)

        sol = QFrame()
        sol.setObjectName("KozmikKutu")
        s_duzen = QVBoxLayout(sol)
        s_duzen.setContentsMargins(12, 12, 12, 12)
        s_duzen.setSpacing(8)

        ust_sol = QHBoxLayout()
        self.sayac_lbl = QLabel("Günlükler")
        self.sayac_lbl.setObjectName("AlanEtiket")
        ust_sol.addWidget(self.sayac_lbl)
        ust_sol.addStretch()

        yeni_btn = QPushButton("Yeni Kayıt +")
        yeni_btn.setObjectName("IkincilButon")
        yeni_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        yeni_btn.clicked.connect(self._formu_temizle)
        ust_sol.addWidget(yeni_btn)
        s_duzen.addLayout(ust_sol)

        self.liste = QListWidget()
        self.liste.currentRowChanged.connect(self._kayit_secildi)
        s_duzen.addWidget(self.liste)
        govde.addWidget(sol, stretch=2)

        sag = QFrame()
        sag.setObjectName("KozmikKutu")
        f_duzen = QVBoxLayout(sag)
        f_duzen.setContentsMargins(18, 16, 18, 16)
        f_duzen.setSpacing(10)

        self.form_baslik = QLabel("✦  Yeni Kozmik Ajanda Kaydı")
        self.form_baslik.setObjectName("BolumBaslik")
        f_duzen.addWidget(self.form_baslik)

        satir1 = QHBoxLayout()
        self.tarih_girdi = QLineEdit()
        self.tarih_girdi.setPlaceholderText("YYYY-AA-GG")
        satir1.addWidget(self.tarih_girdi, stretch=1)

        self.ay_burc_combo = QComboBox()
        self.ay_burc_combo.addItems(BURCLAR)
        satir1.addWidget(self.ay_burc_combo, stretch=1)

        self.ay_faz_combo = QComboBox()
        self.ay_faz_combo.addItems(AY_FAZLARI)
        satir1.addWidget(self.ay_faz_combo, stretch=1)
        f_duzen.addLayout(satir1)

        self.olay_girdi = QLineEdit()
        self.olay_girdi.setPlaceholderText("Gökyüzü olayı / transit notu")
        f_duzen.addWidget(self.olay_girdi)

        self.niyet_girdi = QLineEdit()
        self.niyet_girdi.setPlaceholderText("Günün niyeti...")
        f_duzen.addWidget(self.niyet_girdi)

        self.not_alani = QTextEdit()
        self.not_alani.setPlaceholderText("Ruh hâlin, rüyaların veya günün enerjisi hakkında notların...")
        f_duzen.addWidget(self.not_alani, stretch=1)

        alt_bar = QHBoxLayout()
        self.mesaj_lbl = QLabel("")
        self.mesaj_lbl.setObjectName("BasariMesaj")
        alt_bar.addWidget(self.mesaj_lbl)
        alt_bar.addStretch()

        self.sil_btn = QPushButton("Sil")
        self.sil_btn.setObjectName("MetinButon")
        self.sil_btn.clicked.connect(self._sil)
        alt_bar.addWidget(self.sil_btn)

        self.kaydet_btn = QPushButton("✦  Kaydet")
        self.kaydet_btn.setObjectName("AnaButon")
        self.kaydet_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        self.kaydet_btn.clicked.connect(self._kaydet)
        alt_bar.addWidget(self.kaydet_btn)
        f_duzen.addLayout(alt_bar)

        govde.addWidget(sag, stretch=3)
        dis.addLayout(govde, stretch=1)
        self._formu_temizle()
        return sayfa

    def kozmik_raporu_yenile(self):
        natal = None
        p = self.vt.kozmik.profil_getir()
        if p and p.get("dogum_tarihi"):
            try:
                natal = AstrolojiMotoru.harita_hesapla(
                    p["dogum_tarihi"], p.get("dogum_saati") or "12:00", p.get("dogum_yeri") or "Ankara"
                )
            except ValueError:
                natal = None

        rapor = AstrolojiMotoru.gunluk_tarot_onerisi(natal)
        t = rapor["gokyuzu"]["transitler"]
        retro_str = f"  |  Retro: {', '.join(rapor['gokyuzu']['retrolar'])}" if rapor["gokyuzu"]["retrolar"] else ""

        self.oneri_baslik.setText(f"✦  {rapor['oneri']}")
        self.gokyuzu_lbl.setText(
            f"Güneş {t['Güneş']['metin']}  •  Ay {t['Ay']['metin']} ({rapor['gokyuzu']['ay_fazi']})  •  "
            f"Merkür {t['Merkür']['metin']}  •  Venüs {t['Venüs']['metin']}  •  Mars {t['Mars']['metin']}{retro_str}\n"
            f"{rapor['neden']}"
        )

        if rapor["acilar"]:
            acilar_metni = "   |   ".join(a["metin"] for a in rapor["acilar"][:2])
            self.aci_lbl.setText(f"☾ Kişisel Transit Etkileri: {acilar_metni}")
        elif natal is None:
            self.aci_lbl.setText("☾ Kişisel natal açı analizi için 'Doğum Haritası Profili' sekmesinden haritanı kaydet.")
        else:
            self.aci_lbl.setText("☾ Bugün natal haritanla sert bir transit açısı yok; akış sakin.")

    def listeyi_yenile(self):
        self.kayitlar = self.vt.kozmik.ajandalari_getir()
        self.sayac_lbl.setText(f"Günlükler ({len(self.kayitlar)})")
        self.liste.clear()
        for k in self.kayitlar:
            self.liste.addItem(f"{k['tarih']}  •  ☾ {k['ay_burcu']}\n{k['ay_fazi']} — {k['niyet'] or 'Not'}")
        self.kozmik_raporu_yenile()

    def _formu_temizle(self):
        self.secili_id = None
        self.liste.clearSelection()
        self.form_baslik.setText("✦  Yeni Kozmik Ajanda Kaydı")
        self.kaydet_btn.setText("✦  Kaydet")
        self.sil_btn.hide()
        self.tarih_girdi.setText(date.today().isoformat())

        gok = AstrolojiMotoru.bugunun_gokyuzu()
        self.ay_burc_combo.setCurrentText(gok["transitler"]["Ay"]["burc"])
        if gok["ay_fazi"] in AY_FAZLARI:
            self.ay_faz_combo.setCurrentText(gok["ay_fazi"])
        self.olay_girdi.clear()
        self.niyet_girdi.clear()
        self.not_alani.clear()
        self.mesaj_lbl.setText("")

    def _kayit_secildi(self, sira):
        if sira < 0 or sira >= len(self.kayitlar):
            return
        k = self.kayitlar[sira]
        self.secili_id = k["ajanda_id"]
        self.form_baslik.setText(f"✦  {k['tarih']} Kaydını Düzenle")
        self.kaydet_btn.setText("✦  Güncelle")
        self.sil_btn.show()
        self.tarih_girdi.setText(k["tarih"])
        if k["ay_burcu"] in BURCLAR:
            self.ay_burc_combo.setCurrentText(k["ay_burcu"])
        if k["ay_fazi"] in AY_FAZLARI:
            self.ay_faz_combo.setCurrentText(k["ay_fazi"])
        self.olay_girdi.setText(k.get("gokyuzu_olayi") or "")
        self.niyet_girdi.setText(k.get("niyet") or "")
        self.not_alani.setPlainText(k.get("gunluk_not") or "")
        self.mesaj_lbl.setText("")

    def _mesaj(self, metin, hata=False):
        self.mesaj_lbl.setObjectName("HataMesaj" if hata else "BasariMesaj")
        self.mesaj_lbl.style().unpolish(self.mesaj_lbl)
        self.mesaj_lbl.style().polish(self.mesaj_lbl)
        self.mesaj_lbl.setText(metin)

    def _kaydet(self):
        tarih = self.tarih_girdi.text().strip()
        try:
            datetime.strptime(tarih, "%Y-%m-%d")
        except ValueError:
            self._mesaj("Tarihi YYYY-AA-GG biçiminde gir.", hata=True)
            return

        parametreler = (
            tarih,
            self.ay_burc_combo.currentText(),
            self.ay_faz_combo.currentText(),
            self.olay_girdi.text().strip(),
            self.niyet_girdi.text().strip(),
            self.not_alani.toPlainText().strip(),
        )
        try:
            if self.secili_id is None:
                self.vt.kozmik.ajanda_ekle(*parametreler)
                self._mesaj("✦ Yeni kozmik ajanda kaydı eklendi.")
            else:
                self.vt.kozmik.ajanda_guncelle(self.secili_id, *parametreler)
                self._mesaj("✦ Kayıt güncellendi.")
        except sqlite3.IntegrityError:
            self._mesaj("Bu tarihte zaten kayıt var; soldan seçip güncelleyebilirsin.", hata=True)
            return

        self.listeyi_yenile()

    def _sil(self):
        if self.secili_id is None:
            return
        self.vt.kozmik.ajanda_sil(self.secili_id)
        self.listeyi_yenile()
        self._formu_temizle()
        self._mesaj("Kayıt silindi.")