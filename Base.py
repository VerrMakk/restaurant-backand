from flask import Flask, request, jsonify , session
from flask_cors import CORS
import sqlite3

conn = sqlite3.connect('main.db')
cur = conn.cursor()

# def init_db():
#     conn = sqlite3.connect('main.db')
#     cursor = conn.cursor()
#     cursor.execute('''
#     CREATE TABLE IF NOT EXISTS account (
#         id INTEGER PRIMARY KEY AUTOINCREMENT,
#         name TEXT,
#         email TEXT,
#         password TEXT,
#         number TEXT,
#         favorites TEXT
#     )
#     ''')
#     conn.commit()
#     conn.close()

# init_db()

# def init_db():
#     conn = sqlite3.connect('main.db')
#     cursor = conn.cursor()
#     cursor.execute('''
#     CREATE TABLE IF NOT EXISTS dishes (
#         id INTEGER PRIMARY KEY AUTOINCREMENT,
#         name TEXT,
#         price INTEGER,
#         description TEXT,
#         photo TEXT,
#         restaurant_id TEXT
#     )
#     ''')
#     conn.commit()
#     conn.close()

# init_db()

# def init_db():
#     conn = sqlite3.connect('main.db')
#     cursor = conn.cursor()
#     cursor.execute('''
#     CREATE TABLE IF NOT EXISTS restaurants (
#         id INTEGER PRIMARY KEY AUTOINCREMENT,
#         name TEXT,
#         description TEXT,
#         photo TEXT,
#         rating INTEGER
#     )
#     ''')
#     conn.commit()
#     conn.close()

# init_db()

# def init_db():
#     conn = sqlite3.connect('main.db')
#     cursor = conn.cursor()
#     cursor.execute('''
#     CREATE TABLE IF NOT EXISTS orders (
#         id INTEGER PRIMARY KEY AUTOINCREMENT,
#         user_id TEXT,
#         dishes_id TExt,
#         restaurant_id TEXT,
#         full_price INTEGER,
#         data TEXT,
#         address TEXT
#     )
#     ''')
#     conn.commit()
#     conn.close()

# init_db()

# def init_db():
#     conn = sqlite3.connect('main.db')
#     cursor = conn.cursor()
#     cursor.execute('''
#     CREATE TABLE IF NOT EXISTS form (
#         id INTEGER PRIMARY KEY AUTOINCREMENT,
#         name TEXT,
#         email TEXT,
#         topic TEXT,
#         message TEXT
#         data TEXT
#     )
#     ''')
#     conn.commit()
#     conn.close()

# init_db()

# a = 'Swap - Diet Meal Box'
# b = '223'
# c = 'Healthy food, salads'
# d = '/static/dishes/f69e528f5ccb2a93109bfcf32a020624a2219a7b.png'
# e = '1'
# cur.execute('INSERT INTO dishes (name, price, description, photo, restaurant_id ) VALUES (?, ?, ?, ?, ?)', [a, b, c, d, e])
# conn.commit()

# a = 'The Good Bowl - Traditional Bowls'
# b = '249'
# c = 'North indian, punjabi'
# d = '/static/dishes/dcdafcd4c79df1d794a088d686e5724977df7611.png'
# e = '2'
# cur.execute('INSERT INTO dishes (name, price, description, photo, restaurant_id ) VALUES (?, ?, ?, ?, ?)', [a, b, c, d, e])
# conn.commit()

# a = 'Robert'
# b = 'robert233@email.com'
# c = '1234'
# d = ''
# e = ''
# cur.execute('INSERT INTO account (name, email, password, number, favorites ) VALUES (?, ?, ?, ?, ?)', [a, b, c, d, e])
# conn.commit()

# a = 'Swap - Diet Meal Box'
# b = 'Healthy food, salads'
# c = '/static/dishes/f69e528f5ccb2a93109bfcf32a020624a2219a7b.png'
# d = '4.5'
# cur.execute('INSERT INTO restaurants (name, description, photo, rating ) VALUES (?, ?, ?, ?)', [a, b, c, d])
# conn.commit()

# a = 'The Good Bowl - Traditional Bowls'
# b = 'North indian, punjabi'
# c = '/static/dishes/dcdafcd4c79df1d794a088d686e5724977df7611.png'
# d = '4.8'
# cur.execute('INSERT INTO restaurants (name, description, photo, rating ) VALUES (?, ?, ?, ?)', [a, b, c, d])
# conn.commit()

# cur.execute('UPDATE restaurants SET photo = "/static/restaurants/image1.png"')
# conn.commit()

# cur.execute('UPDATE dishes SET photo = "/static/dishes/d23b816d427ef27f8bc8947db9a725fe9d459985.jpg"')
# conn.commit()





# a = 'Butter Chicken Pizza - 8 serve'
# b = '289'
# c = 'Suren Pastries'
# d = '/static/dishes/1085602949ddbd9cea2c914baa10620c83ee6a7b.png'
# e = '1'
# cur.execute('INSERT INTO dishes (name, price, description, photo, restaurant_id ) VALUES (?, ?, ?, ?, ?)', [a, b, c, d, e])
# conn.commit()

# a = 'Mexican Patty Signature Wraps'
# b = '273'
# c = 'Subway'
# d = '/static/dishes/406affc9012a6c106c7a75b61da84eea252952e0.png'
# e = '2'
# cur.execute('INSERT INTO dishes (name, price, description, photo, restaurant_id ) VALUES (?, ?, ?, ?, ?)', [a, b, c, d, e])
# conn.commit()

# a = 'Southwest Chicken Salad'
# b = '220'
# c = 'Burgerito'
# d = '/static/dishes/260f8c1369ab4b143deea8cf6aebd9e867d3e3aa.png'
# e = '3'
# cur.execute('INSERT INTO dishes (name, price, description, photo, restaurant_id ) VALUES (?, ?, ?, ?, ?)', [a, b, c, d, e])
# conn.commit()

# a = 'Dal Fry Rice Bowl - Fried With Ghee'
# b = '180'
# c = 'The Good Bowl'
# d = '/static/dishes/2178c5d255f3cbd5741cb81a4b5551f9b2c9641a.png'
# e = '4'
# cur.execute('INSERT INTO dishes (name, price, description, photo, restaurant_id ) VALUES (?, ?, ?, ?, ?)', [a, b, c, d, e])
# conn.commit()

# a = 'Swap - Diet Meal Box'
# b = 'Healthy food, salads'
# c = '/static/restaurants/f69e528f5ccb2a93109bfcf32a020624a2219a7b.png'
# d = '4.5'
# cur.execute('INSERT INTO restaurants (name, description, photo, rating ) VALUES (?, ?, ?, ?)', [a, b, c, d])
# conn.commit()

# a = 'The Good Bowl - Traditional Bowls'
# b = 'North indian, punjabi'
# c = '/static/restaurants/dcdafcd4c79df1d794a088d686e5724977df7611.png'
# d = '4.8'
# cur.execute('INSERT INTO restaurants (name, description, photo, rating ) VALUES (?, ?, ?, ?)', [a, b, c, d])
# conn.commit()

# cur.execute('DELETE FROM restaurants WHERE id = 4')
# conn.commit()

# cur.execute('UPDATE restaurants SET id = 4 WHERE id = 6')
# conn.commit()

# def init_db():
#     conn = sqlite3.connect('main.db')
#     cursor = conn.cursor()
#     cursor.execute('''
#     CREATE TABLE IF NOT EXISTS question (
#         id INTEGER PRIMARY KEY AUTOINCREMENT,
#         user_id INTEGER,
#         name TEXT,
#         email TEXT,
#         topic TEXT,
#         message TEXT
#     )
#     ''')
#     conn.commit()
#     conn.close()

# init_db()