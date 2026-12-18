from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QComboBox,
    QDialog,
    QFrame,
    QHBoxLayout,
    QLabel,
    QScrollArea,
    QVBoxLayout,
    QWidget,
)


class TakvimPenceresi(QDialog):
    """Astroloji takvimi olayları ile tarot açılımlarını tek zaman çizelgesinde sunar."""

    def __init__(self, vt, parent=None):
        super().__init__(parent)
        self.vt = vt
        self.setWindowTitle("Kozmik Zaman Çizelgesi & Astroloji Takvimi")
        self.resize(650, 540)
        self._arayuz_kur()
        self._cizelgeyi_yukle("Tümü")

    def _arayuz_kur(self):
        ana = QVBoxLayout(self)
        ana.setContentsMargins(18, 16, 18, 16)
        ana.setSpacing(12)

        ust = QHBoxLayout()
        baslik = QLabel("✦  Astroloji Takvimi & Zaman Çizelgesi")
        baslik.setObjectName("BolumBaslik")
        ust.addWidget(baslik)
        ust.addStretch()

        self.filtre_combo = QComboBox()
        self.filtre_combo.addItems(["Tümü", "Astroloji", "Tarot"])
        self.filtre_combo.currentTextChanged.connect(self._cizelgeyi_yukle)
        ust.addWidget(self.filtre_combo)
        ana.addLayout(ust)

        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        self.icerik = QWidget()
        self.liste_duzen = QVBoxLayout(self.icerik)
        self.liste_duzen.setContentsMargins(2, 2, 6, 2)
        self.liste_duzen.setSpacing(8)
        scroll.setWidget(self.icerik)
        ana.addWidget(scroll, stretch=1)

    def _cizelgeyi_yukle(self, filtre):
        while self.liste_duzen.count():
            item = self.liste_duzen.takeAt(0)
            if item.widget():
                item.widget().deleteLater()

        ogeler = []
        if filtre in ("Tümü", "Astroloji"):
            for o in self.vt.kozmik.takvim_getir():
                ogeler.append({
                    "tarih": o["tarih"],
                    "tip": "Astroloji",
                    "rozet": f"{o['tur']} • {o['burc']}",
                    "baslik": o["baslik"],
                    "detay": o["aciklama"],
                })

        if filtre in ("Tümü", "Tarot"):
            for a in self.vt.acilim.hepsini_getir():
                ogeler.append({
                    "tarih": a["tarih"],
                    "tip": "Tarot",
                    "rozet": f"Tarot • #{a['konu_etiketi']} ({a['durum']})",
                    "baslik": a["baslik"],
                    "detay": a["soru"] or (a["genel_yorum"] or "")[:140],
                })

        ogeler.sort(key=lambda x: x["tarih"])

        for oge in ogeler:
            kutu = QFrame()
            kutu.setObjectName("KozmikKutu")
            kd = QVBoxLayout(kutu)
            kd.setContentsMargins(14, 10, 14, 10)
            kd.setSpacing(4)

            ust = QHBoxLayout()
            tarih_renk = "#DFC286" if oge["tip"] == "Astroloji" else "#A782FF"
            t_lbl = QLabel(oge["tarih"])
            t_lbl.setStyleSheet(f"background: transparent; color: {tarih_renk}; font-weight: bold; font-size: 12px;")
            ust.addWidget(t_lbl)
            ust.addStretch()

            r_lbl = QLabel(oge["rozet"])
            r_lbl.setStyleSheet("background: transparent; color: #9F90BD; font-size: 11px;")
            ust.addWidget(r_lbl)
            kd.addLayout(ust)

            b_lbl = QLabel(oge["baslik"])
            b_lbl.setStyleSheet("background: transparent; color: #F4EEFB; font-weight: bold; font-size: 14px;")
            kd.addWidget(b_lbl)

            if oge["detay"]:
                d_lbl = QLabel(oge["detay"])
                d_lbl.setWordWrap(True)
                d_lbl.setStyleSheet("background: transparent; color: #B4A5CE; font-size: 12px;")
                kd.addWidget(d_lbl)

            self.liste_duzen.addWidget(kutu)

        self.liste_duzen.addStretch()