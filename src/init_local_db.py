# ملف تهيئة قاعدة البيانات المحلية
from src.models.local_db import create_tables
from src.models.seed_data import seed_all

if __name__ == "__main__":
    seed_all()
    print("تم تهيئة قاعدة البيانات المحلية بنجاح.")
