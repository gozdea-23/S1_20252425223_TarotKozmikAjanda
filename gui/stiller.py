TEMALAR = {
    "Kozmik Mor": {
        "arka": "#0A0714", "panel": "#100B1E", "kutu": "#161029",
        "girdi": "#18112B", "girdi_odak": "#1E1636", "kenar": "#2E224A",
        "vurgu1": "#6A44CF", "vurgu2": "#9568FF", "vurgu_kenar": "#B592FF",
        "vurgu_h1": "#7952E0", "vurgu_h2": "#A87FFF",
        "altin": "#DFC286", "metin": "#F2ECF9", "ikincil": "#A496BD",
        "secili_bg": "#241845", "hover_bg": "#1A1230",
    },
    "Obsidyen & Altın": {
        "arka": "#0D0D10", "panel": "#131317", "kutu": "#19191F",
        "girdi": "#1E1E25", "girdi_odak": "#25252E", "kenar": "#2E2E38",
        "vurgu1": "#9E7E43", "vurgu2": "#C4A362", "vurgu_kenar": "#DFC286",
        "vurgu_h1": "#B08E4E", "vurgu_h2": "#D6B574",
        "altin": "#DFC286", "metin": "#F1EFEA", "ikincil": "#9C9A96",
        "secili_bg": "#26231C", "hover_bg": "#202026",
    },
    "Gece Zümrüdü": {
        "arka": "#07100E", "panel": "#0B1714", "kutu": "#10211D",
        "girdi": "#132621", "girdi_odak": "#18302A", "kenar": "#223F37",
        "vurgu1": "#256F5B", "vurgu2": "#38947A", "vurgu_kenar": "#67BFA6",
        "vurgu_h1": "#2D826B", "vurgu_h2": "#44A88B",
        "altin": "#DEC58D", "metin": "#ECF5F2", "ikincil": "#8FB0A6",
        "secili_bg": "#16332B", "hover_bg": "#132923",
    },
    "Kızıl Kadife": {
        "arka": "#11080C", "panel": "#190C12", "kutu": "#221018",
        "girdi": "#28131D", "girdi_odak": "#321824", "kenar": "#452333",
        "vurgu1": "#8C2D4E", "vurgu2": "#B54168", "vurgu_kenar": "#D97595",
        "vurgu_h1": "#9E3559", "vurgu_h2": "#C74E76",
        "altin": "#E5C691", "metin": "#FAF0F3", "ikincil": "#BA95A4",
        "secili_bg": "#361826", "hover_bg": "#2B131E",
    },
}

_QSS_SABLON = """
QWidget {
    background-color: __arka__;
    color: __metin__;
    font-family: "Helvetica Neue", Arial;
    font-size: 13px;
}

QFrame#GirisSagPanel {
    background-color: __panel__;
    border-left: 1px solid __kenar__;
}

QFrame#YanMenu {
    background-color: __panel__;
    border-right: 1px solid __kenar__;
}

QFrame#KozmikKutu {
    background-color: __kutu__;
    border: 1px solid __kenar__;
    border-radius: 14px;
}

QLabel#MarkaBaslik {
    background: transparent;
    color: __altin__;
    font-family: "Georgia";
    font-size: 28px;
    font-weight: bold;
    letter-spacing: 4px;
}

QLabel#BolumBaslik {
    background: transparent;
    color: __altin__;
    font-family: "Georgia";
    font-size: 19px;
    font-weight: bold;
}

QLabel#AltBaslik {
    background: transparent;
    color: __ikincil__;
    font-size: 13px;
}

QLabel#AlanEtiket {
    background: transparent;
    color: __metin__;
    font-size: 12px;
    font-weight: 500;
}

QLabel#HataMesaj {
    background: transparent;
    color: #EA869A;
    font-size: 12px;
}

QLabel#BasariMesaj {
    background: transparent;
    color: #7ED4AE;
    font-size: 12px;
}

QLineEdit, QTextEdit, QComboBox {
    background-color: __girdi__;
    border: 1px solid __kenar__;
    border-radius: 10px;
    padding: 10px 14px;
    color: __metin__;
    font-size: 13px;
}

QLineEdit:focus, QTextEdit:focus, QComboBox:focus {
    border: 1px solid __vurgu_kenar__;
    background-color: __girdi_odak__;
}

QPushButton#AnaButon {
    background: qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 __vurgu1__, stop:1 __vurgu2__);
    color: #FBF8FF;
    border: 1px solid __vurgu_kenar__;
    border-radius: 10px;
    padding: 11px 18px;
    font-size: 13px;
    font-weight: bold;
}

QPushButton#AnaButon:hover {
    background: qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 __vurgu_h1__, stop:1 __vurgu_h2__);
}

QPushButton#IkincilButon {
    background-color: __girdi__;
    color: __altin__;
    border: 1px solid __kenar__;
    border-radius: 10px;
    padding: 9px 15px;
    font-size: 13px;
    font-weight: 600;
}

QPushButton#IkincilButon:hover {
    background-color: __secili_bg__;
    border: 1px solid __altin__;
}

QPushButton#MetinButon {
    background: transparent;
    color: __ikincil__;
    border: none;
    font-size: 12px;
    padding: 6px;
}

QPushButton#MetinButon:hover {
    color: __altin__;
}

QPushButton#MenuButon {
    background: transparent;
    color: __ikincil__;
    border: none;
    border-radius: 10px;
    padding: 11px 14px;
    text-align: left;
    font-size: 13px;
    font-weight: 500;
}

QPushButton#MenuButon:hover {
    background-color: __hover_bg__;
    color: __metin__;
}

QPushButton#MenuButon[aktif="true"] {
    background-color: __secili_bg__;
    color: __altin__;
    border: 1px solid __vurgu1__;
    font-weight: bold;
}

QComboBox::drop-down {
    border: none;
    width: 24px;
}

QComboBox QAbstractItemView {
    background-color: __kutu__;
    color: __metin__;
    border: 1px solid __kenar__;
    selection-background-color: __vurgu1__;
}

QCheckBox {
    background: transparent;
    color: __metin__;
    spacing: 8px;
}

QScrollArea {
    background: transparent;
    border: none;
}

QFrame#TarotKartKutu {
    background-color: __kutu__;
    border: 1px solid __altin__;
    border-radius: 12px;
}

QFrame#TarotKartKutu[rol="ek"] {
    border: 1px solid __vurgu_kenar__;
}

QListWidget {
    background-color: __panel__;
    border: 1px solid __kenar__;
    border-radius: 10px;
    padding: 6px;
    outline: none;
}

QListWidget::item {
    color: __metin__;
    padding: 9px 10px;
    border-radius: 8px;
    margin: 2px 0px;
}

QListWidget::item:hover {
    background-color: __hover_bg__;
}

QListWidget::item:selected {
    background-color: __secili_bg__;
    color: __altin__;
    border: 1px solid __vurgu1__;
}

QTabWidget::pane {
    border: 1px solid __kenar__;
    border-radius: 12px;
    background-color: __panel__;
}

QTabBar::tab {
    background-color: __kutu__;
    color: __ikincil__;
    padding: 9px 18px;
    border-top-left-radius: 8px;
    border-top-right-radius: 8px;
    margin-right: 4px;
}

QTabBar::tab:selected {
    background-color: __secili_bg__;
    color: __altin__;
    font-weight: bold;
}

QScrollBar:vertical, QScrollBar:horizontal {
    background: __arka__;
    width: 8px;
    height: 8px;
    border-radius: 4px;
}

QScrollBar::handle:vertical, QScrollBar::handle:horizontal {
    background: __kenar__;
    border-radius: 4px;
}
"""


def tema_qss_olustur(tema_adi="Kozmik Mor"):
    palet = TEMALAR.get(tema_adi, TEMALAR["Kozmik Mor"])
    qss = _QSS_SABLON
    for anahtar, deger in palet.items():
        qss = qss.replace(f"__{anahtar}__", deger)
    return qss


QSS_TEMA = tema_qss_olustur("Kozmik Mor")