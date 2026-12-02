from flask import abort, Blueprint, render_template, request, redirect, url_for, flash, Response
from flask_login import login_required, current_user
from sqlalchemy import or_

from app import db, limiter
from app.models import Product, Order, User
from app.forms import BioForm, OrderForm
from app.notifications import send_order_confirmation
from app.report import FORMATS, render_orders

main_bp = Blueprint("main", __name__)


@main_bp.route("/robots.txt")
def robots():
    content = "User-agent: *\nDisallow: /orders\n"
    return Response(content, mimetype="text/plain")


@main_bp.route("/")
def index():
    q = request.args.get("q", "").strip()

    if q:
        pattern = f"%{q[:100]}%"
        products = (
            Product.query.filter(or_(Product.name.ilike(pattern), Product.description.ilike(pattern)))
            .order_by(Product.id)
            .all()
        )
    else:
        products = Product.query.order_by(Product.id).all()

    return render_template("index.html", products=products, q=q)


@main_bp.route("/profile/<username>")
def profile(username):
    user = User.query.filter_by(username=username).first_or_404()
    return render_template("profile.html", profile_user=user)


@main_bp.route("/profile/edit", methods=["GET", "POST"])
@login_required
def edit_profile():
    form = BioForm(obj=current_user)
    if form.validate_on_submit():
        current_user.bio = form.bio.data
        db.session.commit()
        flash("Profile updated.", "success")
        return redirect(url_for("main.profile", username=current_user.username))
    return render_template("edit_profile.html", form=form)


@main_bp.route("/orders")
@login_required
def orders():
    my_orders = Order.query.filter_by(user_id=current_user.id).order_by(Order.id.desc()).all()
    return render_template("orders.html", orders=my_orders)


@main_bp.route("/orders/new/<int:product_id>", methods=["GET", "POST"])
@login_required
@limiter.limit("20 per minute")
def new_order(product_id):
    product = Product.query.get_or_404(product_id)
    form = OrderForm()
    if form.validate_on_submit():
        try:
            quantity = int(form.quantity.data)
            if quantity < 1 or quantity > 100:
                raise ValueError
        except ValueError:
            flash("Quantity must be a whole number between 1 and 100.", "error")
            return render_template("new_order.html", form=form, product=product)

        order = Order(
            user_id=current_user.id,
            product_id=product.id,
            quantity=quantity,
            shipping_address=form.shipping_address.data,
        )
        db.session.add(order)
        db.session.commit()
        send_order_confirmation(order)
        flash("Order placed.", "success")
        return redirect(url_for("main.orders"))
    return render_template("new_order.html", form=form, product=product)


@main_bp.route("/orders/export")
@login_required
def export_orders():
    fmt = request.args.get("format", "csv")
    if fmt not in FORMATS:
        abort(400)
    orders = Order.query.filter_by(user_id=current_user.id).order_by(Order.id).all()
    return Response(
        render_orders(orders, fmt),
        mimetype="text/tab-separated-values" if fmt == "tsv" else "text/csv",
        headers={"Content-Disposition": f"attachment; filename=orders.{fmt}"},
    )


@main_bp.route("/admin")
@login_required
def internal_ops():
    if not current_user.is_admin:
        return render_template("errors/403.html"), 403
    users = User.query.order_by(User.id).all()
    orders = Order.query.order_by(Order.id.desc()).limit(50).all()
    return render_template("internal_ops.html", users=users, orders=orders)
