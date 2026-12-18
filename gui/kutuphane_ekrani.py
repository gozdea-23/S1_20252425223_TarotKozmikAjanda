from PySide6.QtWidgets import (
    QComboBox,
    QFrame,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QListWidget,
    QTextEdit,
    QVBoxLayout,
    QWidget,
)


class KutuphaneEkrani(QWidget):
    """78 tarot kartı için canlı arama, filtreleme ve sembolizm detay ekranı."""

    def __init__(self, vt):
        super().__init__()
        self.vt = vt
        self.kartlar = []
        self._arayuz_kur()
        self.kartlari_yukle()

    def _arayuz_kur(self):
        ana = QVBoxLayout(self)
        ana.setContentsMargins(24, 18, 24, 18)
        ana.setSpacing(12)

        filtre = QFrame()
        filtre.setObjectName("KozmikKutu")
        f_duzen = QHBoxLayout(filtre)
        f_duzen.setContentsMargins(14, 10, 14, 10)
        f_duzen.setSpacing(10)

        self.arama_girdi = QLineEdit()
        self.arama_girdi.setPlaceholderText("Kart adı veya sembol ara (ör. Ermiş, ay, kılıç, güneş)...")
        self.arama_girdi.textChanged.connect(self.kartlari_yukle)
        f_duzen.addWidget(self.arama_girdi, stretch=2)

        self.arkana_combo = QComboBox()
        self.arkana_combo.addItems(["Tümü", "Büyük Arkana", "Küçük Arkana"])
        self.arkana_combo.currentTextChanged.connect(self.kartlari_yukle)
        f_duzen.addWidget(self.arkana_combo)

        self.element_combo = QComboBox()
        self.element_combo.addItems(["Tümü", "Ateş", "Su", "Hava", "Toprak"])
        self.element_combo.currentTextChanged.connect(self.kartlari_yukle)
        f_duzen.addWidget(self.element_combo)
        ana.addWidget(filtre)


        govde = QHBoxLayout()
        govde.setSpacing(14)

        sol = QFrame()
        sol.setObjectName("KozmikKutu")
        s_duzen = QVBoxLayout(sol)
        s_duzen.setContentsMargins(12, 12, 12, 12)

        self.sayac_lbl = QLabel("Kartlar (78)")
        self.sayac_lbl.setObjectName("AlanEtiket")
        s_duzen.addWidget(self.sayac_lbl)

        self.liste = QListWidget()
        self.liste.currentRowChanged.connect(self._kart_secildi)
        s_duzen.addWidget(self.liste)
        govde.addWidget(sol, stretch=2)

        sag = QFrame()
        sag.setObjectName("KozmikKutu")
        d_duzen = QVBoxLayout(sag)
        d_duzen.setContentsMargins(20, 18, 20, 18)
        d_duzen.setSpacing(10)

        self.baslik_lbl = QLabel("Bir kart seç")
        self.baslik_lbl.setObjectName("BolumBaslik")
        d_duzen.addWidget(self.baslik_lbl)

        self.meta_lbl = QLabel("")
        self.meta_lbl.setObjectName("AltBaslik")
        self.meta_lbl.setWordWrap(True)
        d_duzen.addWidget(self.meta_lbl)

        self.detay_metin = QTextEdit()
        self.detay_metin.setReadOnly(True)
        d_duzen.addWidget(self.detay_metin, stretch=1)
        govde.addWidget(sag, stretch=3)

        ana.addLayout(govde, stretch=1)

    def kartlari_yukle(self):
        self.kartlar = self.vt.tarot.kartlari_getir(
            arama=self.arama_girdi.text(),
            arkana_turu=self.arkana_combo.currentText(),
            element=self.element_combo.currentText(),
        )
        self.sayac_lbl.setText(f"Kartlar ({len(self.kartlar)})")
        self.liste.clear()

        for k in self.kartlar:
            self.liste.addItem(f"{k['kart_id']:02d} • {k['ad']}  ({k['element']})")

        if self.kartlar:
            self.liste.setCurrentRow(0)
        else:
            self.baslik_lbl.setText("Kart bulunamadı")
            self.meta_lbl.setText("Filtreleri temizleyip tekrar dene.")
            self.detay_metin.clear()

    def _kart_secildi(self, sira):
        if sira < 0 or sira >= len(self.kartlar):
            return
        k = self.kartlar[sira]
        seri = f" — {k['seri']} Serisi" if k["seri"] else ""

        self.baslik_lbl.setText(f"✦  {k['ad']}")
        self.meta_lbl.setText(
            f"{k['arkana_turu']}{seri}  |  Element: {k['element']}  |  Numeroloji: {k['sayi']}\n"
            f"Enerji Yönü: {k['enerji_yonu']}  |  Bakış Yönü: {k['bakis_yonu']}"
        )
        self.detay_metin.setPlainText(
            f"✦ DÜZ ANLAM\n{k['duz_anlam']}\n\n"
            f"✦ TERS ANLAM\n{k['ters_anlam']}\n\n"
            f"✦ GÖRSEL SEMBOLLER\n{k['semboller']}"
        )