# الواجهة الرئيسية للتطبيق بعد تسجيل الدخول
from PyQt6.QtWidgets import QMainWindow, QWidget, QLabel, QVBoxLayout, QHBoxLayout, QPushButton, QStackedWidget, QFrame
from PyQt6.QtGui import QFont, QIcon, QColor, QPalette, QPixmap
from PyQt6.QtCore import Qt

class MainAppWindow(QMainWindow):
    def __init__(self, user_id, username, role):
        super().__init__()
        self.user_id = user_id
        self.username = username
        self.role = role
        self.setWindowTitle("نظام إدارة مستهلكات الطوارئ - مستشفى الشفاء التخصصي")
        self.setGeometry(100, 100, 1100, 700)
        self.setLayoutDirection(Qt.LayoutDirection.RightToLeft)
        from .style_glass_ios import STYLE_GLASS_IOS
        self.setStyleSheet(STYLE_GLASS_IOS)
        self._setup_ui()

    def _main_style(self):
        # ألوان جرادينت متدرجة وخط كوفي عربي مع تأثيرات للأزرار
        return """
        QMainWindow {
            background: qlineargradient(x1:0, y1:0, x2:1, y2:1, stop:0 #e3f2fd, stop:0.5 #b3e5fc, stop:1 #90caf9);
        }
        QLabel, QPushButton {
            font-family: 'Cairo', 'Amiri', 'Tajawal', 'Noto Kufi Arabic';
        }
        QPushButton {
            background: qlineargradient(x1:0, y1:0, x2:1, y2:1, stop:0 #2196f3, stop:1 #43a047);
            color: white;
            border-radius: 16px;
            padding: 12px 28px;
            font-size: 17px;
            font-weight: bold;
            margin: 10px 0;
            box-shadow: 0 4px 16px #2196f344;
            transition: background 0.3s, box-shadow 0.3s;
        }
        QPushButton:hover {
            background: qlineargradient(x1:0, y1:0, x2:1, y2:1, stop:0 #43a047, stop:1 #2196f3);
            box-shadow: 0 8px 24px #43a04744;
        }
        QFrame#sidebar {
            background: qlineargradient(x1:0, y1:0, x2:1, y2:1, stop:0 #e0e7ff, stop:1 #b3e5fc);
            border-radius: 18px;
            box-shadow: 0 2px 12px #b3e5fc33;
        }
        """

    def _setup_ui(self):
        btn_dashboard = QPushButton("لوحة التحكم")
        btn_dashboard.setIcon(QIcon("src/assets/icons/dashboard.gif"))
        btn_dashboard.setStyleSheet("font-size: 13px; font-family: 'Tajawal'; background: #e3f2fd; color: #1769aa; border-radius: 14px; padding: 8px 18px; margin-bottom: 8px; box-shadow: 0 2px 8px #b3e5fc33;")
        btn_supplies = QPushButton("إدارة المستهلكات")
        btn_supplies.setIcon(QIcon("src/assets/icons/supplies.png"))
        btn_supplies.setStyleSheet("font-size: 13px; font-family: 'Tajawal'; background: #e3f2fd; color: #1769aa; border-radius: 14px; padding: 8px 18px; margin-bottom: 8px; box-shadow: 0 2px 8px #b3e5fc33;")
        btn_shifts = QPushButton("الشفتات")
        btn_shifts.setIcon(QIcon("src/assets/icons/shifts.png"))
        btn_shifts.setStyleSheet("font-size: 13px; font-family: 'Tajawal'; background: #e3f2fd; color: #1769aa; border-radius: 14px; padding: 8px 18px; margin-bottom: 8px; box-shadow: 0 2px 8px #b3e5fc33;")
        btn_reports = QPushButton("التقارير")
        btn_reports.setIcon(QIcon("src/assets/icons/reports.png"))
        btn_reports.setStyleSheet("font-size: 13px; font-family: 'Tajawal'; background: #e3f2fd; color: #1769aa; border-radius: 14px; padding: 8px 18px; margin-bottom: 8px; box-shadow: 0 2px 8px #b3e5fc33;")
        from .dashboard_widget import DashboardWidget
        from .supplies_widget import SuppliesWidget
        from .shifts_widget import ShiftsWidget
        from .reports_widget import ReportsWidget
        # الشريط الجانبي
        sidebar = QFrame()
        sidebar.setObjectName("sidebar")
        sidebar.setFixedWidth(220)
        sidebar_layout = QVBoxLayout()
        sidebar_layout.setAlignment(Qt.AlignmentFlag.AlignTop)
        # لوجو المستشفى
        logo_box = QVBoxLayout()
        logo_img = QLabel()
        logo_img.setPixmap(QPixmap("src/assets/icons/hospital_logo.png").scaled(64, 64, Qt.AspectRatioMode.KeepAspectRatio, Qt.TransformationMode.SmoothTransformation))
        logo_img.setAlignment(Qt.AlignmentFlag.AlignCenter)
        logo_img.setStyleSheet("margin-top: 18px; margin-bottom: 6px;")
        logo_text = QLabel("مستشفى الشفاء التخصصي")
        logo_text.setFont(QFont("Noto Kufi Arabic", 16, QFont.Weight.Bold))
        logo_text.setStyleSheet("color: #1769aa; margin-bottom: 18px;")
        logo_text.setAlignment(Qt.AlignmentFlag.AlignCenter)
        logo_box.addWidget(logo_img)
        logo_box.addWidget(logo_text)
        sidebar_layout.addLayout(logo_box)
        # شريط بيانات الحساب أعلى كل واجهة
        from src.models.local_db import get_connection
        conn = get_connection()
        c = conn.cursor()
        c.execute("SELECT name, phone, img FROM users WHERE id=?", (self.user_id,))
        user_row = c.fetchone()
        conn.close()
        account_bar = QWidget()
        account_bar.setStyleSheet('''
            background: qlineargradient(x1:0, y1:0, x2:1, y2:1, stop:0 #e0e7ff, stop:1 #b3e5fc);
            border-bottom: 2px solid #5b6fff;
            border-radius: 0 0 18px 18px;
            padding: 12px 24px;
        ''')
        bar_layout = QHBoxLayout()
        bar_layout.setAlignment(Qt.AlignmentFlag.AlignLeft)
        img_label = QLabel()
        img_path = user_row[2] if user_row and user_row[2] else "src/assets/icons/user.png"
        pixmap = QPixmap(img_path)
        if pixmap.isNull():
            pixmap = QPixmap("src/assets/icons/user.png")
        img_label.setPixmap(pixmap.scaled(54, 54, Qt.AspectRatioMode.KeepAspectRatio, Qt.TransformationMode.SmoothTransformation))
        img_label.setStyleSheet("border-radius: 27px; background: #fff; border: 2px solid #5b6fff;")
        bar_layout.addWidget(img_label)
        info_box = QVBoxLayout()
        name = user_row[0] if user_row and user_row[0] else self.username
        phone = user_row[1] if user_row and user_row[1] else "---"
        username_label = QLabel(f"يوزر: {self.username}")
        username_label.setFont(QFont("Tajawal", 13))
        username_label.setStyleSheet("color: #2196f3;")
        name_label = QLabel(name)
        name_label.setFont(QFont("Noto Kufi Arabic", 18, QFont.Weight.Bold))
        name_label.setStyleSheet("color: #1769aa;")
        info_box.addWidget(name_label)
        info_box.addWidget(username_label)
        role_label = QLabel(f"{self.role.upper()} | هاتف: {phone}")
        role_label.setFont(QFont("Tajawal", 13))
        role_label.setStyleSheet("color: #43a047;")
        info_box.addWidget(role_label)
        bar_layout.addLayout(info_box)
        bar_layout.addStretch()
        account_bar.setLayout(bar_layout)
        # المنطقة الرئيسية
        btn_logout = QPushButton("تسجيل الخروج")
        btn_logout.setIcon(QIcon("src/assets/icons/logout.png"))
        def logout_action():
            self.close()
            from .main_window import run_app
            run_app()
        btn_logout.clicked.connect(logout_action)
        btn_settings = QPushButton("الإعدادات")
        btn_settings.setIcon(QIcon("src/assets/icons/device.gif"))
        sidebar_layout.addWidget(btn_dashboard)
        sidebar_layout.addWidget(btn_supplies)
        sidebar_layout.addWidget(btn_shifts)
        sidebar_layout.addWidget(btn_reports)
        sidebar_layout.addWidget(btn_settings)
        sidebar_layout.addStretch()
        sidebar_layout.addWidget(btn_logout)
        sidebar.setLayout(sidebar_layout)
        # المنطقة الرئيسية
        self.stack = QStackedWidget()
        self.dashboard_widget = DashboardWidget(self.username, self.user_id)
        self.supplies_widget = SuppliesWidget(user_role=self.role)
        self.shifts_widget = ShiftsWidget(self.user_id, self.role)
        self.reports_widget = ReportsWidget(self.user_id, self.role)
        welcome = QLabel(f"مرحباً {self.username}!")
        welcome.setFont(QFont("Noto Kufi Arabic", 22, QFont.Weight.Bold))
        # إضافة شريط بيانات الحساب أعلى الواجهة
        # تخطيط النافذة
        main_widget = QWidget()
        main_layout = QVBoxLayout()
        main_layout.setSpacing(0)
        main_layout.addWidget(account_bar)
        content_layout = QHBoxLayout()
        content_layout.addWidget(sidebar)
        content_layout.addWidget(self.stack)
        main_layout.addLayout(content_layout)
        main_widget.setLayout(main_layout)
        self.setCentralWidget(main_widget)
        welcome.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.stack.addWidget(self.dashboard_widget)  # index 0
        self.stack.addWidget(self.supplies_widget)   # index 1
        self.stack.addWidget(self.shifts_widget)     # index 2
        self.stack.addWidget(self.reports_widget)    # index 3
        self.stack.addWidget(welcome)                # index 4 (احتياطي)
        # ربط الأزرار
        btn_dashboard.clicked.connect(lambda: self.stack.setCurrentIndex(0))
        btn_supplies.clicked.connect(lambda: self.stack.setCurrentIndex(1))
        btn_shifts.clicked.connect(lambda: self.stack.setCurrentIndex(2))
        btn_reports.clicked.connect(lambda: self.stack.setCurrentIndex(3))
        from .settings_dialog import SettingsDialog
        btn_settings.clicked.connect(lambda: SettingsDialog(self).exec())
        # تخطيط النافذة
        main_widget = QWidget()
        main_layout = QHBoxLayout()
        main_layout.addWidget(sidebar)
        main_layout.addWidget(self.stack)
        main_widget.setLayout(main_layout)
        self.setCentralWidget(main_widget)
        self.stack.setCurrentIndex(0)
