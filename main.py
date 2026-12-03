"""Start the Sentinel desktop application."""

import sys

from PySide6.QtWidgets import QApplication

from sentinel.window import SentinelWindow


def main():
    app = QApplication(sys.argv)
    window = SentinelWindow()
    window.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
