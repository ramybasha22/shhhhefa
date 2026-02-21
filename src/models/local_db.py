# إدارة قاعدة البيانات المحلية (SQLite)
import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).parent.parent / "database.db"

def get_connection():
    return sqlite3.connect(DB_PATH)

def create_tables():
    conn = get_connection()
    c = conn.cursor()
    # جدول المستخدمين
    # ترقية الجدول إذا كان موجوداً بإضافة الأعمدة الجديدة
    c.execute('''CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT UNIQUE NOT NULL,
        password TEXT NOT NULL,
        role TEXT NOT NULL
    )''')
    # إضافة أعمدة جديدة إذا لم تكن موجودة
    try:
        c.execute("ALTER TABLE users ADD COLUMN name TEXT")
    except sqlite3.OperationalError:
        pass
    try:
        c.execute("ALTER TABLE users ADD COLUMN phone TEXT")
    except sqlite3.OperationalError:
        pass
    try:
        c.execute("ALTER TABLE users ADD COLUMN info TEXT")
    except sqlite3.OperationalError:
        pass
    try:
        c.execute("ALTER TABLE users ADD COLUMN img TEXT")
    except sqlite3.OperationalError:
        pass
    # جدول المستهلكات
    c.execute('''CREATE TABLE IF NOT EXISTS supplies (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        category TEXT NOT NULL,
        quantity INTEGER NOT NULL,
        cost REAL NOT NULL,
        fixed_quantity INTEGER DEFAULT 5
    )''')
    # ترقية الجدول بإضافة عمود fixed_quantity إذا لم يكن موجوداً
    try:
        c.execute("ALTER TABLE supplies ADD COLUMN fixed_quantity INTEGER DEFAULT 5")
    except sqlite3.OperationalError:
        pass
    # جدول الشفتات
    c.execute('''CREATE TABLE IF NOT EXISTS shifts (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nurse_id INTEGER,
        shift_type TEXT,
        date TEXT,
        start_time TEXT,
        end_time TEXT,
        FOREIGN KEY(nurse_id) REFERENCES users(id)
    )''')
    # إضافة handover_nurse_id إذا لم يكن موجوداً
    try:
        c.execute("ALTER TABLE shifts ADD COLUMN handover_nurse_id INTEGER")
    except sqlite3.OperationalError:
        pass
    # جدول الاستهلاك
    c.execute('''CREATE TABLE IF NOT EXISTS consumption (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        shift_id INTEGER,
        supply_id INTEGER,
        quantity INTEGER,
        FOREIGN KEY(shift_id) REFERENCES shifts(id),
        FOREIGN KEY(supply_id) REFERENCES supplies(id)
    )''')
    # سجل النظام
    c.execute('''CREATE TABLE IF NOT EXISTS system_logs (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER,
        action TEXT,
        timestamp TEXT,
        FOREIGN KEY(user_id) REFERENCES users(id)
    )''')
    conn.commit()
    conn.close()
