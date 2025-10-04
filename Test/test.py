# from flask import Flask, jsonify, abort

# app = Flask(__name__)


# @app.route('/')
# def index():
#     return jsonify({"message": "Главная страница"})


# @app.route('/user/<int:user_id>')
# def get_user(user_id):
#     users = {
#         1: {"name": "Алиса", "age": 25},
#         2: {"name": "Боб", "age": 30}
#     }
    
#     if user_id not in users:
#         abort(404)  # Вызываем ошибку 404
    
#     return jsonify(users[user_id])


# @app.route('/error')
# def trigger_error():
#     # Делим на ноль для вызова ошибки
#     result = 1 / 0
#     return jsonify({"result": result})

# # Страница с доступом запрещена
# @app.route('/forbidden')
# def forbidden():
#     abort(403)

# # Обработка ошибки 404
# @app.errorhandler(404)
# def not_found(error):
#     return jsonify({"error": "Страница не найдена"}), 404

# # Обработка ошибки 403
# @app.errorhandler(403)
# def forbidden_error(error):
#     return jsonify({"error": "Доступ запрещен"}), 403

# # Обработка ошибки 500
# @app.errorhandler(500)
# def internal_error(error):
#     return jsonify({"error": "Внутренняя ошибка сервера"}), 500

# app.run(debug=True)


# @app.before_request
# def before_request():
#     print("➡️ Новый запрос пришёл")
#     if request.endpoint not in ('login', 'static'):
#         if "user_id" not in session:
#             abort(401)

# @app.after_request
# def after_request(response):
#     print("⬅️ Ответ отправлен")
#     return response

# request.endpoint - берем название функции куда пользователь пошел

# data = '1, 2, 3'
# k = data.split(',')
# k.append(4)
# print(k)