import frappe

@frappe.whitelist()
def get_item_details(item_code):

    if not item_code:
        frappe.throw("Item Code is required")

    item = frappe.get_doc("Item", item_code)

    # Get standard buying price
    standard_rate = frappe.db.get_value(
        "Item Price",
        {
            "item_code": item_code,
            "selling": 0   # buying price
        },
        "price_list_rate"
    )

    return {
        "item_code": item.name,
        "item_name": item.item_name,

        # UOM
        "uom": item.stock_uom,
        "stock_uom": item.stock_uom,
        "conversion_factor": 1,  # default (can change if you use UOM table)

        # Qty rules
        "min_order_qty": item.min_order_qty or 0,

        # Classification
        "item_group": item.item_group,

        # Description & price
        "description": item.description,
        "standard_rate": standard_rate or 0,

        # Flags
        "is_stock_item": item.is_stock_item,
        "is_fixed_asset": item.is_fixed_asset
    }
