# Yatube · ПР3

API для публикаций и комментариев. Группы создаёт администратор в /admin/. Выполните в каталоге работы, создавая администратора только при первом запуске.

    python3 -m venv .venv
    source .venv/bin/activate
    pip install -r requirements.txt
    python yatube_api/manage.py migrate
    python yatube_api/manage.py createsuperuser
    pytest -q
    python yatube_api/manage.py runserver 8003

Запросы из второго терминала. Замените данные своими и подставьте полученный access вместо KEY.

    api=http://127.0.0.1:8003/api/v1
    curl -d 'username=demo&password=PASSWORD' "$api/jwt/create/"
    curl -H 'Authorization: Bearer KEY' -d 'text=Привет' "$api/posts/"
    curl -H 'Authorization: Bearer KEY' "$api/posts/"

Документация http://127.0.0.1:8003/redoc/ . Чтение публикаций доступно всем. POST /api/v1/follow/ принимает following с логином автора. GET /api/v1/follow/?search=ann ищет среди своих подписок.
