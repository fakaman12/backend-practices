# TeamFinder · вариант 1

Для первого локального запуска скопируйте .env.example в .env и замените SECRET_KEY и POSTGRES_PASSWORD случайными значениями. Существующий .env сохраните.

    docker-compose up -d --build
    python3 -m venv .venv
    source .venv/bin/activate
    pip install -r requirements.txt
    python manage.py migrate
    python seed_data.py
    python manage.py test
    python manage.py runserver 8005

Откройте http://127.0.0.1:8005/ . Для локальной демонстрации используйте maria@yandex.ru и пароль password. Создайте проект, затем войдите под alex@example.com с тем же паролем, добавьте проект в избранное и вступите в команду. Фильтры доступны на странице участников. Команда python manage.py createsuperuser создаёт администратора.
