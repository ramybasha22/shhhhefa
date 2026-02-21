# واجهة التقارير (تصدير، فلترة، طباعة، رسوم بيانية)
from PyQt6.QtWidgets import QWidget, QLabel, QVBoxLayout, QPushButton, QHBoxLayout
from PyQt6.QtGui import QFont
from PyQt6.QtCore import Qt

class ReportsWidget(QWidget):
    def __init__(self, user_id, role):
        super().__init__()
        self.user_id = user_id
        self.role = role
        self.setLayoutDirection(Qt.LayoutDirection.RightToLeft)
        from .style_glass_ios import STYLE_GLASS_IOS
        self.setStyleSheet(STYLE_GLASS_IOS)
        self._setup_ui()

    def _style(self):
        return """
        QLabel.title {
            color: #1769aa;
            font-size: 22px;
            font-family: 'Noto Kufi Arabic', 'Cairo', 'Tajawal', 'Arial';
            font-weight: bold;
        }
        QPushButton {
            background-color: #2196f3;
            color: white;
            border-radius: 22px;
            padding: 12px 32px;
            font-size: 17px;
                font-family: 'Cairo', 'Tajawal';
            font-weight: bold;
        }
        QPushButton:hover {
            background-color: #1769aa;
        }
        """

    def _setup_ui(self):
        title = QLabel("التقارير والإحصائيات")
        title.setObjectName("title")
        title.setFont(QFont("Noto Kufi Arabic", 20, QFont.Weight.Bold))
        export_btn = QPushButton("تصدير تقرير")
        export_btn.clicked.connect(self.export_report)
        email_btn = QPushButton("إرسال التقرير للإيميل")
        email_btn.clicked.connect(self.send_report_email)
        vbox = QVBoxLayout()
        vbox.addWidget(title)
        vbox.addWidget(export_btn)
        vbox.addWidget(email_btn)
        from PyQt6.QtWidgets import QTableWidget, QTableWidgetItem, QHeaderView, QComboBox
        filter_layout = QHBoxLayout()
        nurse_filter = QComboBox()
        nurse_filter.setEditable(False)
        nurse_filter.setStyleSheet("font-size: 15px; border-radius: 12px; padding: 6px 18px; background: #e3f2fd; color: #1769aa;")
        nurse_filter.addItem("كل الممرضين")
        from src.models.local_db import get_connection
        conn = get_connection()
        c = conn.cursor()
        c.execute("SELECT id, name FROM users WHERE role='nurse'")
        nurses = c.fetchall()
        nurse_ids = {name: id for id, name in nurses}
        for id, name in nurses:
            nurse_filter.addItem(name)
        filter_layout.addWidget(QLabel("فلترة حسب الممرض:"))
        filter_layout.addWidget(nurse_filter)
        vbox.addLayout(filter_layout)
        report_table = QTableWidget()
        report_table.setColumnCount(6)
        report_table.setHorizontalHeaderLabels(["تاريخ الشفت", "نوع الشفت", "الممرض المستلم", "الممرض المسلم", "وقت البداية", "وقت النهاية"])
        report_table.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        def load_reports():
            import datetime
            today = datetime.date.today()
            week_start = today - datetime.timedelta(days=today.weekday())
            week_end = week_start + datetime.timedelta(days=6)
            nurse_name = nurse_filter.currentText()
            if nurse_name == "كل الممرضين":
                c.execute("SELECT date, shift_type, nurse_id, handover_nurse_id, start_time, end_time FROM shifts WHERE date BETWEEN ? AND ?", (week_start.strftime('%Y-%m-%d'), week_end.strftime('%Y-%m-%d')))
            else:
                nurse_id = nurse_ids.get(nurse_name)
                c.execute("SELECT date, shift_type, nurse_id, handover_nurse_id, start_time, end_time FROM shifts WHERE nurse_id=? AND date BETWEEN ? AND ?", (nurse_id, week_start.strftime('%Y-%m-%d'), week_end.strftime('%Y-%m-%d')))
            rows = c.fetchall()
            nurse_names = {}
            for row in rows:
                nurse_id = row[2]
                handover_id = row[3]
                if nurse_id not in nurse_names:
                    c.execute("SELECT name FROM users WHERE id=?", (nurse_id,))
                    nurse_names[nurse_id] = c.fetchone()[0] if c.fetchone() else "---"
                if handover_id and handover_id not in nurse_names:
                    c.execute("SELECT name FROM users WHERE id=?", (handover_id,))
                    nurse_names[handover_id] = c.fetchone()[0] if c.fetchone() else "---"
            report_table.setRowCount(len(rows))
            for i, row in enumerate(rows):
                date, shift_type, nurse_id, handover_id, start_time, end_time = row
                report_table.setItem(i, 0, QTableWidgetItem(str(date)))
                report_table.setItem(i, 1, QTableWidgetItem(str(shift_type)))
                report_table.setItem(i, 2, QTableWidgetItem(nurse_names.get(nurse_id, "---")))
                report_table.setItem(i, 3, QTableWidgetItem(nurse_names.get(handover_id, "---")))
                report_table.setItem(i, 4, QTableWidgetItem(str(start_time)))
                report_table.setItem(i, 5, QTableWidgetItem(str(end_time)))
        load_reports()
        nurse_filter.currentIndexChanged.connect(load_reports)
        conn.close()
        vbox.addWidget(report_table)
        vbox.addStretch()
        self.setLayout(vbox)

    def export_report(self):
        from PyQt6.QtWidgets import QFileDialog, QMessageBox
        from src.controllers.report_exporter import export_supplies_report
        filepath, _ = QFileDialog.getSaveFileName(self, "حفظ التقرير", "", "Excel Files (*.xlsx)")
        if filepath:
            export_supplies_report(filepath)
            QMessageBox.information(self, "تم التصدير", "تم تصدير التقرير بنجاح!", QMessageBox.StandardButton.Ok)

    def send_report_email(self):
        from PyQt6.QtWidgets import QInputDialog, QMessageBox
        from src.controllers.report_exporter import export_supplies_report, send_report_via_email
        filepath = "temp_supplies_report.xlsx"
        export_supplies_report(filepath)
        email, ok = QInputDialog.getText(self, "إرسال للإيميل", "أدخل بريد الإدمن:")
        if ok and email:
            try:
                send_report_via_email(filepath, email)
                QMessageBox.information(self, "تم الإرسال", "تم إرسال التقرير للإيميل بنجاح!", QMessageBox.StandardButton.Ok)
            except Exception as e:
                QMessageBox.critical(self, "خطأ في الإرسال", str(e), QMessageBox.StandardButton.Ok)
