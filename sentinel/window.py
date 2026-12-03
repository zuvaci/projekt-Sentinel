"""Zobrazuje stránky a obnovuje údaje o systéme."""
import psutil
from PySide6.QtCore import QThreadPool, QTimer
from PySide6.QtWidgets import (
    QFrame, QHBoxLayout, QLabel, QMainWindow, QPushButton,
    QStackedWidget, QVBoxLayout, QWidget,
)

from sentinel.home_page import HomePage
from sentinel.monitor import get_system_info
from sentinel.monitor_page import MonitorPage
from sentinel.process_scan import ProcessScan
from sentinel.styles import APP_STYLE


class SentinelWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Sentinel | System Monitor")
        self.resize(1240, 800)
        self.setMinimumSize(900, 600)
        self.setStyleSheet(APP_STYLE)
        self.make_window_layout()

        """Pripraví okno a spustí obnovovanie údajov."""
        self.cpu_percent = 0.0
        self.disk_io_mb_s = 0.0
        self.last_disk_counters = psutil.disk_io_counters()
        self.thread_pool = QThreadPool.globalInstance()
        self.process_scan_running = False

        self.system_timer = QTimer(self)
        self.system_timer.timeout.connect(self.update_live_metrics)
        self.system_timer.start(1000)
        self.process_timer = QTimer(self)
        self.process_timer.timeout.connect(self.refresh_processes_if_visible)
        self.process_timer.start(2000)

        self.update_system_activity()
        self.refresh_system_data()
        self.start_process_scan()

    def make_window_layout(self):
        shell = QWidget()
        shell_layout = QHBoxLayout(shell)
        shell_layout.setContentsMargins(0, 0, 0, 0)
        shell_layout.setSpacing(0)

        sidebar = QFrame()
        sidebar.setObjectName("Sidebar")
        sidebar.setFixedWidth(205)
        sidebar_layout = QVBoxLayout(sidebar)
        sidebar_layout.setContentsMargins(14, 18, 14, 18)
        sidebar_layout.setSpacing(8)
        brand = QLabel("SENTINEL")
        brand.setObjectName("Brand")
        sidebar_layout.addWidget(brand)

        """Vytvorí navigáciu a obe stránky aplikácie."""
        self.pages = QStackedWidget()
        self.home_page = HomePage()
        self.monitor_page = MonitorPage()
        self.pages.addWidget(self.home_page)
        self.pages.addWidget(self.monitor_page)

        home_button = QPushButton("Home")
        home_button.setMinimumHeight(46)
        home_button.setCheckable(True)
        home_button.clicked.connect(self.show_home_page)
        sidebar_layout.addWidget(home_button)
        monitor_button = QPushButton("System Monitor")
        monitor_button.setMinimumHeight(46)
        monitor_button.setCheckable(True)
        monitor_button.clicked.connect(self.show_monitor_page)
        sidebar_layout.addWidget(monitor_button)

        self.nav_buttons = [home_button, monitor_button]
        sidebar_layout.addStretch()
        shell_layout.addWidget(sidebar)
        shell_layout.addWidget(self.pages, 1)
        self.setCentralWidget(shell)
        self.show_page(0)

    def show_home_page(self):
        self.show_page(0)

    def show_monitor_page(self):
        self.show_page(1)

    def show_page(self, page_number):
        self.pages.setCurrentIndex(page_number)
        button_number = 0
        for button in self.nav_buttons:
            if button_number == page_number:
                button.setChecked(True)
            else:
                button.setChecked(False)
            button_number = button_number + 1
        if page_number == 1:
            self.start_process_scan()

    def update_system_activity(self):
        self.cpu_percent = psutil.cpu_percent(interval=None)
        current_counters = psutil.disk_io_counters()
        if current_counters and self.last_disk_counters:
            read_change = current_counters.read_bytes - self.last_disk_counters.read_bytes
            write_change = current_counters.write_bytes - self.last_disk_counters.write_bytes
            transferred = read_change + write_change
            if transferred < 0:
                transferred = 0
            self.disk_io_mb_s = transferred / (1024 * 1024)
        self.last_disk_counters = current_counters

    def refresh_system_data(self):
        info = get_system_info(self.cpu_percent, self.disk_io_mb_s)
        self.home_page.set_system_values(info)
        self.monitor_page.set_system_values(info)

    def update_live_metrics(self):
        self.update_system_activity()
        self.refresh_system_data()

    def refresh_processes_if_visible(self):
        if self.pages.currentIndex() == 1:
            self.start_process_scan()

    def start_process_scan(self):
        if self.process_scan_running:
            return
        self.process_scan_running = True
        worker = ProcessScan()
        worker.signals.finished.connect(self.show_processes)
        worker.signals.failed.connect(self.process_scan_failed)
        self.thread_pool.start(worker)

    def show_processes(self, processes):
        self.process_scan_running = False
        self.home_page.set_process_count(len(processes))
        self.monitor_page.show_processes(processes)

    def process_scan_failed(self):
        self.process_scan_running = False
