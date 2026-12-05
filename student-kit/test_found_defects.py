import io
import pytest
import orders

from orders import Order, add_item, calc_total, cancel_order
from orders import paginate, average_order_value
from orders import find_orders_by_customer, load_orders


def test_d1_shipping_threshold():
    order = Order(1, "Ann", [
        {"name": "A", "price": 500, "qty": 1}
    ])
    assert calc_total(order) == 550.0
