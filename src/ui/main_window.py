# نافذة التطبيق الرئيسية
# سيتم بناء الواجهة باستخدام PyQt6

def run_app():
    import sys
    from PyQt6.QtWidgets import QApplication
    from PyQt6.QtCore import Qt
    from .login_window import LoginWindow
    from .splash_screen import SplashScreen

    def on_login_success(user_id, username, role):
        print(f"[LOG] on_login_success: user_id={user_id}, username={username}, role={role}")
        login.close()
        global _main_window_ref
        if role == "admin":
            print("[LOG] Trying to open AdminPanel...")
            from .admin_panel import AdminPanel
            _main_window_ref = AdminPanel()
            print("[LOG] AdminPanel instance created.")
            _main_window_ref.show()
            print("[LOG] AdminPanel show() called.")
        else:
            print("[LOG] Trying to open MainAppWindow for nurse...")
            from .main_app_window import MainAppWindow
            _main_window_ref = MainAppWindow(user_id, username, role)
            _main_window_ref.show()
            print("[LOG] MainAppWindow show() called.")

    app = QApplication(sys.argv)
    app.setLayoutDirection(Qt.LayoutDirection.RightToLeft)
    splash = SplashScreen()
    def show_login():
        global login
        login = LoginWindow(on_login_success)
        login.show()
    splash.start(show_login)
    sys.exit(app.exec())
