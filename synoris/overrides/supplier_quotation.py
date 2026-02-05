import frappe
from frappe import _

def set_material_request(doc, method):
    """
    Auto-set Procurement Requisition in Supplier Quotation
    from item rows and enforce single PR per quotation.
    """

    pr_set = set()

    for item in doc.items or []:
        if item.material_request:
            pr_set.add(item.material_request)

    # No PR in any item → do nothing
    if not pr_set:
        return

    # More than one PR → BLOCK
    if len(pr_set) > 1:
        frappe.throw(
            _("A Supplier Quotation cannot contain items from multiple Procurement Requisitions.")
        )

    pr = pr_set.pop()

    # Validate mismatch even if manually set
    if doc.custom_procurement_requisition and doc.custom_procurement_requisition != pr:
        frappe.throw(
            _("Item rows belong to Procurement Requisition {0}, but header PR is {1}.")
            .format(pr, doc.custom_procurement_requisition)
        )

    # Auto-set if empty
    if not doc.custom_procurement_requisition:
        doc.custom_procurement_requisition = pr
