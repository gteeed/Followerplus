import sqlite3

conn = sqlite3.connect('followerplus.db')
cursor = conn.cursor()

def create_tables():
    cursor.execute("CREATE TABLE IF NOT EXISTS users (user_id INTEGER PRIMARY KEY, username TEXT, balance INTEGER DEFAULT 0, language TEXT DEFAULT 'tj')")
    cursor.execute("CREATE TABLE IF NOT EXISTS channels (channel_id INTEGER PRIMARY KEY AUTOINCREMENT, channel_username TEXT, owner_id INTEGER, channel_title TEXT)")
    cursor.execute("CREATE TABLE IF NOT EXISTS wallets (user_id INTEGER PRIMARY KEY, rubles INTEGER DEFAULT 0)")
    conn.commit()

def add_user(user_id, username, language='tj'):
    cursor.execute("INSERT OR IGNORE INTO users (user_id, username, language) VALUES (?, ?, ?)", (user_id, username, language))
    cursor.execute("INSERT OR IGNORE INTO wallets (user_id) VALUES (?)", (user_id,))
    conn.commit()

def update_user_language(user_id, language):
    cursor.execute("UPDATE users SET language = ? WHERE user_id = ?", (language, user_id))
    conn.commit()

def get_user_language(user_id):
    cursor.execute("SELECT language FROM users WHERE user_id = ?", (user_id,))
    result = cursor.fetchone()
    return result[0] if result else 'tj'

def get_balance(user_id):
    cursor.execute("SELECT balance FROM users WHERE user_id = ?", (user_id,))
    result = cursor.fetchone()
    return result[0] if result else 0

def add_balance(user_id, amount):
    cursor.execute("UPDATE users SET balance = balance + ? WHERE user_id = ?", (amount, user_id))
    conn.commit()

def add_channel(owner_id, channel_username, channel_title):
    cursor.execute("INSERT INTO channels (owner_id, channel_username, channel_title) VALUES (?, ?, ?)", (owner_id, channel_username, channel_title))
    conn.commit()

def get_random_channel(exclude_owner_id):
    cursor.execute("SELECT channel_username, channel_title FROM channels WHERE owner_id != ? ORDER BY RANDOM() LIMIT 1", (exclude_owner_id,))
    return cursor.fetchone()

def check_channel_exists(channel_username):
    cursor.execute("SELECT * FROM channels WHERE channel_username = ?", (channel_username,))
    return cursor.fetchone()

create_tables()
print("Базаи маълумот бо забонҳо навсозӣ шуд!")
