import os
from app import create_app

app = create_app()

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5443))
    # По умолчанию HTTPS с самоподписанным сертификатом (нужен pyOpenSSL).
    # В контейнере TLS выключается переменной USE_TLS=0: его завершает прокси.
    ssl_context = "adhoc" if os.environ.get("USE_TLS", "1") == "1" else None
    app.run(host="0.0.0.0", port=port, ssl_context=ssl_context, debug=False)
