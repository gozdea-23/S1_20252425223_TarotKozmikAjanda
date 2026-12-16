from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QComboBox,
    QDialog,
    QHBoxLayout,
    QLabel,
    QPushButton,
    QTextEdit,
    QVBoxLayout,
)
from backend.tarot_acilimi import TarotAcilimi
from backend.tarot_karti import TarotKarti


class KiyaslamaPenceresi(QDialog):
    """İki geçmiş açılımı TarotAcilimi.kiyasla() OOP metodu üzerinden karşılaştırır."""

    def __init__(self, vt, parent=None):
        super().__init__(parent)
        self.vt = vt
        self.acilimlar = self.vt.acilim.hepsini_getir()
        self.setWindowTitle("Açılım Kıyaslama")
        self.resize(620, 460)
        self._arayuz_kur()

    def _arayuz_kur(self):
        ana = QVBoxLayout(self)
        ana.setContentsMargins(20, 18, 20, 18)
        ana.setSpacing(12)

        baslik = QLabel("✦  İki Açılımı Kıyasla")
        baslik.setObjectName("BolumBaslik")
        ana.addWidget(baslik)

        secim = QHBoxLayout()
        self.combo_a = QComboBox()
        self.combo_b = QComboBox()
        for ac in self.acilimlar:
            etiket = f"{ac['tarih']} • {ac['baslik']} (#{ac['konu_etiketi']})"
            self.combo_a.addItem(etiket, ac)
            self.combo_b.addItem(etiket, ac)

        if len(self.acilimlar) >= 2:
            self.combo_a.setCurrentIndex(1)
            self.combo_b.setCurrentIndex(0)

        secim.addWidget(self.combo_a, stretch=1)
        secim.addWidget(self.combo_b, stretch=1)
        ana.addLayout(secim)

        kiyas_btn = QPushButton("✦  Karşılaştırma Raporu Oluştur")
        kiyas_btn.setObjectName("AnaButon")
        kiyas_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        kiyas_btn.clicked.connect(self._kiyasla)
        ana.addWidget(kiyas_btn)

        self.rapor = QTextEdit()
        self.rapor.setReadOnly(True)
        ana.addWidget(self.rapor, stretch=1)

        if len(self.acilimlar) < 2:
            self.rapor.setPlainText("Kıyaslama yapabilmek için en az 2 kayıtlı açılımın olmalı.")
        else:
            self._kiyasla()

    def _nesneye_cevir(self, ac):
        acilim = TarotAcilimi(
            kayit_id=ac["acilim_id"],
            tarih=ac["tarih"],
            baslik=ac["baslik"],
            konu_etiketi=ac.get("konu_etiketi", "Genel"),
            acilim_turu=ac.get("acilim_turu", "Serbest"),
            soru=ac.get("soru") or "",
            notlar=ac.get("genel_yorum") or "",
            durum=ac.get("durum") or "Beklemede",
        )
        for k in self.vt.acilim.kartlarini_getir(ac["acilim_id"]):
            kart = TarotKarti(
                kart_id=k.get("kart_id", 0),
                ad=k["ad"],
                arkana_turu=k.get("arkana_turu", "Küçük Arkana"),
                seri=k.get("seri") or "",
                element=k["element"],
                duz_anlam=k.get("duz_anlam", ""),
                ters_anlam=k.get("ters_anlam", ""),
                sayi=k.get("sayi", 0),
                enerji_yonu=k.get("enerji_yonu", ""),
                bakis_yonu=k.get("bakis_yonu", ""),
                semboller=k.get("semboller", ""),
            )
            acilim.kart_ekle(
                kart=kart,
                pozisyon=k.get("pozisyon", "Odak"),
                ters_mi=bool(k.get("ters_mi", 0)),
                kart_rolu=k.get("kart_rolu", "Ana Kart"),
            )
        return acilim

    def _kiyasla(self):
        ac1_veri = self.combo_a.currentData()
        ac2_veri = self.combo_b.currentData()
        if not ac1_veri or not ac2_veri:
            return
        if ac1_veri["acilim_id"] == ac2_veri["acilim_id"]:
            self.rapor.setPlainText("Kıyaslamak için iki farklı açılım seçmelisin.")
            return

        t1 = self._nesneye_cevir(ac1_veri)
        t2 = self._nesneye_cevir(ac2_veri)
        sonuc = t1.kiyasla(t2)

        el1, el2 = sonuc["element_degisimi"]
        ters1, ters2 = sonuc["ters_degisimi"]
        ba1, ba2 = sonuc["buyuk_arkana_degisimi"]
        ortak = ", ".join(sonuc["ortak_kartlar"]) or "Yok (tamamen yeni kart enerjileri)"

        el_yorum = (
            f"Aynı element ({el1 or '-'}) hakimiyetini koruyor."
            if el1 == el2
            else f"Enerji {el1 or '-'} elementinden {el2 or '-'} elementine kaymış."
        )

        num1 = " → ".join(str(s) for s in t1.numeroloji_akisi()) or "-"
        num2 = " → ".join(str(s) for s in t2.numeroloji_akisi()) or "-"
        adlar1 = ", ".join(k["kart"].ad for k in t1) or "-"
        adlar2 = ", ".join(k["kart"].ad for k in t2) or "-"

        metin = (
            f"1. AÇILIM: {t1.ozet_getir()}\n"
            f"   Kartlar: {adlar1}\n"
            f"   Numeroloji: {num1}  |  Baskın: {el1 or '-'}  |  Ters: {ters1}/{len(t1)}  |  Büyük Arkana: {ba1}\n\n"
            f"2. AÇILIM: {t2.ozet_getir()}\n"
            f"   Kartlar: {adlar2}\n"
            f"   Numeroloji: {num2}  |  Baskın: {el2 or '-'}  |  Ters: {ters2}/{len(t2)}  |  Büyük Arkana: {ba2}\n\n"
            f"✦ KARŞILAŞTIRMA SENTEZİ\n"
            f"• Tekrar Eden Kartlar: {ortak}\n"
            f"• Element Dönüşümü: {el_yorum}\n"
            f"• Blokaj / Ters Değişimi: {ters1} → {ters2}\n"
            f"• Büyük Arkana Yoğunluğu: {ba1} → {ba2}"
        )
        self.rapor.setPlainText(metin)