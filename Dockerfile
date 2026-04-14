# Используем официальный образ Python. 3.12-slim — легкий и быстрый.
FROM python:3.12-slim

# Запрещаем Python писать файлы кэша .pyc и включаем мгновенный вывод логов в консоль
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# Указываем рабочую папку внутри контейнера. Все команды будут выполняться в ней.
WORKDIR /app

# Устанавливаем системные зависимости для работы с PostgreSQL (библиотека libpq)
# и компилятор gcc, который нужен для сборки некоторых пакетов Python.
RUN apt-get update && apt-get install -y \
    libpq-dev \
    gcc \
    && rm -rf /var/lib/apt/lists/*

# Сначала копируем только список зависимостей.
# Это позволяет Docker кешировать установленные библиотеки.
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Теперь копируем весь остальной код твоего проекта
COPY . .

# Команда, которая запустит сервер. 
# 0.0.0.0 — это важно, чтобы сервер "слушал" запросы снаружи контейнера.
CMD ["python", "manage.py", "runserver", "0.0.0.0:8000"]