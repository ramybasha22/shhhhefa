# نموذج إدارة الممرضين (قاعدة البيانات)
import sqlite3
from src.models.local_db import get_connection
import bcrypt
import os

class NurseModel:
    @staticmethod
    def get_all(search=None):
        conn = get_connection()
        c = conn.cursor()
        if search:
            c.execute("SELECT id, name, phone, info, img, username FROM users WHERE role='nurse' AND (name LIKE ? OR phone LIKE ? OR username LIKE ?)", (f"%{search}%", f"%{search}%", f"%{search}%"))
        else:
            c.execute("SELECT id, name, phone, info, img, username FROM users WHERE role='nurse'")
        rows = c.fetchall()
        conn.close()
        return rows

    @staticmethod
    def add_nurse(data):
        conn = get_connection()
        c = conn.cursor()
        hashed_pw = bcrypt.hashpw(data['password'].encode(), bcrypt.gensalt()).decode() if data.get('password') else ''
        c.execute("INSERT INTO users (name, phone, info, img, username, password, role) VALUES (?, ?, ?, ?, ?, ?, 'nurse')",
                  (data['name'], data['phone'], data['info'], data['img'], data['username'], hashed_pw))
        conn.commit()
        conn.close()

    @staticmethod
    def update_nurse(nurse_id, data):
        conn = get_connection()
        c = conn.cursor()
        if data.get('password'):
            hashed_pw = bcrypt.hashpw(data['password'].encode(), bcrypt.gensalt()).decode()
            c.execute("UPDATE users SET name=?, phone=?, info=?, img=?, username=?, password=? WHERE id=?",
                      (data['name'], data['phone'], data['info'], data['img'], data['username'], hashed_pw, nurse_id))
        else:
            c.execute("UPDATE users SET name=?, phone=?, info=?, img=?, username=? WHERE id=?",
                      (data['name'], data['phone'], data['info'], data['img'], data['username'], nurse_id))
        conn.commit()
        conn.close()

    @staticmethod
    def delete_nurse(nurse_id):
        conn = get_connection()
        c = conn.cursor()
        c.execute("DELETE FROM users WHERE id=? AND role='nurse'", (nurse_id,))
        conn.commit()
        conn.close()
