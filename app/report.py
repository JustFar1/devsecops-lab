"""Формирование отчёта о заказах пользователя.

Запуск из командной строки: python -m app.report --user 1 --format csv
"""
import argparse
import csv
import io
import sys

FORMATS = {"csv": ",", "tsv": "\t"}


def build_report(user_id, fmt="csv"):
    from app import create_app
    from app.models import Order

    delimiter = FORMATS[fmt]
    buf = io.StringIO()
    writer = csv.writer(buf, delimiter=delimiter)
    writer.writerow(["id", "product", "quantity", "shipping_address", "created_at"])
    app = create_app()
    with app.app_context():
        for o in Order.query.filter_by(user_id=user_id).order_by(Order.id).all():
            writer.writerow([o.id, o.product.name, o.quantity, o.shipping_address, o.created_at.isoformat()])
    return buf.getvalue()


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--user", type=int, required=True)
    p.add_argument("--format", default="csv", choices=sorted(FORMATS))
    a = p.parse_args()
    sys.stdout.write(build_report(a.user, a.format))
