import json
import logging
import os
import urllib.request

log = logging.getLogger(__name__)

API_URL = "https://api.sendgrid.com/v3/mail/send"
SENDGRID_API_KEY = os.environ.get("SENDGRID_API_KEY", "")


def send_order_confirmation(order):
    """Отправляет покупателю письмо о новом заказе через SendGrid."""
    if not SENDGRID_API_KEY:
        log.info("SENDGRID_API_KEY не задан, письмо о заказе %s не отправлено", order.id)
        return False
    payload = {
        "personalizations": [{"to": [{"email": order.user.email}]}],
        "from": {"email": "orders@techstore.dev"},
        "subject": f"Заказ №{order.id} принят",
        "content": [{"type": "text/plain", "value": f"{order.product.name} x {order.quantity}"}],
    }
    req = urllib.request.Request(
        API_URL,
        data=json.dumps(payload).encode(),
        headers={"Authorization": f"Bearer {SENDGRID_API_KEY}", "Content-Type": "application/json"},
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=5) as resp:
            return resp.status == 202
    except OSError as exc:
        log.warning("Не удалось отправить письмо о заказе %s: %s", order.id, exc)
        return False
