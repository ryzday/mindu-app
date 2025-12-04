import sqlite3
from datetime import date

def init_db():
    conn = sqlite3.connect('instance/mood.db')
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS moods (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    date TEXT NOT NULL UNIQUE,
                    mood INTEGER NOT NULL,  -- 1=sedih, 2=cemas, 3=netral, 4=senang, 5=semangat
                    note TEXT
                )''')
    conn.commit()
    conn.close()

def save_mood(mood, note=""):
    conn = sqlite3.connect('instance/mood.db')
    c = conn.cursor()
    today = str(date.today())
    try:
        c.execute("INSERT INTO moods (date, mood, note) VALUES (?, ?, ?)", (today, mood, note))
    except sqlite3.IntegrityError:
        # Jika sudah ada data hari ini, update saja
        c.execute("UPDATE moods SET mood = ?, note = ? WHERE date = ?", (mood, note, today))
    conn.commit()
    conn.close()

def get_mood_history(days=14):
    conn = sqlite3.connect('instance/mood.db')
    c = conn.cursor()
    c.execute("SELECT date, mood FROM moods ORDER BY date DESC LIMIT ?", (days,))
    data = c.fetchall()
    conn.close()
    # Balik urutan biar dari lama ke baru
    return sorted(data, key=lambda x: x[0])