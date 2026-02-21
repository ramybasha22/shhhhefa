# تبويب مراجعة التقارير
from PyQt6.QtWidgets import QWidget, QLabel, QVBoxLayout
from PyQt6.QtGui import QFont
from PyQt6.QtCore import Qt

class AdminReportsTab(QWidget):
    def __init__(self):
        super().__init__()
        vbox = QVBoxLayout()
        title = QLabel("مراجعة تقارير الممرضين")
        title.setFont(QFont("Tajawal", 20, QFont.Weight.Bold))
        vbox.addWidget(title)
        # TODO: عرض التقارير الفعلية لاحقاً
        self.setLayout(vbox)
