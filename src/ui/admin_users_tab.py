# تبويب إدارة المستخدمين (إضافة/تعديل/حذف/بحث)
from PyQt6.QtWidgets import QWidget, QLabel, QVBoxLayout, QPushButton, QTableWidget, QTableWidgetItem, QHBoxLayout, QLineEdit, QFileDialog, QHeaderView, QFrame
from PyQt6.QtGui import QFont, QPixmap
from PyQt6.QtCore import Qt

class AdminUsersTab(QWidget):
    def __init__(self):
        super().__init__()
        main_layout = QHBoxLayout()
        # شريط جانبي احترافي
        sidebar = QFrame()
        sidebar.setObjectName("sidebar")
        sidebar.setFixedWidth(180)
        sidebar_layout = QVBoxLayout()
        sidebar_layout.setAlignment(Qt.AlignmentFlag.AlignTop)
        logo = QLabel("مستشفى الشفاء التخصصي")
        logo.setFont(QFont("Noto Kufi Arabic", 15, QFont.Weight.Bold))
        logo.setStyleSheet("color: #1769aa; margin: 18px 0;")
        sidebar_layout.addWidget(logo)
        btn_users = QPushButton("إدارة المستخدمين")
        btn_users.setStyleSheet("background: #2196f3; color: white; border-radius: 14px; font-size: 15px; padding: 10px 18px; margin-bottom: 8px;")
        btn_supplies = QPushButton("إدارة المستهلكات")
        btn_supplies.setStyleSheet("background: #43a047; color: white; border-radius: 14px; font-size: 15px; padding: 10px 18px; margin-bottom: 8px;")
        btn_shifts = QPushButton("الشفتات")
        btn_shifts.setStyleSheet("background: #ff9800; color: white; border-radius: 14px; font-size: 15px; padding: 10px 18px; margin-bottom: 8px;")
        btn_reports = QPushButton("التقارير")
        btn_reports.setStyleSheet("background: #1769aa; color: white; border-radius: 14px; font-size: 15px; padding: 10px 18px; margin-bottom: 8px;")
        sidebar_layout.addWidget(btn_users)
        sidebar_layout.addWidget(btn_supplies)
        sidebar_layout.addWidget(btn_shifts)
        sidebar_layout.addWidget(btn_reports)
        sidebar_layout.addStretch()
        sidebar.setLayout(sidebar_layout)
        # محتوى رئيسي
        vbox = QVBoxLayout()
        title = QLabel("إدارة حسابات الممرضين")
        title.setFont(QFont("Tajawal", 20, QFont.Weight.Bold))
        vbox.addWidget(title)
        search_box = QLineEdit()
        search_box.setPlaceholderText("بحث بالاسم أو رقم الهاتف أو اليوزر نيم...")
        vbox.addWidget(search_box)
        self.table = QTableWidget()
        self.table.setColumnCount(7)
        self.table.setHorizontalHeaderLabels(["الاسم", "الهاتف", "البيانات", "الصورة", "يوزر نيم", "تعديل", "حذف"])
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        vbox.addWidget(self.table)
        self.load_nurses()
        search_box.textChanged.connect(self.search_nurses)
        add_btn = QPushButton("إضافة ممرض جديد")
        add_btn.setFont(QFont("Tajawal", 15, QFont.Weight.Bold))
        add_btn.clicked.connect(self.add_nurse)
        vbox.addWidget(add_btn)
        main_layout.addWidget(sidebar)
        main_layout.addLayout(vbox)
        self.setLayout(main_layout)
        # ربط أزرار القائمة الجانبية بتغيير التبويب
        btn_users.clicked.connect(lambda: self._switch_tab('users'))
        btn_supplies.clicked.connect(lambda: self._switch_tab('supplies'))
        btn_shifts.clicked.connect(lambda: self._switch_tab('shifts'))
        btn_reports.clicked.connect(lambda: self._switch_tab('reports'))

    def _switch_tab(self, tab_name):
        # يجب أن يتم الربط مع AdminPanel أو التبويب الرئيسي
        # هنا placeholder: يمكن الربط لاحقاً مع التبويب الرئيسي
        print(f"[DEBUG] Switching to tab: {tab_name}")
        # TODO: ربط الوظائف الفعلية لاحقاً

    def add_nurse(self):
        from .nurse_profile_dialog import NurseProfileDialog
        dlg = NurseProfileDialog(on_save=self.save_nurse)
        dlg.exec()

    def save_nurse(self, data):
        from src.models.nurse import NurseModel
        NurseModel.add_nurse(data)
        self.load_nurses()

    def edit_nurse(self, row):
        from .nurse_profile_dialog import NurseProfileDialog
        nurse_id = self.table.item(row, 0).data(Qt.ItemDataRole.UserRole)
        data = {
            'name': self.table.item(row, 0).text(),
            'phone': self.table.item(row, 1).text(),
            'info': self.table.item(row, 2).text(),
            'img': self.table.item(row, 3).text(),
            'username': self.table.item(row, 4).text(),
        }
        dlg = NurseProfileDialog(nurse_data=data, on_save=lambda d: self.update_nurse(nurse_id, d))
        dlg.exec()

    def update_nurse(self, nurse_id, data):
        from src.models.nurse import NurseModel
        NurseModel.update_nurse(nurse_id, data)
        self.load_nurses()

    def delete_nurse(self, nurse_id):
        from src.models.nurse import NurseModel
        NurseModel.delete_nurse(nurse_id)
        self.load_nurses()

    def load_nurses(self, search=None):
        from src.models.nurse import NurseModel
        nurses = NurseModel.get_all(search)
        self.table.setRowCount(len(nurses))
        for i, nurse in enumerate(nurses):
            for j in range(5):
                item = QTableWidgetItem(str(nurse[j+1]))
                if j == 0:
                    item.setData(Qt.ItemDataRole.UserRole, nurse[0])
                self.table.setItem(i, j, item)
            edit_btn = QPushButton("تعديل")
            edit_btn.setFont(QFont("Tajawal", 13, QFont.Weight.Bold))
            edit_btn.clicked.connect(lambda _, row=i: self.edit_nurse(row))
            self.table.setCellWidget(i, 5, edit_btn)
            del_btn = QPushButton("حذف")
            del_btn.setFont(QFont("Tajawal", 13, QFont.Weight.Bold))
            del_btn.clicked.connect(lambda _, nid=nurse[0]: self.delete_nurse(nid))
            self.table.setCellWidget(i, 6, del_btn)

    def search_nurses(self, text):
        self.load_nurses(text)
