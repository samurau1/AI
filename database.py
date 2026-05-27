import sqlite3

def conn_db():
    conn = sqlite3.connect("data.db")
    
    conn.row_factory = sqlite3.Row
    
    return conn
    
    
    
def create_tables():
    conn = conn.db()
    
    cursor = conn.cursor()
    
    cursor.execute('''
                   create table if not exists users (
                       id INTEGER PRIMARY KEY AUTOINCREMENT,
                       username TEXT UNIQUE,
                       password TEXT
                   )
                   ''')
    
    cursor.execute('''
                   create table if not exists users (
                       id INTEGER PRIMARY KEY AUTOINCREMENT,
                       user_id integer,
                       topic text,
                       style text,
                       text text
                   )
                   ''')
    
    conn.comit()
    conn.close()