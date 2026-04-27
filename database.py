import sqlite3

conn=sqlite3.connect("stock.db")
cursor=conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS Users(
user_id INTEGER PRIMARY KEY,
username TEXT,
password TEXT
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS Portfolio(
id INTEGER PRIMARY KEY,
symbol TEXT,
quantity INTEGER
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS Transactions(
id INTEGER PRIMARY KEY,
symbol TEXT,
type TEXT,
quantity INTEGER,
price REAL
)
""")


conn.commit()
conn.close()

print("Database Created")
