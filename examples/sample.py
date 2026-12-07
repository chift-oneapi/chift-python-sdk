import os

import chift

chift.client_secret = os.environ["CHIFT_CLIENT_SECRET"]
chift.client_id = os.environ["CHIFT_CLIENT_ID"]
chift.account_id = os.environ["CHIFT_ACCOUNT_ID"]
chift.url_base = os.environ.get("CHIFT_URL_BASE", "http://chift.localhost:8000")

consumers = chift.Consumer.all()

syncs = chift.Sync.all()

consumer = chift.Consumer.get("0e260397-997e-4791-a674-90ff6dab7caa")

products = consumer.invoicing.Product.all()

product = consumer.invoicing.Product.get("PRD_3789488")

contacts = consumer.invoicing.Contact.all()

data = {
    "first_name": "test",
    "addresses": [
        {
            "address_type": "main",
            "street": "street",
            "city": "city",
            "postal_code": "postal_code",
            "country": "BE",
        }
    ],
}
contact = consumer.invoicing.Contact.create(data)

invoices = consumer.invoicing.Invoice.all({"invoice_type": "customer_invoice"})

connections = consumer.Connection.all()
