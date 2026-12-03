# Swag Labs E2E Test Automation Framework (Page Object Model)

Професійний фреймворк автоматизованого тестування на базі **Python**, **Selenium WebDriver**, **Pytest** та **Allure Framework** із застосуванням архітектурного патерну **Page Object Model (POM)** для інтернет-магазину **[Swag Labs (SauceDemo)](https://www.saucedemo.com/)**.

---

## 1. Стек технологій та системні вимоги

- **Мова програмування:** Python 3.10+
- **Драйвер веб-браузера:** Selenium WebDriver 4.x + `webdriver-manager`
- **Тестовий фреймворк:** Pytest 8.x / 9.x
- **Звітність:** Allure Framework (`allure-pytest` 2.x)
- **Лінтер та стиль коду:** Flake8 (відповідність стандарту PEP8)
- **Контейнеризація та CI/CD:** Docker, Jenkins Pipeline

### Системні вимоги:
1. Встановлений інтерпретатор Python (версії 3.10 або новішої).
2. Браузер Google Chrome або Chromium.
3. Встановлений Java Runtime Environment (JRE/JDK) та Allure CLI (необхідні для формування інтерактивних звітів `allure serve`).

---

## 2. Структура проєкту

```text
final_project/
├── pages/                  # Page Objects (інкапсуляція DOM-елементів та бізнес-методів)
│   ├── __init__.py
│   ├── base_page.py        # Базовий клас з обгортками явних очікувань (WebDriverWait)
│   ├── login_page.py       # Сторінка авторизації
│   ├── inventory_page.py   # Каталог товарів та додавання до кошика
│   ├── cart_page.py        # Сторінка кошика покупця
│   └── checkout_page.py    # Повний цикл оформлення замовлення (3 кроки)
├── tests/                  # Тестові набори
│   ├── __init__.py
│   └── test_buying_process.py # Наскрізний E2E тест оформлення покупки
├── utils/                  # Допоміжні модулі
│   ├── __init__.py
│   └── data_generator.py   # Генерація динамічних випадкових даних клієнта
├── reports/                # Директорія для артефактів звітів (у .gitignore)
│   └── .gitkeep            # Збереження порожньої теки у Git
├── conftest.py             # Pytest фікстури (driver, headless, Allure failure hook)
├── requirements.txt        # Зафіксовані версії залежностей
├── pytest.ini              # Конфігурація запуску Pytest та опції Allure
├── Dockerfile              # Контейнеризація тестового середовища на базі Chromium
├── Jenkinsfile             # Конфігурація пайплайну CI/CD із Quality Gates
├── .gitignore              # Виключення віртуального середовища, кешів та звітів
└── README.md               # Документація проєкту
```

---

## 3. Встановлення залежностей

1. Створіть та активуйте віртуальне середовище:

   **Windows (PowerShell):**
   ```powershell
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```

   **Linux / macOS (Bash):**
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

2. Встановіть необхідні бібліотеки:
   ```bash
   pip install --upgrade pip
   pip install -r requirements.txt
   ```

---

## 4. Запуск автоматизованих тестів

### 4.1. Звичайний віконний режим (локальне налагодження)
За замовчуванням браузер відкривається у звичайному розгорнутому вікні (`driver.maximize_window()`):
```bash
pytest
```

### 4.2. Безголовий режим (Headless Mode)
Headless-режим активується встановленням змінної середовища `HEADLESS=1`:

- **Windows PowerShell:**
  ```powershell
  $env:HEADLESS="1"; pytest
  ```

- **Windows CMD:**
  ```cmd
  set HEADLESS=1 && pytest
  ```

- **Linux / macOS:**
  ```bash
  HEADLESS=1 pytest
  ```

### 4.3. Перевірка якості коду (PEP8)
Перевірка лінтером `flake8`:
```bash
flake8 .
```

---

## 5. Перегляд звітів Allure

Результати прогону тестів автоматично записуються у каталог `reports/allure-results/`.

1. **Генерація та локальний перегляд звіту у веб-браузері:**
   ```bash
   allure serve reports/allure-results
   ```

2. **Експорт статичного HTML-звіту:**
   ```bash
   allure generate reports/allure-results -o reports/allure-report --clean
   allure open reports/allure-report
   ```

> **Примітка:** Якщо Allure CLI не встановлено в системі:
> - Для Windows через Chocolatey: `choco install allure-commandline -y`
> - Для Windows через Scoop: `scoop install allure`
> - Офіційні релізи: [Allure Framework GitHub Releases](https://github.com/allure-framework/allure2/releases)

---

## 6. Запуск у контейнері Docker

Фреймворк повністю готовий до запуску в ізольованому середовищі на базі `python:3.11-slim` з передвстановленим Chromium та ChromeDriver.

1. **Збірка Docker-образу:**
   ```bash
   docker build -t saucedemo-e2e-tests .
   ```

2. **Запуск тестів у контейнері:**
   ```bash
   docker run --rm saucedemo-e2e-tests
   ```

3. **Запуск із монтуванням звітів на хост-машину:**
   ```bash
   docker run --rm -v ${PWD}/reports/allure-results:/app/reports/allure-results saucedemo-e2e-tests
   ```

---

## 7. CI/CD Інтеграція (Jenkins Pipeline)

У файлі `Jenkinsfile` реалізовано декларативний пайплайн за схемою:
1. **Checkout:** отримання коду з Git-репозиторію.
2. **Flake8:** перевірка відповідності стилю коду стандарту PEP8 (Quality Gate).
3. **Install:** ізольоване встановлення залежностей.
4. **Run Tests:** виконання E2E сценаріїв у headless-режимі.
5. **Reporting:** автоматична публікація Allure-звіту у блоці `post { always }`.
