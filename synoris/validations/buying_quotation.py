import frappe


def validate_unique_supplier_per_pr(doc):
    if not doc.supplier or not doc.procurement_requisition:
        return

    existing = frappe.db.exists(
        "Buying Quotation",
        {
            "supplier": doc.supplier,
            "procurement_requisition": doc.procurement_requisition,
            "name": ["!=", doc.name],
            "docstatus": ["<", 2],
        }
    )

    if existing:
        frappe.throw(
            f"Supplier {doc.supplier} already has a quotation for "
            f"Procurement Requisition {doc.procurement_requisition}."
        )


def validate_single_selection(doc):
    if not doc.is_selected or not doc.procurement_requisition:
        return

    existing = frappe.db.exists(
        "Buying Quotation",
        {
            "procurement_requisition": doc.procurement_requisition,
            "is_selected": 1,
            "name": ["!=", doc.name],
        }
    )

    if existing:
        frappe.throw(
            "Another quotation is already selected for this "
            "Procurement Requisition."
        )


def validate(doc, method=None):
    validate_unique_supplier_per_pr(doc)
    validate_single_selection(doc)
