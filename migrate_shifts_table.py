import sqlite3

# Backup and migrate shifts table to add handover_nurse_id column

def migrate_shifts_table(db_path='database.db'):
    conn = sqlite3.connect(db_path)
    c = conn.cursor()
    # Backup old table
    c.execute('''CREATE TABLE IF NOT EXISTS shifts_backup AS SELECT * FROM shifts''')
    # Drop old table
    c.execute('''DROP TABLE IF EXISTS shifts''')
    # Create new table with handover_nurse_id
    c.execute('''CREATE TABLE shifts (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nurse_id INTEGER,
        shift_type TEXT,
        date TEXT,
        start_time TEXT,
        end_time TEXT,
        handover_nurse_id INTEGER,
        FOREIGN KEY(nurse_id) REFERENCES users(id),
        FOREIGN KEY(handover_nurse_id) REFERENCES users(id)
    )''')
    # Restore data (handover_nurse_id will be NULL)
    c.execute('''INSERT INTO shifts (id, nurse_id, shift_type, date, start_time, end_time)
                 SELECT id, nurse_id, shift_type, date, start_time, end_time FROM shifts_backup''')
    # Drop backup table
    c.execute('''DROP TABLE IF EXISTS shifts_backup''')
    conn.commit()
    conn.close()
    print('Migration complete: handover_nurse_id column added to shifts table.')

if __name__ == '__main__':
    migrate_shifts_table()
