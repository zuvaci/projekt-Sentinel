"""Skenuje procesy mimo hlavného vlákna."""
from PySide6.QtCore import QObject, QRunnable, Signal
from sentinel.monitor import get_processes


class ProcessScanSignals(QObject):
    finished = Signal(list)
    failed = Signal()


class ProcessScan(QRunnable):
    def __init__(self):
        """Pripraví signály na výsledok skenovania."""
        super().__init__()
        self.signals = ProcessScanSignals()

    def run(self):
        """Načíta procesy a odošle výsledok."""
        try:
            process_list = get_processes()
            self.signals.finished.emit(process_list)
        except Exception:
            self.signals.failed.emit()
