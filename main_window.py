from PySide6.QtWidgets import QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, QPushButton, QLabel, QStackedWidget, QFrame
from PySide6.QtCore import Qt
from .dashboard import Dashboard
from .portfolio_view import PortfolioView


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle('TITAN — Trading & Portfolio Workstation')
        self.resize(1440, 900)
        self.setMinimumSize(1100, 700)
        self.setStyleSheet(STYLE)


        root = QWidget()
        root_layout = QHBoxLayout(root)
        root_layout.setContentsMargins(0, 0, 0, 0)
        root_layout.setSpacing(0)

        sidebar = QFrame()
        sidebar.setObjectName('sidebar')
        sidebar.setFixedWidth(215)
        side_layout = QVBoxLayout(sidebar)
        side_layout.setContentsMargins(18, 22, 16, 16)
        side_layout.setSpacing(9)

        brand = QLabel('TITAN')
        brand.setObjectName('brand')
        subtitle = QLabel('TRADING WORKSTATION')
        subtitle.setObjectName('brandSub')
        side_layout.addWidget(brand)
        side_layout.addWidget(subtitle)
        side_layout.addSpacing(22)

        self.pages = QStackedWidget()
        self.dashboard = Dashboard()
        self.portfolio = PortfolioView()
        self.pages.addWidget(self.dashboard)
        self.pages.addWidget(self.portfolio)
        self.placeholder_pages = {}

        nav_items = [('Overview', 0), ('Portfolio', 1), ('Market Center', 2), ('Scanner', 3), ('Trade Desk', 4), ('Strategy Lab', 5), ('Risk Manager', 6), ('Trade Journal', 7), ('Alert Center', 8)]
        for title, page_index in nav_items:
            btn = QPushButton(title)
            btn.setObjectName('navButton')
            btn.setCursor(Qt.PointingHandCursor)
            btn.clicked.connect(lambda checked=False, idx=page_index: self.go_page(idx))
            side_layout.addWidget(btn)
        side_layout.addStretch(1)
        status = QLabel('●  SIMULATION MODE')
        status.setObjectName('simStatus')
        side_layout.addWidget(status)
        version = QLabel('TITAN prototype 0.1')
        version.setObjectName('muted')
        side_layout.addWidget(version)

        root_layout.addWidget(sidebar)
        root_layout.addWidget(self.pages, 1)
        self.setCentralWidget(root)

    def go_page(self, index):
        if index == 0:
            self.pages.setCurrentWidget(self.dashboard)
        elif index == 1:
            self.pages.setCurrentWidget(self.portfolio)
        else:
            if index not in self.placeholder_pages:
                names = {2:'Market Center',3:'Market Scanner',4:'Trade Desk',5:'Strategy Lab',6:'Risk Manager',7:'Trade Journal',8:'Alert Center'}
                self.placeholder_pages[index] = self._make_placeholder(names.get(index, 'Module'))
                self.pages.addWidget(self.placeholder_pages[index])
            self.pages.setCurrentWidget(self.placeholder_pages[index])

    def _make_placeholder(self, title):
        widget = QWidget()
        layout = QVBoxLayout(widget)
        layout.setContentsMargins(34, 28, 34, 28)
        heading = QLabel(title)
        heading.setObjectName('pageTitle')
        info = QLabel('This module is mapped out and ready for the next development phase.')
        info.setObjectName('muted')
        layout.addWidget(heading)
        layout.addWidget(info)
        layout.addStretch()
        return widget


STYLE = '''
QMainWindow, QWidget { background:#0b1117; color:#d7e0e8; font-family:Segoe UI; font-size:13px; }
#sidebar { background:#0e151c; border-right:1px solid #202b35; }
#brand { color:#7ef0ad; font-size:28px; font-weight:900; letter-spacing:2px; }
#brandSub { color:#718292; font-size:9px; letter-spacing:1.4px; }
#navButton { text-align:left; padding:11px 12px; border:0; border-radius:6px; background:transparent; color:#a9b7c4; }
#navButton:hover { background:#1a2732; color:#eaf2f7; }
#simStatus { color:#f0b85c; font-size:11px; font-weight:700; padding:8px 0; }
#muted { color:#748594; }
#pageTitle { font-size:25px; font-weight:700; color:#edf4f8; }
QFrame#panel { background:#121c25; border:1px solid #22313e; border-radius:9px; }
QLabel#sectionTitle { color:#dbe5ed; font-size:14px; font-weight:700; }
QLabel#metricLabel { color:#7f92a2; font-size:10px; font-weight:700; }
QLabel#metricValue { color:#e8f0f5; font-size:23px; font-weight:700; }
QLabel#green { color:#72dda0; font-weight:700; }
QLabel#red { color:#ff7b7b; font-weight:700; }
QTableWidget { background:#121c25; gridline-color:#202d39; border:1px solid #22313e; border-radius:8px; selection-background-color:#233b4b; }
QHeaderView::section { background:#17232d; color:#8295a5; border:0; padding:9px; font-size:10px; font-weight:700; }
QTableWidget::item { padding:7px; border-bottom:1px solid #202d39; }
'''
