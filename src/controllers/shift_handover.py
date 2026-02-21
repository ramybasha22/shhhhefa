# منطق استلام وتسليم الشفتات مع التأكيد
import sqlite3
from src.models.local_db import get_connection
import bcrypt

class ShiftHandover:
    @staticmethod
    def get_last_shift():
        conn = get_connection()
        c = conn.cursor()
        c.execute("SELECT id, nurse_id, shift_type, date, end_time FROM shifts ORDER BY id DESC LIMIT 1")
        row = c.fetchone()
        conn.close()
        return row

    @staticmethod
    def confirm_handover(current_nurse, prev_nurse, prev_pass, supplies_received):
        conn = get_connection()
        c = conn.cursor()
        # تحقق من كلمة مرور الممرض السابق
        c.execute("SELECT password FROM users WHERE username=?", (prev_nurse,))
        row = c.fetchone()
        if not row or not bcrypt.checkpw(prev_pass.encode(), row[0].encode()):
            conn.close()
            return False, "كلمة مرور الممرض السابق غير صحيحة!"
        # تسجيل استلام المستهلكات
        for supply_id, qty in supplies_received.items():
            c.execute("INSERT INTO consumption (shift_id, supply_id, quantity) VALUES (?, ?, ?)", (ShiftHandover.get_last_shift()[0], supply_id, qty))
        conn.commit()
        conn.close()
        return True, "تم تأكيد استلام الشفت بنجاح!"
