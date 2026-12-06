QSS_TEMA = """
QWidget {
    background-color: #0A0714;
    color: #F2ECF9;
    font-family: "SF Pro Text", "Helvetica Neue", Arial;
    font-size: 13px;
}

QFrame#GirisSagPanel {
    background-color: #100B1E;
    border-left: 1px solid #2A1E44;
}

QFrame#YanMenu {
    background-color: #100B1E;
    border-right: 1px solid #2A1E44;
}

QFrame#KozmikKutu {
    background-color: #161029;
    border: 1px solid #2E224A;
    border-radius: 14px;
}

QLabel#MarkaBaslik {
    background: transparent;
    color: #DFC286;
    font-family: "Georgia";
    font-size: 28px;
    font-weight: bold;
    letter-spacing: 4px;
}

QLabel#BolumBaslik {
    background: transparent;
    color: #DFC286;
    font-family: "Georgia";
    font-size: 19px;
    font-weight: bold;
}

QLabel#AltBaslik {
    background: transparent;
    color: #A496BD;
    font-size: 13px;
}

QLabel#AlanEtiket {
    background: transparent;
    color: #C7B9DF;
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
    background-color: #18112B;
    border: 1px solid #322452;
    border-radius: 10px;
    padding: 10px 14px;
    color: #F6F1FC;
    font-size: 13px;
}

QLineEdit:focus, QTextEdit:focus, QComboBox:focus {
    border: 1px solid #A782FF;
    background-color: #1E1636;
}

QPushButton#AnaButon {
    background: qlineargradient(
        x1:0, y1:0, x2:1, y2:0,
        stop:0 #6A44CF, stop:1 #9568FF
    );
    color: #FBF8FF;
    border: 1px solid #B592FF;
    border-radius: 10px;
    padding: 12px 18px;
    font-size: 14px;
    font-weight: bold;
}

QPushButton#AnaButon:hover {
    background: qlineargradient(
        x1:0, y1:0, x2:1, y2:0,
        stop:0 #7952E0, stop:1 #A87FFF
    );
}

QPushButton#IkincilButon {
    background-color: #1C1433;
    color: #DFC286;
    border: 1px solid #4A386E;
    border-radius: 10px;
    padding: 10px 16px;
    font-size: 13px;
    font-weight: 600;
}

QPushButton#IkincilButon:hover {
    background-color: #261B45;
    border: 1px solid #DFC286;
}

QPushButton#MetinButon {
    background: transparent;
    color: #A999C6;
    border: none;
    font-size: 12px;
    padding: 6px;
}

QPushButton#MetinButon:hover {
    color: #DFC286;
}
QPushButton#MenuButon {
    background: transparent;
    color: #B4A5CE;
    border: none;
    border-radius: 10px;
    padding: 11px 14px;
    text-align: left;
    font-size: 13px;
    font-weight: 500;
}

QPushButton#MenuButon:hover {
    background-color: #1A1230;
    color: #F4EEFB;
}

QPushButton#MenuButon[aktif="true"] {
    background-color: #241845;
    color: #DFC286;
    border: 1px solid #4B3678;
    font-weight: bold;
}

QComboBox::drop-down {
    border: none;
    width: 24px;
}

QComboBox QAbstractItemView {
    background-color: #161029;
    color: #F2ECF9;
    border: 1px solid #4A386E;
    selection-background-color: #6A44CF;
}

QCheckBox {
    background: transparent;
    color: #D5C8EB;
    spacing: 8px;
}

QScrollArea {
    background: transparent;
    border: none;
}

QFrame#TarotKartKutu {
    background-color: #17102B;
    border: 1px solid #DFC286;
    border-radius: 12px;
}

QFrame#TarotKartKutu[rol="ek"] {
    border: 1px solid #A782FF;
}
"""
