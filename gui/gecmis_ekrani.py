from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QCheckBox,
    QComboBox,
    QFrame,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QListWidget,
    QPushButton,
    QScrollArea,
    QTextEdit,
    QVBoxLayout,
    QWidget,
)
from gui.kart_gorunumu import ELEMENT_RENK
from gui.kiyaslama_penceresi import KiyaslamaPenceresi


class GecmisEkrani(QWidget):
    """Kayıtlı tarot açılımları arşivi, sonradan ek kart ekleme ve kıyaslama ekranı."""

    def __init__(self, vt):
        super().__init__()
        self.vt = vt
        self.acilimlar = []
        self.secili_acilim = None
        self.tum_kartlar = self.vt.tarot.kartlari_getir()
        self._arayuz_kur()
        self.listeyi_yenile()

    def _arayuz_kur(self):
        ana = QVBoxLayout(self)
        ana.setContentsMargins(24, 18, 24, 18)
        ana.setSpacing(12)


        ust = QFrame()
        ust.setObjectName("KozmikKutu")
        u_duzen = QHBoxLayout(ust)
        u_duzen.setContentsMargins(14, 10, 14, 10)
        u_duzen.setSpacing(10)

        self.arama_girdi = QLineEdit()
        self.arama_girdi.setPlaceholderText("Açılım başlığı veya soru ara...")
        self.arama_girdi.textChanged.connect(self.listeyi_yenile)
        u_duzen.addWidget(self.arama_girdi, stretch=2)

        self.etiket_combo = QComboBox()
        self.etiket_combo.addItems(["Tümü", "Genel", "Aşk", "Kariyer", "İç Dünya", "Karar"])
        self.etiket_combo.currentTextChanged.connect(self.listeyi_yenile)
        u_duzen.addWidget(self.etiket_combo)

        kiyas_btn = QPushButton("✦ İki Açılımı Kıyasla")
        kiyas_btn.setObjectName("IkincilButon")
        kiyas_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        kiyas_btn.clicked.connect(self._kiyaslama_ac)
        u_duzen.addWidget(kiyas_btn)
        ana.addWidget(ust)


        govde = QHBoxLayout()
        govde.setSpacing(14)

        sol = QFrame()
        sol.setObjectName("KozmikKutu")
        s_duzen = QVBoxLayout(sol)
        s_duzen.setContentsMargins(12, 12, 12, 12)

        self.sayac_lbl = QLabel("Açılımlarım")
        self.sayac_lbl.setObjectName("AlanEtiket")
        s_duzen.addWidget(self.sayac_lbl)

        self.liste = QListWidget()
        self.liste.currentRowChanged.connect(self._acilim_secildi)
        s_duzen.addWidget(self.liste)
        govde.addWidget(sol, stretch=2)

        sag = QFrame()
        sag.setObjectName("KozmikKutu")
        d_duzen = QVBoxLayout(sag)
        d_duzen.setContentsMargins(18, 16, 18, 16)
        d_duzen.setSpacing(10)

        self.baslik_lbl = QLabel("Bir açılım seç")
        self.baslik_lbl.setObjectName("BolumBaslik")
        d_duzen.addWidget(self.baslik_lbl)

        self.meta_lbl = QLabel("")
        self.meta_lbl.setObjectName("AltBaslik")
        self.meta_lbl.setWordWrap(True)
        d_duzen.addWidget(self.meta_lbl)


        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setFixedHeight(112)
        scroll.setVerticalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        self.kart_icerik = QWidget()
        self.kart_duzen = QHBoxLayout(self.kart_icerik)
        self.kart_duzen.setContentsMargins(2, 2, 2, 2)
        self.kart_duzen.setSpacing(8)
        scroll.setWidget(self.kart_icerik)
        d_duzen.addWidget(scroll)


        ek_bar = QHBoxLayout()
        self.ek_kart_combo = QComboBox()
        for k in self.tum_kartlar:
            self.ek_kart_combo.addItem(f"{k['kart_id']:02d} • {k['ad']}", k["kart_id"])
        ek_bar.addWidget(self.ek_kart_combo, stretch=2)

        self.ek_rol_combo = QComboBox()
        self.ek_rol_combo.addItems(["Açıklayıcı", "Jumper"])
        ek_bar.addWidget(self.ek_rol_combo)

        self.ek_ters_check = QCheckBox("Ters")
        ek_bar.addWidget(self.ek_ters_check)

        ek_btn = QPushButton("Sonradan Ekle +")
        ek_btn.setObjectName("IkincilButon")
        ek_btn.clicked.connect(self._sonradan_kart_ekle)
        ek_bar.addWidget(ek_btn)
        d_duzen.addLayout(ek_bar)

        self.soru_girdi = QLineEdit()
        self.soru_girdi.setPlaceholderText("Sorulan soru veya niyet...")
        d_duzen.addWidget(self.soru_girdi)

        self.yorum_alani = QTextEdit()
        d_duzen.addWidget(self.yorum_alani, stretch=1)

        alt_bar = QHBoxLayout()
        self.durum_combo = QComboBox()
        self.durum_combo.addItems(["Beklemede", "Gerçekleşti", "Farklı Gelişti"])
        alt_bar.addWidget(self.durum_combo)

        self.mesaj_lbl = QLabel("")
        self.mesaj_lbl.setObjectName("BasariMesaj")
        alt_bar.addWidget(self.mesaj_lbl)
        alt_bar.addStretch()

        sil_btn = QPushButton("Sil")
        sil_btn.setObjectName("MetinButon")
        sil_btn.clicked.connect(self._acilim_sil)
        alt_bar.addWidget(sil_btn)

        kaydet_btn = QPushButton("✦ Güncelle")
        kaydet_btn.setObjectName("AnaButon")
        kaydet_btn.clicked.connect(self._acilim_guncelle)
        alt_bar.addWidget(kaydet_btn)
        d_duzen.addLayout(alt_bar)

        govde.addWidget(sag, stretch=3)
        ana.addLayout(govde, stretch=1)

    def listeyi_yenile(self):
        self.acilimlar = self.vt.acilim.hepsini_getir(
            konu_etiketi=self.etiket_combo.currentText(),
            arama=self.arama_girdi.text(),
        )
        self.sayac_lbl.setText(f"Açılımlarım ({len(self.acilimlar)})")
        self.liste.clear()

        for ac in self.acilimlar:
            self.liste.addItem(f"{ac['tarih']} • #{ac['konu_etiketi']}\n{ac['baslik']} ({ac['durum']})")

        if self.acilimlar:
            self.liste.setCurrentRow(0)
        else:
            self.secili_acilim = None
            self.baslik_lbl.setText("Henüz açılım yok")
            self.meta_lbl.setText("Tarot Stüdyosu sekmesinden ilk açılımını kaydedebilirsin.")
            self.soru_girdi.clear()
            self.yorum_alani.clear()
            self._kart_seridini_temizle()

    def _kart_seridini_temizle(self):
        while self.kart_duzen.count():
            item = self.kart_duzen.takeAt(0)
            if item.widget():
                item.widget().deleteLater()

    def _acilim_secildi(self, sira):
        if sira < 0 or sira >= len(self.acilimlar):
            return
        ac = self.acilimlar[sira]
        self.secili_acilim = ac
        self.mesaj_lbl.setText("")

        self.baslik_lbl.setText(f"✦  {ac['baslik']}")
        meta = f"{ac['tarih']}  |  #{ac['konu_etiketi']}  |  {ac['acilim_turu']}"
        if ac.get("deste_adi"):
            meta += f"  |  {ac['deste_adi']}"
        if ac.get("gunun_ay_burcu"):
            meta += f"  |  ☾ Ay: {ac['gunun_ay_burcu']}"
        self.meta_lbl.setText(meta)

        self.soru_girdi.setText(ac.get("soru") or "")
        self.yorum_alani.setPlainText(ac.get("genel_yorum") or "")
        self.durum_combo.setCurrentText(ac["durum"])

        self._kart_seridini_temizle()
        for k in self.vt.acilim.kartlarini_getir(ac["acilim_id"]):
            kutu = QFrame()
            kutu.setObjectName("TarotKartKutu")
            kutu.setProperty("rol", "ana" if k["kart_rolu"] == "Ana Kart" else "ek")
            kutu.setFixedSize(148, 92)
            kd = QVBoxLayout(kutu)
            kd.setContentsMargins(8, 6, 8, 6)
            kd.setSpacing(2)

            p_lbl = QLabel(f"{k['sira']}. {k['pozisyon'][:16]}")
            p_lbl.setStyleSheet("background: transparent; color: #9F90BD; font-size: 10px;")
            kd.addWidget(p_lbl)

            a_lbl = QLabel(k["ad"])
            a_lbl.setWordWrap(True)
            a_lbl.setStyleSheet(
                "background: transparent; color: #F0D9A8; font-family: Georgia; font-size: 12px; font-weight: bold;"
            )
            kd.addWidget(a_lbl)

            renk = ELEMENT_RENK.get(k["element"], "#DFC286")
            yon = "↺ TERS" if k["ters_mi"] else "DÜZ"
            y_lbl = QLabel(f"{yon} • {k['kart_rolu']}")
            y_lbl.setStyleSheet(f"background: transparent; color: {renk}; font-size: 10px; font-weight: bold;")
            kd.addWidget(y_lbl)
            self.kart_duzen.addWidget(kutu)
        self.kart_duzen.addStretch()

    def _sonradan_kart_ekle(self):
        if not self.secili_acilim:
            return
        rol = self.ek_rol_combo.currentText()
        self.vt.acilim.kart_ekle(
            acilim_id=self.secili_acilim["acilim_id"],
            kart_id=self.ek_kart_combo.currentData(),
            pozisyon=f"Sonradan {rol}",
            ters_mi=1 if self.ek_ters_check.isChecked() else 0,
            kart_rolu=rol,
        )
        self._acilim_secildi(self.liste.currentRow())
        self.mesaj_lbl.setText(f"✦ {rol} kart eklendi.")

    def _acilim_guncelle(self):
        if not self.secili_acilim:
            return
        self.vt.acilim.guncelle(
            acilim_id=self.secili_acilim["acilim_id"],
            baslik=self.secili_acilim["baslik"],
            konu_etiketi=self.secili_acilim["konu_etiketi"],
            soru=self.soru_girdi.text().strip(),
            genel_yorum=self.yorum_alani.toPlainText().strip(),
            durum=self.durum_combo.currentText(),
        )
        self.listeyi_yenile()
        self.mesaj_lbl.setText("✦ Kayıt güncellendi.")

    def _acilim_sil(self):
        if not self.secili_acilim:
            return
        self.vt.acilim.sil(self.secili_acilim["acilim_id"])
        self.listeyi_yenile()

    def _kiyaslama_ac(self):
        pencere = KiyaslamaPenceresi(self.vt, self)
        pencere.exec()