from PySide6.QtWidgets import QWidget, QVBoxLayout, QHBoxLayout, QLabel, QFrame, QTableWidget, QTableWidgetItem, QHeaderView
from PySide6.QtCore import Qt

class PortfolioView(QWidget):
    def __init__(self):
        super().__init__(); layout=QVBoxLayout(self); layout.setContentsMargins(30,25,30,25); layout.setSpacing(16)
        title=QLabel('Portfolio'); title.setObjectName('pageTitle'); layout.addWidget(title)
        sub=QLabel('Holdings, allocation, performance, and portfolio-level risk. Demo values only.'); sub.setObjectName('muted'); layout.addWidget(sub)
        cards=QHBoxLayout(); cards.setSpacing(12)
        for label,value,detail in [('NET LIQUIDATION','$102,845.60','Demo account'),('INVESTED','$74,210.00','72.2% invested'),('CASH','$28,635.60','27.8% available'),('TOTAL P&L','+$2,845.60','+2.85%')]:
            frame=QFrame(); frame.setObjectName('panel'); box=QVBoxLayout(frame); box.setContentsMargins(15,13,15,13)
            a=QLabel(label); a.setObjectName('metricLabel'); b=QLabel(value); b.setObjectName('metricValue'); c=QLabel(detail); c.setObjectName('green' if '+' in detail else 'muted')
            box.addWidget(a); box.addWidget(b); box.addWidget(c); cards.addWidget(frame)
        layout.addLayout(cards)
        holdings=QTableWidget(6,7); holdings.setHorizontalHeaderLabels(['SYMBOL','SHARES','AVG COST','LAST','MARKET VALUE','P&L','WEIGHT']); holdings.verticalHeader().setVisible(False); holdings.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch); holdings.setEditTriggers(QTableWidget.NoEditTriggers)
        data=[('SPY','30','$667.32','$684.32','$20,529.60','+$510.00','20.0%'),('NVDA','50','$171.62','$188.42','$9,421.00','+$840.00','9.2%'),('AMD','40','$215.81','$223.81','$8,952.40','+$320.00','8.7%'),('MSFT','12','$506.28','$521.65','$6,259.80','+$184.50','6.1%'),('META','10','$621.20','$638.70','$6,387.00','+$175.00','6.2%'),('AAPL','20','$279.16','$278.11','$5,562.20','-$21.00','5.4%')]
        for r,row in enumerate(data):
            for c,val in enumerate(row):
                item=QTableWidgetItem(val); item.setTextAlignment(Qt.AlignVCenter | (Qt.AlignLeft if c==0 else Qt.AlignRight))
                if c==5: item.setForeground(Qt.green if val.startswith('+') else Qt.red)
                holdings.setItem(r,c,item)
        layout.addWidget(holdings); layout.addStretch()
