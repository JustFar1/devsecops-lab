# TechStore

Интернет-магазин компьютерной периферии на Flask.

## Запуск

```bash
python -m venv venv
venv\Scripts\activate        # Linux: source venv/bin/activate
pip install -r requirements.txt
python run.py
```

Приложение открывается на https://127.0.0.1:5443 (самоподписанный сертификат).

## Переменные окружения

| Переменная | Назначение |
|---|---|
| `SECRET_KEY` | ключ подписи сессий |
| `SENDGRID_API_KEY` | ключ SendGrid для писем о заказах |
| `FORCE_HTTPS` | `0` — не перенаправлять на HTTPS (за прокси) |
| `USE_TLS` | `0` — запуск без собственного сертификата |

## Docker

```bash
docker build -t techstore .
docker run -d -p 5000:5000 -e SECRET_KEY=... techstore
```

Приложение отвечает на http://127.0.0.1:5000.
