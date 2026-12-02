from PySide6.QtWidgets import QWidget, QVBoxLayout, QHBoxLayout, QLabel, QFrame, QTableWidget, QTableWidgetItem, QHeaderView
from PySide6.QtCore import Qt


class Dashboard(QWidget):
    def __init__(self):
        super().__init__()
        layout = QVBoxLayout(self)
        layout.setContentsMargins(30, 25, 30, 25)
        layout.setSpacing(17)
        top = QHBoxLayout()
        title = QLabel('Market Overview')
        title.setObjectName('pageTitle')
        top.addWidget(title)
        top.addStretch()
        mode = QLabel('PAPER ACCOUNT  ·  MARKET DATA SIMULATED')
        mode.setStyleSheet('color:#f0b85c;font-size:10px;font-weight:700;')
        top.addWidget(mode)
        layout.addLayout(top)

        cards = QHBoxLayout(); cards.setSpacing(12)
        cards.addWidget(self.metric('ACCOUNT EQUITY', '$102,845.60', '+2.85% total', True))
        cards.addWidget(self.metric('DAY P&L', '+$384.25', '+0.38% today', True))
        cards.addWidget(self.metric('BUYING POWER', '$28,940.00', 'Available capital', None))
        cards.addWidget(self.metric('OPEN POSITIONS', '08', 'Across 5 symbols', None))
        layout.addLayout(cards)

        mid = QHBoxLayout(); mid.setSpacing(14)
        chart_panel = self.panel('MARKET SNAPSHOT · SPY')
        chart_inner = QVBoxLayout(); chart_inner.setContentsMargins(14, 10, 14, 14)
        quote = QHBoxLayout()
        price = QLabel('$684.32'); price.setStyleSheet('font-size:27px;font-weight:700;')
        change = QLabel('+1.42%'); change.setObjectName('green')
        quote.addWidget(price); quote.addSpacing(10); quote.addWidget(change); quote.addStretch()
        chart_inner.addLayout(quote)
        chart_inner.addWidget(self.chart_widget())
        chart_panel.layout().addLayout(chart_inner)
        mid.addWidget(chart_panel, 2)

        watch_panel = self.panel('WATCHLIST')
        watch_table = self.table(['SYMBOL','PRICE','CHANGE'], [
            ('NVDA','$188.42','+2.41%'),('TSLA','$341.20','-1.32%'),('AMD','$223.81','+0.87%'),('MSFT','$521.65','+0.62%'),('AAPL','$278.11','-0.21%'),('META','$638.70','+1.05%')])
        watch_panel.layout().addWidget(watch_table)
        mid.addWidget(watch_panel, 1)
        layout.addLayout(mid, 2)

        bottom = QHBoxLayout(); bottom.setSpacing(14)
        positions = self.panel('OPEN POSITIONS')
        pos_table = self.table(['SYMBOL','SHARES','VALUE','UNREALIZED P&L'], [
            ('NVDA','50','$9,421.00','+$840.00'),('AMD','40','$8,952.40','+$320.00'),('SPY','30','$20,529.60','+$510.00'),('MSFT','12','$6,259.80','+$184.50')])
        positions.layout().addWidget(pos_table)
        bottom.addWidget(positions, 2)
        summary = self.panel('RISK SNAPSHOT')
        for label, value in [('Portfolio exposure','$45,162.80'),('Largest holding','SPY · 45.1%'),('Daily risk limit','2.0%'),('Current drawdown','0.4%')]:
            row = QHBoxLayout(); a=QLabel(label); a.setStyleSheet('color:#8496a5'); b=QLabel(value); b.setStyleSheet('font-weight:700;')
            row.addWidget(a); row.addStretch(); row.addWidget(b); summary.layout().addLayout(row)
        bottom.addWidget(summary, 1)
        layout.addLayout(bottom, 2)

    def metric(self, name, value, foot, positive):
        p=self.panel(); l=p.layout(); label=QLabel(name); label.setObjectName('metricLabel'); val=QLabel(value); val.setObjectName('metricValue')
        if positive is True: val.setStyleSheet('color:#72dda0;font-size:23px;font-weight:700;')
        f=QLabel(foot); f.setObjectName('green' if positive is True else 'muted')
        l.addWidget(label); l.addWidget(val); l.addWidget(f); return p

    def panel(self, title=None):
        p=QFrame(); p.setObjectName('panel'); l=QVBoxLayout(p); l.setContentsMargins(15,14,15,14); l.setSpacing(10)
        if title:
            t=QLabel(title); t.setObjectName('sectionTitle'); l.addWidget(t)
        return p


    def table(self, headers, rows):
        t=QTableWidget(len(rows), len(headers)); t.setHorizontalHeaderLabels(headers); t.verticalHeader().setVisible(False); t.setEditTriggers(QTableWidget.NoEditTriggers); t.setSelectionBehavior(QTableWidget.SelectRows); t.setAlternatingRowColors(False)
        t.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch); t.setMinimumHeight(205)
        for r,row in enumerate(rows):
            for c,val in enumerate(row):
                item=QTableWidgetItem(val); item.setTextAlignment(Qt.AlignVCenter | (Qt.AlignLeft if c==0 else Qt.AlignRight))
                if c==len(row)-1 and (val.startswith('+') or val.startswith('-')):
                    item.setForeground(Qt.green if val.startswith('+') else Qt.red)
                t.setItem(r,c,item)
        return t

    def chart_widget(self):
        from PySide6.QtWidgets import QWidget
        from PySide6.QtGui import QPainter, QPen
        from PySide6.QtCore import QPointF
        class Chart(QWidget):
            def paintEvent(self, event):
                painter=QPainter(self); painter.setRenderHint(QPainter.Antialiasing)
                w=self.width(); h=self.height(); pad=18
                painter.setPen(QPen(Qt.darkGray,1,Qt.DotLine))
                for i in range(5):
                    y=pad+(h-2*pad)*i/4; painter.drawLine(pad,int(y),w-pad,int(y))
                vals=[30,34,32,38,36,41,39,46,44,49,45,52,50,57,54,61,58,65,62,70,67,74,71,78,75,82]
                mn=min(vals); mx=max(vals); pts=[]
                for i,v in enumerate(vals): pts.append(QPointF(pad+i*(w-2*pad)/(len(vals)-1), h-pad-(v-mn)*(h-2*pad)/(mx-mn)))
                painter.setPen(QPen(Qt.green,2)); painter.drawPolyline(pts)
                painter.setPen(QPen(Qt.gray)); painter.drawText(pad,h-2,'9:30'); painter.drawText(w/2,h-2,'12:00'); painter.drawText(w-pad-35,h-2,'16:00')
        c=Chart(); c.setMinimumHeight(225); return c
