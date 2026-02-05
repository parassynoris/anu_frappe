import frappe
from frappe.utils import add_days, nowdate
from frappe.workflow import apply_workflow as original_apply_workflow


def apply_workflow(doc, action):
    """
    Intercept workflow actions for Purchase Order
    """
    frappe.throw("🔥 WORKFLOW OVERRIDE HIT 🔥")

    # Only for Purchase Order
    if doc.doctype == "Purchase Order":

        # FIRST approve only
        if (
            action == "Approve"
            and not doc.custom_delivery_date
            and doc.custom_delivery_days
        ):
            doc.custom_delivery_date = add_days(
                nowdate(),
                int(doc.custom_delivery_days)
            )

    # Continue normal workflow execution
    return original_apply_workflow(doc, action)
