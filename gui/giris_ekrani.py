from PySide6.QtCore import Qt, Signal
from PySide6.QtWidgets import (
    QFrame,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QPushButton,
    QVBoxLayout,
    QWidget,
)
from gui.kozmik_tuval import KozmikTuval


class GirisEkrani(QWidget):
    """Sol kozmik Ay fazı sahnesi + sağ ferah kullanıcı adı/parola giriş ekranı."""

    giris_basarili = Signal(dict)

    def __init__(self, vt):
        super().__init__()
        self.vt = vt
        self.kayit_modu = False
        self._arayuz_kur()

    def _arayuz_kur(self):
        ana = QHBoxLayout(self)
        ana.setContentsMargins(0, 0, 0, 0)
        ana.setSpacing(0)

        # Sol: Atmosferik yıldızlı gökyüzü & günün Ay fazı
        self.tuval = KozmikTuval()
        ana.addWidget(self.tuval, stretch=11)

        # Sağ: Ferah giriş / kayıt alanı
        sag = QFrame()
        sag.setObjectName("GirisSagPanel")
        sag_duzen = QVBoxLayout(sag)
        sag_duzen.setAlignment(Qt.AlignmentFlag.AlignCenter)
        sag_duzen.setContentsMargins(52, 40, 52, 40)

        form = QWidget()
        form.setStyleSheet("background: transparent;")
        form.setMaximumWidth(340)
        ic = QVBoxLayout(form)
        ic.setSpacing(12)

        baslik = QLabel("ARCANA")
        baslik.setObjectName("MarkaBaslik")
        ic.addWidget(baslik)

        self.alt_baslik = QLabel("Tarot Günlüğü & Kozmik Ajanda")
        self.alt_baslik.setObjectName("AltBaslik")
        ic.addWidget(self.alt_baslik)
        ic.addSpacing(22)

        ic.addWidget(self._etiket("Kullanıcı Adı"))
        self.kullanici_girdi = QLineEdit()
        self.kullanici_girdi.setPlaceholderText("Kullanıcı adını gir")
        ic.addWidget(self.kullanici_girdi)

        ic.addWidget(self._etiket("Parola"))
        self.parola_girdi = QLineEdit()
        self.parola_girdi.setPlaceholderText("En az 6 karakter")
        self.parola_girdi.setEchoMode(QLineEdit.EchoMode.Password)
        self.parola_girdi.returnPressed.connect(self._islem_yap)
        ic.addWidget(self.parola_girdi)

        self.tekrar_etiket = self._etiket("Parola Tekrar")
        self.tekrar_girdi = QLineEdit()
        self.tekrar_girdi.setPlaceholderText("Parolanı tekrar gir")
        self.tekrar_girdi.setEchoMode(QLineEdit.EchoMode.Password)
        self.tekrar_girdi.returnPressed.connect(self._islem_yap)
        ic.addWidget(self.tekrar_etiket)
        ic.addWidget(self.tekrar_girdi)
        self.tekrar_etiket.hide()
        self.tekrar_girdi.hide()

        self.mesaj_etiket = QLabel("")
        self.mesaj_etiket.setObjectName("HataMesaj")
        self.mesaj_etiket.setWordWrap(True)
        ic.addWidget(self.mesaj_etiket)

        ic.addSpacing(6)
        self.ana_btn = QPushButton("✦  Stüdyoya Gir")
        self.ana_btn.setObjectName("AnaButon")
        self.ana_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        self.ana_btn.clicked.connect(self._islem_yap)
        ic.addWidget(self.ana_btn)

        self.gecis_btn = QPushButton("Hesabın yok mu? Kayıt Ol")
        self.gecis_btn.setObjectName("MetinButon")
        self.gecis_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        self.gecis_btn.clicked.connect(self._mod_degistir)
        ic.addWidget(self.gecis_btn)

        sag_duzen.addWidget(form)
        ana.addWidget(sag, stretch=9)

    def _etiket(self, metin):
        lbl = QLabel(metin)
        lbl.setObjectName("AlanEtiket")
        return lbl

    def _mod_degistir(self):
        self.kayit_modu = not self.kayit_modu
        self.mesaj_etiket.setText("")
        self.tekrar_etiket.setVisible(self.kayit_modu)
        self.tekrar_girdi.setVisible(self.kayit_modu)

        if self.kayit_modu:
            self.alt_baslik.setText("Kişisel kozmik defterini oluştur")
            self.ana_btn.setText("✦  Kayıt Ol")
            self.gecis_btn.setText("Zaten hesabın var mı? Giriş Yap")
        else:
            self.alt_baslik.setText("Tarot Günlüğü & Kozmik Ajanda")
            self.ana_btn.setText("✦  Stüdyoya Gir")
            self.gecis_btn.setText("Hesabın yok mu? Kayıt Ol")

    def _mesaj_goster(self, metin, basari=False):
        self.mesaj_etiket.setObjectName("BasariMesaj" if basari else "HataMesaj")
        self.mesaj_etiket.style().unpolish(self.mesaj_etiket)
        self.mesaj_etiket.style().polish(self.mesaj_etiket)
        self.mesaj_etiket.setText(metin)

    def _islem_yap(self):
        ad = self.kullanici_girdi.text().strip()
        parola = self.parola_girdi.text()

        if self.kayit_modu:
            if parola != self.tekrar_girdi.text():
                self._mesaj_goster("Parolalar eşleşmiyor.")
                return
            try:
                self.vt.kullanici.kayit_ol(ad, parola)
            except ValueError as hata:
                self._mesaj_goster(str(hata))
                return
            self._mod_degistir()
            self.parola_girdi.clear()
            self.tekrar_girdi.clear()
            self._mesaj_goster("Hesap oluşturuldu, şimdi giriş yapabilirsin.", basari=True)
            return

        kullanici = self.vt.kullanici.giris_yap(ad, parola)
        if not kullanici:
            self._mesaj_goster("Kullanıcı adı veya parola hatalı.")
            return
        self.giris_basarili.emit(kullanici)