# ستايل داكن حديث لكل الواجهات
STYLE_DARK = '''
QWidget {
    background-color: #1a2236;
    color: #e0f7fa;
    font-family: 'Noto Kufi Arabic', 'Cairo', 'Tajawal';
}
QFrame#sidebar {
    background-color: #232b3e;
    border-radius: 24px;
    box-shadow: 0 4px 24px #00000033;
}
QLabel.title {
    color: #00eaff;
    font-size: 28px;
    font-weight: bold;
}
QPushButton {
    background-color: qlineargradient(x1:0, y1:0, x2:1, y2:1, stop:0 #00eaff, stop:1 #2196f3);
    color: #fff;
    border-radius: 22px;
    font-size: 18px;
    font-weight: bold;
    padding: 12px 32px;
    margin: 8px 0;
    box-shadow: 0 2px 8px #00eaff33;
}
QPushButton:hover {
    background-color: #1769aa;
}
QTableWidget {
    background: #232b3e;
    border-radius: 18px;
    font-size: 16px;
    border: 1.5px solid #00eaff33;
    selection-background-color: #00eaff33;
    selection-color: #00eaff;
    gridline-color: #2196f3;
}
QHeaderView::section {
    background-color: #232b3e;
    color: #00eaff;
    font-size: 16px;
    border-radius: 18px;
    padding: 8px;
}
QScrollBar:vertical {
    border: none;
    background: #232b3e;
    width: 16px;
    margin: 16px 0 16px 0;
    border-radius: 8px;
}
QScrollBar::handle:vertical {
    background: #00eaff;
    min-height: 30px;
    border-radius: 8px;
}
QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {
    height: 0px;
}
QLineEdit {
    border-radius: 14px;
    border: 1.5px solid #00eaff33;
    padding: 8px 14px;
    font-size: 15px;
    background: #232b3e;
    color: #fff;
}
QMessageBox {
    background-color: #232b3e;
    color: #00eaff;
    border-radius: 18px;
}
'''