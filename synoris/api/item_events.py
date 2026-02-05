import frappe

def update_buying_price(doc, method):

    if not doc.custom_standard_buying_rate:
        return

    price_list = "Standard Buying"

    existing = frappe.db.get_value(
        "Item Price",
        {
            "item_code": doc.name,
            "price_list": price_list
        },
        "name"
    )

    if existing:
        frappe.db.set_value(
            "Item Price",
            existing,
            "price_list_rate",
            doc.custom_standard_buying_rate
        )
    else:
        ip = frappe.new_doc("Item Price")
        ip.item_code = doc.name
        ip.price_list = price_list
        ip.price_list_rate = doc.custom_standard_buying_rate
        ip.buying = 1
        ip.selling = 0
        ip.insert(ignore_permissions=True)
