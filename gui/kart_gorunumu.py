from PySide6.QtCore import Qt, Signal
from PySide6.QtWidgets import QFrame, QHBoxLayout, QLabel, QPushButton, QVBoxLayout

ELEMENT_RENK = {
    "Ateş": "#E8896B",
    "Su": "#74B9E8",
    "Hava": "#C5B0FF",
    "Toprak": "#86C284",
}


class KartGorunumu(QFrame):
    """Masaya açılan tek bir tarot kartını gösterir."""

    kaldirildi = Signal(int)

    def __init__(self, indeks, kayit):
        super().__init__()
        self.indeks = indeks
        kart = kayit["kart"]
        ters = kayit["ters_mi"]
        rol = kayit["kart_rolu"]

        self.setObjectName("TarotKartKutu")
        self.setProperty("rol", "ana" if rol == "Ana Kart" else "ek")
        self.setFixedSize(172, 186)

        duzen = QVBoxLayout(self)
        duzen.setContentsMargins(10, 8, 10, 10)
        duzen.setSpacing(4)

        ust = QHBoxLayout()
        poz_lbl = QLabel(f"{indeks + 1}. {kayit['pozisyon'][:15]}")
        poz_lbl.setStyleSheet("background: transparent; color: #9F90BD; font-size: 10px;")
        ust.addWidget(poz_lbl)
        ust.addStretch()

        sil_btn = QPushButton("×")
        sil_btn.setFixedSize(20, 20)
        sil_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        sil_btn.setStyleSheet(
            "background: transparent; color: #9F90BD; border: none; font-size: 14px;"
        )
        sil_btn.clicked.connect(lambda: self.kaldirildi.emit(self.indeks))
        ust.addWidget(sil_btn)
        duzen.addLayout(ust)

        el_renk = ELEMENT_RENK.get(kart["element"], "#DFC286")
        meta = QLabel(f"No.{kart['sayi']}  •  {kart['element']}")
        meta.setAlignment(Qt.AlignmentFlag.AlignCenter)
        meta.setStyleSheet(f"background: transparent; color: {el_renk}; font-size: 11px; font-weight: bold;")
        duzen.addWidget(meta)

        ad = QLabel(kart["ad"])
        ad.setAlignment(Qt.AlignmentFlag.AlignCenter)
        ad.setWordWrap(True)
        ad.setStyleSheet(
            "background: transparent; color: #F0D9A8; font-family: Georgia; font-size: 14px; font-weight: bold;"
        )
        duzen.addWidget(ad)

        yon_yazi = "↺ TERS" if ters else "✦ DÜZ"
        yon_renk = "#EA869A" if ters else "#7ED4AE"
        rol_ek = f" • {rol}" if rol != "Ana Kart" else ""
        yon = QLabel(f"{yon_yazi}{rol_ek}")
        yon.setAlignment(Qt.AlignmentFlag.AlignCenter)
        yon.setStyleSheet(f"background: transparent; color: {yon_renk}; font-size: 10px; font-weight: bold;")
        duzen.addWidget(yon)

        anlam_metin = kart["ters_anlam"] if ters else kart["duz_anlam"]
        anlam = QLabel(anlam_metin[:76] + "...")
        anlam.setAlignment(Qt.AlignmentFlag.AlignCenter)
        anlam.setWordWrap(True)
        anlam.setStyleSheet("background: transparent; color: #B4A5CE; font-size: 10px;")
        duzen.addWidget(anlam, stretch=1)