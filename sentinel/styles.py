APP_STYLE = """
    QWidget { background: white; color: black; }
    QFrame#Sidebar { border-right: 1px solid black; }
    QFrame#Card { background: white; border: 1px solid black; }
    QLabel#Brand, QLabel#PageTitle, QLabel#Metric, QLabel#BigMetric,
    QLabel#CardTitle { font-weight: bold; }
    QLabel#Brand { font-size: 19pt; }
    QLabel#PageTitle { font-size: 25pt; }
    QLabel#Metric { font-size: 22pt; }
    QLabel#BigMetric { font-size: 25pt; }
    QLabel#Eyebrow, QLabel#TinyLabel { font-size: 8pt; font-weight: bold; }
    QPushButton {
        background: white;
        color: black;
        border: 1px solid white;
        text-align: left;
        padding: 12px 14px;
    }
    QPushButton:hover, QPushButton:checked {
        background: black;
        color: white;
        border-color: black;
    }
    QTableWidget {
        background: white;
        alternate-background-color: white;
        color: black;
        border: 1px solid black;
        selection-background-color: white;
        selection-color: black;
        outline: 0;
    }
    QTableWidget::item { padding: 8px; }
    QTableWidget::item:hover {
        background: white;
        color: black;
    }
    QTableWidget::item:selected {
        background: white;
        color: black;
        border: 1px solid black;
    }
    QHeaderView::section {
        background: black;
        color: white;
        padding: 8px;
        padding-right: 24px;
        border: 0;
        font-weight: bold;
    }
    QTableCornerButton::section { background: black; border: 0; }
    QScrollBar:vertical { background: white; width: 8px; }
    QScrollBar::handle:vertical { background: black; min-height: 28px; }
    QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical { height: 0; }
"""
