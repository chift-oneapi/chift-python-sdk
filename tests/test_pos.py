import pytest

from chift.api.client import ChiftClient
from chift.openapi.models import Consumer
from chift.openapi.openapi import ClosureOperationType
from tests.fixtures import pos


@pytest.mark.mock_chift_response(pos.CUSTOMER_CREATE, pos.CUSTOMER_GET)
def test_contact(pos_consumer: Consumer):
    consumer = pos_consumer

    # create contact
    data = {
        "first_name": "Test",
        "last_name": "Customer",
        "email": "test.customer@example.com",
    }
    expected_contact = consumer.pos.Customer.create(data)

    assert expected_contact.id, "create() failed"

    # find it back with its id
    actual_contact = consumer.pos.Customer.get(str(expected_contact.id))

    assert expected_contact == actual_contact, "get() failed"


@pytest.mark.mock_chift_response(
    pos.CUSTOMER_ALL, pos.CUSTOMER_ALL["items"][0], pos.CUSTOMER_ALL["items"][1]
)
def test_contact_all(pos_consumer: Consumer):
    consumer = pos_consumer
    contacts = consumer.pos.Customer.all(limit=2)

    assert contacts

    for contact in contacts:
        assert contact.first_name


@pytest.mark.mock_chift_response(
    pos.PAYMENT_METHOD_ALL,
    pos.PAYMENT_METHOD_ALL["items"][0],
    pos.PAYMENT_METHOD_ALL["items"][1],
)
def test_payment_methods_all(pos_consumer: Consumer):
    consumer = pos_consumer
    payments = consumer.pos.PaymentMethod.all(limit=2)

    assert payments

    for payment in payments:
        assert payment.name


@pytest.mark.mock_chift_response(
    pos.SALES_ITEM,
)
@pytest.mark.skip(
    reason="consumer.pos.Sale.all returning array but in API we have one item. Potential bug"
)
def test_sales_all(pos_consumer: Consumer):
    consumer = pos_consumer
    sales = consumer.pos.Sale.all(
        params={"date_from": "2023-01-08", "date_to": "2023-01-01"}, limit=2
    )
    assert sales


@pytest.mark.mock_chift_response(pos.PAYMENT_ALL)
def test_payment(pos_consumer: Consumer):
    consumer = pos_consumer
    payments = consumer.pos.Payment.all(
        params={"date_from": "2023-01-08", "date_to": "2023-01-01"}, limit=2
    )

    for payment in payments:
        assert payment.payment_method_name


@pytest.mark.mock_chift_response(
    pos.LOCATION_ALL, pos.LOCATION_ALL["items"][0], pos.LOCATION_ALL["items"][1]
)
def test_location(pos_consumer: Consumer):
    consumer = pos_consumer

    locations = consumer.pos.Location.all(limit=2)

    assert locations

    for location in locations:
        assert location.id

    first, second = locations
    assert first.currency == "USD"
    assert second.currency is None


@pytest.mark.mock_chift_response(
    pos.ORDER_ALL, pos.ORDER_ALL["items"][0], pos.ORDER_ALL["items"][1]
)
def test_order(pos_consumer: Consumer):
    consumer = pos_consumer

    orders = consumer.pos.Order.all(
        {"date_from": "2023-01-08", "date_to": "2023-01-01"}
    )

    for order in orders:  # probably no order in given timeframe
        assert order == consumer.pos.Order.get(order.id)

    first, second = orders

    assert first.items[0].prepayment_method_id is None
    assert second.items[0].prepayment_method_id == "giftVoucher"

    assert "employee_id" in type(first.items[0]).model_fields
    assert "employee_name" in type(first.items[0]).model_fields
    assert first.items[0].employee_id == "emp-001"
    assert first.items[0].employee_name == "John"
    assert second.items[0].employee_id is None
    assert second.items[0].employee_name is None

    assert first.items[0].discounts[0].type.value == "DISCOUNT"


@pytest.mark.mock_chift_response(pos.CLOSURE)
def test_closure(pos_consumer: Consumer):
    consumer = pos_consumer

    closure = consumer.pos.Closure.get("2023-01-01")

    assert closure.status

    assert closure.closures[0].currency == "EUR"

    (operation,) = closure.closures[0].operations

    assert operation.type == ClosureOperationType.withdrawal
    assert operation.total == 50.0


@pytest.mark.mock_chift_response(
    pos.PRODUCT_ALL,
    pos.PRODUCT_ALL["items"][0],
)
def test_product_all(pos_consumer: Consumer):
    consumer = pos_consumer

    products = consumer.pos.Product.all(limit=1)

    assert products
    for product in products:
        assert product.name

    assert "sku" in type(products[0]).model_fields
    assert products[0].sku == "COFFEE-01"


@pytest.mark.mock_chift_response(
    pos.PRODUCT_CATEGORY_ALL,
    pos.PRODUCT_CATEGORY_ALL["items"][0],
)
def test_productcategories_all(pos_consumer: Consumer):
    consumer = pos_consumer
    categories = consumer.pos.ProductCategory.all()

    assert categories
    for category in categories:
        assert category.id


@pytest.mark.mock_chift_response(
    pos.TAX_ALL, pos.TAX_ALL["items"][0], pos.TAX_ALL["items"][1]
)
def test_tax_all(pos_consumer: Consumer):
    consumer = pos_consumer
    taxes = consumer.pos.Tax.all(limit=2)

    assert taxes

    for tax in taxes:
        assert tax.id
        assert tax.rate is not None


def test_tax_all_location_id(pos_consumer: Consumer, monkeypatch):
    consumer = pos_consumer
    calls = []

    def fake_make_request(self, method, path, **kw):
        calls.append((path, kw.get("params")))
        return pos.TAX_ALL

    monkeypatch.setattr(ChiftClient, "make_request", fake_make_request)

    taxes = consumer.pos.Tax.all(params={"location_id": "loc-1"}, limit=2)

    assert taxes
    path, params = calls[0]
    assert path.endswith("/pos/tax-rates")
    assert params["location_id"] == "loc-1"


@pytest.mark.mock_chift_response(
    {
        "items": [
            {
                **pos.PAYMENT_ALL["items"][0],
                "order_id": "order-001",
                "order_creation_date": "2025-01-17T09:00:00Z",
                "order_taxes": [{"tax_rate": 10.0, "total": 9.09, "tax_amount": 0.91}],
            }
        ],
        "total": 1,
        "page": 1,
        "size": 50,
    }
)
def test_payment_keeps_fields_outside_the_public_spec(pos_consumer: Consumer):
    # order_creation_date and order_taxes are hidden from the public spec (Apitic only):
    # the model must pass them through as extra fields
    [payment] = pos_consumer.pos.Payment.all(params={"location_id": "loc-1"})

    assert payment.order_creation_date == "2025-01-17T09:00:00Z"
    assert payment.order_taxes == [
        {"tax_rate": 10.0, "total": 9.09, "tax_amount": 0.91}
    ]
    assert payment.model_dump()["order_taxes"][0]["tax_amount"] == 0.91
