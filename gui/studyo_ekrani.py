from datetime import date
import random
from PySide6.QtCore import Qt, Signal
from PySide6.QtWidgets import (
    QCheckBox,
    QComboBox,
    QFrame,
    QHBoxLayout,
    QLabel,
    QPushButton,
    QScrollArea,
    QVBoxLayout,
    QWidget,
)
from backend.astroloji_motoru import AstrolojiMotoru
from backend.kozmik_gunluk import KozmikGunluk
from backend.tarot_acilimi import TarotAcilimi
from backend.tarot_karti import TarotKarti
from backend.yorum_motoru import YorumMotoru
from gui.deste_tuvali import DesteTuvali
from gui.kart_gorunumu import KartGorunumu
from gui.studyo_paneller import FizikselSeciciPanel, KayitYorumPaneli


class StudyoEkrani(QWidget):
    """Dijital/Fiziksel deste, ritüel karıştırma masası ve açılım akışı yöneticisi."""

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

        bosalt_btn = QPushButton("Masayı Boşalt")
        bosalt_btn.setObjectName("IkincilButon")
        bosalt_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        bosalt_btn.clicked.connect(self._masayi_temizle)
        u_duzen.addWidget(bosalt_btn)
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

        # 2B. Fiziksel Deste Seçim Paneli
        self.fiziksel_panel = FizikselSeciciPanel(self.tum_kartlar)
        self.fiziksel_panel.kart_eklendi.connect(self._fiziksel_kart_ekle)
        self.fiziksel_panel.hide()
        ana.addWidget(self.fiziksel_panel)

        # 3. Açılan Kartlar Masası
        masa_scroll = QScrollArea()
        masa_scroll.setWidgetResizable(True)
        masa_scroll.setFixedHeight(206)
        masa_scroll.setVerticalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        masa_icerik = QWidget()
        self.masa_duzen = QHBoxLayout(masa_icerik)
        self.masa_duzen.setContentsMargins(4, 4, 4, 4)
        self.masa_duzen.setSpacing(10)
        masa_scroll.setWidget(masa_icerik)
        ana.addWidget(masa_scroll)

        # 4. Alt Kayıt & Yorum Paneli
        self.kayit_paneli = KayitYorumPaneli()
        self.kayit_paneli.yorum_istendi.connect(self._akis_yorumu_uret)
        self.kayit_paneli.kaydet_istendi.connect(self._acilimi_kaydet)
        ana.addWidget(self.kayit_paneli, stretch=1)

        # Sinyaller tüm bileşenler hazır olduktan sonra bağlanır
        self.mod_combo.currentTextChanged.connect(self._mod_degisti)
        self.sablon_combo.currentIndexChanged.connect(self._sablon_degisti)
        self._masayi_yenile()

    def _hedef_kart_sayisi(self):
        poz_str = self.sablon_combo.currentData() or "Odak"
        return len([p.strip() for p in poz_str.split(",") if p.strip()])

    def _ana_kart_sayisi(self):
        return sum(1 for k in self.secilen_kartlar if k["kart_rolu"] == "Ana Kart")

    def _mod_degisti(self, mod):
        dijital = mod == "Dijital Deste"
        self.dijital_kutu.setVisible(dijital)
        self.fiziksel_panel.setVisible(not dijital)

    def _sablon_degisti(self):
        self._masayi_temizle()
        self.durum_lbl.setText(f"✦ Yeni açılım hazır (0/{self._hedef_kart_sayisi()} kart) — Desteyi karıştır")

    def _durum_guncelle(self, metin):
        self.durum_lbl.setText(metin)

    def _limit_senkronize_et(self):
        ana, hedef = self._ana_kart_sayisi(), self._hedef_kart_sayisi()
        doldu = ana >= hedef
        self.tuval.secim_durumu_ayarla(not doldu)
        if doldu:
            self.durum_lbl.setText(
                f"✦ {ana}/{hedef} ana kart tamamlandı! Jumper/Açıklayıcı ekleyebilir veya kaydedebilirsin."
            )
        elif self.tuval.mod == "yelpaze":
            self.durum_lbl.setText(f"✦ Kart seçimi ({ana}/{hedef}) — Masadan {hedef - ana} kart daha seçebilirsin")

    def _karistir_veya_durdur(self):
        if self.tuval.mod == "karistiriliyor":
            self.tuval.durdur_ve_yay()
            self.karistir_btn.setText("✦  Tekrar Karıştır")
            self._limit_senkronize_et()
        else:
            if self._ana_kart_sayisi() >= self._hedef_kart_sayisi():
                self._masayi_temizle()
            self.tuval.karistirmayi_baslat()
            self.karistir_btn.setText("✦  Durdur ve Kartları Yay")

    def _siradaki_pozisyon(self):
        poz_str = self.sablon_combo.currentData() or "Odak"
        pozlar = [p.strip() for p in poz_str.split(",") if p.strip()]
        ana = self._ana_kart_sayisi()
        return (pozlar[ana], "Ana Kart") if ana < len(pozlar) else (None, None)

    def _rastgele_kart_al(self):
        secili = {k["kart"]["kart_id"] for k in self.secilen_kartlar}
        havuz = [k for k in self.tum_kartlar if k["kart_id"] not in secili]
        if not havuz:
            return None
        return random.choice(havuz), (self.ters_check.isChecked() and random.random() < 0.30)

    def _yelpazeden_kart_ekle(self):
        poz, rol = self._siradaki_pozisyon()
        if not poz:
            self._limit_senkronize_et()
            return
        sonuc = self._rastgele_kart_al()
        if sonuc:
            kart, ters = sonuc
            self.secilen_kartlar.append({"kart": kart, "pozisyon": poz, "ters_mi": ters, "kart_rolu": rol})
            self._masayi_yenile()

    def _ek_kart_cek(self, rol):
        sonuc = self._rastgele_kart_al()
        if sonuc:
            kart, ters = sonuc
            self.secilen_kartlar.append({"kart": kart, "pozisyon": f"{rol} Kart", "ters_mi": ters, "kart_rolu": rol})
            self._masayi_yenile()

    def _fiziksel_kart_ekle(self, veri):
        if any(k["kart"]["kart_id"] == veri["kart"]["kart_id"] for k in self.secilen_kartlar):
            self.kayit_paneli.bildirim_goster("Bu kart masada zaten mevcut.")
            return
        rol, ozel_poz = veri["rol"], veri["ozel_poz"]
        if rol == "Ana Kart":
            oto_poz, _ = self._siradaki_pozisyon()
            if not oto_poz:
                self.kayit_paneli.bildirim_goster(
                    f"Bu açılım en fazla {self._hedef_kart_sayisi()} ana kart alır. Ek kart için Jumper veya Açıklayıcı seç."
                )
                return
            poz = ozel_poz or oto_poz
        else:
            poz = ozel_poz or f"{rol} Kart"

        self.secilen_kartlar.append(
            {"kart": veri["kart"], "pozisyon": poz, "ters_mi": veri["ters_mi"], "kart_rolu": rol}
        )
        self.fiziksel_panel.pozisyonu_temizle()
        self.kayit_paneli.bildirim_goster("")
        self._masayi_yenile()

    def _masayi_yenile(self):
        while self.masa_duzen.count():
            item = self.masa_duzen.takeAt(0)
            if item is not None:
                widget = item.widget()
                if widget is not None:
                    widget.deleteLater()

        if not self.secilen_kartlar:
            bos = QLabel("✦  Seçtiğin tarot kartları burada açılacak.")
            bos.setAlignment(Qt.AlignmentFlag.AlignCenter)
            bos.setStyleSheet("background: transparent; color: #8D7FA8; font-family: Georgia; font-size: 14px;")
            self.masa_duzen.addWidget(bos, stretch=1)
        else:
            for i, kayit in enumerate(self.secilen_kartlar):
                w = KartGorunumu(i, kayit)
                w.kaldirildi.connect(self._kart_kaldir)
                self.masa_duzen.addWidget(w)
            self.masa_duzen.addStretch()
        self._limit_senkronize_et()

    def _kart_kaldir(self, indeks):
        if 0 <= indeks < len(self.secilen_kartlar):
            self.secilen_kartlar.pop(indeks)
            self._masayi_yenile()

    def _akis_yorumu_uret(self):
        if not self.secilen_kartlar:
            self.kayit_paneli.bildirim_goster("Önce masaya kart eklemelisin.")
            return

        veri = self.kayit_paneli.verileri_al()
        bugun = date.today().isoformat()
        baslik = veri["baslik"] or f"{self.sablon_combo.currentText()} ({bugun})"

        acilim = TarotAcilimi(
            kayit_id=None,
            tarih=bugun,
            baslik=baslik,
            konu_etiketi=veri["etiket"],
            acilim_turu=self.sablon_combo.currentText(),
            soru=veri["soru"],
        )
        for k in self.secilen_kartlar:
            kart_nesne = TarotKarti.sozlukten_olustur(k["kart"])
            acilim.kart_ekle(kart_nesne, k["pozisyon"], k["ters_mi"], k["kart_rolu"])

        natal = None
        p = self.vt.kozmik.profil_getir()
        if p and p.get("dogum_tarihi"):
            try:
                natal = AstrolojiMotoru.harita_hesapla(
                    p["dogum_tarihi"], p.get("dogum_saati") or "12:00", p.get("dogum_yeri") or "Ankara"
                )
            except ValueError:
                natal = None

        ajanda_satir = (
            self.vt.kozmik.ajanda_getir_tarih(bugun)
            if hasattr(self.vt.kozmik, "ajanda_getir_tarih")
            else next((a for a in self.vt.kozmik.ajandalari_getir() if a["tarih"] == bugun), None)
        )
        gunluk = KozmikGunluk.sozlukten_olustur(ajanda_satir) if ajanda_satir else None

        sentez = YorumMotoru.sentez_olustur(acilim, natal_harita=natal, kozmik_gunluk=gunluk)
        self.kayit_paneli.yorum_yaz(sentez)
        self.kayit_paneli.bildirim_goster("✦ 6 katmanlı kozmik sentez yorumu oluşturuldu.")

    def _acilimi_kaydet(self):
        if not self.secilen_kartlar:
            self.kayit_paneli.bildirim_goster("Kaydetmek için en az bir kart seçmelisin.")
            return

        veri = self.kayit_paneli.verileri_al()
        bugun = date.today().isoformat()
        baslik = veri["baslik"] or f"{self.sablon_combo.currentText()} ({bugun})"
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
            konu_etiketi=veri["etiket"],
            acilim_turu=self.sablon_combo.currentText(),
            deste_id=self.deste_combo.currentData(),
            soru=veri["soru"],
            genel_yorum=veri["yorum"],
            durum="Beklemede",
            kart_kayitlari=kart_kayitlari,
        )
        self._masayi_temizle()
        self.kayit_paneli.bildirim_goster("✦ Açılım kaydedildi!")
        self.acilim_kaydedildi.emit()

    def _masayi_temizle(self):
        self.secilen_kartlar.clear()
        self.kayit_paneli.temizle()
        self.karistir_btn.setText("✦  Desteyi Karıştır")
        self.tuval.sifirla()
        self._masayi_yenile()

    def secenekleri_yenile(self):
        """Yeni eklenen/silinen deste ve şablonları stüdyo kutularına anında yansıtır."""
        self.desteler = self.vt.tarot.desteleri_getir()
        self.sablonlar = self.vt.tarot.sablonlari_getir()

        self.deste_combo.blockSignals(True)
        self.deste_combo.clear()
        for d in self.desteler:
            self.deste_combo.addItem(d["ad"], d["deste_id"])
        self.deste_combo.blockSignals(False)

        self.sablon_combo.blockSignals(True)
        self.sablon_combo.clear()
        for s in self.sablonlar:
            self.sablon_combo.addItem(s["ad"], s["pozisyonlar"])
        self.sablon_combo.blockSignals(False)
        self._limit_senkronize_et()