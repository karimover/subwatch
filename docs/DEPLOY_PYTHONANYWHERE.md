# Деплой SubWatch на PythonAnywhere

Документ описывает фактическую конфигурацию работающего демонстрационного сайта и повторное развёртывание проекта.

## Текущий публичный экземпляр

- Сайт: https://emirkarimover.pythonanywhere.com/
- PythonAnywhere username: `Emirkarimover`
- GitHub: https://github.com/karimover/subwatch
- Ветка: `main`
- Python: 3.12.8
- Web App: Manual configuration
- Виртуальное окружение: `/home/Emirkarimover/subwatch/venv`
- Каталог проекта и Working directory: `/home/Emirkarimover/subwatch`
- WSGI settings module: `config.settings`
- База данных: SQLite (`db.sqlite3`)
- Каталог собранной статики: `/home/Emirkarimover/subwatch/staticfiles`

Текущий бесплатный сайт необходимо периодически продлевать кнопкой **Run until 1 month from today** на вкладке Web. Смотри дату отключения, показанную в панели PythonAnywhere.

## 1. Production-переменные

В корне проекта на сервере находится файл `.env`. Текущие несекретные значения:

```dotenv
DEBUG=False
ALLOWED_HOSTS=emirkarimover.pythonanywhere.com
CSRF_TRUSTED_ORIGINS=https://emirkarimover.pythonanywhere.com
TIME_ZONE=Asia/Yekaterinburg
BASE_CURRENCY=RUB
DATABASE_URL=
EMAIL_HOST=
EMAIL_PORT=587
EMAIL_HOST_USER=
EMAIL_HOST_PASSWORD=
EMAIL_USE_TLS=True
DEFAULT_FROM_EMAIL=SubWatch <noreply@example.com>
```

В `.env` также задан уникальный `DJANGO_SECRET_KEY`. Не копируйте его в GitHub и не публикуйте. Права файла ограничены командой `chmod 600 .env`. Пустой `DATABASE_URL` означает, что Django использует SQLite.

## 2. Создание окружения и установка зависимостей

Для нового экземпляра в Bash-консоли PythonAnywhere:

```bash
cd ~
git clone https://github.com/karimover/subwatch.git
cd subwatch
python3.12 -m venv venv
source venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
```

Выбирайте **Python 3.12** и **Manual configuration** при создании Web App. Не выбирайте Django wizard: проект уже имеет собственную структуру настроек и WSGI.

## 3. База данных и статика

```bash
python manage.py check --deploy
python manage.py migrate
python manage.py createsuperuser
python manage.py collectstatic --noinput
```

При первоначальной настройке production-проверка завершилась сообщением `System check identified no issues (0 silenced)`. Миграции применились успешно, администратор создан, Django собрал 158 статических файлов в `staticfiles`.

Для создания демонстрационных данных:

```bash
python manage.py load_demo_data --username subwatch_demo
```

Команда добавляет до 12 примерных подписок, историю платежей, напоминания и примеры изменения стоимости. Повторный запуск безопасен: уже существующие демонстрационные записи не дублируются.

Данные для входа в общий демо-аккаунт опубликованы в основном [README](../README.md). Поскольку аккаунт общий, не храните в нём личные данные.

## 4. Параметры Web App

В разделе **Web** укажите следующие значения:

| Поле | Значение |
|---|---|
| Python version | 3.12 |
| Source code | `/home/Emirkarimover/subwatch` |
| Working directory | `/home/Emirkarimover/subwatch` |
| Virtualenv | `/home/Emirkarimover/subwatch/venv` |

### WSGI

Содержимое файла WSGI:

```python
import os
import sys

path = "/home/Emirkarimover/subwatch"

if path not in sys.path:
    sys.path.insert(0, path)

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")

from django.core.wsgi import get_wsgi_application

application = get_wsgi_application()
```

### Static files

В разделе **Static files** должна быть одна запись:

| URL | Directory |
|---|---|
| `/static/` | `/home/Emirkarimover/subwatch/staticfiles` |

После изменения WSGI, путей или сопоставления статики нажмите **Reload** на странице Web.

## 5. Проверка работающего сайта

- [x] `DEBUG=False`, правильный `ALLOWED_HOSTS` и HTTPS origin.
- [x] `python manage.py check --deploy` завершился без замечаний.
- [x] Миграции применены.
- [x] Суперпользователь Django создан.
- [x] 158 статических файлов собраны.
- [x] Web App настроен на Python 3.12 и виртуальное окружение проекта.
- [x] WSGI использует `config.settings`.
- [x] `/static/` указывает на каталог `staticfiles`.
- [x] Публичный HTTPS-сайт открывается; основные разделы проверены вручную.
- [x] В демо-аккаунте есть демонстрационные данные.
- [ ] Реальная отправка писем через SMTP.
- [ ] Автоматический ежедневный запуск команды напоминаний.

## 6. Напоминания по расписанию

В текущем бесплатном аккаунте PythonAnywhere ежедневная задача не настроена. Для автоматической рассылки потребуются доступное расписание задач и SMTP-провайдер. До настройки реальной отправки можно проверить выборку напоминаний:

```bash
cd /home/Emirkarimover/subwatch
source venv/bin/activate
python manage.py send_subscription_reminders --dry-run
```

Не добавляйте SMTP-пароли в GitHub; задавайте их только в серверном `.env`.

## 7. Обновление опубликованной версии

После отправки изменений в GitHub:

```bash
cd /home/Emirkarimover/subwatch
git pull origin main
source venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py collectstatic --noinput
```

Затем откройте вкладку **Web** и нажмите **Reload**.
