# Kittygram

Для первого локального запуска скопируйте .env.example в .env и замените SECRET_KEY и POSTGRES_PASSWORD случайными значениями. Существующий .env сохраните.

    docker-compose up -d --build
    docker-compose exec backend python manage.py test
    docker-compose run --rm -e CI=true frontend npm test -- --watchAll=false --runInBand

Откройте http://localhost:9000/kittygram и зарегистрируйтесь. Для остановки используйте docker-compose down.

При push в main выполняются Ruff, сборка, тесты и запрос страницы. Для публикации трёх образов задайте секреты репозитория DOCKER_USERNAME и DOCKER_PASSWORD (токен с правом записи), для уведомления TELEGRAM_TOKEN и TELEGRAM_TO. Затем запустите workflow вручную. Внешний сервер не настроен.
