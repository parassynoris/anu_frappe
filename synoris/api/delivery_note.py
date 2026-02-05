import frappe

@frappe.whitelist()
def get_grn_details(grn):
    grn_doc = frappe.get_doc("Goods Receive Note", grn)

    items = []
    for i in grn_doc.items:
        items.append({
            "item_code": i.item_code,
            "item_name": i.item_name,
            "qty": i.qty - (i.rejected_qty or 0),
            "uom": i.uom,
            "rate": i.rate
        })

    return {
        "supplier": grn_doc.supplier,
        "purchase_order": grn_doc.purchase_order,
        "items": items
    }

@frappe.whitelist()
def check_grn_already_used(grn, current_dn=None):
    filters = {
        "custom_grn": grn,
        "docstatus": 1   # Submitted / Approved
    }

    if current_dn:
        filters["name"] = ["!=", current_dn]

    dn = frappe.db.get_value(
        "Delivery Note",
        filters,
        "name"
    )

    if dn:
        return {
            "exists": True,
            "delivery_note": dn
        }

    return {"exists": False}