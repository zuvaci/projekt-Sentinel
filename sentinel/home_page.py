"""Zobrazuje hlavný panel Sentinel."""
from PySide6.QtCore import Qt
from PySide6.QtWidgets import QFrame, QHBoxLayout, QLabel, QScrollArea, QVBoxLayout, QWidget
from sentinel.gauge import GaugeWidget


class HomePage(QScrollArea):
    def __init__(self):
        """Vytvorí hlavný panel a jeho karty."""
        super().__init__()
        self.setWidgetResizable(True)
        self.setFrameShape(QFrame.Shape.NoFrame)
        page = QWidget()
        layout = QVBoxLayout(page)
        layout.setContentsMargins(30, 24, 30, 28)
        layout.setSpacing(18)

        eyebrow = QLabel("SENTINEL  /  SECURITY OVERVIEW")
        eyebrow.setObjectName("Eyebrow")
        layout.addWidget(eyebrow)
        title = QLabel("System dashboard")
        title.setObjectName("PageTitle")
        layout.addWidget(title)
        subtitle = QLabel("Live health and activity for this computer.")
        subtitle.setObjectName("Muted")
        layout.addWidget(subtitle)

        metric_row = QHBoxLayout()
        self.cpu_gauge = self.make_gauge_card(metric_row, "CPU USAGE")
        self.memory_gauge = self.make_gauge_card(metric_row, "MEMORY")
        self.disk_value = self.make_info_card(
            metric_row, "DISK I/O", "0.0", "MB/s", "Read + write throughput"
        )
        self.process_count = self.make_info_card(
            metric_row, "RUNNING PROCESSES", "—", "processes",
            "Open System Monitor for details"
        )
        layout.addLayout(metric_row)

        lower_row = QHBoxLayout()
        lower_row.addWidget(self.make_message_card(
            "Security alerts",
            "No alerts yet. Alerts will appear here when event detection is added."
        ))
        lower_row.addWidget(self.make_message_card(
            "Recent activity",
            "No events recorded yet. Event history will be added later."
        ))
        layout.addLayout(lower_row)
        layout.addStretch()
        self.setWidget(page)

    def make_card(self):
        """Vytvorí prázdnu kartu."""
        card = QFrame()
        card.setObjectName("Card")
        return card

    def make_gauge_card(self, row, title):
        """Pridá kartu s kruhovým ukazovateľom."""
        card = self.make_card()
        card.setFixedHeight(180)
        card_layout = QVBoxLayout(card)
        card_layout.setContentsMargins(16, 14, 16, 14)
        card_layout.setSpacing(8)
        caption = QLabel(title)
        caption.setObjectName("TinyLabel")
        card_layout.addWidget(caption)
        gauge = GaugeWidget()
        gauge.setFixedSize(112, 112)
        card_layout.addWidget(gauge, 0, Qt.AlignmentFlag.AlignHCenter)
        card_layout.addStretch()
        row.addWidget(card, 1)
        return gauge

    def make_info_card(self, row, title, value, unit, note):
        """Pridá kartu s hodnotou a krátkym popisom."""
        card = self.make_card()
        card.setFixedHeight(180)
        card_layout = QVBoxLayout(card)
        card_layout.setContentsMargins(16, 14, 16, 14)
        caption = QLabel(title)
        caption.setObjectName("TinyLabel")
        card_layout.addWidget(caption)
        number = QLabel(value)
        number.setObjectName("BigMetric")
        card_layout.addWidget(number)
        units = QLabel(unit)
        units.setObjectName("Muted")
        card_layout.addWidget(units)
        description = QLabel(note)
        description.setObjectName("Muted")
        description.setWordWrap(True)
        card_layout.addStretch()
        card_layout.addWidget(description)
        row.addWidget(card, 1)
        return number

    def make_message_card(self, title, message):
        """Pridá kartu s textovou správou."""
        card = self.make_card()
        card_layout = QVBoxLayout(card)
        card_layout.setContentsMargins(18, 16, 18, 16)
        heading = QLabel(title)
        heading.setObjectName("CardTitle")
        card_layout.addWidget(heading)
        text = QLabel(message)
        text.setObjectName("Muted")
        text.setWordWrap(True)
        card_layout.addWidget(text)
        return card

    def set_system_values(self, info):
        """Aktualizuje systémové hodnoty na paneli."""
        self.cpu_gauge.set_value(info["cpu"])
        self.memory_gauge.set_value(info["memory"])
        self.disk_value.setText(f"{info['disk_io_mb_s']:.1f}")

    def set_process_count(self, count):
        """Nastaví počet spustených procesov."""
        self.process_count.setText(str(count))
