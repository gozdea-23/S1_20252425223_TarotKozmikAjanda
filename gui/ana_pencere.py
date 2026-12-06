from PySide6.QtCore import Qt, Signal
from PySide6.QtWidgets import (
    QFrame,
    QHBoxLayout,
    QLabel,
    QPushButton,
    QStackedWidget,
    QVBoxLayout,
    QWidget,
)
from gui.kozmik_tuval import bugunun_ay_fazi
from gui.studyo_ekrani import StudyoEkrani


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
        s_duzen.addSpacing(14)

        # Sağ Sayfa Yığını
        self.yigin = QStackedWidget()
        self.studyo = StudyoEkrani(self.vt)
        self.yigin.addWidget(self.studyo)
        self.yigin.addWidget(self._yer_tutucu("Geçmiş Açılımlar & Kıyaslama", "Bir sonraki adımda (Adım 2B) buraya bağlanacak."))
        self.yigin.addWidget(self._yer_tutucu("78 Kart Kütüphanesi", "Bir sonraki adımda (Adım 2B) buraya bağlanacak."))
        self.yigin.addWidget(self._yer_tutucu("Kozmik Ajanda & Doğum Haritası", "Bir sonraki adımda (Adım 2B) buraya bağlanacak."))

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

        cikis_btn = QPushButton("Çıkış Yap")
        cikis_btn.setObjectName("MetinButon")
        cikis_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        cikis_btn.clicked.connect(self.cikis_istendi.emit)
        s_duzen.addWidget(cikis_btn)

        ana.addWidget(sol)
        ana.addWidget(self.yigin, stretch=1)
        self.sayfa_degistir(0)

    def _yer_tutucu(self, baslik, aciklama):
        w = QWidget()
        d = QVBoxLayout(w)
        d.setAlignment(Qt.AlignmentFlag.AlignCenter)
        b = QLabel(f"✦  {baslik}")
        b.setObjectName("BolumBaslik")
        b.setAlignment(Qt.AlignmentFlag.AlignCenter)
        a = QLabel(aciklama)
        a.setObjectName("AltBaslik")
        a.setAlignment(Qt.AlignmentFlag.AlignCenter)
        d.addWidget(b)
        d.addWidget(a)
        return w

    def sayfa_degistir(self, indeks):
        self.yigin.setCurrentIndex(indeks)
        for i, btn in self.menu_butonlari.items():
            btn.setProperty("aktif", "true" if i == indeks else "false")
            btn.style().unpolish(btn)
            btn.style().polish(btn)