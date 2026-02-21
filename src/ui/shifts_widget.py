# واجهة إدارة الشفتات (عرض، إضافة، بحث، تقارير)
from PyQt6.QtWidgets import QWidget, QLabel, QVBoxLayout, QHBoxLayout, QPushButton, QTableWidget, QTableWidgetItem, QHeaderView, QLineEdit
from PyQt6.QtGui import QFont
from PyQt6.QtCore import Qt
from src.models.local_db import get_connection

class ShiftsWidget(QWidget):
    def __init__(self, user_id, role):
        super().__init__()
        self.user_id = user_id
        self.role = role
        self.setLayoutDirection(Qt.LayoutDirection.RightToLeft)
        from .style_glass_ios import STYLE_GLASS_IOS
        self.setStyleSheet(STYLE_GLASS_IOS)
        self._setup_ui()
        self.load_shifts()

    def _style(self):
        return """
        QLabel.title {
            color: #1769aa;
            font-size: 22px;
            font-family: 'Noto Kufi Arabic', 'Cairo', 'Tajawal';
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
            font-family: 'Noto Kufi Arabic', 'Cairo', 'Tajawal';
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
        QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {
            height: 0px;
        }
        QPushButton {
            background-color: #43a047;
            color: white;
            border-radius: 18px;
            padding: 10px 24px;
            font-size: 16px;
            font-family: 'Cairo', 'Tajawal';
            font-weight: bold;
            margin: 0 6px;
        }
        QPushButton#addBtn {
            background-color: #2196f3;
            border-radius: 22px;
        }
        QPushButton#addBtn:hover {
            background-color: #1769aa;
        }
        QLineEdit {
            border-radius: 14px;
            border: 1.5px solid #bbdefb;
            padding: 8px 14px;
            font-size: 15px;
            font-family: 'Cairo', 'Tajawal';
        }
        """

    def _setup_ui(self):
        # نظام تقييم وملاحظات لكل ممرض (للأدمن فقط)
        if self.role == "admin":
            from PyQt6.QtWidgets import QTableWidget, QTableWidgetItem, QHeaderView, QSpinBox, QLineEdit, QPushButton, QMessageBox, QComboBox
            c = get_connection().cursor()
            c.execute("SELECT id, name FROM users WHERE role='nurse'")
            nurses = c.fetchall()
            eval_table = QTableWidget()
            eval_table.setColumnCount(3)
            eval_table.setHorizontalHeaderLabels(["الممرض", "التقييم (من 10)", "ملاحظة"])
            eval_table.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
            eval_table.setRowCount(len(nurses))
            for i, (nurse_id, nurse_name) in enumerate(nurses):
                eval_table.setItem(i, 0, QTableWidgetItem(nurse_name))
                spin = QSpinBox()
                spin.setRange(0, 10)
                eval_table.setCellWidget(i, 1, spin)
                note = QLineEdit()
                note.setPlaceholderText("اكتب ملاحظة...")
                eval_table.setCellWidget(i, 2, note)
            def save_evals():
                conn = get_connection()
                c = conn.cursor()
                c.execute("CREATE TABLE IF NOT EXISTS nurse_evals (nurse_id INTEGER, eval INTEGER, note TEXT, week INTEGER, year INTEGER, PRIMARY KEY(nurse_id, week, year))")
                import datetime
                today = datetime.date.today()
                week = today.isocalendar()[1]
                year = today.year
                for i, (nurse_id, nurse_name) in enumerate(nurses):
                    eval_val = eval_table.cellWidget(i, 1).value()
                    note_val = eval_table.cellWidget(i, 2).text()
                    c.execute("INSERT OR REPLACE INTO nurse_evals (nurse_id, eval, note, week, year) VALUES (?, ?, ?, ?, ?)", (nurse_id, eval_val, note_val, week, year))
                conn.commit()
                conn.close()
                QMessageBox.information(eval_table, "تم الحفظ", "تم حفظ تقييمات الممرضين بنجاح!", QMessageBox.StandardButton.Ok)
            save_btn = QPushButton("حفظ التقييمات والملاحظات")
            save_btn.setStyleSheet("background: #43a047; color: white; border-radius: 18px; font-size: 16px; padding: 10px 24px; margin-top: 18px;")
            save_btn.clicked.connect(save_evals)
            vbox.addWidget(QLabel("تقييم وملاحظات الممرضين:"))
            vbox.addWidget(eval_table)
            vbox.addWidget(save_btn)
            # جدول روستر أسبوعي للممرضين (للأدمن فقط)
            week_days = ["السبت", "الأحد", "الإثنين", "الثلاثاء", "الأربعاء", "الخميس", "الجمعة"]
            roster_table = QTableWidget()
            roster_table.setColumnCount(8)
            roster_table.setHorizontalHeaderLabels(["الممرض"] + week_days)
            roster_table.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
            roster_table.setRowCount(len(nurses))
            for i, (nurse_id, nurse_name) in enumerate(nurses):
                roster_table.setItem(i, 0, QTableWidgetItem(nurse_name))
                for j in range(1, 8):
                    combo = QComboBox()
                    combo.addItems(["", "A (صباحي)", "B (ظهر)", "C (سهر)", "A+B", "A+C", "B+C", "A+B+C"])
                    roster_table.setCellWidget(i, j, combo)
            def save_roster():
                conn = get_connection()
                c = conn.cursor()
                today = datetime.date.today()
                week_start = today - datetime.timedelta(days=today.weekday())
                for i, (nurse_id, nurse_name) in enumerate(nurses):
                    for j in range(1, 8):
                        day_date = week_start + datetime.timedelta(days=j-1)
                        shift_val = roster_table.cellWidget(i, j).currentText()
                        if shift_val:
                            periods = []
                            if "A" in shift_val: periods.append("A")
                            if "B" in shift_val: periods.append("B")
                            if "C" in shift_val: periods.append("C")
                            for period in periods:
                                c.execute("INSERT OR IGNORE INTO shifts (nurse_id, shift_type, date, start_time, end_time) VALUES (?, ?, ?, ?, ?)",
                                    (nurse_id, period, day_date.strftime('%Y-%m-%d'), "08:00" if period=="A" else "14:00" if period=="B" else "20:00", "14:00" if period=="A" else "20:00" if period=="B" else "08:00"))
                conn.commit()
                conn.close()
                QMessageBox.information(roster_table, "تم الحفظ", "تم حفظ الروستر الأسبوعي بنجاح!", QMessageBox.StandardButton.Ok)
            save_btn_roster = QPushButton("حفظ الروستر الأسبوعي")
            save_btn_roster.setStyleSheet("background: #2196f3; color: white; border-radius: 18px; font-size: 16px; padding: 10px 24px; margin-top: 18px;")
            save_btn_roster.clicked.connect(save_roster)
            vbox.addWidget(QLabel("تصميم الروستر الأسبوعي للممرضين:"))
            vbox.addWidget(roster_table)
            vbox.addWidget(save_btn_roster)
        from PyQt6.QtWidgets import QLabel, QLineEdit, QPushButton, QTableWidget, QHeaderView, QHBoxLayout
        title = QLabel("إدارة الشفتات")
        title.setObjectName("title")
        title.setFont(QFont("Noto Kufi Arabic", 20, QFont.Weight.Bold))
        search_box = QLineEdit()
        search_box.setPlaceholderText("بحث عن شفت...")
        search_box.textChanged.connect(self.filter_shifts)
        add_btn = QPushButton("إضافة شفت جديد")
        add_btn.setObjectName("addBtn")
        add_btn.clicked.connect(self.add_shift)
        hbox = QHBoxLayout()
        hbox.addWidget(search_box)
        hbox.addWidget(add_btn)
        self.table = QTableWidget()
        self.table.setColumnCount(5)
        self.table.setHorizontalHeaderLabels(["الممرض", "النوع", "التاريخ", "من", "إلى"])
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        self.table.setVerticalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAsNeeded)
        self.table.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAsNeeded)
        self.table.setShowGrid(True)
        self.table.setAlternatingRowColors(True)
        vbox = QVBoxLayout()
        vbox.addWidget(title)
        vbox.addLayout(hbox)
        vbox.addWidget(self.table)
        # جدول متابعة الشفتات الحالية لكل ممرض (للأدمن فقط)
        if self.role == "admin":
            from PyQt6.QtWidgets import QTableWidget, QTableWidgetItem, QHeaderView
            current_table = QTableWidget()
            current_table.setColumnCount(6)
            current_table.setHorizontalHeaderLabels(["الممرض", "النوع", "التاريخ", "من", "إلى", "الحالة"])
            current_table.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
            from src.models.local_db import get_connection
            import datetime
            today = datetime.date.today().strftime('%Y-%m-%d')
            conn = get_connection()
            c = conn.cursor()
            c.execute("SELECT nurse_id, shift_type, date, start_time, end_time FROM shifts WHERE date=?", (today,))
            rows = c.fetchall()
            nurse_names = {}
            for row in rows:
                nurse_id = row[0]
                if nurse_id not in nurse_names:
                    c.execute("SELECT name FROM users WHERE id=?", (nurse_id,))
                    nurse_names[nurse_id] = c.fetchone()[0] if c.fetchone() else "---"
            current_table.setRowCount(len(rows))
            for i, row in enumerate(rows):
                nurse_id, shift_type, date, start_time, end_time = row
                current_table.setItem(i, 0, QTableWidgetItem(nurse_names.get(nurse_id, "---")))
                current_table.setItem(i, 1, QTableWidgetItem(str(shift_type)))
                current_table.setItem(i, 2, QTableWidgetItem(str(date)))
                current_table.setItem(i, 3, QTableWidgetItem(str(start_time)))
                current_table.setItem(i, 4, QTableWidgetItem(str(end_time)))
                current_table.setItem(i, 5, QTableWidgetItem("جاري"))
            conn.close()
            vbox.addWidget(QLabel("الشفتات الجارية اليوم:"))
            vbox.addWidget(current_table)
        self.setLayout(vbox)
        self.search_box = search_box

    def load_shifts(self):
        conn = get_connection()
        c = conn.cursor()
        if self.role == "admin":
            c.execute("SELECT nurse_id, shift_type, date, start_time, end_time FROM shifts")
        else:
            c.execute("SELECT nurse_id, shift_type, date, start_time, end_time FROM shifts WHERE nurse_id=?", (self.user_id,))
        rows = c.fetchall()
        conn.close()
        self.shifts = rows
        self.display_shifts(rows)

    def display_shifts(self, rows):
        self.table.setRowCount(len(rows))
        for i, row in enumerate(rows):
            for j, val in enumerate(row):
                item = QTableWidgetItem(str(val))
                item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
                self.table.setItem(i, j, item)

    def filter_shifts(self, text):
        filtered = [s for s in self.shifts if text.strip() in str(s)]
        self.display_shifts(filtered)

    def add_shift(self):
        from PyQt6.QtWidgets import QDialog, QLabel, QVBoxLayout, QHBoxLayout, QPushButton, QLineEdit, QMessageBox, QTableWidget, QTableWidgetItem
        from src.controllers.shift_handover import ShiftHandover
        class HandoverDialog(QDialog):
            def __init__(self, prev_nurse):
                super().__init__()
                self.setWindowTitle("تأكيد استلام الشفت")
                self.setStyleSheet("background-color: #e3f2fd; border-radius: 18px;")
                self.setFixedSize(500, 420)
                vbox = QVBoxLayout()
                vbox.setAlignment(Qt.AlignmentFlag.AlignTop)
                title = QLabel(f"استلام الشفت من {prev_nurse}")
                title.setFont(QFont("Noto Kufi Arabic", 18, QFont.Weight.Bold))
                title.setStyleSheet("color: #1769aa;")
                vbox.addWidget(title)
                supplies_table = QTableWidget()
                supplies_table.setColumnCount(3)
                supplies_table.setHorizontalHeaderLabels(["الصنف", "العدد المستلم", "العدد الثابت"])
                supplies_table.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
                conn = get_connection()
                c = conn.cursor()
                c.execute("SELECT id, name, quantity FROM supplies")
                supplies = c.fetchall()
                conn.close()
                supplies_inputs = {}
                for i, (sid, name, qty) in enumerate(supplies):
                    supplies_table.insertRow(i)
                    supplies_table.setItem(i, 0, QTableWidgetItem(name))
                    input_qty = QLineEdit()
                    input_qty.setPlaceholderText("أدخل العدد المستلم")
                    supplies_table.setCellWidget(i, 1, input_qty)
                    supplies_table.setItem(i, 2, QTableWidgetItem(str(qty)))
                    supplies_inputs[sid] = input_qty
                vbox.addWidget(supplies_table)
                prev_pass_label = QLabel("كلمة مرور الممرض السابق:")
                prev_pass_input = QLineEdit()
                prev_pass_input.setEchoMode(QLineEdit.EchoMode.Password)
                vbox.addWidget(prev_pass_label)
                vbox.addWidget(prev_pass_input)
                confirm_btn = QPushButton("تأكيد الاستلام")
                confirm_btn.setStyleSheet("background-color: #43a047; color: white; border-radius: 18px; font-size: 16px; padding: 10px 24px;")
                def confirm():
                    supplies_received = {sid: int(inp.text() or 0) for sid, inp in supplies_inputs.items()}
                    success, msg = ShiftHandover.confirm_handover(self.user_id, prev_nurse, prev_pass_input.text(), supplies_received)
                    if success:
                        QMessageBox.information(self, "نجاح الاستلام", msg, QMessageBox.StandardButton.Ok)
                        self.accept()
                    else:
                        QMessageBox.critical(self, "خطأ", msg, QMessageBox.StandardButton.Ok)
                confirm_btn.clicked.connect(confirm)
                vbox.addWidget(confirm_btn)
                self.setLayout(vbox)
        # جلب اسم الممرض السابق
        last_shift = ShiftHandover.get_last_shift()
        if last_shift:
            prev_nurse_id = last_shift[1]
            conn = get_connection()
            c = conn.cursor()
            c.execute("SELECT username FROM users WHERE id=?", (prev_nurse_id,))
            prev_nurse = c.fetchone()[0]
            conn.close()
            dlg = HandoverDialog(prev_nurse)
            dlg.exec()
        else:
            QMessageBox.warning(self, "لا يوجد شفت سابق", "لا يوجد شفت سابق لاستلام المستهلكات.")
