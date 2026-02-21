# لوحة التحكم الرئيسية (Dashboard) مع عناصر بصرية حديثة
from PyQt6.QtWidgets import QWidget, QLabel, QHBoxLayout, QVBoxLayout, QFrame
from PyQt6.QtGui import QFont, QColor
from PyQt6.QtCore import Qt

class DashboardWidget(QWidget):
    def __init__(self, username, user_id=None):
        super().__init__()
        self.username = username
        self.user_id = user_id
        self.setLayoutDirection(Qt.LayoutDirection.RightToLeft)
        from .style_glass_ios import STYLE_GLASS_IOS
        self.setStyleSheet(STYLE_GLASS_IOS)
        self._setup_ui()

    def _style(self):
        return """
        QLabel.title {
            color: #1769aa;
            font-size: 28px;
            font-family: 'Noto Kufi Arabic', 'Cairo', 'Tajawal', 'Arial';
            font-weight: bold;
        }
        QFrame.card {
            background: qlineargradient(x1:0, y1:0, x2:1, y2:1, stop:0 #e3f2fd, stop:1 #bbdefb);
            border-radius: 18px;
            border: 1px solid #90caf9;
            padding: 18px;
        }
        QLabel.value {
            color: #2196f3;
            font-size: 32px;
            font-family: 'Cairo', 'Tajawal', 'Arial';
            font-weight: bold;
        }
        QLabel.label {
            color: #333;
            font-size: 16px;
        }
        """

    def _setup_ui(self):
        title = QLabel("لوحة التحكم")
        title.setObjectName("title")
        title.setAlignment(Qt.AlignmentFlag.AlignRight)
        title.setFont(QFont("Noto Kufi Arabic", 24, QFont.Weight.Bold))
        # بطاقات إحصائية تفاعلية
        cards_layout = QHBoxLayout()
        cards_layout.setSpacing(18)
        from src.models.local_db import get_connection
        import datetime
        def get_stats():
            conn = get_connection()
            c = conn.cursor()
            today = datetime.date.today()
            week_start = today - datetime.timedelta(days=today.weekday())
            week_end = week_start + datetime.timedelta(days=6)
            c.execute("SELECT COUNT(*) FROM shifts WHERE nurse_id=? AND date BETWEEN ? AND ?", (self.user_id, week_start.strftime('%Y-%m-%d'), week_end.strftime('%Y-%m-%d')))
            shift_count = c.fetchone()[0] if self.user_id else 0
            c.execute("SELECT COUNT(*) FROM supplies")
            supplies_count = c.fetchone()[0]
            c.execute("SELECT SUM(quantity) FROM supplies")
            total_stock = c.fetchone()[0] or 0
            c.execute("SELECT SUM(cost*quantity) FROM supplies")
            total_cost = c.fetchone()[0] or 0
            # إحصائيات الممرضين
            c.execute("SELECT COUNT(*) FROM users WHERE role='nurse'")
            nurse_count = c.fetchone()[0]
            conn.close()
            return supplies_count, shift_count, total_stock, total_cost, nurse_count
        supplies_count, shift_count, total_stock, total_cost, nurse_count = get_stats()
        card1 = self._stat_card("عدد المستهلكات", str(supplies_count))
        card2 = self._stat_card("عدد الشفتات هذا الأسبوع", str(shift_count))
        card3 = self._stat_card("المخزون الكلي", str(total_stock))
        card4 = self._stat_card("إجمالي التكاليف", f"{total_cost} ج.م")
        card5 = self._stat_card("عدد الممرضين", str(nurse_count))
        cards_layout.addWidget(card1)
        cards_layout.addWidget(card2)
        cards_layout.addWidget(card3)
        cards_layout.addWidget(card4)
        cards_layout.addWidget(card5)
        # زر تحديث مباشر
        from PyQt6.QtWidgets import QPushButton
        update_btn = QPushButton("تحديث البيانات")
        update_btn.setStyleSheet("background: #1769aa; color: white; border-radius: 18px; font-size: 15px; padding: 8px 18px; margin-top: 12px;")
        def refresh():
            nonlocal supplies_count, shift_count, total_stock, total_cost, nurse_count
            supplies_count, shift_count, total_stock, total_cost, nurse_count = get_stats()
            card1.findChild(QLabel, "value").setText(str(supplies_count))
            card2.findChild(QLabel, "value").setText(str(shift_count))
            card3.findChild(QLabel, "value").setText(str(total_stock))
            card4.findChild(QLabel, "value").setText(f"{total_cost} ج.م")
            card5.findChild(QLabel, "value").setText(str(nurse_count))
        update_btn.clicked.connect(refresh)
        cards_layout.addWidget(update_btn)
        # التخطيط النهائي
        vbox = QVBoxLayout()
        vbox.addWidget(title)
        vbox.addSpacing(18)
        vbox.addLayout(cards_layout)
        # كاردات نصائح طبية وسياسات الجودة وجمل تحفيزية
        advice_layout = QHBoxLayout()
        advice_layout.setSpacing(18)
        advice_cards = [
            ("نصيحة طبية", "اغسل يديك جيداً قبل وبعد التعامل مع المرضى لمنع العدوى."),
            ("سياسة الجودة", "تأكد من تعقيم الأدوات الطبية قبل كل استخدام."),
            ("جملة تحفيزية", "أنت خط الدفاع الأول لصحة المرضى، استمر في العطاء!")
        ]
        for title, text in advice_cards:
            advice_card = QFrame()
            advice_card.setObjectName("card")
            advice_card.setStyleSheet("background: #fffbe7; border: 2px solid #ffd600; border-radius: 18px; padding: 18px;")
            layout = QVBoxLayout()
            lbl_title = QLabel(title)
            lbl_title.setFont(QFont("Noto Kufi Arabic", 16, QFont.Weight.Bold))
            lbl_title.setStyleSheet("color: #ff9800;")
            lbl_text = QLabel(text)
            lbl_text.setFont(QFont("Tajawal", 13))
            lbl_text.setStyleSheet("color: #333;")
            lbl_text.setWordWrap(True)
            layout.addWidget(lbl_title)
            layout.addWidget(lbl_text)
            advice_card.setLayout(layout)
            advice_layout.addWidget(advice_card)
        vbox.addSpacing(18)
        vbox.addLayout(advice_layout)
        vbox.addStretch()
        self.setLayout(vbox)

    def _stat_card(self, label, value):
        card = QFrame()
        card.setObjectName("card")
        card.setFixedSize(200, 120)
        layout = QVBoxLayout()
        val_lbl = QLabel(value)
        val_lbl.setObjectName("value")
        val_lbl.setAlignment(Qt.AlignmentFlag.AlignCenter)
        val_lbl.setFont(QFont("Cairo", 28, QFont.Weight.Bold))
        lbl = QLabel(label)
        lbl.setObjectName("label")
        lbl.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(val_lbl)
        layout.addWidget(lbl)
        card.setLayout(layout)
        return card
