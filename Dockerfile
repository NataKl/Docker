# Используем официальный образ Python
FROM python:3.11-slim

# Устанавливаем рабочую директорию в контейнере
WORKDIR /app

# Копируем файл зависимостей
COPY requirements.txt .

# Устанавливаем зависимости
RUN pip install --no-cache-dir -r requirements.txt

# Копируем файлы приложения
COPY app.py .

# Устанавливаем переменные окружения
ENV APP_NAME="Docker Test App"
ENV APP_VERSION="1.0.0"
ENV PORT=5000

# Открываем порт
EXPOSE 5000

# Команда для запуска приложения
CMD ["python", "app.py"]
