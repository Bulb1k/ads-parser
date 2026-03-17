# ADS Parser

- **Парсинг OLX**: парсинг категорій "Робота" та "Послуги".
- **Фонові задачі**: Парсинг відбувається кожні 10 хв.
- **Сповіщення про нові оголошення**:
  - **Email**: Відпрака листа про нові оголошення.
  - **SMS**: Відпрака смс про нові оголошення через `TurboSMS`.

## Стек технологій

- **Python 3.12+**
- **FastAPI** 
- **SQLAlchemy 2 / aiosqlite** — асинхронна ORM
- **BeautifulSoup4 / httpx** — для завантаження та парсингу
- **APScheduler** — для налаштування фонових задач (запуск парсерів).
- **fastapi-mail** — модуль для відправки електронної пошти.
- **Docker / Docker Compose** — середовище для стабільного запуску та розгортання проєкту.

## Структурна схема проекту

```
olx-parse/
├── app/
│   ├── api/v1/                   # Роутери ендпоінтів (jobs, services)
│   ├── core/                     # Конфігурація
│   ├── db/                       # Моделі бд та CRUD 
│   ├── schemas/                  # Pydantic схеми для валідації 
│   ├── services/                 # Бізнес логіка
│   │   ├── scrapers              # Логіка парсерів OLX (послуги, робота)
│   │   ├── email.py              # Клас EmailService (для відправки листів)
│   │   ├── sms.py                # Клас SmsService (для відправки SMS)
│   │   └── scheduler.py          # Логіка APScheduler (запуск парсерів кожні 10 хв.)
│   ├── templates/email/          # HTML шаблони (Jinja2) для листів
│   └── main.py                   # Осоновний файл FastAPI
├── .env.example                  
├── docker-compose.yml
├── Dockerfile
├── requirements.txt
└── README.md
```

## Як запустити

### 1. Налаштування оточення

Скопіюйте приклад файлу оточення `.env.example` у файл `.env` та заповніть його потрібними значеннями.

```bash
cp .env.example .env
```

Приклад налаштувань для відправки повідомлень у `.env`:
```ini

# Налаштування email-повідомлень та отримувача
NOTIFICATION_EMAIL=recipient@example.com
MAIL_USERNAME=your_smtp_user@gmail.com
MAIL_PASSWORD=your_smtp_password
MAIL_FROM=your_smtp_user@gmail.com

# Налаштування SMS (TurboSMS) та номеру отримувача
NOTIFICATION_PHONE=+380000000000
TURBOSMS_API_KEY=your_turbosms_api_key
TURBOSMS_SENDER=Msg
```

### 2. Запуск через Docker (Рекомендований метод)


```bash
docker compose up --build -d
```
*Сервер буде доступний на порту 8000.*

### 3. Запуск локально (Без Docker)


```bash

# Встановіть залежності
pip install -r requirements.txt

# Запустіть uvicorn-сервер
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

## Документація API

Після запуску додатку можна переглянути документацію щодо всіх ендпоінтів. 

- **Swagger UI**: [http://localhost:8000/docs](http://localhost:8000/docs)
- **ReDoc**: [http://localhost:8000/redoc](http://localhost:8000/redoc)