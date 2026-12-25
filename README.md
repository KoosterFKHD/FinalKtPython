# TaskFlow API

Учебное backend-приложение на FastAPI для управления задачами и комментариями.

## Запуск

```bash
docker compose up --build
```

Документация API: `http://localhost:8000/docs`.

## Модули

- `auth`: регистрация, OAuth2 Password Flow, JWT и профиль пользователя.
- `tasks`: CRUD задач, связь с пользователем и Celery-уведомление.
- `comments`: комментарии к задачам.
- `admin`: статистика только для роли `admin`.

Для production замените `SECRET_KEY`, настройте `CORS_ORIGINS` и добавьте публичный URL Railway/VPS в документацию проекта.
