# واجهة إدارة المناوبات (Roster)
from PyQt6.QtWidgets import QWidget, QLabel, QVBoxLayout, QHBoxLayout, QPushButton, QTableWidget, QTableWidgetItem, QHeaderView, QLineEdit
from PyQt6.QtGui import QFont
from PyQt6.QtCore import Qt

class RosterWidget(QWidget):
    def __init__(self, user_id, role):
        super().__init__()
        self.user_id = user_id
        self.role = role
        self.setLayoutDirection(Qt.LayoutDirection.RightToLeft)
        from .style_glass_ios import STYLE_GLASS_IOS
        self.setStyleSheet(STYLE_GLASS_IOS)
        self._setup_ui()
        self.load_roster()

    def _setup_ui(self):
        title = QLabel("جدول المناوبات")
        title.setFont(QFont("Noto Kufi Arabic", 20, QFont.Weight.Bold))
        search_box = QLineEdit()
        search_box.setPlaceholderText("بحث عن مناوبة...")
        search_box.textChanged.connect(self.filter_roster)
        add_btn = QPushButton("إضافة مناوبة")
        add_btn.setObjectName("addBtn")
        add_btn.clicked.connect(self.add_roster)
        hbox = QHBoxLayout()
        hbox.addWidget(search_box)
        hbox.addWidget(add_btn)
        self.table = QTableWidget()
        self.table.setColumnCount(5)
        self.table.setHorizontalHeaderLabels(["الممرض", "اليوم", "التاريخ", "من", "إلى"])
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        vbox = QVBoxLayout()
        vbox.addWidget(title)
        vbox.addLayout(hbox)
        vbox.addWidget(self.table)
        self.setLayout(vbox)
        self.search_box = search_box

    def load_roster(self):
        # TODO: جلب المناوبات من قاعدة البيانات
        # مثال بيانات تجريبية
        self.roster = [
            ("ممرض 1", "الأحد", "2024-06-01", "08:00", "16:00"),
            ("ممرض 2", "الإثنين", "2024-06-02", "16:00", "00:00"),
        ]
        self.display_roster(self.roster)

    def display_roster(self, rows):
        self.table.setRowCount(len(rows))
        for i, row in enumerate(rows):
            for j, val in enumerate(row):
                item = QTableWidgetItem(str(val))
                item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
                self.table.setItem(i, j, item)

    def filter_roster(self, text):
        filtered = [r for r in self.roster if text.strip() in str(r)]
        self.display_roster(filtered)

    def add_roster(self):
        # TODO: نافذة إضافة مناوبة جديدة
        pass
