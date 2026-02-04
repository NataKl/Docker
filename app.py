from flask import Flask, jsonify
from flask_cors import CORS
import os
import socket
from datetime import datetime

app = Flask(__name__)
CORS(app)  # Включаем CORS для всех маршрутов

@app.route('/')
def home():
    """Главная страница с информацией о приложении"""
    return jsonify({
        'message': 'Привет из Docker контейнера!',
        'status': 'running',
        'timestamp': datetime.now().isoformat()
    })

@app.route('/health')
def health():
    """Проверка здоровья приложения"""
    return jsonify({
        'status': 'healthy',
        'timestamp': datetime.now().isoformat()
    })

@app.route('/info')
def info():
    """Информация о контейнере"""
    return jsonify({
        'hostname': socket.gethostname(),
        'platform': os.name,
        'python_version': os.sys.version,
        'environment': {
            'APP_NAME': os.getenv('APP_NAME', 'Docker Test App'),
            'APP_VERSION': os.getenv('APP_VERSION', '1.0.0')
        }
    })

@app.route('/test')
def test():
    """Простой тестовый эндпоинт"""
    return jsonify({
        'test': 'success',
        'message': 'Контейнер работает корректно!',
        'endpoints': [
            '/ - главная страница',
            '/health - проверка здоровья',
            '/info - информация о контейнере',
            '/test - тестовый эндпоинт',
            '/multiply/<a>/<b> - умножение двух чисел',
            '/divide/<a>/<b> - деление двух чисел'
        ]
    })

@app.route('/multiply/<int:a>/<int:b>')
def multiply(a, b):
    """Умножение двух чисел"""
    return jsonify({
        'operation': 'multiply',
        'a': a,
        'b': b,
        'result': a * b
    }), 200

@app.route('/divide/<int:a>/<int:b>')
def divide(a, b):
    """Деление двух чисел"""
    if b == 0:
        return jsonify({
            'error': 'Деление на ноль невозможно!'
        }), 400
    return jsonify({
        'operation': 'divide',
        'a': a,
        'b': b,
        'result': a / b
    }), 200

if __name__ == '__main__':
    port = int(os.getenv('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=False)
