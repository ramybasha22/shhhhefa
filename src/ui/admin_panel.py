# لوحة تحكم الإدمن لإدارة المستخدمين والتقارير
from PyQt6.QtWidgets import QMainWindow, QWidget, QLabel, QVBoxLayout, QPushButton, QTabWidget
from PyQt6.QtGui import QFont
from PyQt6.QtCore import Qt

class AdminPanel(QMainWindow):
    def __init__(self):
        print("[LOG] AdminPanel __init__ started.")
        super().__init__()
        self.setWindowTitle("لوحة تحكم الإدمن - مستشفى الشفاء التخصصي")
        self.setGeometry(120, 120, 1000, 650)
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        self.setStyleSheet('background: rgba(255,255,255,0.85); border-radius: 32px;')
        vbox = QVBoxLayout()
        vbox.setAlignment(Qt.AlignmentFlag.AlignTop)
        title = QLabel("لوحة تحكم الإدمن")
        title.setFont(QFont("Tajawal", 26, QFont.Weight.Bold))
        title.setStyleSheet("color: #5b6fff; margin-bottom: 18px;")
        vbox.addWidget(title)
        tabs = QTabWidget()
        print("[LOG] Importing admin tabs...")
        from .admin_users_tab import AdminUsersTab
        from .admin_reports_tab import AdminReportsTab
        print("[LOG] Creating admin tabs...")
        tabs.addTab(AdminUsersTab(), "إدارة المستخدمين")
        tabs.addTab(AdminReportsTab(), "مراجعة التقارير")
        vbox.addWidget(tabs)
        central_widget.setLayout(vbox)
        print("[LOG] AdminPanel __init__ finished.")
