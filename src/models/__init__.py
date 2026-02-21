# استيراد قاعدة البيانات المحلية وتهيئة البيانات
from .local_db import get_connection, create_tables
from .seed_data import seed_all
