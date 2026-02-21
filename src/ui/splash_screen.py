# سبلاش سكرين احترافية بأسلوب glassmorphism
from PyQt6.QtWidgets import QSplashScreen, QLabel, QVBoxLayout, QWidget, QProgressBar
from PyQt6.QtGui import QPixmap, QFont, QPainter, QColor
from PyQt6.QtCore import Qt, QTimer

class SplashScreen(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowFlags(Qt.WindowType.FramelessWindowHint | Qt.WindowType.WindowStaysOnTopHint)
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)
        self.setFixedSize(540, 350)
        # إزالة البلور وجعل الخلفية واضحة ومتناسقة
        self.setStyleSheet('''
            background: qlineargradient(x1:0, y1:0, x2:1, y2:1, stop:0 #e3f2fd, stop:1 #b3e5fc);
            border-radius: 38px;
        ''')
        vbox = QVBoxLayout()
        vbox.setAlignment(Qt.AlignmentFlag.AlignCenter)
        title = QLabel("مستشفى الشفاء التخصصي")
        title.setFont(QFont("Noto Kufi Arabic", 34, QFont.Weight.Bold))
        title.setStyleSheet("color: #5b6fff;")
        vbox.addWidget(title)
        msg = QLabel("صحتك أمانة... معًا نحو رعاية أفضل")
        msg.setFont(QFont("Noto Kufi Arabic", 19))
        msg.setStyleSheet("color: #232b3e;")
        vbox.addWidget(msg)
        self.progress = QProgressBar()
        self.progress.setFixedHeight(22)
        self.progress.setStyleSheet('''
            QProgressBar {
                background: rgba(255,255,255,0.7);
                border-radius: 12px;
                text-align: center;
                color: #5b6fff;
                font-size: 16px;
                font-family: 'Noto Kufi Arabic', 'Tajawal', 'Cairo';
            }
            QProgressBar::chunk {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:1, stop:0 #5b6fff, stop:1 #b3e5fc);
                border-radius: 12px;
            }
        ''')
        vbox.addWidget(self.progress)
        tips = QLabel("#الوقاية_خير_من_العلاج   #الإنسان_أغلى_ما_نملك")
        tips.setFont(QFont("Noto Kufi Arabic", 15))
        tips.setStyleSheet("color: #5b6fff; margin-top: 18px;")
        vbox.addWidget(tips)
        self.setLayout(vbox)
        self.center_on_screen()
        self.timer = QTimer()
        self.timer.timeout.connect(self.update_progress)
        self.value = 0
    def start(self, on_finish):
        self.show()
        self.value = 0
        self.progress.setValue(0)
        self.on_finish = on_finish
        # مدة 5 ثواني (5000ms) على 100 خطوة = 50ms لكل خطوة
        self.timer.start(50)
    def update_progress(self):
        self.value += 2
        self.progress.setValue(self.value)
        if self.value >= 100:
            self.timer.stop()
            self.close()
            if self.on_finish:
                self.on_finish()
    def center_on_screen(self):
        screen = self.screen().geometry()
        self.move(
            screen.center().x() - self.width() // 2,
            screen.center().y() - self.height() // 2
        )
