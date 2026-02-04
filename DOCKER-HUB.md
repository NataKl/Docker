# 🐳 Docker Hub - Flask Backend

## ✅ Образ успешно опубликован!

**Docker Hub репозиторий**: https://hub.docker.com/r/natakl2011/flask-backend

### 📦 Доступные теги:

- `natakl2011/flask-backend:latest` - последняя версия
- `natakl2011/flask-backend:v1.0.0` - версия 1.0.0

## 🚀 Использование образа

### Быстрый запуск одним контейнером:

```bash
docker run -d -p 5000:5000 --name flask-backend natakl2011/flask-backend:latest
```

### Запуск с переменными окружения:

```bash
docker run -d -p 5000:5000 \
  -e APP_NAME="My Flask App" \
  -e APP_VERSION="2.0.0" \
  --name flask-backend \
  natakl2011/flask-backend:latest
```

### Использование в docker-compose:

Создан файл `docker-compose.hub.yml`, который использует образ из Docker Hub:

```bash
# Запуск с использованием образа из Docker Hub
docker-compose -f docker-compose.hub.yml up -d
```

## 📊 Информация об образе:

- **Репозиторий**: natakl2011/flask-backend
- **Теги**: latest, v1.0.0
- **Размер**: ~210 MB
- **Базовый образ**: python:3.11-slim
- **Платформа**: linux/amd64

## 🔧 Содержимое образа:

### Технологии:
- Python 3.11
- Flask 3.0.0
- flask-cors 4.0.0
- Werkzeug 3.0.1

### API эндпоинты:
- `GET /` - главная страница
- `GET /health` - health check
- `GET /info` - информация о контейнере
- `GET /test` - тестовый эндпоинт
- `GET /multiply/<a>/<b>` - умножение
- `GET /divide/<a>/<b>` - деление

## 🔄 Обновление образа:

### Для разработчика (вы):

```bash
# 1. Внести изменения в app.py
# 2. Пересобрать образ
docker build -t flask-backend .

# 3. Тегировать новую версию
docker tag flask-backend natakl2011/flask-backend:v1.1.0
docker tag flask-backend natakl2011/flask-backend:latest

# 4. Запушить обновленный образ
docker push natakl2011/flask-backend:v1.1.0
docker push natakl2011/flask-backend:latest
```

### Для пользователей:

```bash
# Скачать последнюю версию
docker pull natakl2011/flask-backend:latest

# Или конкретную версию
docker pull natakl2011/flask-backend:v1.0.0

# Перезапустить контейнер с новым образом
docker stop flask-backend
docker rm flask-backend
docker run -d -p 5000:5000 --name flask-backend natakl2011/flask-backend:latest
```

## 📥 Скачивание образа:

```bash
# Скачать latest версию
docker pull natakl2011/flask-backend:latest

# Скачать конкретную версию
docker pull natakl2011/flask-backend:v1.0.0
```

## ✅ Проверка работы:

```bash
# Запустить контейнер
docker run -d -p 5000:5000 --name test-backend natakl2011/flask-backend:latest

# Проверить статус
curl http://localhost:5000/health

# Остановить и удалить
docker stop test-backend
docker rm test-backend
```

## 🌐 Публичный доступ:

Теперь любой может использовать ваш образ:

```bash
docker pull natakl2011/flask-backend:latest
```

Образ доступен публично на Docker Hub без необходимости авторизации!

## 📋 Полный docker-compose с Docker Hub образом:

Используйте `docker-compose.hub.yml` для запуска приложения с образом из Docker Hub:

```yaml
services:
  backend:
    image: natakl2011/flask-backend:latest  # Вместо build
    container_name: flask-backend
    environment:
      - APP_NAME=Docker Flask Backend
      - APP_VERSION=1.0.0
      - PORT=5000
    ports:
      - "5000:5000"
    networks:
      - app-network
```

## 🎯 Преимущества использования Docker Hub:

✅ **Быстрое развертывание** - не нужно собирать образ локально  
✅ **Версионирование** - можно откатиться на предыдущую версию  
✅ **Общий доступ** - коллеги могут использовать образ  
✅ **CI/CD интеграция** - легко встроить в пайплайн  
✅ **Кэширование** - Docker Hub кэширует слои образа  

## 🔗 Ссылки:

- **Docker Hub**: https://hub.docker.com/r/natakl2011/flask-backend
- **Pull команда**: `docker pull natakl2011/flask-backend:latest`
- **Исходный код**: C:\ZeroCode\Projects\Docker

---

**Создано**: 2026-02-04  
**Автор**: natakl2011  
**Версия**: 1.0.0
