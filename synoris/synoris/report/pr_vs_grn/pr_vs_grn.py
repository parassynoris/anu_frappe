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
    pr_count = frappe.db.count("Material Request", {
        "docstatus": 1
    })

    grn_count = frappe.db.count("Goods Receive Note", {
        "docstatus": 1
    })

    return [
        {
            "doctype": "Purchase Requisition (PR)",
            "count": pr_count
        },
        {
            "doctype": "Goods Receive Note (GRN)",
            "count": grn_count
        }
    ]


def get_chart(data):
    labels = [row["doctype"] for row in data]
    values = [row["count"] for row in data]

    return {
        "data": {
            "labels": labels,
            "datasets": [
                {
                    "name": "Count",
                    "values": values
                }
            ]
        },
        "type": "bar",
        "height": 300
    }
