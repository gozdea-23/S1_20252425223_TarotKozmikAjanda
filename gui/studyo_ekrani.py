from datetime import date
import random
from PySide6.QtCore import Qt, Signal
from PySide6.QtWidgets import (
    QCheckBox,
    QComboBox,
    QFrame,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QPushButton,
    QScrollArea,
    QTextEdit,
    QVBoxLayout,
    QWidget,
)
from gui.deste_tuvali import DesteTuvali
from gui.kart_gorunumu import KartGorunumu


class StudyoEkrani(QWidget):
    """Dijital/Fiziksel deste, uzun ritüelli karıştırma ve açılım kayıt stüdyosu."""

    acilim_kaydedildi = Signal()

    def __init__(self, vt):
        super().__init__()
        self.vt = vt
        self.tum_kartlar = self.vt.tarot.kartlari_getir()
        self.desteler = self.vt.tarot.desteleri_getir()
        self.sablonlar = self.vt.tarot.sablonlari_getir()
        self.secilen_kartlar = []
        self._arayuz_kur()

    def _arayuz_kur(self):
        ana = QVBoxLayout(self)
        ana.setContentsMargins(24, 18, 24, 18)
        ana.setSpacing(12)

        # 1. Üst Ayar Barı
        ust = QFrame()
        ust.setObjectName("KozmikKutu")
        u_duzen = QHBoxLayout(ust)
        u_duzen.setContentsMargins(14, 10, 14, 10)
        u_duzen.setSpacing(10)

        self.mod_combo = QComboBox()
        self.mod_combo.addItems(["Dijital Deste", "Fiziksel Deste"])
        self.mod_combo.currentTextChanged.connect(self._mod_degisti)
        u_duzen.addWidget(self.mod_combo)

        self.deste_combo = QComboBox()
        for d in self.desteler:
            self.deste_combo.addItem(d["ad"], d["deste_id"])
        u_duzen.addWidget(self.deste_combo, stretch=1)

        self.sablon_combo = QComboBox()
        for s in self.sablonlar:
            self.sablon_combo.addItem(s["ad"], s["pozisyonlar"])
        if self.sablon_combo.count() > 1:
            self.sablon_combo.setCurrentIndex(1)
        u_duzen.addWidget(self.sablon_combo, stretch=1)

        self.ters_check = QCheckBox("Ters Kart")
        self.ters_check.setChecked(True)
        u_duzen.addWidget(self.ters_check)
        ana.addWidget(ust)

        # 2A. Dijital Karıştırma Alanı
        self.dijital_kutu = QWidget()
        d_duzen = QVBoxLayout(self.dijital_kutu)
        d_duzen.setContentsMargins(0, 0, 0, 0)
        d_duzen.setSpacing(8)

        self.tuval = DesteTuvali()
        self.tuval.kart_secildi.connect(self._yelpazeden_kart_ekle)
        self.tuval.durum_degisti.connect(self._durum_guncelle)
        d_duzen.addWidget(self.tuval)

        kontrol = QHBoxLayout()
        self.durum_lbl = QLabel("✦ Başlamak için desteyi karıştır")
        self.durum_lbl.setStyleSheet("background: transparent; color: #DFC286; font-size: 12px;")
        kontrol.addWidget(self.durum_lbl)
        kontrol.addStretch()

        self.karistir_btn = QPushButton("✦  Desteyi Karıştır")
        self.karistir_btn.setObjectName("AnaButon")
        self.karistir_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        self.karistir_btn.clicked.connect(self._karistir_veya_durdur)
        kontrol.addWidget(self.karistir_btn)

        for metin, rol in [("Jumper +", "Jumper"), ("Açıklayıcı +", "Açıklayıcı")]:
            b = QPushButton(metin)
            b.setObjectName("IkincilButon")
            b.setCursor(Qt.CursorShape.PointingHandCursor)
            b.clicked.connect(lambda _c=False, r=rol: self._ek_kart_cek(r))
            kontrol.addWidget(b)

        d_duzen.addLayout(kontrol)
        ana.addWidget(self.dijital_kutu)

        # 2B. Fiziksel Deste Seçim Barı (başta gizli)
        self.fiziksel_kutu = QFrame()
        self.fiziksel_kutu.setObjectName("KozmikKutu")
        f_duzen = QHBoxLayout(self.fiziksel_kutu)
        f_duzen.setContentsMargins(14, 14, 14, 14)
        f_duzen.setSpacing(10)

        self.fiz_kart_combo = QComboBox()
        for k in self.tum_kartlar:
            self.fiz_kart_combo.addItem(f"{k['kart_id']:02d} • {k['ad']}", k)
        f_duzen.addWidget(self.fiz_kart_combo, stretch=2)

        self.fiz_rol_combo = QComboBox()
        self.fiz_rol_combo.addItems(["Ana Kart", "Jumper", "Açıklayıcı"])
        f_duzen.addWidget(self.fiz_rol_combo)

        self.fiz_poz_girdi = QLineEdit()
        self.fiz_poz_girdi.setPlaceholderText("Pozisyon (boşsa otomatik)")
        f_duzen.addWidget(self.fiz_poz_girdi, stretch=1)

        self.fiz_ters_check = QCheckBox("Ters")
        f_duzen.addWidget(self.fiz_ters_check)

        fiz_ekle = QPushButton("Masaya Ekle +")
        fiz_ekle.setObjectName("AnaButon")
        fiz_ekle.clicked.connect(self._fiziksel_kart_ekle)
        f_duzen.addWidget(fiz_ekle)
        self.fiziksel_kutu.hide()
        ana.addWidget(self.fiziksel_kutu)

        # 3. Açılan Kartlar Masası
        self.masa_scroll = QScrollArea()
        self.masa_scroll.setWidgetResizable(True)
        self.masa_scroll.setFixedHeight(206)
        self.masa_scroll.setVerticalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        self.masa_icerik = QWidget()
        self.masa_duzen = QHBoxLayout(self.masa_icerik)
        self.masa_duzen.setContentsMargins(4, 4, 4, 4)
        self.masa_duzen.setSpacing(10)
        self.masa_scroll.setWidget(self.masa_icerik)
        ana.addWidget(self.masa_scroll)

        # 4. Kayıt & Akış Yorumu Paneli
        alt = QFrame()
        alt.setObjectName("KozmikKutu")
        a_duzen = QVBoxLayout(alt)
        a_duzen.setContentsMargins(14, 12, 14, 12)
        a_duzen.setSpacing(8)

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
        a_duzen.addLayout(satir1)

        self.yorum_alani = QTextEdit()
        self.yorum_alani.setPlaceholderText("Otomatik akış yorumunu üret veya kendi sezgisel notunu yaz...")
        self.yorum_alani.setMinimumHeight(92)
        a_duzen.addWidget(self.yorum_alani)

        alt_btn = QHBoxLayout()
        self.bildirim_lbl = QLabel("")
        self.bildirim_lbl.setObjectName("BasariMesaj")
        alt_btn.addWidget(self.bildirim_lbl)
        alt_btn.addStretch()

        temizle_btn = QPushButton("Masayı Temizle")
        temizle_btn.setObjectName("MetinButon")
        temizle_btn.clicked.connect(self._masayi_temizle)
        alt_btn.addWidget(temizle_btn)

        yorum_btn = QPushButton("✦ Akış Yorumu Üret")
        yorum_btn.setObjectName("IkincilButon")
        yorum_btn.clicked.connect(self._akis_yorumu_uret)
        alt_btn.addWidget(yorum_btn)

        kaydet_btn = QPushButton("✦ Açılımı Kaydet")
        kaydet_btn.setObjectName("AnaButon")
        kaydet_btn.clicked.connect(self._acilimi_kaydet)
        alt_btn.addWidget(kaydet_btn)
        a_duzen.addLayout(alt_btn)

        ana.addWidget(alt, stretch=1)
        self._masayi_yenile()

    def _mod_degisti(self, mod):
        dijital = mod == "Dijital Deste"
        self.dijital_kutu.setVisible(dijital)
        self.fiziksel_kutu.setVisible(not dijital)

    def _durum_guncelle(self, metin):
        self.durum_lbl.setText(metin)

    def _karistir_veya_durdur(self):
        if self.tuval.mod == "karistiriliyor":
            self.tuval.durdur_ve_yay()
            self.karistir_btn.setText("✦  Tekrar Karıştır")
        else:
            self.tuval.karistirmayi_baslat()
            self.karistir_btn.setText("✦  Durdur ve Kartları Yay")

    def _siradaki_pozisyon(self):
        poz_str = self.sablon_combo.currentData() or "Odak"
        pozlar = [p.strip() for p in poz_str.split(",") if p.strip()]
        ana_sayisi = sum(1 for k in self.secilen_kartlar if k["kart_rolu"] == "Ana Kart")
        if ana_sayisi < len(pozlar):
            return pozlar[ana_sayisi], "Ana Kart"
        return f"Ek Kart {len(self.secilen_kartlar) + 1}", "Açıklayıcı"

    def _rastgele_kart_al(self):
        secili_idler = {k["kart"]["kart_id"] for k in self.secilen_kartlar}
        havuz = [k for k in self.tum_kartlar if k["kart_id"] not in secili_idler]
        if not havuz:
            return None
        ters = self.ters_check.isChecked() and random.random() < 0.30
        return random.choice(havuz), ters

    def _yelpazeden_kart_ekle(self):
        sonuc = self._rastgele_kart_al()
        if not sonuc:
            return
        kart, ters = sonuc
        poz, rol = self._siradaki_pozisyon()
        self.secilen_kartlar.append({"kart": kart, "pozisyon": poz, "ters_mi": ters, "kart_rolu": rol})
        self._masayi_yenile()

    def _ek_kart_cek(self, rol):
        sonuc = self._rastgele_kart_al()
        if not sonuc:
            return
        kart, ters = sonuc
        self.secilen_kartlar.append({"kart": kart, "pozisyon": f"{rol} Kart", "ters_mi": ters, "kart_rolu": rol})
        self._masayi_yenile()

    def _fiziksel_kart_ekle(self):
        kart = self.fiz_kart_combo.currentData()
        rol = self.fiz_rol_combo.currentText()
        ozel_poz = self.fiz_poz_girdi.text().strip()
        oto_poz, _ = self._siradaki_pozisyon()
        poz = ozel_poz if ozel_poz else (oto_poz if rol == "Ana Kart" else f"{rol} Kart")
        self.secilen_kartlar.append(
            {"kart": kart, "pozisyon": poz, "ters_mi": self.fiz_ters_check.isChecked(), "kart_rolu": rol}
        )
        self.fiz_poz_girdi.clear()
        self._masayi_yenile()

    def _masayi_yenile(self):
        while self.masa_duzen.count():
            item = self.masa_duzen.takeAt(0)
            if item.widget():
                item.widget().deleteLater()

        if not self.secilen_kartlar:
            bos = QLabel("✦  Seçtiğin tarot kartları burada açılacak.")
            bos.setAlignment(Qt.AlignmentFlag.AlignCenter)
            bos.setStyleSheet("background: transparent; color: #8D7FA8; font-family: Georgia; font-size: 14px;")
            self.masa_duzen.addWidget(bos, stretch=1)
            return

        for i, kayit in enumerate(self.secilen_kartlar):
            widget = KartGorunumu(i, kayit)
            widget.kaldirildi.connect(self._kart_kaldir)
            self.masa_duzen.addWidget(widget)
        self.masa_duzen.addStretch()

    def _kart_kaldir(self, indeks):
        if 0 <= indeks < len(self.secilen_kartlar):
            self.secilen_kartlar.pop(indeks)
            self._masayi_yenile()

    def _akis_yorumu_uret(self):
        if not self.secilen_kartlar:
            self.bildirim_lbl.setText("Önce masaya kart eklemelisin.")
            return

        sayilar = " → ".join(str(k["kart"]["sayi"]) for k in self.secilen_kartlar)
        elem_sayac = {}
        enerji_yonleri = []
        for k in self.secilen_kartlar:
            el = k["kart"]["element"]
            elem_sayac[el] = elem_sayac.get(el, 0) + 1
            enerji_yonleri.append(k["kart"]["enerji_yonu"])
        baskin = max(elem_sayac, key=elem_sayac.get)

        satirlar = [
            f"✦ Numeroloji Akışı: {sayilar}  |  Baskın Element: {baskin}",
            f"✦ Enerji Hareketi: {' → '.join(enerji_yonleri)}",
            "",
        ]
        for k in self.secilen_kartlar:
            kart = k["kart"]
            yon = "Ters" if k["ters_mi"] else "Düz"
            anlam = kart["ters_anlam"] if k["ters_mi"] else kart["duz_anlam"]
            satirlar.append(f"• {k['pozisyon']} ({kart['ad']} - {yon}): {anlam}")

        self.yorum_alani.setPlainText("\n".join(satirlar))
        self.bildirim_lbl.setText("✦ Akış yorumu hazır.")

    def _acilimi_kaydet(self):
        if not self.secilen_kartlar:
            self.bildirim_lbl.setText("Kaydetmek için en az bir kart seçmelisin.")
            return

        bugun = date.today().isoformat()
        baslik = self.baslik_girdi.text().strip() or f"{self.sablon_combo.currentText()} ({bugun})"
        kart_kayitlari = [
            {
                "kart_id": k["kart"]["kart_id"],
                "sira": i + 1,
                "pozisyon": k["pozisyon"],
                "ters_mi": 1 if k["ters_mi"] else 0,
                "kart_rolu": k["kart_rolu"],
            }
            for i, k in enumerate(self.secilen_kartlar)
        ]

        self.vt.acilim.ekle(
            tarih=bugun,
            baslik=baslik,
            konu_etiketi=self.etiket_combo.currentText(),
            acilim_turu=self.sablon_combo.currentText(),
            deste_id=self.deste_combo.currentData(),
            soru=self.soru_girdi.text().strip(),
            genel_yorum=self.yorum_alani.toPlainText().strip(),
            durum="Beklemede",
            kart_kayitlari=kart_kayitlari,
        )
        self._masayi_temizle()
        self.bildirim_lbl.setText("✦ Açılım kaydedildi!")
        self.acilim_kaydedildi.emit()

    def _masayi_temizle(self):
        self.secilen_kartlar.clear()
        self.baslik_girdi.clear()
        self.soru_girdi.clear()
        self.yorum_alani.clear()
        self.karistir_btn.setText("✦  Desteyi Karıştır")
        self.tuval.sifirla()
        self._masayi_yenile()