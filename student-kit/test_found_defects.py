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


def test_d2_cancel_invalid_status():
    order = Order(1, "Ann", [])
    order.status = "shipped"
    assert cancel_order(order) is False
    assert order.status == "shipped"


def test_d3_paginate_second_page():
    assert paginate(list(range(10)), 2, 3) == [3, 4, 5]


def test_d4_fixed_discount():
    order = Order(1, "Ann", [
        {"name": "A", "price": 30, "qty": 1}
    ], "FIXED50")
    assert calc_total(order) == 30.0


def test_d5_invalid_coupon():
    order = Order(1, "Ann", [
        {"name": "A", "price": 100, "qty": 1}
    ], "INVALID")
    assert calc_total(order) == 140.0


def test_d6_round_total():
    order = Order(1, "Ann", [
        {"name": "Cap", "price": 19.99, "qty": 3}
    ])
    assert calc_total(order) == 95.97


def test_d7_independent_items():
    first = Order(1, "Ann")
    second = Order(2, "Bob")
    assert first.items is not second.items
    add_item(first, "But", 100)
    assert second.items == []

    items = []
    third = Order(3, "Ann", items)
    fourth = Order(4, "Bob", items)
    assert third.items is not fourth.items


def test_d8_empty_average():
    assert average_order_value([]) == 0


def test_d9_exact_customer_name():
    data = [
        Order(1, "Ann", []),
        Order(2, "Anna", []),
        Order(3, "ANN", [])
    ]
    result = find_orders_by_customer(data, "ann")
    assert [order.id for order in result] == [1, 3]


def test_d10_close_file(monkeypatch):
    stream = io.StringIO('[{"id": 1, "customer": "Ann"}]')
    monkeypatch.setattr(
        orders, "open",
        lambda *args, **kwargs: stream,
        raising=False
    )
    result = load_orders("orders.json")
    assert len(result) == 1
    assert result[0].items == []
    assert result[0].coupon is None
    assert stream.closed


def test_invoice_text_characterization():
    order = Order(1, "Ann", [
        {"name": "Bút", "price": 100, "qty": 2}
    ], "SAVE10")

    expected = (
        "Đơn hàng #1\n"
        "Khách: Ann\n"
        "Bút x2 = 200\n"
        "Mã giảm giá: SAVE10\n"
        "Tổng: 228.0"
    )

    assert orders.invoice_text(order) == expected
