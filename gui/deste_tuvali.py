import math
import random
from PySide6.QtCore import QPointF, QRectF, Qt, QTimer, Signal
from PySide6.QtGui import QColor, QFont, QLinearGradient, QPainter, QPen, QRadialGradient
from PySide6.QtWidgets import QWidget


class DesteTuvali(QWidget):
    """Uzun ritüelli deste karıştırma animasyonu ve tıklanabilir kart yelpazesi."""

    kart_secildi = Signal()
    durum_degisti = Signal(str)

    def __init__(self):
        super().__init__()
        self.setMinimumHeight(196)
        self.setMouseTracking(True)

        self.mod = "beklemede"  # beklemede | karistiriliyor | yelpaze
        self.t = 0.0
        self.gecen_sn = 0.0
        self.kalan_kartlar = list(range(13))
        self.hover_idx = None
        self.secim_acik = True

        rng = random.Random(7)
        self.yildizlar = [
            (rng.random(), rng.random(), rng.uniform(0.8, 1.8)) for _ in range(38)
        ]

        self.zamanlayici = QTimer(self)
        self.zamanlayici.timeout.connect(self._adim)

    def karistirmayi_baslat(self):
        self.mod = "karistiriliyor"
        self.t = 0.0
        self.gecen_sn = 0.0
        self.hover_idx = None
        self.zamanlayici.start(30)
        self.durum_degisti.emit("✦ Niyetine odaklan — deste karıştırılıyor (0.0 sn)")
        self.update()

    def durdur_ve_yay(self):
        self.zamanlayici.stop()
        self.mod = "yelpaze"
        self.kalan_kartlar = list(range(13))
        self.hover_idx = None
        self.secim_acik = True
        self.durum_degisti.emit("✦ Deste açıldı — içine sinen kartlara tıkla")
        self.update()

    def sifirla(self):
        self.zamanlayici.stop()
        self.mod = "beklemede"
        self.kalan_kartlar = list(range(13))
        self.hover_idx = None
        self.secim_acik = True
        self.durum_degisti.emit("✦ Başlamak için desteyi karıştır")
        self.update()

    def secim_durumu_ayarla(self, acik):
        self.secim_acik = acik
        if not acik:
            self.hover_idx = None
            self.setCursor(Qt.CursorShape.ArrowCursor)
            self.update()

    def _adim(self):
        self.t += 0.14
        self.gecen_sn += 0.03
        self.durum_degisti.emit(
            f"✦ Niyetine odaklan — deste karıştırılıyor ({self.gecen_sn:.1f} sn) • Hazır olunca durdur"
        )
        self.update()

    def _yelpaze_dikdortgenleri(self):
        n = len(self.kalan_kartlar)
        if n == 0:
            return []
        w, h = self.width(), self.height()
        kw, kh = 76, 122
        adim = min(56, (w - 130) / max(n, 1))
        bas_x = (w - (adim * (n - 1) + kw)) / 2
        merkez = (n - 1) / 2.0

        sonuc = []
        for i, kart_no in enumerate(self.kalan_kartlar):
            yay_y = abs(i - merkez) * 2.2
            yukselme = -14 if self.hover_idx == i else 0
            x = bas_x + i * adim
            y = (h - kh) / 2 + 6 + yay_y + yukselme
            sonuc.append((i, kart_no, QRectF(x, y, kw, kh)))
        return sonuc

    def _kart_sirti_ciz(self, p, rect, vurgulu=False):
        p.save()
        dolgu = QLinearGradient(rect.topLeft(), rect.bottomRight())
        dolgu.setColorAt(0.0, QColor("#241744") if vurgulu else QColor("#1B1233"))
        dolgu.setColorAt(1.0, QColor("#120B24"))
        p.setBrush(dolgu)
        p.setPen(QPen(QColor("#F3D79B" if vurgulu else "#C9AC72"), 1.8 if vurgulu else 1.3))
        p.drawRoundedRect(rect, 9, 9)

        ic = rect.adjusted(6, 6, -6, -6)
        p.setBrush(Qt.BrushStyle.NoBrush)
        p.setPen(QPen(QColor(167, 130, 255, 115), 1.0))
        p.drawRoundedRect(ic, 5, 5)

        p.setPen(QColor("#E8CC92"))
        p.setFont(QFont("Georgia", 17))
        p.drawText(rect, Qt.AlignmentFlag.AlignCenter, "✦")
        p.restore()

    def paintEvent(self, _event):
        p = QPainter(self)
        p.setRenderHint(QPainter.RenderHint.Antialiasing)
        w, h = self.width(), self.height()

        # Derin mor kadife masa zemini
        zemin = QLinearGradient(0, 0, w, h)
        zemin.setColorAt(0.0, QColor("#0C0818"))
        zemin.setColorAt(0.5, QColor("#150E2A"))
        zemin.setColorAt(1.0, QColor("#0E091C"))
        p.setBrush(zemin)
        p.setPen(QPen(QColor("#2E224A"), 1.2))
        p.drawRoundedRect(QRectF(1, 1, w - 2, h - 2), 14, 14)

        # Merkez parıltısı
        parilti = QRadialGradient(w / 2, h / 2, w * 0.38)
        parilti.setColorAt(0.0, QColor(140, 96, 245, 58 if self.mod == "karistiriliyor" else 32))
        parilti.setColorAt(1.0, QColor(0, 0, 0, 0))
        p.setPen(Qt.PenStyle.NoPen)
        p.setBrush(parilti)
        p.drawRoundedRect(QRectF(2, 2, w - 4, h - 4), 13, 13)

        # İnce arka plan yıldızları
        p.setBrush(QColor(225, 212, 255, 110))
        for nx, ny, cap in self.yildizlar:
            p.drawEllipse(QPointF(nx * w, ny * h), cap, cap)

        kw, kh = 76, 122
        cx, cy = (w - kw) / 2, (h - kh) / 2

        if self.mod == "beklemede":
            for i in range(5):
                self._kart_sirti_ciz(p, QRectF(cx - i * 2.5, cy - i * 1.5, kw, kh))
        elif self.mod == "karistiriliyor":
            # 6 kartın akıcı sağ-sol dalgalı karışma ritüeli
            for i in range(6):
                faz = self.t + i * 1.05
                dx = math.sin(faz) * 95
                dy = math.cos(faz * 2) * 14
                self._kart_sirti_ciz(p, QRectF(cx + dx, cy + dy, kw, kh), vurgulu=(i == 5))
        elif self.mod == "yelpaze":
            for i, _kart_no, rect in self._yelpaze_dikdortgenleri():
                self._kart_sirti_ciz(p, rect, vurgulu=(self.hover_idx == i))

    def mouseMoveEvent(self, event):
        if self.mod != "yelpaze" or not self.secim_acik:
            self.setCursor(Qt.CursorShape.ArrowCursor)
            return
        pos = event.position()
        yeni_hover = None
        for i, _no, rect in reversed(self._yelpaze_dikdortgenleri()):
            if rect.contains(pos):
                yeni_hover = i
                break
        if yeni_hover != self.hover_idx:
            self.hover_idx = yeni_hover
            self.setCursor(
                Qt.CursorShape.PointingHandCursor if yeni_hover is not None else Qt.CursorShape.ArrowCursor
            )
            self.update()

    def leaveEvent(self, _event):
        if self.hover_idx is not None:
            self.hover_idx = None
            self.update()

    def mousePressEvent(self, event):
        if self.mod == "yelpaze" and self.secim_acik and self.hover_idx is not None:
            self.kalan_kartlar.pop(self.hover_idx)
            self.hover_idx = None
            if not self.kalan_kartlar:
                self.kalan_kartlar = list(range(13))
            self.update()
            self.kart_secildi.emit()