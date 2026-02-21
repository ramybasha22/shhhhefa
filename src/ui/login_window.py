# نافذة تسجيل الدخول - PyQt6
from PyQt6.QtWidgets import (QWidget, QLabel, QLineEdit, QPushButton, QVBoxLayout, QHBoxLayout, QMessageBox)
from PyQt6.QtGui import QFont
from PyQt6.QtCore import Qt
from src.models.local_db import get_connection
import bcrypt

class LoginWindow(QWidget):
    def __init__(self, on_login_success):
        super().__init__()
        self.on_login_success = on_login_success
        self.setWindowTitle("تسجيل الدخول - مستشفى الشفاء التخصصي")
        self.setLayoutDirection(Qt.LayoutDirection.RightToLeft)
        self.setFixedSize(420, 340)
        from .style_glass_ios import STYLE_GLASS_IOS
        self.setStyleSheet(STYLE_GLASS_IOS)
        self.setup_ui()

    def setup_ui(self):
        font = QFont("Cairo", 12)
        title = QLabel("تسجيل الدخول")
        title.setFont(QFont("Cairo", 18, QFont.Weight.Bold))
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        user_label = QLabel("اسم المستخدم أو رقم الهاتف:")
        self.user_input = QLineEdit()
        self.user_input.setFont(font)
        self.user_input.setPlaceholderText("اسم المستخدم أو رقم الهاتف")
        pass_label = QLabel("كلمة المرور:")
        self.pass_input = QLineEdit()
        self.pass_input.setFont(font)
        self.pass_input.setEchoMode(QLineEdit.EchoMode.Password)
        login_btn = QPushButton("دخول")
        login_btn.setFont(font)
        login_btn.clicked.connect(self.handle_login)
        vbox = QVBoxLayout()
        vbox.addWidget(title)
        vbox.addSpacing(20)
        vbox.addWidget(user_label)
        vbox.addWidget(self.user_input)
        vbox.addWidget(pass_label)
        vbox.addWidget(self.pass_input)
        vbox.addSpacing(10)
        vbox.addWidget(login_btn)
        self.setLayout(vbox)

    def handle_login(self):
        username = self.user_input.text().strip()
        password = self.pass_input.text().strip()
        if not username or not password:
            QMessageBox.warning(self, "خطأ", "يرجى إدخال اسم المستخدم وكلمة المرور.")
            return
        conn = get_connection()
        c = conn.cursor()
        # دعم البحث بالهاتف أو اليوزر
        c.execute("SELECT id, username, password, role FROM users WHERE username=? OR phone=?", (username, username))
        row = c.fetchone()
        conn.close()
        if row and bcrypt.checkpw(password.encode(), row[2].encode()):
            self.on_login_success(user_id=row[0], username=row[1], role=row[3])
        else:
            QMessageBox.critical(self, "فشل الدخول", "اسم المستخدم/الهاتف أو كلمة المرور غير صحيحة.")
