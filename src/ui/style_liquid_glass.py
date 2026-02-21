# ستايل Liquid Glass (فاتح وشفاف واحترافي)
STYLE_LIQUID_GLASS = '''
QWidget {
    background: qlineargradient(x1:0, y1:0, x2:1, y2:1, stop:0 #fafdff, stop:1 #e3f2fd);
    color: #1a2236;
    font-family: 'Noto Kufi Arabic', 'Cairo', 'Tajawal';
}
QFrame#sidebar {
    background: rgba(255,255,255,0.7);
    border-radius: 28px;
    box-shadow: 0 8px 32px #b0c4de55;
    backdrop-filter: blur(12px);
}
QLabel.title {
    color: #2196f3;
    font-size: 28px;
    font-weight: bold;
    text-shadow: 0 2px 8px #b0c4de55;
}
QPushButton {
    background: qlineargradient(x1:0, y1:0, x2:1, y2:1, stop:0 #e3f2fd, stop:1 #b3e5fc);
    color: #1769aa;
    border-radius: 22px;
    font-size: 18px;
    font-weight: bold;
    padding: 12px 32px;
    margin: 8px 0;
    box-shadow: 0 2px 8px #b0c4de33;
    border: 1.5px solid #b3e5fc;
}
QPushButton:hover {
    background: #e1f5fe;
    color: #2196f3;
}
QTableWidget {
    background: rgba(255,255,255,0.8);
    border-radius: 18px;
    font-size: 16px;
    border: 1.5px solid #b3e5fc;
    selection-background-color: #e3f2fd;
    selection-color: #1769aa;
    gridline-color: #b3e5fc;
}
QHeaderView::section {
    background: rgba(255,255,255,0.7);
    color: #2196f3;
    font-size: 16px;
    border-radius: 18px;
    padding: 8px;
}
QScrollBar:vertical {
    border: none;
    background: #e3f2fd;
    width: 16px;
    margin: 16px 0 16px 0;
    border-radius: 8px;
}
QScrollBar::handle:vertical {
    background: #b3e5fc;
    min-height: 30px;
    border-radius: 8px;
}
QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {
    height: 0px;
}
QLineEdit {
    border-radius: 14px;
    border: 1.5px solid #b3e5fc;
    padding: 8px 14px;
    font-size: 15px;
    background: rgba(255,255,255,0.8);
    color: #1a2236;
}
QMessageBox {
    background: rgba(255,255,255,0.9);
    color: #2196f3;
    border-radius: 18px;
}
'''
