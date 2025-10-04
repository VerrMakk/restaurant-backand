from flask import Flask, jsonify, send_from_directory, request, session
from flask_cors import CORS, cross_origin
import sqlite3
import os

app = Flask(__name__, static_folder='static')
app.config['UPLOAD_FOLDER'] = 'static'
app.secret_key = "Ver"

CORS(app,
     resources={r"/api/*": {"origins": "http://localhost:3000"}},
     supports_credentials=True)
app.config.update(
    SESSION_COOKIE_SAMESITE=None,
    SESSION_COOKIE_SECURE=False  
)

@app.route('/api/restaurants', methods=['GET'])
def get_restaurants():
    conn = sqlite3.connect('main.db')
    conn.row_factory = sqlite3.Row
    c = conn.cursor()
    c.execute("SELECT * FROM restaurants ORDER BY RANDOM() LIMIT ?", (2,))
    restaurants = [dict(row) for row in c.fetchall()]
    conn.close()
    return jsonify(restaurants)

@app.route('/api/dishes', methods=['GET'])
def get_dishes():
    conn = sqlite3.connect('main.db')
    conn.row_factory = sqlite3.Row
    c = conn.cursor()
    c.execute(f"SELECT * FROM dishes ORDER BY RANDOM() LIMIT ?", (6,))
    dishes = [dict(row) for row in c.fetchall()]
    print(len(dishes))
    conn.close()
    return jsonify(dishes)


@app.route('/static/<path:filename>')
def serve_static(filename):
    return send_from_directory(app.config['UPLOAD_FOLDER'], filename)

@app.route('/api/dishes/search', methods=['GET'])
def search_dishes():
    query = request.args.get('q', '')
    conn = sqlite3.connect('main.db')
    conn.row_factory = sqlite3.Row
    c = conn.cursor()
    
    c.execute("""
        SELECT dishes.*, restaurants.name as restaurant_name 
        FROM dishes 
        JOIN restaurants ON dishes.restaurant_id = restaurants.id
        WHERE dishes.name LIKE ? OR dishes.description LIKE ?
    """, (f'%{query}%', f'%{query}%'))
    
    dishes = [dict(row) for row in c.fetchall()]
    conn.close()
    return jsonify(dishes)

@app.route('/api/restaurants/search', methods=['GET'])
def search_restaurants():
    query = request.args.get('q', '')
    conn = sqlite3.connect('main.db')
    conn.row_factory = sqlite3.Row
    c = conn.cursor()
    
    c.execute("""
        SELECT * FROM restaurants 
        WHERE name LIKE ? OR description LIKE ?
    """, (f'%{query}%', f'%{query}%'))
    
    restaurants = [dict(row) for row in c.fetchall()]
    conn.close()
    return jsonify(restaurants)

@app.route('/api/entry/register', methods=['POST'])
def register():
    data = request.get_json()

    if not data or not data.get('email') or not data.get('password') or not data.get('name'):
        return jsonify({'message': 'Вам необходимо указать имя, email и пароль'}), 400

    conn = sqlite3.connect('main.db')
    c = conn.cursor()
    
    c.execute("SELECT id FROM account WHERE email = ?", (data['email'],))
    user = c.fetchone()

    if user:
        session['user_id'] = user['id']
        session.permanent = True
        conn.close()
        
        return jsonify({'message': 'Пользователь с таким email уже существует'}), 400

    c.execute('''INSERT INTO account (name, email, password) VALUES (?, ?, ?)''', (data['name'], data['email'], data['password']))
    conn.commit()
    conn.close()
    return jsonify({'message': 'Регистрация прошла успешно'}), 200

@app.route('/api/entry/login', methods=['POST'])
def login():
    data = request.get_json()

    if not data or not data.get('email') or not data.get('password'):
        return jsonify({'message': 'Необходимо указать email и пароль'}), 400
    
    conn = sqlite3.connect('main.db')
    c = conn.cursor()

    c.execute("SELECT * FROM account WHERE email = ?", (data['email'],))
    user = c.fetchone()
    conn.close()

    if not user:
        return jsonify({'message': 'Пользователь с таким email не найден'}), 404

    if not (user[3], data['password']):
        return jsonify({'message': 'Неверный пароль'}), 401
        
    session['user_id'] = user[0]
    # session.permanent = True

    print(user[0])

    return jsonify({'message': 'Вход прошёл успешно'}), 200

@app.route('/api/restpage/rest', methods=['GET'])
def get_rest():
    query = request.args.get('q', '')
    conn = sqlite3.connect('main.db')
    conn.row_factory = sqlite3.Row
    c = conn.cursor()
    c.execute("SELECT * FROM restaurants WHERE id = ?", (f'{query}'))
    restaurant = c.fetchone()

    if not restaurant:
        return jsonify({"error": "Ресторан не найден"}), 404

    c.execute("SELECT * FROM dishes WHERE restaurant_id = ?", (f'{query}'))
    dishes = [dict(row) for row in c.fetchall()]
    conn.close()

    response = {
        "restaurant": dict(restaurant),
        "dishes": dishes
    }

    print(response)
        
    return jsonify(response)

@app.route('/api/restpage/dish', methods=['GET'])
def get_dish():
    query = request.args.get('q', '')
    conn = sqlite3.connect('main.db')
    conn.row_factory = sqlite3.Row
    c = conn.cursor()
    c.execute("SELECT * FROM dishes WHERE restaurant_id = ?", (f'{query}'))
    dishes = [dict(row) for row in c.fetchall()]
    conn.close()
    return jsonify(dishes)

@app.route('/api/cabinet', methods=['GET'])
def get_cabinet():
    if 'user_id' not in session:
        return jsonify ({"error": "Не авторизован"}), 401
    
    conn = sqlite3.connect('main.db')
    conn.row_factory = sqlite3.Row
    c = conn.cursor()

    try:
        c.execute("SELECT name, email, number FROM account WHERE id = ?", (session['user_id'],))
        user = c.fetchone()

        if not user:
            return jsonify({"error": "Пользователь не найден"}), 404

        return jsonify(dict(user))
    finally:
        conn.close()

@app.route('/api/cabinet/update', methods=['POST'])
def update_account():
    if 'user_id' not in session:
        return jsonify({"error": "Не авторизован"}), 401
    
    data = request.get_json()
    if not data:
        return jsonify({"error": "Нет данных"}), 400
    
    conn = sqlite3.connect('main.db')
    c = conn.cursor()
    
    try:
        c.execute("UPDATE account SET name = ?, number = ? WHERE id = ?", (data.get('name'), data.get('number'), session['user_id']))
        
        conn.commit()
        return jsonify({"message": "Данные обновлены"})
    finally:
        conn.close()

@app.route('/api/favorites/add', methods=['POST'])
# @cross_origin(supports_credentials=True)
def add_to_favorites():
    if 'user_id' not in session:
        return jsonify({"error": "Не авторизован"}), 401
    
    data = request.get_json()
    if not data or 'dish_id' not in data:
        return jsonify({"error": "Не указан ID блюда"}), 400
    
    dish_id = data['dish_id']
    user_id = session['user_id']
    
    conn = sqlite3.connect('main.db')
    c = conn.cursor()
    
    try:
        # Проверяем существование блюда
        c.execute("SELECT id FROM dishes WHERE id = ?", (dish_id,))
        dish = c.fetchone()
        
        if not dish:
            return jsonify({"error": "Блюдо не найдено"}), 404
        
        # Получаем текущие избранные блюда
        c.execute("SELECT favorites FROM account WHERE id = ?", (user_id,))
        data = c.fetchone()
        
        if data and data[0]:
            # Разделяем строку на список ID
            favorites_list = data[0].split(',')
            
            # Проверяем, нет ли уже этого блюда в избранном
            if str(dish_id) in favorites_list:
                return jsonify({"message": "Блюдо уже в избранном"}), 200
            
            # Добавляем новое блюдо
            favorites_list.append(str(dish_id))
            new_favorites = ','.join(favorites_list)
        else:
            # Создаем новый список избранного
            new_favorites = str(dish_id)
        
        # Обновляем базу данных
        c.execute("UPDATE account SET favorites = ? WHERE id = ?", (new_favorites, user_id))
        conn.commit()
        
        return jsonify({"message": "Блюдо добавлено в избранное"})
        
    except Exception as e:
        return jsonify({"error": str(e)}), 500
    finally:
        conn.close()

@app.route('/api/favorites/remove', methods=['POST'])
# @cross_origin(supports_credentials=True)
def remove_from_favorites():
    if 'user_id' not in session:
        return jsonify({"error": "Не авторизован"}), 401
    
    data = request.get_json()
    if not data or 'dish_id' not in data:
        return jsonify({"error": "Не указан ID блюда"}), 400
    
    dish_id = data['dish_id']
    user_id = session['user_id']
    
    conn = sqlite3.connect('main.db')
    c = conn.cursor()
    
    try:
        # Получаем текущие избранные блюда
        c.execute("SELECT favorites FROM account WHERE id = ?", (user_id,))
        data = c.fetchone()
        
        if not data or not data[0]:
            return jsonify({"error": "Нет избранных блюд"}), 404
        
        # Разделяем строку на список ID
        favorites_list = data[0].split(',')
        
        # Удаляем блюдо из списка
        if str(dish_id) not in favorites_list:
            return jsonify({"error": "Блюдо не найдено в избранном"}), 404
        
        favorites_list.remove(str(dish_id))
        new_favorites = ','.join(favorites_list) if favorites_list else ''
        
        # Обновляем базу данных
        c.execute("UPDATE account SET favorites = ? WHERE id = ?", (new_favorites, user_id))
        conn.commit()
        
        return jsonify({"message": "Блюдо удалено из избранного"})
        
    except Exception as e:
        return jsonify({"error": str(e)}), 500
    finally:
        conn.close()

@app.route('/api/favorites', methods=['GET'])
# @cross_origin(supports_credentials=True)
def get_favorites():
    if 'user_id' not in session:
        return jsonify({"error": "Не авторизован"}), 401
    
    user_id = session['user_id']
    
    conn = sqlite3.connect('main.db')
    conn.row_factory = sqlite3.Row
    c = conn.cursor()
    
    try:
        # Получаем список ID избранных блюд
        c.execute("SELECT favorites FROM account WHERE id = ?", (user_id,))
        data = c.fetchone()
        
        if not data or not data['favorites']:
            return jsonify([])
        
        # Разбиваем строку на список ID
        favorite_ids = data['favorites'].split(',')
        
        if not favorite_ids:
            return jsonify([])
        
        # Получаем информацию о блюдах
        placeholders = ','.join('?' * len(favorite_ids))
        query = f"SELECT * FROM dishes WHERE id IN ({placeholders})"
        c.execute(query, favorite_ids)
        
        favorites = [dict(row) for row in c.fetchall()]
        return jsonify(favorites)
        
    except Exception as e:
        return jsonify({"error": str(e)}), 500
    finally:
        conn.close()

@app.route('/api/favorites/check/<int:dish_id>', methods=['GET'])
# @cross_origin(supports_credentials=True)
def check_favorite(dish_id):
    if 'user_id' not in session:
        return jsonify({"is_favorite": False})
    
    user_id = session['user_id']
    
    conn = sqlite3.connect('main.db')
    c = conn.cursor()
    
    try:
        c.execute("SELECT favorites FROM account WHERE id = ?", (user_id,))
        data = c.fetchone()
        
        if not data or not data[0]:
            return jsonify({"is_favorite": False})
        
        favorites_list = data[0].split(',')
        is_favorite = str(dish_id) in favorites_list
        
        return jsonify({"is_favorite": is_favorite})
        
    except Exception as e:
        return jsonify({"error": str(e)}), 500
    finally:
        conn.close()

@app.route('/api/cabinet/logout', methods=['POST'])
# @cross_origin()
def logout():
    session.pop('user_id', None)
    return jsonify({"message": "Успешный выход"})

@app.route('/api/orders/create', methods=['POST'])
def create_order():
    if 'user_id' not in session:
        return jsonify({"error": "Не авторизован"}), 401
    
    data = request.get_json()
    if not data or 'cartItems' not in data:
        return jsonify({"error": "Нет данных корзины"}), 400
    
    user_id = session['user_id']
    cart_items = data['cartItems']
    total_price = data['totalPrice']
    
    # Получаем список ID блюд с количеством
    dish_data = []
    for item in cart_items:
        dish_data.append(f"{item['id']}:{item['quantity']}")
    
    dish_ids_str = ','.join(dish_data)
    
    conn = sqlite3.connect('main.db')
    c = conn.cursor()
    
    try:
        # Вставляем заказ в таблицу orders
        c.execute('''INSERT INTO orders (user_id, dishes_id, full_price, data)
                     VALUES (?, ?, ?, datetime('now'))''',
                 (user_id, dish_ids_str, total_price))
        
        conn.commit()
        order_id = c.lastrowid
        
        # Очищаем корзину пользователя после успешного заказа
        # (если хотите сохранять корзину между сессиями, удалите эту строку)
        # localStorage.removeItem('cart');
        
        return jsonify({
            "message": "Заказ успешно создан",
            "orderId": order_id
        }), 201
        
    except Exception as e:
        conn.rollback()
        return jsonify({"error": str(e)}), 500
    finally:
        conn.close()

@app.route('/api/cabinet/orders', methods=['GET'])
def get_user_orders():
    if 'user_id' not in session:
        return jsonify({"error": "Не авторизован"}), 401
    
    user_id = session['user_id']
    limit = request.args.get('limit', 10)  # Ограничение на 10 заказов
    
    conn = sqlite3.connect('main.db')
    conn.row_factory = sqlite3.Row
    c = conn.cursor()
    
    try:
        # Получаем последние заказы пользователя (не более limit)
        c.execute('''SELECT * FROM orders 
                     WHERE user_id = ? 
                     ORDER BY data DESC 
                     LIMIT ?''', (user_id, limit))
        
        orders = [dict(row) for row in c.fetchall()]
        
        # Для каждого заказа получаем информацию о блюдах
        for order in orders:
            dish_data = order['dishes_id'].split(',')
            order['dishes'] = []
            order['total_items'] = 0
            
            for dish_info in dish_data:
                if ':' in dish_info:
                    dish_id, quantity = dish_info.split(':')
                    
                    # Получаем информацию о блюде
                    c.execute("SELECT * FROM dishes WHERE id = ?", (dish_id,))
                    dish = c.fetchone()
                    
                    if dish:
                        dish_dict = dict(dish)
                        dish_dict['quantity'] = int(quantity)
                        order['dishes'].append(dish_dict)
                        order['total_items'] += int(quantity)
        
        return jsonify(orders)
        
    except Exception as e:
        return jsonify({"error": str(e)}), 500
    finally:
        conn.close()

@app.route('/api/cabinet/orders', methods=['POST'])
def creat_form():
    conn = sqlite3.connect('main.db')
    c = conn.cursor()

    c.execute("SELECT * FROM from", ([''],))
    conn.close()
    
if __name__ == '__main__':
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)