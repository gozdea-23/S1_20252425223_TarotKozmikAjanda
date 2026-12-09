from PySide6.QtCore import Qt, Signal
from PySide6.QtWidgets import (
    QCheckBox,
    QComboBox,
    QFrame,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QPushButton,
    QTextEdit,
    QVBoxLayout,
)


class FizikselSeciciPanel(QFrame):

    kart_eklendi = Signal(dict)

    def __init__(self, tum_kartlar):
        super().__init__()
        self.setObjectName("KozmikKutu")
        duzen = QHBoxLayout(self)
        duzen.setContentsMargins(14, 14, 14, 14)
        duzen.setSpacing(10)

        self.kart_combo = QComboBox()
        for k in tum_kartlar:
            self.kart_combo.addItem(f"{k['kart_id']:02d} • {k['ad']}", k)
        duzen.addWidget(self.kart_combo, stretch=2)

        self.rol_combo = QComboBox()
        self.rol_combo.addItems(["Ana Kart", "Jumper", "Açıklayıcı"])
        duzen.addWidget(self.rol_combo)

        self.poz_girdi = QLineEdit()
        self.poz_girdi.setPlaceholderText("Pozisyon (boşsa otomatik)")
        duzen.addWidget(self.poz_girdi, stretch=1)

        self.ters_check = QCheckBox("Ters")
        duzen.addWidget(self.ters_check)

        ekle_btn = QPushButton("Masaya Ekle +")
        ekle_btn.setObjectName("AnaButon")
        ekle_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        ekle_btn.clicked.connect(self._ekle_tiklandi)
        duzen.addWidget(ekle_btn)

    def _ekle_tiklandi(self):
        self.kart_eklendi.emit({
            "kart": self.kart_combo.currentData(),
            "rol": self.rol_combo.currentText(),
            "ozel_poz": self.poz_girdi.text().strip(),
            "ters_mi": self.ters_check.isChecked(),
        })

    def pozisyonu_temizle(self):
        self.poz_girdi.clear()


class KayitYorumPaneli(QFrame):

    yorum_istendi = Signal()
    kaydet_istendi = Signal()

    def __init__(self):
        super().__init__()
        self.setObjectName("KozmikKutu")
        duzen = QVBoxLayout(self)
        duzen.setContentsMargins(14, 12, 14, 12)
        duzen.setSpacing(8)

        satir1 = QHBoxLayout()
        self.baslik_girdi = QLineEdit()
        self.baslik_girdi.setPlaceholderText("Açılım başlığı (ör. Aralık Niyet Akışı)")
        satir1.addWidget(self.baslik_girdi, stretch=2)

        self.etiket_combo = QComboBox()
        self.etiket_combo.addItems(["Genel", "Aşk", "Kariyer", "İç Dünya", "Karar"])
        satir1.addWidget(self.etiket_combo)

        self.soru_girdi = QLineEdit()
        self.soru_girdi.setPlaceholderText("Sorduğun soru veya niyetin...")
        satir1.addWidget(self.soru_girdi, stretch=2)
        duzen.addLayout(satir1)

        self.yorum_alani = QTextEdit()
        self.yorum_alani.setPlaceholderText("Otomatik akış yorumunu üret veya kendi sezgisel notunu yaz...")
        self.yorum_alani.setMinimumHeight(92)
        duzen.addWidget(self.yorum_alani)

        alt_btn = QHBoxLayout()
        self.bildirim_lbl = QLabel("")
        self.bildirim_lbl.setObjectName("BasariMesaj")
        alt_btn.addWidget(self.bildirim_lbl)
        alt_btn.addStretch()

        yorum_btn = QPushButton("✦ Akış Yorumu Üret")
        yorum_btn.setObjectName("IkincilButon")
        yorum_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        yorum_btn.clicked.connect(self.yorum_istendi.emit)
        alt_btn.addWidget(yorum_btn)

        kaydet_btn = QPushButton("✦ Açılımı Kaydet")
        kaydet_btn.setObjectName("AnaButon")
        kaydet_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        kaydet_btn.clicked.connect(self.kaydet_istendi.emit)
        alt_btn.addWidget(kaydet_btn)
        duzen.addLayout(alt_btn)

    def verileri_al(self):
        return {
            "baslik": self.baslik_girdi.text().strip(),
            "etiket": self.etiket_combo.currentText(),
            "soru": self.soru_girdi.text().strip(),
            "yorum": self.yorum_alani.toPlainText().strip(),
        }

    def yorum_yaz(self, metin):
        self.yorum_alani.setPlainText(metin)

    def bildirim_goster(self, metin):
        self.bildirim_lbl.setText(metin)

    def temizle(self):
        self.baslik_girdi.clear()
        self.soru_girdi.clear()
        self.yorum_alani.clear()
        self.bildirim_lbl.setText("")