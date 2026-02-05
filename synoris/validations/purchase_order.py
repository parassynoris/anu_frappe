import frappe
from frappe import _

def validate_pr_amount(doc, method):
    if not doc.custom_procurement_requisition:
        return

    pr_name = doc.custom_procurement_requisition

    # Calculate PR total from items
    pr_total = frappe.db.sql(
        """
        SELECT SUM(qty * rate)
        FROM `tabMaterial Request Item`
        WHERE parent = %s
        """,
        pr_name
    )[0][0] or 0

    # Compare with PO grand total
    if doc.total > pr_total:
        frappe.throw(
            _(
                "Purchase Order value ({0}) cannot exceed "
                "Procurement Requisition value ({1})."
            ).format(
                frappe.utils.fmt_money(doc.total),
                frappe.utils.fmt_money(pr_total)
            ),
            title=_("Invalid Purchase Order Amount")
        )

    # Validate PO qty must match PR qty
    pr_items = frappe.db.sql(
        """
        SELECT item_code, qty
        FROM `tabMaterial Request Item`
        WHERE parent = %s
        """,
        pr_name,
        as_dict=True
    )

    pr_qty_map = {d.item_code: d.qty for d in pr_items}

    for item in doc.items:
        if item.item_code in pr_qty_map:
            if item.qty != pr_qty_map[item.item_code]:
                frappe.throw(
                    _(
                        "Quantity mismatch for Item {0}. "
                        "Purchase Order Qty: {1}, Procurement Requisition Qty: {2}"
                    ).format(
                        item.item_code,
                        item.qty,
                        pr_qty_map[item.item_code]
                    ),
                    title=_("Invalid Quantity")
                )
