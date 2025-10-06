 # Job Scraper API - HH.ru Vacancies Parser
 
 Асинхронный REST API для парсинга и анализа вакансий с сайта hh.ru. Проект позволяет собирать данные о вакансиях, сохранять их в базу данных PostgreSQL и предоставлять API для поиска и фильтрации.
 
 ## 🚀 Функциональность
 
 - **Парсинг вакансий** с hh.ru через официальный API
 - **Асинхронная база данных** PostgreSQL с SQLAlchemy
 - **REST API** на FastAPI с фильтрацией и поиском
 - **Валидация данных** через Pydantic модели
 - **Гибкая фильтрация** по названию, городу, зарплате
 - **Сортировка** по дате публикации и зарплате
 
 ## 📁 Структура проекта
 
 ```
 ├── main.py              # FastAPI приложение и эндпоинты
 ├── models.py            # SQLAlchemy ORM модели
 ├── schemas.py           # Pydantic модели для API
 ├── db.py                # Конфигурация базы данных
 ├── fetch_hh.py          # Парсер hh.ru API
 ├── load_db_async.py     # Загрузка данных в БД
 ├── requirements.txt     # Зависимости Python
 ├── vacancies_page1.json # Пример данных (1 страница)
 ├── vacancies_all.json   # Все собранные вакансии
 └── README.md           # Этот файл
 ```
 
 ## 🛠️ Технологический стек
 
 - **Python 3.8+**
 - **FastAPI** - современный веб-фреймворк
 - **SQLAlchemy 2.0** - асинхронный ORM
 - **PostgreSQL** - база данных
 - **Pydantic** - валидация данных
 - **Requests** - HTTP клиент для API hh.ru
 - **python-dotenv** - управление переменными окружения
 
 ## 📋 Установка и настройка
 
 ### 1. Клонирование и установка зависимостей
 
 ```bash
 git clone <repository-url>
 cd "Парсер + REST API Скраппер например, вакансии с hh.ru"
 pip install -r requirements.txt
 ```
 
 ### 2. Настройка базы данных PostgreSQL
 
 Создайте базу данных PostgreSQL и настройте переменные окружения:
 
 ```bash
 # Создайте файл .env в корне проекта
 DB_USER=your_username
 DB_PASS=your_password
 DB_NAME=your_database
 DB_HOST=localhost
 DB_PORT=5432
 ```
 
 ### 3. Запуск парсера
 
 Сбор вакансий с hh.ru:
 
 ```bash
 python fetch_hh.py
 ```
 
 Эта команда соберет вакансии по запросу "Python" с первых 3 страниц и сохранит их в `vacancies_all.json`.
 
 ### 4. Загрузка данных в базу
 
 ```bash
 python load_db_async.py
 ```
 
 ### 5. Запуск API сервера
 
 ```bash
 uvicorn main:app --reload
 ```
 
 API будет доступен по адресу: `http://localhost:8000`
 
 ## 📚 API Документация
 
 После запуска сервера доступна автоматическая документация:
 - **Swagger UI**: `http://localhost:8000/docs`
 - **ReDoc**: `http://localhost:8000/redoc`
 
 ## 🔌 Эндпоинты API
 
 ### GET /vacancies
 
 Получение списка вакансий с возможностью фильтрации и сортировки.
 
 **Параметры запроса:**
 - `q` (optional) - поиск по названию вакансии
 - `area` (optional) - фильтр по городу
 - `salary_from` (optional) - минимальная зарплата
 - `sort_by` (optional) - сортировка (`published_at` или `salary_from`)
 
 **Примеры запросов:**
 
 ```bash
 # Получить все вакансии
 GET /vacancies
 
 # Поиск по ключевому слову
 GET /vacancies?q=Python
 
 # Фильтр по городу
 GET /vacancies?area=Москва
 
 # Фильтр по минимальной зарплате
 GET /vacancies?salary_from=100000
 
 # Комбинированный запрос с сортировкой
 GET /vacancies?q=Junior&area=Москва&salary_from=50000&sort_by=salary_from
 ```
 
 **Пример ответа:**
 
 ```json
 [
   {
     "id": "125979327",
     "name": "Junior Python разработчик",
     "url": "https://hh.ru/vacancy/125979327",
     "employer": "РТК-ЦОД",
     "area": "Москва",
     "salary_from": null,
     "salary_to": null,
     "currency": null,
     "published_at": "2025-09-30T17:28:27+0300"
   }
 ]
 ```
 
 ## 🗄️ Модель данных
 
 ### Vacancy (вакансия)
 
 | Поле | Тип | Описание |
 |------|-----|----------|
 | `id` | String | Уникальный идентификатор вакансии |
 | `name` | Text | Название вакансии |
 | `url` | Text | Ссылка на вакансию |
 | `employer` | Text | Название компании |
 | `area` | Text | Город/регион |
 | `salary_from` | Integer | Минимальная зарплата |
 | `salary_to` | Integer | Максимальная зарплата |
 | `currency` | String(3) | Валюта (RUR, USD и т.д.) |
 | `published_at` | Timestamp | Дата публикации |
 
 ## 🔧 Конфигурация
 
 ### Настройка парсера (fetch_hh.py)
 
 ```python
 # Измените параметры для сбора других вакансий
 data = fetch_page(query="Python", per_page=20, page=page)
 ```
 
 ### Ограничения API hh.ru
 
 - Используются задержки между запросами для соблюдения лимитов
 - User-Agent настроен для эмуляции браузера
 - Таймаут запросов: 10 секунд
 
 ## 🚀 Разработка
 
 ### Добавление новых полей
 
 1. Обновите модель в `models.py`
 2. Обновите схему в `schemas.py`
 3. Измените функцию `extract()` в `fetch_hh.py`
 4. Обновите логику загрузки в `load_db_async.py`
 
 ### Расширение API
 
 Добавляйте новые эндпоинты в `main.py` following FastAPI patterns.
 
 ## 📝 Примеры использования
 
 ### 1. Сбор вакансий для анализа рынка
 
 ```bash
 # Собрать вакансии для Python разработчиков
 python fetch_hh.py
 
 # Загрузить в базу
 python load_db_async.py
 
 # Запустить API
 uvicorn main:app --reload
 ```
 
 ### 2. Анализ зарплат по городам
 
 ```bash
 GET /vacancies?area=Москва&sort_by=salary_from
 GET /vacancies?area=Санкт-Петербург&sort_by=salary_from
 ```
 
 ### 3. Поиск junior позиций
 
 ```bash
 GET /vacancies?q=Junior&sort_by=published_at
 ```
 
 ## ⚠️ Важные замечания
 
 - Убедитесь, что PostgreSQL сервер запущен и доступен
 - Проверьте правильность учетных данных в `.env` файле
 - Соблюдайте лимиты API hh.ru при массовом парсинге
 - Проект использует асинхронный подход для лучшей производительности
 
