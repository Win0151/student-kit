"""orders.py - Xử lý đơn hàng cho một cửa hàng nhỏ (mã xuất phát cho bài thực hành)."""
import json

RATES = {"SAVE10": 0.1, "SAVE20": 0.2}
FIXED_DISCOUNT = 50
FREE_SHIPPING_THRESHOLD = 500
SHIPPING_FEE = 30
TAX_RATE = 0.1
DECIMAL_PLACES = 2


class Order:
    def __init__(self, id, customer, items=None, coupon=None):
        self.id = id
        self.customer = customer
        self.items = list(items) if items is not None else []
        self.coupon = coupon
        self.status = "new"


def add_item(o, name, price, qty=1):
    o.items.append({"name": name, "price": price, "qty": qty})


def _subtotal(items):
    amount = 0
    for item in items:
        amount = amount + item["price"] * item["qty"]
    return amount


def _apply_discount(amount, coupon):
    if coupon:
        if coupon == "FIXED50":
            amount = max(0, amount - FIXED_DISCOUNT)
        else:
            amount = amount - amount * RATES.get(coupon, 0)
    return amount


def _shipping_fee(amount):
    if amount >= FREE_SHIPPING_THRESHOLD:
        return 0
    return SHIPPING_FEE


def calc_total(o):
    amount = _subtotal(o.items)
    amount = _apply_discount(amount, o.coupon)
    shipping = _shipping_fee(amount)
    tax = amount * TAX_RATE
    return round(amount + tax + shipping, DECIMAL_PLACES)


def cancel_order(o):
    if o.status in ("new", "paid"):
        o.status = "cancelled"
        return True
    return False


def find_orders_by_customer(lst, name):
    r = []
    for x in lst:
        if name.lower() == x.customer.lower():
            r.append(x)
    return r


def paginate(items, page, size):
    if page < 1 or size < 1:
        raise ValueError("page và size phải >= 1")
    start = (page - 1) * size
    return items[start:start + size]


def average_order_value(orders):
    if not orders:
        return 0
    total = 0
    for o in orders:
        total += calc_total(o)
    return round(total / len(orders), 2)


def total_revenue(orders):
    s = 0
    for o in orders:
        if o.status != "cancelled":
            s += calc_total(o)
    return round(s, 2)


def load_orders(path):
    with open(path, encoding="utf-8") as file:
        data = json.load(file)
    result = []
    for d in data:
        result.append(Order(d["id"], d["customer"], d.get("items", []), d.get("coupon")))
    return result


def invoice_text(o):
    lines = []
    lines.append("Đơn hàng #" + str(o.id))
    lines.append("Khách: " + o.customer)
    for i in o.items:
        lines.append(i["name"] + " x" + str(i["qty"]) + " = " + str(i["price"] * i["qty"]))
    if o.coupon:
        lines.append("Mã giảm giá: " + o.coupon)
    lines.append("Tổng: " + str(calc_total(o)))
    return "\n".join(lines)
