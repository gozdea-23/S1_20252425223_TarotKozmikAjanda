from PySide6.QtCore import Qt, Signal
from PySide6.QtWidgets import (
    QApplication,
    QComboBox,
    QFrame,
    QHBoxLayout,
    QLabel,
    QPushButton,
    QStackedWidget,
    QVBoxLayout,
    QWidget,
)
from gui.stiller import TEMALAR, tema_qss_olustur
from gui.kozmik_tuval import bugunun_ay_fazi
from gui.studyo_ekrani import StudyoEkrani
from gui.gecmis_ekrani import GecmisEkrani
from gui.kutuphane_ekrani import KutuphaneEkrani
from gui.ajanda_ekrani import AjandaEkrani
from gui.takvim_penceresi import TakvimPenceresi
from gui.ozel_yonetim_penceresi import OzelYonetimPenceresi


class AnaPencere(QWidget):
    """Oturum açıldıktan sonraki ana kozmik çalışma alanı."""

    cikis_istendi = Signal()

    def __init__(self, vt, kullanici):
        super().__init__()
        self.vt = vt
        self.kullanici = kullanici
        self.menu_butonlari = {}
        self._arayuz_kur()

    def _arayuz_kur(self):
        ana = QHBoxLayout(self)
        ana.setContentsMargins(0, 0, 0, 0)
        ana.setSpacing(0)

        # Sol Kozmik Menü
        sol = QFrame()
        sol.setObjectName("YanMenu")
        sol.setFixedWidth(232)
        s_duzen = QVBoxLayout(sol)
        s_duzen.setContentsMargins(16, 26, 16, 20)
        s_duzen.setSpacing(6)

        marka = QLabel("ARCANA")
        marka.setObjectName("MarkaBaslik")
        marka.setStyleSheet("font-size: 22px; letter-spacing: 3px;")
        s_duzen.addWidget(marka)

        _, faz_adi, tarih_metni = bugunun_ay_fazi()
        kullanici_kart = QFrame()
        kullanici_kart.setObjectName("KozmikKutu")
        k_duzen = QVBoxLayout(kullanici_kart)
        k_duzen.setContentsMargins(12, 10, 12, 10)
        k_duzen.setSpacing(2)

        ad_lbl = QLabel(f"✦  {self.kullanici['kullanici_adi']}")
        ad_lbl.setStyleSheet("background: transparent; color: #DFC286; font-weight: bold;")
        k_duzen.addWidget(ad_lbl)

        faz_lbl = QLabel(f"☾ {faz_adi}\n{tarih_metni}")
        faz_lbl.setStyleSheet("background: transparent; color: #9F90BD; font-size: 11px;")
        k_duzen.addWidget(faz_lbl)

        s_duzen.addSpacing(8)
        s_duzen.addWidget(kullanici_kart)
        s_duzen.addSpacing(12)

        # Sağ Sayfa Yığını
        self.yigin = QStackedWidget()
        self.studyo = StudyoEkrani(self.vt)
        self.gecmis = GecmisEkrani(self.vt)
        self.kutuphane = KutuphaneEkrani(self.vt)
        self.ajanda = AjandaEkrani(self.vt)
        self.studyo.acilim_kaydedildi.connect(self.gecmis.listeyi_yenile)

        self.yigin.addWidget(self.studyo)
        self.yigin.addWidget(self.gecmis)
        self.yigin.addWidget(self.kutuphane)
        self.yigin.addWidget(self.ajanda)

        menuler = [
            (0, "✦   Tarot Stüdyosu"),
            (1, "◈   Geçmiş Açılımlar"),
            (2, "❖   Kart Kütüphanesi"),
            (3, "☾   Kozmik Ajanda"),
        ]
        for idx, etiket in menuler:
            btn = QPushButton(etiket)
            btn.setObjectName("MenuButon")
            btn.setCursor(Qt.CursorShape.PointingHandCursor)
            btn.clicked.connect(lambda _c=False, i=idx: self.sayfa_degistir(i))
            s_duzen.addWidget(btn)
            self.menu_butonlari[idx] = btn

        s_duzen.addStretch()

        # Göz Dostu Tema Seçici
        tema_lbl = QLabel("Tema")
        tema_lbl.setObjectName("AltBaslik")
        tema_lbl.setStyleSheet("font-size: 11px; padding-left: 4px;")
        s_duzen.addWidget(tema_lbl)

        self.tema_combo = QComboBox()
        self.tema_combo.addItems(list(TEMALAR.keys()))
        self.tema_combo.currentTextChanged.connect(self._tema_degistir)
        s_duzen.addWidget(self.tema_combo)
        s_duzen.addSpacing(6)

        yonetim_btn = QPushButton("❖  Deste & Şablonlar")
        yonetim_btn.setObjectName("IkincilButon")
        yonetim_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        yonetim_btn.clicked.connect(self._yonetim_ac)
        s_duzen.addWidget(yonetim_btn)

        takvim_btn = QPushButton("◷  Astroloji Takvimi")
        takvim_btn.setObjectName("IkincilButon")
        takvim_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        takvim_btn.clicked.connect(self._takvim_ac)
        s_duzen.addWidget(takvim_btn)

        cikis_btn = QPushButton("Çıkış Yap")
        cikis_btn.setObjectName("MetinButon")
        cikis_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        cikis_btn.clicked.connect(self.cikis_istendi.emit)
        s_duzen.addWidget(cikis_btn)

        ana.addWidget(sol)
        ana.addWidget(self.yigin, stretch=1)
        self.sayfa_degistir(0)

    def sayfa_degistir(self, indeks):
        self.yigin.setCurrentIndex(indeks)
        for i, btn in self.menu_butonlari.items():
            btn.setProperty("aktif", "true" if i == indeks else "false")
            btn.style().unpolish(btn)
            btn.style().polish(btn)
        if indeks == 1:
            self.gecmis.listeyi_yenile()
        elif indeks == 3:
            self.ajanda.listeyi_yenile()

    def _tema_degistir(self, tema_adi):
        app = QApplication.instance()
        if app:
            app.setStyleSheet(tema_qss_olustur(tema_adi))

    def _yonetim_ac(self):
        pencere = OzelYonetimPenceresi(self.vt, self)
        pencere.degisiklik_yapildi.connect(self.studyo.secenekleri_yenile)
        pencere.exec()

    def _takvim_ac(self):
        pencere = TakvimPenceresi(self.vt, self)
        pencere.exec()