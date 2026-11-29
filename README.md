# SubWatch

**Учебный веб-проект для учёта подписок и регулярных платежей.**

SubWatch помогает вести личный список подписок, контролировать даты следующих списаний, записывать фактические платежи и анализировать регулярные расходы.

[Открыть работающий сайт](https://emirkarimover.pythonanywhere.com/) · [Исходный код на GitHub](https://github.com/karimover/subwatch)

## Демонстрационный доступ

Для просмотра приложения используйте общий демонстрационный аккаунт:

| Поле | Значение |
|---|---|
| Сайт | https://emirkarimover.pythonanywhere.com/ |
| Логин | `subwatch_demo` |
| Пароль | `V7!mQ2#rLp9@xT4` |

**Важно:** это публичный демонстрационный аккаунт. Все посетители входят в один и тот же профиль и могут создавать, изменять и удалять его записи. Не сохраняйте в нём личные данные и не используйте этот пароль в других сервисах.

## Интерфейс приложения

### Обзор

На главной панели отображаются месячные расходы, годовой прогноз, активные подписки, ближайшие платежи и распределение по категориям.

![Главная панель SubWatch](https://github.com/user-attachments/assets/b3609847-2ffd-44cd-bc84-96d4fb55ce76)

### Список подписок

Поиск и фильтры помогают управлять всеми регулярными платежами. Для каждой записи видны стоимость, валюта, категория, следующая дата списания и статус.

![Список подписок SubWatch](https://github.com/user-attachments/assets/c662f48f-dd9b-44d6-88b8-5693ad2ad7d8)

### Аналитика

Раздел аналитики показывает историю расходов по месяцам, распределение по категориям и наиболее затратные подписки.

![Аналитика SubWatch](https://github.com/user-attachments/assets/6311f558-9ab4-4a98-b5a6-642de58cbe5f)

## Возможности

- регистрация пользователей и отдельный личный кабинет;
- создание, просмотр, редактирование и удаление подписок;
- категории, поставщик, стоимость, валюта, периодичность и дата следующего платежа;
- приостановка и возобновление подписки;
- расчёт месячного эквивалента и годового прогноза;
- получение справочных валютных курсов через Frankfurter API v2;
- ближайшие списания и пользовательские напоминания;
- история платежей и изменений стоимости;
- аналитика расходов по месяцам и категориям;
- пересчёт сумм в выбранную основную валюту;
- REST API с авторизацией, пагинацией, поиском и изоляцией пользовательских данных;
- Django Admin для администрирования предметных моделей.

## Технологии

- Python 3.12+
- Django 5.2
- SQLite (текущий демонстрационный деплой) / PostgreSQL через `DATABASE_URL`
- Django REST Framework
- Requests, Pandas, python-dateutil
- Bootstrap 5, HTML, CSS, JavaScript
- Chart.js
- WhiteNoise и Gunicorn
- PythonAnywhere для размещения демонстрационной версии

## Локальный запуск (macOS / Linux)

Требуется Python 3.12 или новее. На macOS Python 3.12 можно установить через Homebrew:

```bash
brew install python@3.12
```

Затем выполните:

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

Откройте http://127.0.0.1:8000/. Регистрация доступна на странице `/signup/`.

Для создания администратора:

```bash
python manage.py createsuperuser
```

Для добавления демонстрационных записей сначала зарегистрируйте пользователя, затем выполните:

```bash
python manage.py load_demo_data --username <ваш_username>
```

Команда добавляет до 12 примерных подписок и историю платежей, а также напоминания и примеры изменения стоимости. Повторный запуск не создаёт дубликаты.

## Переменные окружения

Скопируйте `.env.example` в `.env`. Для production задайте уникальный `DJANGO_SECRET_KEY`, `DEBUG=False`, `ALLOWED_HOSTS`, `CSRF_TRUSTED_ORIGINS` и `DATABASE_URL` при использовании PostgreSQL. Не добавляйте файл `.env` в Git.

## Проверки

Для установки инструментов разработки и запуска проверок:

```bash
pip install -r requirements-dev.txt
python manage.py check
python manage.py test
python manage.py makemigrations --check --dry-run
```

Последний зафиксированный запуск GitHub Actions проверил Python 3.12 и 3.13: Ruff, Django System Check, миграции и 35 тестов на каждой версии. Подробности — в [статусе технической проверки](docs/QA_STATUS.md).

## Напоминания по email

Команда проверки напоминаний:

```bash
python manage.py send_subscription_reminders --dry-run
python manage.py send_subscription_reminders
```

Для реальной отправки писем задайте SMTP-переменные `EMAIL_HOST`, `EMAIL_PORT`, `EMAIL_HOST_USER`, `EMAIL_HOST_PASSWORD` и `DEFAULT_FROM_EMAIL`. В текущем бесплатном размещении SMTP и ежедневное расписание не настроены; см. [инструкцию по деплою](docs/DEPLOY_PYTHONANYWHERE.md).

## Развёртывание на PythonAnywhere

Работающая демонстрационная версия: **https://emirkarimover.pythonanywhere.com/**.

Для повторного развёртывания используйте PythonAnywhere с ручной конфигурацией Web App и Python 3.12.

1. В Bash-консоли клонируйте репозиторий и установите зависимости:

   ```bash
   git clone https://github.com/karimover/subwatch.git
   cd subwatch
   python3.12 -m venv venv
   source venv/bin/activate
   pip install --upgrade pip
   pip install -r requirements.txt
   ```

2. Создайте в корне проекта файл `.env`. Для production задайте уникальный секретный ключ и параметры домена:

   ```dotenv
   DJANGO_SECRET_KEY=<уникальный-длинный-секрет>
   DEBUG=False
   ALLOWED_HOSTS=<username>.pythonanywhere.com
   CSRF_TRUSTED_ORIGINS=https://<username>.pythonanywhere.com
   TIME_ZONE=Asia/Yekaterinburg
   BASE_CURRENCY=RUB
   DATABASE_URL=
   ```

   Не публикуйте `.env` и не добавляйте секретный ключ в Git.

3. Подготовьте базу данных и соберите статику:

   ```bash
   python manage.py check --deploy
   python manage.py migrate
   python manage.py createsuperuser
   python manage.py collectstatic --noinput
   ```

4. В панели PythonAnywhere создайте **Manual configuration** для Python 3.12. Укажите пути:

   | Настройка | Значение |
   |---|---|
   | Source code и Working directory | `/home/<username>/subwatch` |
   | Virtualenv | `/home/<username>/subwatch/venv` |
   | Static URL | `/static/` |
   | Static directory | `/home/<username>/subwatch/staticfiles` |

5. В WSGI-файле укажите путь к проекту и модуль настроек:

   ```python
   import os
   import sys

   path = "/home/<username>/subwatch"
   if path not in sys.path:
       sys.path.insert(0, path)

   os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")

   from django.core.wsgi import get_wsgi_application
   application = get_wsgi_application()
   ```

6. Сохраните WSGI-файл и нажмите **Reload** на странице Web. Проверьте главную страницу, вход, `/admin/` и загрузку CSS.

Для актуального экземпляра проекта используются PythonAnywhere username `Emirkarimover` и адрес https://emirkarimover.pythonanywhere.com/. Полная инструкция с фактическими путями и проверочным списком: [docs/DEPLOY_PYTHONANYWHERE.md](docs/DEPLOY_PYTHONANYWHERE.md).

Текущий бесплатный аккаунт PythonAnywhere требует периодически продлевать Web App кнопкой **Run until 1 month from today**. Автоматические ежедневные задачи и отправка email в демонстрационном экземпляре не настроены.

## Внешние данные

Курсы валют загружаются через [Frankfurter API](https://frankfurter.dev/). Это справочные курсы, а не гарантированные курсы банковских списаний. Запись платежа сохраняет снимок применённого курса. Сводная аналитика и эквиваленты в списках пересчитываются в текущую основную валюту по доступным справочным курсам.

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
