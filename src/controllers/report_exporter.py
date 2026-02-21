# تصدير التقارير إلى Excel وإرسالها للإيميل
import pandas as pd
import smtplib
from email.message import EmailMessage
from src.models.local_db import get_connection

def export_supplies_report(filepath):
    conn = get_connection()
    df = pd.read_sql_query("SELECT * FROM supplies", conn)
    df.to_excel(filepath, index=False)
    conn.close()
    return filepath

def send_report_via_email(filepath, to_email, subject="تقرير المستهلكات"):
    msg = EmailMessage()
    msg["Subject"] = subject
    msg["From"] = "noreply@hospital.com"
    msg["To"] = to_email
    msg.set_content("مرفق تقرير المستهلكات.")
    with open(filepath, "rb") as f:
        msg.add_attachment(f.read(), maintype="application", subtype="vnd.openxmlformats-officedocument.spreadsheetml.sheet", filename=filepath.split("/")[-1])
    with smtplib.SMTP("localhost") as s:
        s.send_message(msg)
