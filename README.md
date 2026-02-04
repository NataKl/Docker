# Flask Docker Compose приложение

Полнофункциональное приложение с Flask бэкендом и современным веб-интерфейсом, объединенные в Docker Compose.

## 🏗️ Архитектура

```
┌─────────────────┐
│   Frontend      │
│   (Nginx:8080)  │
│                 │
└────────┬────────┘
         │
         │ HTTP
         │
┌────────▼────────┐
│   Backend       │
│   (Flask:5000)  │
│                 │
└─────────────────┘
```

## 📁 Структура проекта

```
Docker/
├── app.py                  # Flask приложение
├── Dockerfile              # Dockerfile для backend
├── requirements.txt        # Python зависимости
├── docker-compose.yml      # Конфигурация docker-compose
├── README-COMPOSE.md       # Данный файл
└── frontend/
    ├── index.html          # Веб-интерфейс
    ├── Dockerfile          # Dockerfile для frontend
    └── nginx.conf          # Конфигурация Nginx
```

## 🚀 Быстрый старт

### Запуск приложения

```bash
# Запустить оба сервиса
docker-compose up -d

# Просмотр логов
docker-compose logs -f

# Остановить сервисы
docker-compose down
```

### Пересборка после изменений

```bash
# Пересобрать и запустить
docker-compose up -d --build

# Пересобрать только backend
docker-compose build backend

# Пересобрать только frontend
docker-compose build frontend
```

## 🌐 Доступ к сервисам

- **Frontend (Веб-интерфейс)**: http://localhost:8080
- **Backend API**: http://localhost:5000

## 📡 API эндпоинты

### Информационные эндпоинты

- `GET /` - Главная страница с информацией о приложении
- `GET /health` - Проверка здоровья приложения
- `GET /info` - Информация о контейнере
- `GET /test` - Тестовый эндпоинт со списком всех доступных маршрутов

### Калькулятор

- `GET /multiply/<a>/<b>` - Умножение двух чисел
- `GET /divide/<a>/<b>` - Деление двух чисел

### Примеры запросов

```bash
# Статус приложения
curl http://localhost:5000/

# Здоровье системы
curl http://localhost:5000/health

# Информация о контейнере
curl http://localhost:5000/info

# Умножение: 5 * 3
curl http://localhost:5000/multiply/5/3

# Деление: 10 / 2
curl http://localhost:5000/divide/10/2
```

## 🎨 Возможности веб-интерфейса

### Dashboard
- **Статус приложения** - текущий статус Flask бэкенда
- **Здоровье системы** - мониторинг health check
- **Информация о контейнере** - hostname, платформа, версия
- **Доступные эндпоинты** - список всех API маршрутов

### Калькулятор
- **Умножение** - интерактивное умножение чисел
- **Деление** - деление с проверкой деления на ноль

### Автообновление
- Автоматическое обновление статуса каждые 10 секунд
- Анимированные индикаторы состояния
- Современный, отзывчивый дизайн

## 🔧 Конфигурация

### Backend (Flask)

Переменные окружения в `docker-compose.yml`:

```yaml
environment:
  - APP_NAME=Docker Flask Backend
  - APP_VERSION=1.0.0
  - PORT=5000
```

### Frontend (Nginx)

Порт можно изменить в `docker-compose.yml`:

```yaml
ports:
  - "8080:80"  # Изменить 8080 на нужный порт
```

## 🌐 Сетевое взаимодействие

Оба сервиса находятся в одной Docker сети `app-network`. Frontend обращается к Backend по имени сервиса:

- В docker-compose: `backend:5000`
- Из браузера: `localhost:5000`

## 🔍 Проверка работы

### Проверка запущенных контейнеров

```bash
docker-compose ps
```

Должно показать:
```
       Name                 Command          State           Ports
---------------------------------------------------------------------------
flask-backend    python app.py           Up      0.0.0.0:5000->5000/tcp
flask-frontend   nginx -g daemon off;    Up      0.0.0.0:8080->80/tcp
```

### Проверка логов

```bash
# Логи backend
docker-compose logs backend

# Логи frontend
docker-compose logs frontend

# Все логи в реальном времени
docker-compose logs -f
```

### Health Check

```bash
# Проверка статуса здоровья backend
docker inspect flask-backend | grep -A 20 Health
```

## 🛠️ Управление сервисами

```bash
# Запустить только backend
docker-compose up -d backend

# Запустить только frontend
docker-compose up -d frontend

# Перезапустить backend
docker-compose restart backend

# Остановить все сервисы
docker-compose stop

# Удалить контейнеры и сети
docker-compose down

# Удалить контейнеры, сети и образы
docker-compose down --rmi all

# Удалить всё включая volumes
docker-compose down -v --rmi all
```

## 📊 Мониторинг

### Просмотр ресурсов

```bash
docker stats flask-backend flask-frontend
```

### Проверка сети

```bash
docker network inspect docker_app-network
```

## 🐛 Troubleshooting

### Frontend не может подключиться к Backend

1. Проверьте, что оба контейнера запущены:
   ```bash
   docker-compose ps
   ```

2. Проверьте логи backend:
   ```bash
   docker-compose logs backend
   ```

3. Проверьте CORS настройки в `app.py`

### Порт уже занят

Если порты 5000 или 8080 заняты, измените их в `docker-compose.yml`:

```yaml
ports:
  - "5001:5000"  # Backend на порту 5001
  - "8081:80"    # Frontend на порту 8081
```

### Пересборка после изменения кода

```bash
docker-compose down
docker-compose build --no-cache
docker-compose up -d
```

## 💡 Полезные команды

```bash
# Войти в контейнер backend
docker exec -it flask-backend sh

# Войти в контейнер frontend
docker exec -it flask-frontend sh

# Просмотр процессов в контейнере
docker-compose top

# Очистка неиспользуемых образов
docker image prune -a
```

## 🎯 Что дальше?

Возможные улучшения:
- Добавить базу данных (PostgreSQL/MongoDB)
- Добавить Redis для кэширования
- Настроить volumes для персистентности данных
- Добавить environment файлы для разных окружений
- Настроить reverse proxy для production
- Добавить SSL сертификаты

## 📝 Лицензия

Этот проект создан для демонстрационных целей.
