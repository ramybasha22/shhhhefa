# واجهة إدارة المستهلكات (عرض، بحث، إضافة، تعديل، حذف)
from PyQt6.QtWidgets import QWidget, QLabel, QVBoxLayout, QHBoxLayout, QPushButton, QTableWidget, QTableWidgetItem, QHeaderView, QLineEdit
from PyQt6.QtGui import QFont
from PyQt6.QtCore import Qt
from src.models.local_db import get_connection

class SuppliesWidget(QWidget):
    def __init__(self, user_role="nurse"):
        super().__init__()
        self.user_role = user_role
        self.setLayoutDirection(Qt.LayoutDirection.RightToLeft)
        from .style_glass_ios import STYLE_GLASS_IOS
        self.setStyleSheet(STYLE_GLASS_IOS)
        self._setup_ui()
        self.load_supplies()

    def _style(self):
        return """
        QLabel.title {
            color: #1769aa;
            font-size: 22px;
            font-family: 'Noto Kufi Arabic', 'Cairo', 'Tajawal', 'Arial';
            font-weight: bold;
        }
        QTableWidget {
            background: #fff;
            border-radius: 18px;
            font-size: 16px;
            border: 1.5px solid #e3f2fd;
            selection-background-color: #e3f2fd;
            selection-color: #1769aa;
            gridline-color: #bbdefb;
        }
        QHeaderView::section {
            background-color: #e3f2fd;
            color: #1769aa;
            font-size: 16px;
            font-family: 'Noto Kufi Arabic', 'Cairo', 'Tajawal', 'Arial';
            border-radius: 18px;
            padding: 8px;
        }
        QScrollBar:vertical {
            border: none;
            background: #e3f2fd;
            width: 16px;
            margin: 16px 0 16px 0;
            border-radius: 8px;
        }
        QScrollBar::handle:vertical {
            background: #2196f3;
            min-height: 30px;
            border-radius: 8px;
        }
            # ...existing code...
        }
        QPushButton {
            background-color: #43a047;
            color: white;
            border-radius: 18px;
            padding: 10px 24px;
            font-size: 16px;
            font-family: 'Cairo', 'Tajawal', 'Arial';
            font-weight: bold;
            margin: 0 6px;
        }
        QPushButton#addBtn {
            background-color: #2196f3;
            border-radius: 22px;
        }
            # ...existing code...
        }
        QLineEdit {
            border-radius: 14px;
            border: 1.5px solid #bbdefb;
            padding: 8px 14px;
            font-size: 15px;
            font-family: 'Cairo', 'Tajawal', 'Arial';
        }
        """

    def _setup_ui(self):
        title = QLabel("إدارة المستهلكات")
        title.setObjectName("title")
        title.setFont(QFont("Noto Kufi Arabic", 20, QFont.Weight.Bold))
        search_box = QLineEdit()
        search_box.setPlaceholderText("بحث عن صنف...")
        search_box.textChanged.connect(self.filter_supplies)
        hbox = QHBoxLayout()
        hbox.addWidget(search_box)
        if self.user_role == "admin":
            add_btn = QPushButton("إضافة صنف جديد")
            add_btn.setObjectName("addBtn")
            add_btn.clicked.connect(self.add_supply)
            hbox.addWidget(add_btn)
        self.table = QTableWidget()
        if self.user_role == "admin":
            self.table.setColumnCount(5)
            self.table.setHorizontalHeaderLabels(["الاسم", "الفئة", "الكمية", "التكلفة", "العدد الثابت"])
        else:
            self.table.setColumnCount(5)
            self.table.setHorizontalHeaderLabels(["رقم", "المستهلكات", "العدد الثابت", "العدد المستلم", "التحقق"])
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        self.table.setVerticalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAsNeeded)
        self.table.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAsNeeded)
        self.table.setShowGrid(True)
        self.table.setAlternatingRowColors(True)
        vbox = QVBoxLayout()
        vbox.addWidget(title)
        vbox.addLayout(hbox)
        vbox.addWidget(self.table)
        # جدول النواقص
        if self.user_role != "admin":
            self.missing_table = QTableWidget()
            self.missing_table.setColumnCount(3)
            self.missing_table.setHorizontalHeaderLabels(["المستهلكات الناقصة", "العدد الثابت", "المتبقي"])
            self.missing_table.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
            vbox.addWidget(self.missing_table)
            confirm_btn = QPushButton("تأكيد الاستلام")
            confirm_btn.setStyleSheet("background: #43a047; color: white; border-radius: 18px; font-size: 16px; padding: 10px 24px; margin-top: 18px;")
            confirm_btn.clicked.connect(self.confirm_supplies)
            vbox.addWidget(confirm_btn)
        self.setLayout(vbox)
        self.search_box = search_box

    def load_supplies(self):
        conn = get_connection()
        c = conn.cursor()
        if self.user_role == "admin":
            c.execute("SELECT name, category, quantity, cost, fixed_quantity FROM supplies")
            rows = c.fetchall()
            conn.close()
            self.supplies = rows
            self.display_supplies(rows)
        else:
            c.execute("SELECT id, name, fixed_quantity FROM supplies")
            rows = c.fetchall()
            conn.close()
            self.supplies = rows
            self.display_supplies(rows)

    def display_supplies(self, rows):
        self.table.setRowCount(len(rows))
        if self.user_role == "admin":
            for i, row in enumerate(rows):
                for j, val in enumerate(row):
                    item = QTableWidgetItem(str(val))
                    item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
                    self.table.setItem(i, j, item)
                edit_btn = QPushButton("تعديل العدد الثابت")
                edit_btn.setFont(QFont("Tajawal", 13, QFont.Weight.Bold))
                edit_btn.clicked.connect(lambda _, row_idx=i: self.edit_fixed_quantity(row_idx))
                self.table.setCellWidget(i, 4, edit_btn)
        else:
            self.input_boxes = {}
            for i, row in enumerate(rows):
                self.table.setItem(i, 0, QTableWidgetItem(str(row[0])))
                self.table.setItem(i, 1, QTableWidgetItem(str(row[1])))
                self.table.setItem(i, 2, QTableWidgetItem(str(row[2])))
                input_box = QLineEdit()
                input_box.setPlaceholderText("أدخل العدد المستلم")
                input_box.setStyleSheet("border-radius: 10px; border: 1.5px solid #bbdefb; padding: 6px 10px; font-size: 14px;")
                self.table.setCellWidget(i, 3, input_box)
                self.input_boxes[row[0]] = input_box
                verify_item = QTableWidgetItem("")
                verify_item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
                self.table.setItem(i, 4, verify_item)
            self.table.resizeRowsToContents()
            self.table.resizeColumnsToContents()
            self.missing_table.setRowCount(0)
    def confirm_supplies(self):
        from PyQt6.QtWidgets import QInputDialog, QMessageBox
        missing = []
        for i, row in enumerate(self.supplies):
            supply_id, name, fixed_qty = row
            received = self.input_boxes[supply_id].text()
            try:
                received_qty = int(received)
            except:
                received_qty = 0
            if received_qty == fixed_qty:
                self.table.setItem(i, 4, QTableWidgetItem("✔"))
            else:
                diff = fixed_qty - received_qty
                self.table.setItem(i, 4, QTableWidgetItem(f"- {diff}"))
                missing.append((name, fixed_qty, diff))
        # عرض النواقص في جدول منفصل
        self.missing_table.setRowCount(len(missing))
        for i, (name, fixed_qty, diff) in enumerate(missing):
            self.missing_table.setItem(i, 0, QTableWidgetItem(name))
            self.missing_table.setItem(i, 1, QTableWidgetItem(str(fixed_qty)))
            self.missing_table.setItem(i, 2, QTableWidgetItem(str(diff)))
        # تأكيد بكلمة مرور الممرض الحالي والسابق
        nurse_pass, ok1 = QInputDialog.getText(self, "كلمة مرورك", "أدخل كلمة مرورك:")
        prev_pass, ok2 = QInputDialog.getText(self, "كلمة مرور الممرض السابق", "أدخل كلمة مرور الممرض السابق:")
        if ok1 and ok2:
            # تحقق من كلمة المرور (يمكن ربطها بقاعدة البيانات لاحقاً)
            QMessageBox.information(self, "تم التأكيد", "تم تأكيد الاستلام والمراجعة بنجاح!", QMessageBox.StandardButton.Ok)
    def edit_fixed_quantity(self, row_idx):
        from PyQt6.QtWidgets import QInputDialog, QMessageBox
        conn = get_connection()
        c = conn.cursor()
        supply_name = self.table.item(row_idx, 0).text()
        new_val, ok = QInputDialog.getInt(self, "تعديل العدد الثابت", f"أدخل العدد الثابت الجديد لـ {supply_name}", 5, 1, 100)
        if ok:
            c.execute("UPDATE supplies SET fixed_quantity=? WHERE name=?", (new_val, supply_name))
            conn.commit()
            conn.close()
            QMessageBox.information(self, "تم التعديل", "تم تعديل العدد الثابت بنجاح!", QMessageBox.StandardButton.Ok)
            self.load_supplies()
        else:
            conn.close()

    def filter_supplies(self, text):
        filtered = [s for s in self.supplies if text.strip() in s[0]]
        self.display_supplies(filtered)

    def add_supply(self):
        if self.user_role != "admin":
            return
        # نافذة إضافة صنف جديد (لاحقاً)
        pass
