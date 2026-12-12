import sqlite3
from PySide6.QtCore import Qt, Signal
from PySide6.QtWidgets import (
    QCheckBox,
    QComboBox,
    QDialog,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QListWidget,
    QPushButton,
    QTabWidget,
    QVBoxLayout,
    QWidget,
)


class OzelYonetimPenceresi(QDialog):
    """Kullanıcının kendi özel destelerini ve açılım şablonlarını yönettiği pencere."""

    degisiklik_yapildi = Signal()

    def __init__(self, vt, parent=None):
        super().__init__(parent)
        self.vt = vt
        self.desteler = []
        self.sablonlar = []
        self.setWindowTitle("Özel Deste & Açılım Şablonları")
        self.resize(620, 480)
        self._arayuz_kur()
        self._desteleri_yukle()
        self._sablonlari_yukle()

    def _arayuz_kur(self):
        ana = QVBoxLayout(self)
        ana.setContentsMargins(18, 16, 18, 16)
        ana.setSpacing(10)

        baslik = QLabel("✦  Özel Deste & Şablon Yönetimi")
        baslik.setObjectName("BolumBaslik")
        ana.addWidget(baslik)

        sekmeler = QTabWidget()
        sekmeler.addTab(self._deste_sekmesi_kur(), "❖  Destelerim")
        sekmeler.addTab(self._sablon_sekmesi_kur(), "✦  Açılım Şablonlarım")
        ana.addWidget(sekmeler, stretch=1)

        self.mesaj_lbl = QLabel("")
        self.mesaj_lbl.setObjectName("BasariMesaj")
        ana.addWidget(self.mesaj_lbl)

    def _deste_sekmesi_kur(self):
        sayfa = QWidget()
        d = QVBoxLayout(sayfa)
        d.setContentsMargins(14, 14, 14, 14)
        d.setSpacing(10)

        self.deste_liste = QListWidget()
        d.addWidget(self.deste_liste, stretch=1)

        satir1 = QHBoxLayout()
        self.deste_ad_girdi = QLineEdit()
        self.deste_ad_girdi.setPlaceholderText("Yeni deste adı (ör. Wild Unknown Tarot)")
        satir1.addWidget(self.deste_ad_girdi, stretch=2)

        self.deste_tur_combo = QComboBox()
        self.deste_tur_combo.addItems(["Fiziksel", "Dijital"])
        satir1.addWidget(self.deste_tur_combo)

        self.deste_ters_check = QCheckBox("Ters Kart")
        self.deste_ters_check.setChecked(True)
        satir1.addWidget(self.deste_ters_check)
        d.addLayout(satir1)

        self.deste_aciklama = QLineEdit()
        self.deste_aciklama.setPlaceholderText("Kısa not (opsiyonel, ör. Kişisel fiziksel destem)")
        d.addWidget(self.deste_aciklama)

        butonlar = QHBoxLayout()
        sil_btn = QPushButton("Seçili Desteyi Sil")
        sil_btn.setObjectName("MetinButon")
        sil_btn.clicked.connect(self._deste_sil)
        butonlar.addWidget(sil_btn)
        butonlar.addStretch()

        ekle_btn = QPushButton("✦  Deste Ekle")
        ekle_btn.setObjectName("AnaButon")
        ekle_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        ekle_btn.clicked.connect(self._deste_ekle)
        butonlar.addWidget(ekle_btn)
        d.addLayout(butonlar)
        return sayfa

    def _sablon_sekmesi_kur(self):
        sayfa = QWidget()
        d = QVBoxLayout(sayfa)
        d.setContentsMargins(14, 14, 14, 14)
        d.setSpacing(10)

        self.sablon_liste = QListWidget()
        d.addWidget(self.sablon_liste, stretch=1)

        self.sablon_ad_girdi = QLineEdit()
        self.sablon_ad_girdi.setPlaceholderText("Şablon adı (ör. İlişki Aynası 4 Kart)")
        d.addWidget(self.sablon_ad_girdi)

        self.sablon_poz_girdi = QLineEdit()
        self.sablon_poz_girdi.setPlaceholderText("Pozisyonları virgülle ayır (ör. Ben, Karşı Taraf, Ortak Enerji, Sonuç)")
        d.addWidget(self.sablon_poz_girdi)

        butonlar = QHBoxLayout()
        sil_btn = QPushButton("Seçili Şablonu Sil")
        sil_btn.setObjectName("MetinButon")
        sil_btn.clicked.connect(self._sablon_sil)
        butonlar.addWidget(sil_btn)
        butonlar.addStretch()

        ekle_btn = QPushButton("✦  Şablon Ekle")
        ekle_btn.setObjectName("AnaButon")
        ekle_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        ekle_btn.clicked.connect(self._sablon_ekle)
        butonlar.addWidget(ekle_btn)
        d.addLayout(butonlar)
        return sayfa

    def _mesaj(self, metin, hata=False):
        self.mesaj_lbl.setObjectName("HataMesaj" if hata else "BasariMesaj")
        self.mesaj_lbl.style().unpolish(self.mesaj_lbl)
        self.mesaj_lbl.style().polish(self.mesaj_lbl)
        self.mesaj_lbl.setText(metin)

    def _desteleri_yukle(self):
        self.desteler = self.vt.tarot.desteleri_getir()
        self.deste_liste.clear()
        for item in self.desteler:
            ters = "Ters Açık" if item["ters_kart_aktif"] else "Sadece Düz"
            self.deste_liste.addItem(f"{item['ad']}  •  {item['tur']} ({ters})")

    def _sablonlari_yukle(self):
        self.sablonlar = self.vt.tarot.sablonlari_getir()
        self.sablon_liste.clear()
        for item in self.sablonlar:
            self.sablon_liste.addItem(f"{item['ad']} ({item['kart_sayisi']} Kart) — {item['pozisyonlar']}")

    def _deste_ekle(self):
        ad = self.deste_ad_girdi.text().strip()
        if len(ad) < 2:
            return self._mesaj("Deste adı en az 2 karakter olmalı.", hata=True)
        try:
            self.vt.tarot.deste_ekle(
                ad, self.deste_tur_combo.currentText(),
                self.deste_ters_check.isChecked(), self.deste_aciklama.text(),
            )
        except sqlite3.IntegrityError:
            return self._mesaj("Bu isimde bir deste zaten kayıtlı.", hata=True)
        self.deste_ad_girdi.clear()
        self.deste_aciklama.clear()
        self._desteleri_yukle()
        self.degisiklik_yapildi.emit()
        self._mesaj(f"✦ '{ad}' destesi eklendi.")

    def _deste_sil(self):
        sira = self.deste_liste.currentRow()
        if sira < 0:
            return
        if len(self.desteler) <= 1:
            return self._mesaj("Sistemde en az bir deste kalmalıdır.", hata=True)
        try:
            self.vt.tarot.deste_sil(self.desteler[sira]["deste_id"])
        except sqlite3.IntegrityError:
            return self._mesaj("Bu deste geçmiş açılımlarda kullanıldığı için silinemiyor.", hata=True)
        self._desteleri_yukle()
        self.degisiklik_yapildi.emit()
        self._mesaj("Deste silindi.")

    def _sablon_ekle(self):
        ad = self.sablon_ad_girdi.text().strip()
        pozlar = [p.strip() for p in self.sablon_poz_girdi.text().split(",") if p.strip()]
        if len(ad) < 2 or not pozlar:
            return self._mesaj("Şablon adı ve virgülle ayrılmış en az 1 pozisyon girmelisin.", hata=True)
        try:
            self.vt.tarot.sablon_ekle(ad, pozlar)
        except sqlite3.IntegrityError:
            return self._mesaj("Bu isimde bir şablon zaten mevcut.", hata=True)
        self.sablon_ad_girdi.clear()
        self.sablon_poz_girdi.clear()
        self._sablonlari_yukle()
        self.degisiklik_yapildi.emit()
        self._mesaj(f"✦ '{ad}' ({len(pozlar)} kart) şablonu eklendi.")

    def _sablon_sil(self):
        sira = self.sablon_liste.currentRow()
        if sira < 0:
            return
        if len(self.sablonlar) <= 1:
            return self._mesaj("Sistemde en az bir açılım şablonu kalmalıdır.", hata=True)
        self.vt.tarot.sablon_sil(self.sablonlar[sira]["sablon_id"])
        self._sablonlari_yukle()
        self.degisiklik_yapildi.emit()
        self._mesaj("Şablon silindi.")