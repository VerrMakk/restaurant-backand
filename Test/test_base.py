from flask import Flask, request, jsonify , session
from flask_cors import CORS
import sqlite3

conn = sqlite3.connect('test.db')
cur = conn.cursor()

# def init_db():
#     conn = sqlite3.connect('test.db')
#     cursor = conn.cursor()
#     cursor.execute('''
#     CREATE TABLE IF NOT EXISTS list (
#         id INTEGER PRIMARY KEY AUTOINCREMENT,
#         dish_id TEXT
#     )
#     ''')
#     conn.commit()
#     conn.close()

# init_db()

# data = '1,5,7'
# cur.execute('INSERT INTO list (dish_id) VALUES (?)', [data])
# conn.commit()

cur.execute('SELECT dish_id FROM list WHERE  id = 1')
data = cur.fetchone()
spl = data[0]
k = spl.split(',')
k.append('8')
l = ','.join(k)
cur.execute('UPDATE list SET dish_id = ?', (l,))
conn.commit()