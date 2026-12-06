import math
import random
from datetime import datetime
from PySide6.QtCore import QPointF, QRectF, Qt, QTimer
from PySide6.QtGui import (
    QColor,
    QFont,
    QLinearGradient,
    QPainter,
    QPainterPath,
    QPen,
    QRadialGradient,
)
from PySide6.QtWidgets import QWidget

AYLAR_TR = [
    "", "Ocak", "Şubat", "Mart", "Nisan", "Mayıs", "Haziran",
    "Temmuz", "Ağustos", "Eylül", "Ekim", "Kasım", "Aralık",
]


def bugunun_ay_fazi():
    """Bugün için 0..1 arası Ay döngüsü değerini ve Türkçe faz adını hesaplar."""
    simdi = datetime.now()
    referans = datetime(2000, 1, 6, 18, 14)
    gun_farki = (simdi - referans).total_seconds() / 86400.0
    faz = (gun_farki % 29.53058867) / 29.53058867

    etiketler = [
        (0.03, "Yeniay"), (0.22, "Hilal (Büyüyen)"), (0.28, "İlk Dördün"),
        (0.47, "Şişkin Ay (Büyüyen)"), (0.53, "Dolunay"), (0.72, "Şişkin Ay (Küçülen)"),
        (0.78, "Son Dördün"), (0.97, "Küçülen Hilal"), (1.01, "Yeniay"),
    ]
    ad = next(isim for sinir, isim in etiketler if faz < sinir)
    tarih_metni = f"{simdi.day} {AYLAR_TR[simdi.month]} {simdi.year}"
    return faz, ad, tarih_metni


class KozmikTuval(QWidget):
    """Sol panel için hafifçe titreşen yıldızlı gökyüzü ve günün Ay fazı illüstrasyonu."""

    def __init__(self):
        super().__init__()
        self.faz, self.faz_adi, self.tarih_metni = bugunun_ay_fazi()
        self.tick = 0.0

        rng = random.Random(23)
        self.yildizlar = [
            (rng.random(), rng.random(), rng.uniform(0.9, 2.3), rng.uniform(0, 6.28), rng.random() < 0.28)
            for _ in range(72)
        ]

        self.zamanlayici = QTimer(self)
        self.zamanlayici.timeout.connect(self._animasyon_adimi)
        self.zamanlayici.start(90)

    def _animasyon_adimi(self):
        self.tick += 0.14
        self.update()

    def paintEvent(self, _event):
        p = QPainter(self)
        p.setRenderHint(QPainter.RenderHint.Antialiasing)
        w, h = self.width(), self.height()
        cx, cy = w * 0.5, h * 0.43

        # 1. Derin gece moru geçişli arka plan
        bg = QLinearGradient(0, 0, w, h)
        bg.setColorAt(0.0, QColor("#080512"))
        bg.setColorAt(0.55, QColor("#150C2B"))
        bg.setColorAt(1.0, QColor("#1E1138"))
        p.fillRect(0, 0, w, h, bg)

        # 2. Mor ve lavanta nebula parıltıları
        nebula = QRadialGradient(cx, cy, min(w, h) * 0.55)
        nebula.setColorAt(0.0, QColor(147, 98, 248, 88))
        nebula.setColorAt(0.45, QColor(102, 54, 184, 38))
        nebula.setColorAt(1.0, QColor(10, 7, 20, 0))
        p.fillRect(0, 0, w, h, nebula)

        # 3. Hafifçe parlayan yıldızlar
        p.setPen(Qt.PenStyle.NoPen)
        for nx, ny, cap, faz_ofset, altin_mi in self.yildizlar:
            alfa = int(95 + 145 * (0.5 + 0.5 * math.sin(self.tick + faz_ofset)))
            renk = QColor(232, 204, 146, alfa) if altin_mi else QColor(228, 218, 255, alfa)
            p.setBrush(renk)
            p.drawEllipse(QPointF(nx * w, ny * h), cap, cap)

        # 4. Antika altın göksel halkalar (mistik usturlap hissi)
        r = min(w, h) * 0.18
        p.setBrush(Qt.BrushStyle.NoBrush)
        p.setPen(QPen(QColor(223, 194, 134, 65), 1.1))
        p.drawEllipse(QPointF(cx, cy), r * 1.55, r * 1.55)
        p.setPen(QPen(QColor(175, 140, 255, 55), 1.0, Qt.PenStyle.DashLine))
        p.drawEllipse(QPointF(cx, cy), r * 1.92, r * 1.92)

        # Halka üzerindeki 4 küçük yıldız işareti
        p.setPen(QColor(223, 194, 134, 175))
        p.setFont(QFont("Georgia", 11))
        for aci in (0, 90, 180, 270):
            rad = math.radians(aci)
            sx = cx + math.cos(rad) * r * 1.55
            sy = cy + math.sin(rad) * r * 1.55
            p.drawText(QRectF(sx - 8, sy - 9, 16, 18), Qt.AlignmentFlag.AlignCenter, "✦")

        # 5. Günün Ay Fazı illüstrasyonu
        self._ay_ciz(p, cx, cy, r)

        # 6. Alt mistik başlık ve tarih
        p.setPen(QColor("#DFC286"))
        p.setFont(QFont("Georgia", 18, QFont.Weight.Bold))
        p.drawText(QRectF(24, cy + r * 2.15, w - 48, 32), Qt.AlignmentFlag.AlignCenter, self.faz_adi)

        p.setPen(QColor("#C6B6E0"))
        p.setFont(QFont("Georgia", 11))
        p.drawText(
            QRectF(24, cy + r * 2.15 + 32, w - 48, 24),
            Qt.AlignmentFlag.AlignCenter,
            f"✦  {self.tarih_metni}  ✦",
        )

        p.setPen(QColor(178, 164, 206, 190))
        p.setFont(QFont("Georgia", 10, italic=True))
        p.drawText(
            QRectF(40, h - 68, w - 80, 42),
            Qt.AlignmentFlag.AlignCenter | Qt.TextFlag.TextWordWrap,
            "“Gökyüzü ritmi fısıldar, kartlar aynayı tutar.”",
        )

    def _ay_ciz(self, p, cx, cy, r):
        ay_rect = QRectF(cx - r, cy - r, 2 * r, 2 * r)

        # Yumuşak ay halesi
        hale = QRadialGradient(cx, cy, r * 1.8)
        hale.setColorAt(0.45, QColor(232, 208, 160, 70))
        hale.setColorAt(0.75, QColor(156, 114, 255, 36))
        hale.setColorAt(1.0, QColor(0, 0, 0, 0))
        p.setPen(Qt.PenStyle.NoPen)
        p.setBrush(hale)
        p.drawEllipse(QPointF(cx, cy), r * 1.8, r * 1.8)

        p.save()
        yol = QPainterPath()
        yol.addEllipse(ay_rect)
        p.setClipPath(yol)

        karanlik = QColor("#18102C")
        aydinlik = QColor("#F0E1BE")

        p.setBrush(karanlik)
        p.drawEllipse(ay_rect)

        w_elips = r * abs(math.cos(2 * math.pi * self.faz))
        elips_rect = QRectF(cx - w_elips, cy - r, 2 * w_elips, 2 * r)

        if self.faz <= 0.5:
            p.setBrush(aydinlik)
            p.drawChord(ay_rect, -90 * 16, 180 * 16)
            p.setBrush(karanlik if self.faz < 0.25 else aydinlik)
            p.drawEllipse(elips_rect)
        else:
            p.setBrush(aydinlik)
            p.drawChord(ay_rect, 90 * 16, 180 * 16)
            p.setBrush(aydinlik if self.faz < 0.75 else karanlik)
            p.drawEllipse(elips_rect)

        p.restore()
        p.setPen(QPen(QColor(223, 194, 134, 135), 1.3))
        p.setBrush(Qt.BrushStyle.NoBrush)
        p.drawEllipse(ay_rect)