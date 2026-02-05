# Copyright (c) 2025, Mayank and contributors
# For license information, please see license.txt

import frappe


def execute(filters=None):
    columns = get_columns()
    data = get_data()
    chart = get_chart(data)

    return columns, data, None, chart


def get_columns():
    return [
        {
            "label": "Document Type",
            "fieldname": "doctype",
            "fieldtype": "Data",
            "width": 240
        },
        {
            "label": "Count",
            "fieldname": "count",
            "fieldtype": "Int",
            "width": 120
        }
    ]


def get_data():
    grn_count = frappe.db.count(
        "Goods Receive Note",
        {"docstatus": 1}
    )

    payment_count = frappe.db.count(
        "Payment Entry",
        {
            "docstatus": 1,
            "party_type": "Supplier"
        }
    )

    return [
        {
            "doctype": "Goods Receive Note (GRN)",
            "count": grn_count
        },
        {
            "doctype": "Payment Note (PN)",
            "count": payment_count
        }
    ]


def get_chart(data):
    # 👇 Short names ONLY for chart (UI fix)
    chart_labels = ["GRN", "PN"]
    chart_values = [row["count"] for row in data]

    return {
        "data": {
            "labels": chart_labels,
            "datasets": [
                {
                    "name": "Count",
                    "values": chart_values
                }
            ]
        },
        "type": "donut",
        "height": 260
    }
