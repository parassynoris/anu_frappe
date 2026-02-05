import frappe


def apply_date_filter(filters, field, from_date, to_date):
    if from_date and to_date:
        filters[field] = ["between", [from_date, to_date]]
    return filters

@frappe.whitelist()
def pr_dashboard_counts(from_date=None, to_date=None):
    base_filters = {
        "docstatus": ["in", [0, 1]]  # Draft + Submitted
    }
    base_filters = apply_date_filter(
        base_filters, "transaction_date", from_date, to_date
    )

    total_pr = frappe.db.count("Material Request", base_filters)

    approved_pr = frappe.db.count(
        "Material Request",
        {**base_filters, "workflow_state": "Approved", "docstatus": 1}
    )

    rejected_pr = frappe.db.count(
        "Material Request",
        {**base_filters, "workflow_state": "Rejected"}
    )

    pending_pr = frappe.db.count(
        "Material Request",
        {
            **base_filters,
            "workflow_state": ["not in", ["Approved", "Rejected"]]
        }
    )

    return {
        "total_pr": total_pr,
        "approved_pr": approved_pr,
        "pending_pr": pending_pr,
        "rejected_pr": rejected_pr
    }

@frappe.whitelist()
def pr_po_conversion_counts(from_date=None, to_date=None):
    pr_filters = {
        "docstatus": 1,
        "workflow_state": "Approved"
    }
    pr_filters = apply_date_filter(
        pr_filters, "transaction_date", from_date, to_date
    )

    total_pr = frappe.db.count("Material Request", pr_filters)

    date_condition = ""
    params = {}

    if from_date and to_date:
        date_condition = "AND mr.transaction_date BETWEEN %(from_date)s AND %(to_date)s"
        params = {"from_date": from_date, "to_date": to_date}

    converted_pr = frappe.db.sql(f"""
        SELECT COUNT(DISTINCT poi.material_request)
        FROM `tabPurchase Order Item` poi
        INNER JOIN `tabPurchase Order` po ON po.name = poi.parent
        INNER JOIN `tabMaterial Request` mr ON mr.name = poi.material_request
        WHERE po.docstatus = 1
        AND mr.docstatus = 1
        AND mr.workflow_state = 'Approved'
        {date_condition}
    """, params)[0][0]

    return {
        "total_pr": total_pr,
        "converted_pr": converted_pr,
        "not_converted_pr": max(total_pr - converted_pr, 0)
    }


@frappe.whitelist()
def pr_vs_po_chart(from_date=None, to_date=None):
    data = pr_po_conversion_counts(from_date, to_date)

    return {
        "labels": ["Approved PR", "Converted to PO", "Not Converted"],
        "datasets": [{
            "name": "PR vs PO",
            "values": [
                data["total_pr"],
                data["converted_pr"],
                data["not_converted_pr"]
            ]
        }]
    }

@frappe.whitelist()
def po_grn_counts(from_date=None, to_date=None):
    po_filters = {"docstatus": 1}
    po_filters = apply_date_filter(
        po_filters, "transaction_date", from_date, to_date
    )

    total_po = frappe.db.count("Purchase Order", po_filters)

    date_condition = ""
    params = {}

    if from_date and to_date:
        date_condition = "AND pr.posting_date BETWEEN %(from_date)s AND %(to_date)s"
        params = {"from_date": from_date, "to_date": to_date}

    received_po = frappe.db.sql(f"""
        SELECT COUNT(DISTINCT pri.purchase_order)
        FROM `tabPurchase Receipt Item` pri
        INNER JOIN `tabPurchase Receipt` pr ON pr.name = pri.parent
        WHERE pri.purchase_order IS NOT NULL
        AND pr.docstatus = 1
        {date_condition}
    """, params)[0][0]

    return {
        "total_po": total_po,
        "received_po": received_po,
        "pending_po": max(total_po - received_po, 0)
    }


@frappe.whitelist()
def po_vs_grn_chart(from_date=None, to_date=None):
    data = po_grn_counts(from_date, to_date)

    return {
        "labels": ["Total PO", "GRN Created", "Pending GRN"],
        "datasets": [{
            "name": "PO vs GRN",
            "values": [
                data["total_po"],
                data["received_po"],
                data["pending_po"]
            ]
        }]
    }

@frappe.whitelist()
def pr_grn_counts(from_date=None, to_date=None):
    pr_filters = {
        "docstatus": 1,
        "workflow_state": "Approved"
    }
    pr_filters = apply_date_filter(
        pr_filters, "transaction_date", from_date, to_date
    )

    total_pr = frappe.db.count("Material Request", pr_filters)

    date_condition = ""
    params = {}

    if from_date and to_date:
        date_condition = "AND mr.transaction_date BETWEEN %(from_date)s AND %(to_date)s"
        params = {"from_date": from_date, "to_date": to_date}

    grn_pr = frappe.db.sql(f"""
        SELECT COUNT(DISTINCT poi.material_request)
        FROM `tabPurchase Receipt Item` pri
        INNER JOIN `tabPurchase Receipt` pr ON pr.name = pri.parent
        INNER JOIN `tabPurchase Order Item` poi ON poi.parent = pri.purchase_order
        INNER JOIN `tabMaterial Request` mr ON mr.name = poi.material_request
        WHERE pr.docstatus = 1
        AND mr.docstatus = 1
        AND mr.workflow_state = 'Approved'
        {date_condition}
    """, params)[0][0]

    return {
        "total_pr": total_pr,
        "grn_pr": grn_pr,
        "pending_pr": max(total_pr - grn_pr, 0)
    }


@frappe.whitelist()
def pr_vs_grn_chart(from_date=None, to_date=None):
    data = pr_grn_counts(from_date, to_date)

    return {
        "labels": ["Approved PR", "PR with GRN", "Pending GRN"],
        "datasets": [{
            "name": "PR vs GRN",
            "values": [
                data["total_pr"],
                data["grn_pr"],
                data["pending_pr"]
            ]
        }]
    }

@frappe.whitelist()
def grn_vs_pn_chart(from_date=None, to_date=None):
    grn_filters = {"docstatus": 1}
    grn_filters = apply_date_filter(
        grn_filters, "posting_date", from_date, to_date
    )

    total_grn = frappe.db.count("Purchase Receipt", grn_filters)

    date_condition = ""
    params = {}

    if from_date and to_date:
        date_condition = "AND pe.posting_date BETWEEN %(from_date)s AND %(to_date)s"
        params = {"from_date": from_date, "to_date": to_date}

    paid_grn = frappe.db.sql(f"""
        SELECT COUNT(DISTINCT per.reference_name)
        FROM `tabPayment Entry Reference` per
        INNER JOIN `tabPayment Entry` pe ON pe.name = per.parent
        WHERE per.reference_doctype = 'Purchase Receipt'
        AND pe.docstatus = 1
        {date_condition}
    """, params)[0][0]

    return {
        "labels": ["Total GRN", "Paid GRN", "Pending Payment"],
        "datasets": [{
            "name": "GRN vs Payment",
            "values": [
                total_grn,
                paid_grn,
                max(total_grn - paid_grn, 0)
            ]
        }]
    }
