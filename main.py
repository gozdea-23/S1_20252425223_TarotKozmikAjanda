import sys
from PySide6.QtWidgets import QApplication, QMainWindow
from veritabani import VeriTabani
from gui.stiller import QSS_TEMA
from gui.giris_ekrani import GirisEkrani
from gui.ana_pencere import AnaPencere


class UygulamaPenceresi(QMainWindow):
    def __init__(self, vt):
        super().__init__()
        self.vt = vt
        self.setWindowTitle("Arcana — Tarot & Kozmik Ajanda")
        self.resize(1220, 780)
        self.setMinimumSize(1020, 680)
        self._giris_goster()

    def _giris_goster(self):
        giris = GirisEkrani(self.vt)
        giris.giris_basarili.connect(self._studyo_goster)
        self.setCentralWidget(giris)

    def _studyo_goster(self, kullanici):
        ana = AnaPencere(self.vt, kullanici)
        ana.cikis_istendi.connect(self._giris_goster)
        self.setCentralWidget(ana)


def main():
    app = QApplication(sys.argv)
    app.setStyle("Fusion")
    app.setStyleSheet(QSS_TEMA)

    vt = VeriTabani()
    pencere = UygulamaPenceresi(vt)
    pencere.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()