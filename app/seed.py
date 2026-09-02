from app import db
from app.models import User, Product


def seed_data():
    if User.query.first() is not None:
        return

    admin = User(username="admin", email="admin@example.test", is_admin=True)
    admin.set_password("Sup3r-Secure-Admin-Pass!")

    alice = User(username="alice", email="alice@example.test", bio="Hi, I'm Alice. I like hiking.")
    alice.set_password("AlicePassword2026!")

    bob = User(username="bob", email="bob@example.test", bio="Bob here. Coffee enthusiast.")
    bob.set_password("BobPassword2026!")

    db.session.add_all([admin, alice, bob])

    products = [
        Product(name="Wireless Mouse", description="Ergonomic 2.4GHz mouse", price=19.99),
        Product(name="Mechanical Keyboard", description="Hot-swappable switches", price=89.50),
        Product(name="USB-C Hub", description="7-in-1 adapter", price=34.00),
        Product(name="Webcam 1080p", description="Autofocus, built-in mic", price=45.25),
        Product(name="Laptop Stand", description="Aluminium, adjustable", price=27.75),
    ]
    db.session.add_all(products)
    db.session.commit()
