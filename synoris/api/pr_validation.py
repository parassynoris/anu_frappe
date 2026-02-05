import frappe

def validate_pr_item_types(doc, method):

    has_service = False
    has_stock = False
    has_asset = False

    for row in doc.items:
        item = frappe.get_doc("Item", row.item_code)

        if item.is_fixed_asset:
            has_asset = True

        elif item.is_stock_item:
            has_stock = True

        else:
            has_service = True

    # # CASE 1 – All service
    # if has_service and not has_stock and not has_asset:
    #     frappe.throw(
    #         "This request contains only Service items. "
    #         "Please create Purchase Order directly."
    #     )

    # CASE 2 – Mixed service
    if has_service and (has_stock or has_asset):
        frappe.throw(
            "Service items cannot be mixed with "
            "Stock / Fixed Asset items."
        )

    # CASE 3 – Mixed stock + asset
    if has_stock and has_asset:
        frappe.throw(
            "Stock and Fixed Asset items cannot be mixed."
        )

    # SET TYPE
    if has_stock:
        doc.custom_request_type = "Stock"

    if has_asset:
        doc.custom_request_type = "Asset"
        
    if has_service:
        doc.custom_request_type = "Service"
