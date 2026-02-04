# Docker Test Application

Простое Python приложение на Flask для тестирования Docker контейнеров.

## Описание

Это базовое веб-приложение с несколькими эндпоинтами для проверки работы Docker контейнера:

- `/` - главная страница с информацией о приложении
- `/health` - проверка здоровья приложения
- `/info` - информация о контейнере и окружении
- `/test` - тестовый эндпоинт с описанием всех доступных маршрутов

## Требования

- Docker установлен на вашей системе
- Порт 5000 доступен (или измените на другой)

## Сборка Docker образа

Чтобы собрать Docker образ, выполните команду:

```bash
docker build -t python-test-app .
```

Где:
- `-t python-test-app` - имя образа (можете изменить на свое)
- `.` - путь к директории с Dockerfile (текущая директория)

## Запуск контейнера

### Базовый запуск

```bash
docker run -p 5000:5000 python-test-app
```

### Запуск в фоновом режиме

```bash
docker run -d -p 5000:5000 --name my-test-app python-test-app
```

### Запуск с кастомными переменными окружения

```bash
docker run -p 5000:5000 -e APP_NAME="Мое приложение" -e APP_VERSION="2.0.0" python-test-app
```

### Запуск на другом порту

```bash
docker run -p 8080:5000 python-test-app
```

Приложение внутри контейнера будет слушать порт 5000, но снаружи будет доступно на порту 8080.

## Тестирование приложения

После запуска контейнера, откройте браузер или используйте curl:

```bash
# Главная страница
curl http://localhost:5000/

# Проверка здоровья
curl http://localhost:5000/health

# Информация о контейнере
curl http://localhost:5000/info

# Тестовый эндпоинт
curl http://localhost:5000/test
```

## Управление контейнером

### Просмотр запущенных контейнеров

```bash
docker ps
```

### Просмотр логов

```bash
docker logs my-test-app
```

### Остановка контейнера

```bash
docker stop my-test-app
```

### Запуск остановленного контейнера

```bash
docker start my-test-app
```

### Удаление контейнера

```bash
docker rm my-test-app
```

### Удаление образа

```bash
docker rmi python-test-app
```

## Структура проекта

```
.
├── app.py              # Основное приложение Flask
├── requirements.txt    # Зависимости Python
├── Dockerfile          # Инструкции для сборки образа
├── .dockerignore       # Файлы, игнорируемые при сборке
└── README.md           # Документация
```

## Дополнительные команды

### Запуск с автоматическим удалением после остановки

```bash
docker run --rm -p 5000:5000 python-test-app
```

### Интерактивный режим (с выводом логов в консоль)

```bash
docker run -it -p 5000:5000 python-test-app
```

### Инспекция образа

```bash
docker inspect python-test-app
```

### Просмотр истории слоев образа

```bash
docker history python-test-app
```

## Устранение неполадок

### Порт уже занят

Если порт 5000 уже используется, используйте другой порт:

```bash
docker run -p 8080:5000 python-test-app
```

### Контейнер не запускается

Проверьте логи:

```bash
docker logs my-test-app
```

### Пересборка образа с нуля

```bash
docker build --no-cache -t python-test-app .
```

## Разработка

Для локальной разработки без Docker:

```bash
# Создайте виртуальное окружение
python -m venv venv

# Активируйте его
# Windows:
venv\Scripts\activate
# Linux/Mac:
source venv/bin/activate

# Установите зависимости
pip install -r requirements.txt

# Запустите приложение
python app.py
```

## Лицензия

Это тестовое приложение, используйте свободно для обучения и тестирования.
