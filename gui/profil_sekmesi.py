from PySide6.QtCore import Qt, Signal
from PySide6.QtWidgets import (
    QComboBox,
    QFrame,
    QGridLayout,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QPushButton,
    QVBoxLayout,
    QWidget,
)
from backend.astroloji_motoru import AstrolojiMotoru, BURCLAR
from backend.sehirler import SEHIRLER


class ProfilSekmesi(QWidget):
    profil_guncellendi = Signal()

    def __init__(self, vt):
        super().__init__()
        self.vt = vt
        self._arayuz_kur()
        self._profili_yukle()

    def _arayuz_kur(self):
        ana = QVBoxLayout(self)
        ana.setContentsMargins(18, 16, 18, 16)
        ana.setSpacing(12)

        baslik = QLabel("✦  Doğum Haritası Profili")
        baslik.setObjectName("BolumBaslik")
        ana.addWidget(baslik)

        aciklama = QLabel(
            "Doğum tarihini, saatini ve şehrini girip 'Haritamı Hesapla' dediğinde "
            "gezegen yerleşimlerin yörünge formülleriyle otomatik doldurulur (istersen elle düzeltebilirsin)."
        )
        aciklama.setObjectName("AltBaslik")
        aciklama.setWordWrap(True)
        ana.addWidget(aciklama)

        # Üst Kutu: Doğum Bilgileri + Hesapla Butonu
        giris_kutu = QFrame()
        giris_kutu.setObjectName("KozmikKutu")
        g_duzen = QGridLayout(giris_kutu)
        g_duzen.setContentsMargins(16, 14, 16, 14)
        g_duzen.setHorizontalSpacing(14)
        g_duzen.setVerticalSpacing(10)

        self.ad_girdi = self._girdi_ekle(g_duzen, 0, 0, "Ad / Hitap", "Örn: Elif")
        self.tarih_girdi = self._girdi_ekle(g_duzen, 0, 1, "Doğum Tarihi (YYYY-AA-GG)", "2001-05-15")
        self.saat_girdi = self._girdi_ekle(g_duzen, 1, 0, "Doğum Saati (SS:DD)", "10:30")

        sehir_kapsa = QVBoxLayout()
        s_lbl = QLabel("Doğum Yeri (81 İl)")
        s_lbl.setObjectName("AlanEtiket")
        self.sehir_combo = QComboBox()
        self.sehir_combo.setEditable(True)
        self.sehir_combo.addItems(sorted(SEHIRLER.keys()))
        self.sehir_combo.setCurrentText("İzmir")
        sehir_kapsa.addWidget(s_lbl)
        sehir_kapsa.addWidget(self.sehir_combo)
        g_duzen.addLayout(sehir_kapsa, 1, 1)

        hesapla_btn = QPushButton("✦  Doğum Haritasını Otomatik Hesapla")
        hesapla_btn.setObjectName("IkincilButon")
        hesapla_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        hesapla_btn.clicked.connect(self._haritayi_hesapla)
        g_duzen.addWidget(hesapla_btn, 2, 0, 1, 2)
        ana.addWidget(giris_kutu)

        # Derece Özet Bandı
        self.ozet_lbl = QLabel("✦ Hesaplanan dereceler burada görünecek.")
        self.ozet_lbl.setObjectName("AltBaslik")
        self.ozet_lbl.setWordWrap(True)
        ana.addWidget(self.ozet_lbl)

        # Alt Kutu: Hesaplanan / Düzenlenebilir Natal Yerleşimler
        burc_kutu = QFrame()
        burc_kutu.setObjectName("KozmikKutu")
        b_duzen = QGridLayout(burc_kutu)
        b_duzen.setContentsMargins(16, 14, 16, 14)
        b_duzen.setHorizontalSpacing(14)
        b_duzen.setVerticalSpacing(10)

        secenekler = ["Belirtilmedi"] + BURCLAR
        self.gunes_combo = self._secim_ekle(b_duzen, 0, 0, "☀ Güneş", secenekler)
        self.ay_combo = self._secim_ekle(b_duzen, 0, 1, "☾ Ay", secenekler)
        self.yukselen_combo = self._secim_ekle(b_duzen, 0, 2, "↑ Yükselen", secenekler)
        self.merkur_combo = self._secim_ekle(b_duzen, 1, 0, "☿ Merkür", secenekler)
        self.venus_combo = self._secim_ekle(b_duzen, 1, 1, "♀ Venüs", secenekler)
        self.mars_combo = self._secim_ekle(b_duzen, 1, 2, "♂ Mars", secenekler)
        ana.addWidget(burc_kutu)

        alt = QHBoxLayout()
        self.mesaj_lbl = QLabel("")
        self.mesaj_lbl.setObjectName("BasariMesaj")
        alt.addWidget(self.mesaj_lbl)
        alt.addStretch()

        kaydet_btn = QPushButton("✦  Profili Kaydet")
        kaydet_btn.setObjectName("AnaButon")
        kaydet_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        kaydet_btn.clicked.connect(self._kaydet)
        alt.addWidget(kaydet_btn)
        ana.addLayout(alt)
        ana.addStretch()

    def _girdi_ekle(self, izgara, satir, sutun, etiket, placeholder):
        kapsa = QVBoxLayout()
        lbl = QLabel(etiket)
        lbl.setObjectName("AlanEtiket")
        girdi = QLineEdit()
        girdi.setPlaceholderText(placeholder)
        kapsa.addWidget(lbl)
        kapsa.addWidget(girdi)
        izgara.addLayout(kapsa, satir, sutun)
        return girdi

    def _secim_ekle(self, izgara, satir, sutun, etiket, degerler):
        kapsa = QVBoxLayout()
        lbl = QLabel(etiket)
        lbl.setObjectName("AlanEtiket")
        combo = QComboBox()
        combo.addItems(degerler)
        kapsa.addWidget(lbl)
        kapsa.addWidget(combo)
        izgara.addLayout(kapsa, satir, sutun)
        return combo

    def _mesaj(self, metin, hata=False):
        self.mesaj_lbl.setObjectName("HataMesaj" if hata else "BasariMesaj")
        self.mesaj_lbl.style().unpolish(self.mesaj_lbl)
        self.mesaj_lbl.style().polish(self.mesaj_lbl)
        self.mesaj_lbl.setText(metin)

    def _haritayi_hesapla(self):
        tarih = self.tarih_girdi.text().strip()
        saat = self.saat_girdi.text().strip() or "12:00"
        sehir = self.sehir_combo.currentText().strip()
        try:
            harita = AstrolojiMotoru.harita_hesapla(tarih, saat, sehir)
        except ValueError:
            self._mesaj("Tarihi YYYY-AA-GG, saati SS:DD biçiminde gir (ör. 2001-05-15 ve 10:30).", hata=True)
            return

        self.gunes_combo.setCurrentText(harita["Güneş"]["burc"])
        self.ay_combo.setCurrentText(harita["Ay"]["burc"])
        self.yukselen_combo.setCurrentText(harita["Yükselen"]["burc"])
        self.merkur_combo.setCurrentText(harita["Merkür"]["burc"])
        self.venus_combo.setCurrentText(harita["Venüs"]["burc"])
        self.mars_combo.setCurrentText(harita["Mars"]["burc"])

        ozet = "   •   ".join(
            [f"{ad}: {harita[ad]['metin']}" for ad in ("Güneş", "Ay", "Yükselen", "Merkür", "Venüs", "Mars")]
        )
        self.ozet_lbl.setText(f"✦ {ozet}")
        self._mesaj("✦ Doğum haritan hesaplandı! Kaydetmek için 'Profili Kaydet'e bas.")

    def _profili_yukle(self):
        p = self.vt.kozmik.profil_getir()
        if not p:
            return
        self.ad_girdi.setText(p.get("ad") or "")
        self.tarih_girdi.setText(p.get("dogum_tarihi") or "")
        self.saat_girdi.setText(p.get("dogum_saati") or "")
        if p.get("dogum_yeri"):
            self.sehir_combo.setCurrentText(p["dogum_yeri"])

        for combo, alan in (
            (self.gunes_combo, "gunes_burcu"), (self.ay_combo, "ay_burcu"),
            (self.yukselen_combo, "yukselen_burc"), (self.merkur_combo, "merkur_burcu"),
            (self.venus_combo, "venus_burcu"), (self.mars_combo, "mars_burcu"),
        ):
            deger = p.get(alan)
            combo.setCurrentText(deger if deger in BURCLAR else "Belirtilmedi")

        try:
            harita = AstrolojiMotoru.harita_hesapla(
                p["dogum_tarihi"], p.get("dogum_saati") or "12:00", p.get("dogum_yeri") or "Ankara"
            )
            ozet = "   •   ".join(
                [f"{ad}: {harita[ad]['metin']}" for ad in ("Güneş", "Ay", "Yükselen", "Merkür", "Venüs", "Mars")]
            )
            self.ozet_lbl.setText(f"✦ {ozet}")
        except ValueError:
            pass

    def _kaydet(self):
        ad = self.ad_girdi.text().strip()
        tarih = self.tarih_girdi.text().strip()
        saat = self.saat_girdi.text().strip() or "12:00"
        sehir = self.sehir_combo.currentText().strip()
        if not ad or not tarih:
            self._mesaj("Ad ve doğum tarihi zorunludur.", hata=True)
            return

        if self.gunes_combo.currentText() == "Belirtilmedi":
            self._haritayi_hesapla()

        def temiz(c):
            return "" if c.currentText() == "Belirtilmedi" else c.currentText()

        self.vt.kozmik.profil_kaydet(
            ad=ad,
            dogum_tarihi=tarih,
            dogum_saati=saat,
            dogum_yeri=sehir,
            gunes_burcu=self.gunes_combo.currentText(),
            ay_burcu=self.ay_combo.currentText(),
            yukselen_burc=temiz(self.yukselen_combo),
            merkur_burcu=temiz(self.merkur_combo),
            venus_burcu=temiz(self.venus_combo),
            mars_burcu=temiz(self.mars_combo),
        )
        self._mesaj("✦ Doğum haritası profilin kaydedildi.")
        self.profil_guncellendi.emit()