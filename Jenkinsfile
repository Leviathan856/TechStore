pipeline {
    agent any

    environment {
        HEADLESS = '1'
        CHROME_BIN = '/usr/bin/chromium'
        CHROMEDRIVER_PATH = '/usr/bin/chromedriver'
        REPO_URL = 'https://github.com/kasperskaaa/TechStore.git'
    }

    stages {
        stage('Checkout') {
            steps {
                echo "Клонування вихідного коду з репозиторію: ${REPO_URL}..."
                checkout scm
            }
        }

        stage('Install') {
            steps {
                echo 'Створення віртуального оточення та встановлення залежностей...'
                sh 'python3 -m venv .venv'
                sh '.venv/bin/pip install --no-cache-dir --upgrade pip'
                sh '.venv/bin/pip install --no-cache-dir -r requirements.txt flake8'
            }
        }

        stage('Flake8') {
            steps {
                echo 'Статичний аналіз якості коду за стандартом PEP8 (Flake8)...'
                sh '.venv/bin/flake8 --max-line-length=79 --exclude=.venv,venv,__pycache__ .'
            }
        }

        stage('Run Tests') {
            steps {
                echo 'Запуск E2E автотестів у безголовому режимі (HEADLESS=1)...'
                sh '.venv/bin/pytest'
            }
        }
    }

    post {
        always {
            echo 'Публікація інтерактивного звіту Allure Reporting...'
            allure results: [[path: 'reports/allure-results']]
        }
        success {
            echo 'Усі тести та Quality Gates успішно пройдені!'
        }
        failure {
            echo 'Пайплайн завершився з помилкою!'
        }
    }
}
