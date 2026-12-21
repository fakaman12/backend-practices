# Yatube · ПР2

API для публикаций и комментариев. Группы создаёт администратор в /admin/. Выполните в каталоге работы, создавая администратора только при первом запуске.

    python3 -m venv .venv
    source .venv/bin/activate
    pip install -r requirements.txt
    python yatube_api/manage.py migrate
    python yatube_api/manage.py createsuperuser
    pytest -q
    python yatube_api/manage.py runserver 8002

Запросы из второго терминала. Замените данные своими и подставьте полученный token вместо KEY.

    api=http://127.0.0.1:8002/api/v1
    curl -d 'username=demo&password=PASSWORD' "$api/api-token-auth/"
    curl -H 'Authorization: Token KEY' -d 'text=Привет' "$api/posts/"
    curl -H 'Authorization: Token KEY' "$api/posts/"

Каждый запрос к контенту требует токен.