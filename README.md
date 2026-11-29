# SubWatch

**Учебный веб-проект для учёта подписок и регулярных платежей.**

SubWatch позволяет вести личный список подписок, контролировать даты следующих списаний, записывать фактические платежи и анализировать регулярные расходы.

## Реализованные возможности

- регистрация пользователей и личный кабинет;
- создание, просмотр, редактирование и удаление подписок;
- категории, поставщик, стоимость, валюта, периодичность и дата следующего платежа;
- приостановка и возобновление подписки;
- расчёт месячного эквивалента и годового прогноза;
- пересчёт валют по справочным курсам Frankfurter API v2;
- ближайшие списания и пользовательские напоминания;
- история фактических платежей и изменений стоимости;
- аналитика расходов по месяцам и категориям, список наиболее затратных сервисов; суммы пересчитываются в выбранную основную валюту по справочным курсам;
- REST API с авторизацией, пагинацией, поиском и изоляцией пользовательских данных;
- Django Admin для работы с предметными моделями.

## Технологии

- Python 3.12+
- Django 5.2
- SQLite локально / PostgreSQL через `DATABASE_URL`
- Django REST Framework
- Requests, Pandas, python-dateutil
- Bootstrap 5, HTML, CSS, JavaScript
- Chart.js для графиков
- WhiteNoise для статических файлов

## Локальный запуск (macOS / Linux)

Для проекта требуется Python 3.12 или новее. На macOS можно установить Python 3.12 с помощью Homebrew:

```bash
brew install python@3.12
```

Затем из терминала:

```bash
git clone https://github.com/karimover/subwatch.git
cd subwatch
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
cp .env.example .env
python manage.py migrate
python manage.py runserver
```

Откройте `http://127.0.0.1:8000/`. Регистрация находится по адресу `/signup/`.

Для создания администратора выполните:

```bash
python manage.py createsuperuser
```

Для добавления демонстрационных записей сначала зарегистрируйте пользователя, затем выполните:

```bash
python manage.py load_demo_data --username <ваш_username>
```

Команда добавляет тестовые подписки и историю платежей выбранному пользователю. Её можно запускать повторно: повторные демонстрационные записи не создаются.

## Переменные окружения

Скопируйте `.env.example` в `.env`. Для production задайте уникальный `DJANGO_SECRET_KEY`, `DEBUG=False`, `ALLOWED_HOSTS`, `CSRF_TRUSTED_ORIGINS` и `DATABASE_URL` при использовании PostgreSQL. Не добавляйте файл `.env` в Git.

## Проверка

Для установки инструментов разработки и запуска проверок:

```bash
pip install -r requirements-dev.txt
python manage.py check
python manage.py test
python manage.py makemigrations --check --dry-run
```

## Напоминания по email

Команда проверяет напоминания, срок которых наступил, и отправляет письма на адрес пользователя:

```bash
python manage.py send_subscription_reminders --dry-run
python manage.py send_subscription_reminders
```

Для реальной отправки задайте SMTP-переменные `EMAIL_HOST`, `EMAIL_PORT`, `EMAIL_HOST_USER`, `EMAIL_HOST_PASSWORD` и `DEFAULT_FROM_EMAIL`. Без SMTP письма выводятся в консоль.

## Деплой

Проект подготовлен к WSGI-развёртыванию. Инструкция находится в [docs/DEPLOY_PYTHONANYWHERE.md](docs/DEPLOY_PYTHONANYWHERE.md). В production необходимо настроить переменные окружения, HTTPS, выполнить миграции и собрать статику командой `python manage.py collectstatic`.

## Внешние данные

Курсы валют загружаются через [Frankfurter API](https://frankfurter.dev/). Это справочные курсы, а не гарантированные курсы банковских списаний. Запись платежа сохраняет снимок применённого курса. Сводная аналитика и эквиваленты в списках пересчитываются в текущую основную валюту по доступным справочным курсам, поэтому при изменении валюты аккаунта старые платежи не пропадают из отчётов.

## REST API

Все API endpoints требуют авторизации. В браузере используется сессионная аутентификация; для автоматизированных клиентов доступна HTTP Basic Authentication по HTTPS.

| Метод | Endpoint | Назначение |
|---|---|---|
| GET, POST | `/api/v1/subscriptions/` | Список собственных подписок и создание |
| GET, PATCH, DELETE | `/api/v1/subscriptions/<id>/` | Просмотр, изменение и удаление собственной подписки |
| GET | `/api/v1/payments/` | История платежей текущего пользователя |
| GET | `/api/v1/categories/` | Справочник категорий |

Список подписок поддерживает параметры `search`, `status`, `category` и `ordering`. Например: `/api/v1/subscriptions/?status=active&ordering=next_payment_date`.

## Лицензия

Учебный проект. Лицензия может быть выбрана перед публичным распространением.
