FROM python:3.11-slim

# Встановлення Chromium та необхідних системних бібліотек
RUN apt-get update && apt-get install -y --no-install-recommends \
    chromium \
    chromium-driver \
    curl \
    && rm -rf /var/lib/apt/lists/*

# Налаштування змінних середовища для безголового режиму браузера
ENV CHROME_BIN=/usr/bin/chromium \
    CHROMEDRIVER_PATH=/usr/bin/chromedriver \
    HEADLESS=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app

# Копіювання та встановлення залежностей
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Копіювання вихідного коду тестів
COPY . .

# Точка входу: запуск автотестів із генерацією Allure результатів
CMD ["pytest"]
