# Copyright (c) 2025, Mayank and contributors
# For license information, please see license.txt

import frappe


def execute(filters=None):
    columns = get_columns()
    data = get_data()
    return columns, data


def get_columns():
    return [
        {
            "label": "Document Type",
            "fieldname": "doctype",
            "fieldtype": "Data",
            "width": 220
        },
        {
            "label": "Count",
            "fieldname": "count",
            "fieldtype": "Int",
            "width": 120
        }
    ]


def get_data():
    # Approved PR count
    pr_count = frappe.db.count(
        "Material Request",
        {
            "docstatus": 1
        }
    )

    # PO count ONLY if linked to PR
    po_count = frappe.db.sql("""
        SELECT COUNT(*)
        FROM `tabPurchase Order`
        WHERE
            custom_procurement_requisition IS NOT NULL
            AND custom_procurement_requisition != ''
            AND workflow_state = 'Completed'
    """)[0][0]

    return [
        {
            "doctype": "Procurement Requisition (PR)",
            "count": pr_count
        },
        {
            "doctype": "Purchase Order (PO)",
            "count": po_count
        }
    ]
