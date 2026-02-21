# تهيئة قاعدة البيانات وإنشاء الجداول مع بيانات تجريبية
import sqlite3
import bcrypt

DB_PATH = "database.db"

def init_db():
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    # إنشاء جدول المستخدمين
    c.execute('''CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT UNIQUE NOT NULL,
        password TEXT NOT NULL,
        role TEXT NOT NULL,
        name TEXT,
        phone TEXT,
        info TEXT,
        img TEXT
    )''')
    # إنشاء جدول المستهلكات
    c.execute('''CREATE TABLE IF NOT EXISTS supplies (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        category TEXT NOT NULL,
        quantity INTEGER NOT NULL,
        cost REAL NOT NULL
    )''')
    # إنشاء جدول الشفتات
    c.execute('''CREATE TABLE IF NOT EXISTS shifts (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nurse_id INTEGER,
        shift_type TEXT,
        date TEXT,
        start_time TEXT,
        end_time TEXT,
        FOREIGN KEY(nurse_id) REFERENCES users(id)
    )''')
    # إنشاء جدول الاستهلاك
    c.execute('''CREATE TABLE IF NOT EXISTS consumption (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        shift_id INTEGER,
        supply_id INTEGER,
        quantity INTEGER,
        FOREIGN KEY(shift_id) REFERENCES shifts(id),
        FOREIGN KEY(supply_id) REFERENCES supplies(id)
    )''')
    # إنشاء سجل النظام
    c.execute('''CREATE TABLE IF NOT EXISTS system_logs (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER,
        action TEXT,
        timestamp TEXT,
        FOREIGN KEY(user_id) REFERENCES users(id)
    )''')
    # إضافة مستخدمين تجريبيين
    admin_pw = bcrypt.hashpw("admin123".encode(), bcrypt.gensalt()).decode()
    nurse_pw = bcrypt.hashpw("nurse123".encode(), bcrypt.gensalt()).decode()
    try:
        c.execute("INSERT INTO users (username, password, role) VALUES (?, ?, ?)", ("admin", admin_pw, "admin"))
    except:
        pass
    try:
        c.execute("INSERT INTO users (username, password, role) VALUES (?, ?, ?)", ("nurse1", nurse_pw, "nurse"))
    except:
        pass
    # إضافة أصناف تجريبية
    supplies_data = [
        ("سرنجات", "مستهلكات", 200, 1.5),
        ("شاش", "مستهلكات", 150, 0.5),
        ("قطن", "مستهلكات", 100, 0.4),
        ("قفازات", "مستهلكات", 300, 0.7),
        ("كمامات", "مستهلكات", 250, 0.6),
        ("جهاز ضغط", "أجهزة", 5, 250),
        ("جهاز سكر", "أجهزة", 4, 200),
        ("ترمومتر", "أجهزة", 6, 80),
        ("أوكسيميتر", "أجهزة", 3, 120),
        ("كحول", "مطهرات", 50, 10),
        ("بيتادين", "مطهرات", 30, 12),
        ("ديتول", "مطهرات", 20, 15),
        ("محلول ملح", "محاليل", 40, 8),
        ("محلول جلوكوز", "محاليل", 35, 9),
        ("رينجر", "محاليل", 25, 10),
        ("كراش كارت", "أجهزة طوارئ", 2, 5000),
        ("DC Shock", "أجهزة طوارئ", 1, 7000),
        ("جهاز تنفس صناعي", "أجهزة طوارئ", 1, 15000),
        ("أدرينالين", "أدوية", 60, 2),
        ("أتروبين", "أدوية", 40, 2),
        ("مورفين", "أدوية", 20, 5),
        ("باراسيتامول", "أدوية", 100, 1),
        ("أموكسيسيللين", "أدوية", 80, 1.2),
        ("هيبارين", "أدوية", 30, 3),
        ("فولتارين", "أدوية", 50, 1.5),
        ("سيفترياكسون", "أدوية", 25, 2.5),
        ("رانيتيدين", "أدوية", 40, 1.1),
        ("ديازيبام", "أدوية", 15, 4),
        ("ألبرازولام", "أدوية", 10, 4.5),
        ("أوكسجين", "أجهزة طوارئ", 2, 1000)
    ]
    for s in supplies_data:
        try:
            c.execute("INSERT INTO supplies (name, category, quantity, cost) VALUES (?, ?, ?, ?)", s)
        except:
            pass
    conn.commit()
    conn.close()

if __name__ == "__main__":
    init_db()
