# ستايل Glassmorphism/Neumorphism عصري مستوحى من iOS 17/26
STYLE_GLASS_IOS = '''
QWidget {
    background: qlineargradient(x1:0, y1:0, x2:1, y2:1, stop:0 #f3f6fd, stop:1 #e0e7ff);
    color: #232b3e;
    font-family: 'Tajawal', 'Cairo', 'Noto Kufi Arabic';
    font-size: 17px;
}
QFrame#sidebar {
    background: rgba(255,255,255,0.55);
    border-radius: 32px;
    box-shadow: 0 8px 32px #b0c4de55;
    backdrop-filter: blur(18px);
    border: 1.5px solid #e0e7ff;
}
QLabel.title {
    color: #5b6fff;
    font-size: 30px;
    font-weight: bold;
     /* text-shadow: 0 2px 8px #b0c4de55; */
}
QPushButton {
    background: qlineargradient(x1:0, y1:0, x2:1, y2:1, stop:0 #e0e7ff, stop:1 #b3e5fc);
    color: #232b3e;
    border-radius: 26px;
    font-size: 19px;
    font-weight: bold;
    padding: 14px 38px;
    margin: 10px 0;
     /* box-shadow: 0 2px 12px #b0c4de33; */
    border: 1.5px solid #b3e5fc;
    letter-spacing: 1px;
}
QPushButton:hover {
    background: #e1f5fe;
    color: #5b6fff;
}
QPushButton#iconBtn {
    background: rgba(255,255,255,0.7);
    border-radius: 50%;
    min-width: 54px;
    min-height: 54px;
    max-width: 54px;
    max-height: 54px;
    box-shadow: 0 2px 8px #b0c4de33;
    border: 1.5px solid #e0e7ff;
}
QTableWidget {
    background: rgba(255,255,255,0.85);
    border-radius: 22px;
    font-size: 17px;
    border: 1.5px solid #b3e5fc;
    selection-background-color: #e3f2fd;
    selection-color: #232b3e;
    gridline-color: #b3e5fc;
}
QHeaderView::section {
    background: rgba(255,255,255,0.7);
    color: #5b6fff;
    font-size: 18px;
    border-radius: 22px;
    padding: 10px;
}
QScrollBar:vertical {
    border: none;
    background: #e3f2fd;
    width: 18px;
    margin: 18px 0 18px 0;
    border-radius: 9px;
}
QScrollBar::handle:vertical {
    background: #b3e5fc;
    min-height: 36px;
    border-radius: 9px;
}
QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {
    height: 0px;
}
QLineEdit {
    border-radius: 18px;
    border: 1.5px solid #b3e5fc;
    padding: 10px 18px;
    font-size: 17px;
    background: rgba(255,255,255,0.85);
    color: #232b3e;
}
QMessageBox {
    background: rgba(255,255,255,0.93);
    color: #5b6fff;
    border-radius: 22px;
}
'''