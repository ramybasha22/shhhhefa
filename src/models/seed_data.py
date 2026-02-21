# إضافة بيانات تجريبية لقاعدة البيانات المحلية
import bcrypt
from .local_db import get_connection, create_tables

def seed_users():
    conn = get_connection()
    c = conn.cursor()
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
    conn.commit()
    conn.close()

def seed_supplies():
    conn = get_connection()
    c = conn.cursor()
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

def seed_all():
    create_tables()
    seed_users()
    seed_supplies()

if __name__ == "__main__":
    seed_all()
