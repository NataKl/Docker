# 🚀 Быстрый старт

## Запуск приложения одной командой

```bash
docker-compose up -d --build
```

## Доступ к приложению

После запуска откройте в браузере:

### 🎨 Веб-интерфейс (Frontend)
```
http://localhost:8080
```

### 🔧 API (Backend)
```
http://localhost:5000
```

## Проверка работы

```bash
# Проверить статус контейнеров
docker-compose ps

# Посмотреть логи
docker-compose logs -f

# Проверить backend
curl http://localhost:5000/health

# Проверить frontend
curl http://localhost:8080
```

## Остановка

```bash
docker-compose down
```

## Что вы увидите в веб-интерфейсе?

✅ **Dashboard с 4 секциями:**
- Статус приложения
- Здоровье системы  
- Информация о контейнере
- Список API эндпоинтов

✅ **Интерактивный калькулятор:**
- Умножение чисел
- Деление чисел с проверкой на ноль

✅ **Автообновление данных каждые 10 секунд**

✅ **Современный градиентный дизайн**

## Архитектура

```
Frontend (Nginx:8080) ──HTTP──> Backend (Flask:5000)
        │                              │
        └──────── app-network ─────────┘
```

Оба сервиса работают в одной Docker сети и могут общаться между собой!

## Troubleshooting

### Если порты заняты

Отредактируйте `docker-compose.yml` и измените порты:

```yaml
ports:
  - "5001:5000"  # Backend
  - "8081:80"    # Frontend
```

### Полная пересборка

```bash
docker-compose down --rmi all
docker-compose up -d --build
```

---

📚 Подробную документацию см. в `README-COMPOSE.md`
