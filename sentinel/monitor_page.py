"""Zobrazuje systémové údaje a zoznam procesov."""
from PySide6.QtCore import QPoint, Qt
from PySide6.QtGui import QColor, QPainter, QPolygon
from PySide6.QtWidgets import (
    QAbstractItemView, QFrame, QHeaderView, QHBoxLayout, QLabel,
    QTableWidget, QTableWidgetItem, QVBoxLayout, QWidget,
)


class SortHeaderView(QHeaderView):
    def __init__(self, orientation, parent=None):
        super().__init__(orientation, parent)
        self.setSortIndicatorShown(False)
        self.sortIndicatorChanged.connect(self.refresh_sort_indicator)

    def refresh_sort_indicator(self, section, _order):
        self.updateSection(section)

    def paintSection(self, painter, rect, logical_index):
        super().paintSection(painter, rect, logical_index)
        if logical_index != self.sortIndicatorSection():
            return

        center_x = rect.right() - 13
        center_y = rect.center().y()
        if self.sortIndicatorOrder() == Qt.SortOrder.AscendingOrder:
            points = [
                QPoint(center_x - 5, center_y + 2),
                QPoint(center_x + 5, center_y + 2),
                QPoint(center_x, center_y - 4),
            ]
        else:
            points = [
                QPoint(center_x - 5, center_y - 2),
                QPoint(center_x + 5, center_y - 2),
                QPoint(center_x, center_y + 4),
            ]

        painter.save()
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        painter.setPen(Qt.PenStyle.NoPen)
        painter.setBrush(QColor("white"))
        painter.drawPolygon(QPolygon(points))
        painter.restore()


class NumberItem(QTableWidgetItem):
    def __lt__(self, other):
        """Porovnáva číselné hodnoty ako čísla."""
        try:
            return float(self.text()) < float(other.text())
        except ValueError:
            return self.text().lower() < other.text().lower()


class MonitorPage(QWidget):
    def __init__(self):
        """Vytvorí stránku monitora a tabuľku procesov."""
        super().__init__()
        layout = QVBoxLayout(self)
        layout.setContentsMargins(28, 24, 28, 24)
        layout.setSpacing(14)

        eyebrow = QLabel("SENTINEL / MONITORING")
        eyebrow.setObjectName("Eyebrow")
        layout.addWidget(eyebrow)
        title = QLabel("System Monitor")
        title.setObjectName("PageTitle")
        layout.addWidget(title)
        subtitle = QLabel("A live view of the processes running on this device.")
        subtitle.setObjectName("Muted")
        layout.addWidget(subtitle)

        cards = QHBoxLayout()
        self.cpu_value = self.make_metric_card(cards, "CPU USAGE")
        self.memory_value = self.make_metric_card(cards, "MEMORY")
        self.disk_value = self.make_metric_card(cards, "DISK I/O")
        layout.addLayout(cards)

        note = QLabel("Running Processes  ·  click a column header to sort")
        note.setObjectName("Muted")
        layout.addWidget(note)
        self.process_table = QTableWidget(0, 5)
        self.process_table.setHorizontalHeaderLabels([
            "PID", "Process", "CPU (%)", "RAM (%)", "Disk I/O (MB/s)"
        ])
        self.process_table.setHorizontalHeader(
            SortHeaderView(Qt.Orientation.Horizontal, self.process_table)
        )
        header = self.process_table.horizontalHeader()
        header.setSectionResizeMode(
            1, QHeaderView.ResizeMode.Stretch
        )
        header.setSectionsClickable(True)
        header.sectionClicked.connect(self.sort_by_column)
        self.process_table.setAlternatingRowColors(True)
        self.process_table.setSortingEnabled(False)
        self.sort_column = 2
        self.sort_order = Qt.SortOrder.DescendingOrder
        header.setSortIndicator(self.sort_column, self.sort_order)
        self.process_table.sortItems(self.sort_column, self.sort_order)
        self.process_table.setShowGrid(False)
        self.process_table.setSelectionBehavior(
            QAbstractItemView.SelectionBehavior.SelectRows
        )
        self.process_table.setSelectionMode(
            QAbstractItemView.SelectionMode.SingleSelection
        )
        self.process_table.verticalHeader().setVisible(False)
        self.process_table.verticalHeader().setDefaultSectionSize(42)
        self.process_table.setColumnWidth(0, 82)
        self.process_table.setColumnWidth(2, 105)
        self.process_table.setColumnWidth(3, 120)
        self.process_table.setColumnWidth(4, 130)
        layout.addWidget(self.process_table, 1)

    def sort_by_column(self, column):
        """Zmení zoradenie tabuľky podľa stĺpca."""
        if column == self.sort_column:
            if self.sort_order == Qt.SortOrder.DescendingOrder:
                self.sort_order = Qt.SortOrder.AscendingOrder
            else:
                self.sort_order = Qt.SortOrder.DescendingOrder
        else:
            self.sort_column = column
            self.sort_order = Qt.SortOrder.DescendingOrder

        header = self.process_table.horizontalHeader()
        header.setSortIndicator(self.sort_column, self.sort_order)
        self.process_table.sortItems(self.sort_column, self.sort_order)

    def make_metric_card(self, row, title):
        """Pridá kartu s jednou systémovou hodnotou."""
        card = QFrame()
        card.setObjectName("Card")
        card_layout = QVBoxLayout(card)
        caption = QLabel(title)
        caption.setObjectName("Muted")
        card_layout.addWidget(caption)
        value = QLabel("—")
        value.setObjectName("Metric")
        card_layout.addWidget(value)
        row.addWidget(card)
        return value

    def set_system_values(self, info):
        """Aktualizuje hodnoty CPU, pamäte a disku."""
        self.cpu_value.setText(f"{info['cpu']:.1f}%")
        self.memory_value.setText(f"{info['memory']:.1f}%")
        self.disk_value.setText(f"{info['disk_io_mb_s']:.1f} MB/s")

    def show_processes(self, processes):
        """Zobrazí procesy v tabuľke."""
        self.process_table.setUpdatesEnabled(False)
        self.process_table.setRowCount(len(processes))

        row = 0
        for process in processes:
            values = [
                process["pid"], process["name"], process["cpu"],
                process["memory"], process["disk_io"],
            ]
            column = 0
            for value in values:
                if isinstance(value, float):
                    text = f"{value:.1f}"
                else:
                    text = str(value)

                if column == 1:
                    item = QTableWidgetItem(text)
                else:
                    item = NumberItem(text)
                    item.setTextAlignment(
                        Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignVCenter
                    )

                self.process_table.setItem(row, column, item)
                column = column + 1
            row = row + 1

        self.process_table.setUpdatesEnabled(True)
        self.process_table.sortItems(self.sort_column, self.sort_order)
