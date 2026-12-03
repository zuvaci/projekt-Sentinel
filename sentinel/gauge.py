"""Kreslí kruhový ukazovateľ využitia zdrojov."""
from PySide6.QtCore import Qt
from PySide6.QtGui import QColor, QFont, QPainter, QPen
from PySide6.QtWidgets import QWidget


class GaugeWidget(QWidget):
    def __init__(self):
        """Pripraví ukazovateľ s nulovou hodnotou."""
        super().__init__()
        self.value = 0.0
        self.setMinimumSize(112, 112)
        self.setMaximumSize(150, 150)

    def set_value(self, value):
        """Nastaví hodnotu v rozsahu od 0 do 100."""
        if value < 0:
            value = 0
        if value > 100:
            value = 100
        self.value = float(value)
        self.update()

    def paintEvent(self, event):
        """Vykreslí kruh a aktuálnu hodnotu."""
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)

        side = min(self.width(), self.height())
        left = (self.width() - side) // 2 + 9
        top = (self.height() - side) // 2 + 9
        right = -(self.width() - side) // 2 - 9
        bottom = -(self.height() - side) // 2 - 9
        bounds = self.rect().adjusted(left, top, right, bottom)

        track_pen = QPen(
            QColor("black"), 3, Qt.PenStyle.SolidLine, Qt.PenCapStyle.RoundCap
        )
        painter.setPen(track_pen)
        painter.drawArc(bounds, 0, 360 * 16)

        arc_length = -int(self.value * 3.6 * 16)
        painter.setPen(
            QPen(QColor("black"), 9, Qt.PenStyle.SolidLine, Qt.PenCapStyle.RoundCap)
        )
        painter.drawArc(bounds, 90 * 16, arc_length)

        painter.setPen(QColor("black"))
        painter.setFont(QFont("Segoe UI", 18, QFont.Weight.DemiBold))
        painter.drawText(self.rect(), Qt.AlignmentFlag.AlignCenter, f"{self.value:.0f}%")
