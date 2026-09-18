from flask import Blueprint, jsonify
from flask_login import login_required, current_user

from app.models import Order

api_bp = Blueprint("api", __name__)


@api_bp.route("/orders/<int:order_id>")
@login_required
def get_order(order_id):
    order = Order.query.filter_by(id=order_id, user_id=current_user.id).first_or_404()
    return jsonify(
        {
            "id": order.id,
            "user_id": order.user_id,
            "product": order.product.name,
            "quantity": order.quantity,
            "shipping_address": order.shipping_address,
            "created_at": order.created_at.isoformat(),
        }
    )


@api_bp.route("/me")
@login_required
def me():
    return jsonify(
        {
            "id": current_user.id,
            "username": current_user.username,
            "email": current_user.email,
            "is_admin": current_user.is_admin,
        }
    )
