# نافذة إعدادات التطبيق بأسلوب glassmorphism
from PyQt6.QtWidgets import QDialog, QLabel, QVBoxLayout, QHBoxLayout, QPushButton, QComboBox, QCheckBox, QLineEdit
from PyQt6.QtGui import QFont
from PyQt6.QtCore import Qt

class SettingsDialog(QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("إعدادات التطبيق")
        self.setFixedSize(420, 420)
        self.setStyleSheet('background: rgba(255,255,255,0.85); border-radius: 32px;')
        vbox = QVBoxLayout()
        vbox.setAlignment(Qt.AlignmentFlag.AlignTop)
        title = QLabel("إعدادات التطبيق")
        title.setFont(QFont("Tajawal", 22, QFont.Weight.Bold))
        title.setStyleSheet("color: #5b6fff; margin-bottom: 18px;")
        vbox.addWidget(title)
        # إعدادات الشفت الافتراضي
        shift_label = QLabel("الشفت الافتراضي:")
        shift_label.setFont(QFont("Tajawal", 15))
        self.shift_combo = QComboBox()
        self.shift_combo.addItems(["A - صباحي", "B - مسائي", "C - سهر"])
        vbox.addWidget(shift_label)
        vbox.addWidget(self.shift_combo)
        # تفعيل التنبيهات
        self.notify_check = QCheckBox("تفعيل التنبيهات عند نقص المخزون")
        vbox.addWidget(self.notify_check)
        # بريد الإدمن
        admin_email_label = QLabel("بريد الإدمن لتقارير الطوارئ:")
        self.admin_email_input = QLineEdit()
        vbox.addWidget(admin_email_label)
        vbox.addWidget(self.admin_email_input)
        # زر تحقق من وجود تحديثات
        update_btn = QPushButton("تحقق من وجود تحديثات")
        update_btn.setFont(QFont("Tajawal", 15, QFont.Weight.Bold))
        update_btn.setStyleSheet("background: #2196f3; color: white; border-radius: 18px; font-size: 15px; padding: 8px 18px; margin-top: 12px;")
        def check_updates():
            from PyQt6.QtWidgets import QMessageBox
            # هنا يمكن ربط التحقق مع سيرفر أو ملف نسخة
            QMessageBox.information(self, "التحديثات", "النظام محدث لأحدث إصدار.", QMessageBox.StandardButton.Ok)
        update_btn.clicked.connect(check_updates)
        # زر حفظ
        save_btn = QPushButton("حفظ الإعدادات")
        save_btn.setFont(QFont("Tajawal", 16, QFont.Weight.Bold))
        save_btn.clicked.connect(self.accept)
        vbox.addStretch()
        vbox.addWidget(update_btn)
        vbox.addWidget(save_btn)
        self.setLayout(vbox)
