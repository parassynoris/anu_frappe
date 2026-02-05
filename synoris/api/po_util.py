
import frappe
from frappe.utils import add_days, nowdate

@frappe.whitelist()
def fetch_pr_items(pr):

    pr_doc = frappe.get_doc("Material Request", pr)

    # -----------------------------
    # PR must be submitted
    # -----------------------------
    if pr_doc.docstatus != 1:
        frappe.throw(
            "Selected Procurement Requisition is not Submitted. "
            "Please submit it before creating Purchase Order."
        )

    # -----------------------------
    # PR already linked to PO
    # -----------------------------
    existing_po = frappe.db.exists(
        "Purchase Order",
        {
            "custom_procurement_requisition": pr,
            "docstatus": ["!=", 2]
        }
    )

    if existing_po:
        frappe.throw(
            f"Purchase Order {existing_po} already exists "
            f"for this Procurement Requisition."
        )

    # -----------------------------
    # Fetch items
    # -----------------------------
    items = []

    for row in pr_doc.items:
        qty = row.qty or 0
        rate = row.rate or 0

        items.append({
            "item_code": row.item_code,
            "item_name": row.item_name,
            "qty": qty,
            "uom": row.uom,
            "stock_uom": row.stock_uom,
            "conversion_factor": row.conversion_factor,
            "rate": rate,
            "warehouse": row.warehouse,
            "amount": qty * rate,
            "schedule_date": row.schedule_date
        })


    # -----------------------------
    # Return header + items
    # -----------------------------
    return {
        # PO main field
        "schedule_date": pr_doc.schedule_date,

        "items": items
    }

def po_on_update(doc, method):
    update_delivery_date_if_required(doc)


def po_on_submit(doc, method):
    update_delivery_date_if_required(doc)


def update_delivery_date_if_required(doc):

    if doc.doctype != "Purchase Order":
        return

    if not doc.custom_delivery_days:
        return

    if doc.custom_delivery_date:
        return

    # FINAL APPROVE (Completed + Submitted)
    if (
        doc.workflow_state == "Completed"
        or doc.workflow_state == "Pending Provost Approval"
        ):
        delivery_date = add_days(
            nowdate(),
            int(doc.custom_delivery_days)
        )

        doc.db_set(
            "custom_delivery_date",
            delivery_date,
            update_modified=False
        )



