# نافذة تعديل بيانات الممرض (اسم، هاتف، بيانات، صورة، يوزر، باسوورد)
from PyQt6.QtWidgets import QDialog, QLabel, QVBoxLayout, QHBoxLayout, QPushButton, QLineEdit, QFileDialog, QComboBox
from PyQt6.QtGui import QFont, QPixmap
from PyQt6.QtCore import Qt
import os

class NurseProfileDialog(QDialog):
    def __init__(self, nurse_data=None, on_save=None):
        super().__init__()
        self.setWindowTitle("تعديل بيانات الممرض")
        self.setFixedSize(420, 520)
        self.setStyleSheet('background: rgba(255,255,255,0.93); border-radius: 32px;')
        vbox = QVBoxLayout()
        vbox.setAlignment(Qt.AlignmentFlag.AlignTop)
        title = QLabel("تعديل بيانات الممرض")
        title.setFont(QFont("Tajawal", 22, QFont.Weight.Bold))
        title.setStyleSheet("color: #5b6fff; margin-bottom: 18px;")
        vbox.addWidget(title)
        # صورة شخصية
        self.img_label = QLabel()
        self.img_label.setFixedSize(90, 90)
        self.img_label.setStyleSheet("border-radius: 45px; background: #e3f2fd; margin-bottom: 8px;")
        vbox.addWidget(self.img_label, alignment=Qt.AlignmentFlag.AlignCenter)
        img_btn = QPushButton("تغيير الصورة")
        img_btn.clicked.connect(self.choose_img)
        vbox.addWidget(img_btn, alignment=Qt.AlignmentFlag.AlignCenter)
        # حقول البيانات
        self.name_input = QLineEdit()
        self.name_input.setPlaceholderText("اسم الممرض")
        self.phone_input = QLineEdit()
        self.phone_input.setPlaceholderText("رقم الهاتف")
        self.info_input = QLineEdit()
        self.info_input.setPlaceholderText("بيانات إضافية")
        self.user_input = QLineEdit()
        self.user_input.setPlaceholderText("اسم المستخدم")
        self.pass_input = QLineEdit()
        self.pass_input.setPlaceholderText("كلمة المرور الجديدة (اختياري)")
        self.pass_input.setEchoMode(QLineEdit.EchoMode.Password)
        for w in [self.name_input, self.phone_input, self.info_input, self.user_input, self.pass_input]:
            vbox.addWidget(w)
        save_btn = QPushButton("حفظ التعديلات")
        save_btn.setFont(QFont("Tajawal", 16, QFont.Weight.Bold))
        save_btn.clicked.connect(lambda: on_save(self.get_data()) if on_save else self.accept())
        vbox.addStretch()
        vbox.addWidget(save_btn)
        self.setLayout(vbox)
        # تحميل البيانات إن وجدت
        if nurse_data:
            self.set_data(nurse_data)
    def choose_img(self):
        file, _ = QFileDialog.getOpenFileName(self, "اختر صورة", "", "Images (*.png *.jpg *.jpeg)")
        if file:
            self.img_label.setPixmap(QPixmap(file).scaled(90, 90, Qt.AspectRatioMode.KeepAspectRatio, Qt.TransformationMode.SmoothTransformation))
            self.img_path = file
    def set_data(self, data):
        self.name_input.setText(data.get('name', ''))
        self.phone_input.setText(data.get('phone', ''))
        self.info_input.setText(data.get('info', ''))
        self.user_input.setText(data.get('username', ''))
        if data.get('img') and os.path.exists(data['img']):
            self.img_label.setPixmap(QPixmap(data['img']).scaled(90, 90, Qt.AspectRatioMode.KeepAspectRatio, Qt.TransformationMode.SmoothTransformation))
            self.img_path = data['img']
    def get_data(self):
        return {
            'name': self.name_input.text(),
            'phone': self.phone_input.text(),
            'info': self.info_input.text(),
            'username': self.user_input.text(),
            'password': self.pass_input.text(),
            'img': getattr(self, 'img_path', None)
        }
