import os
import redis
from flask import Flask

app = Flask(__name__)

# Инициализация подключения к Redis
cache = redis.Redis(
    host=os.getenv('REDIS_HOST', '127.0.0.1'), 
    port=6379, 
    db=0
)

@app.route('/')
def hello():
    try:
        visits = cache.incr('hits')
        return f"Привет! Эту страницу посмотрели {visits} раз(а).\n"
    except redis.exceptions.ConnectionError as exc:
        return "Ошибка: Невозможно подключиться к базе данных.\n", 500

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)