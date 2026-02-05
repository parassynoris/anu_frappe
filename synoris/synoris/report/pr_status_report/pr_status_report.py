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
            "label": "Requisition No",
            "fieldname": "name",
            "fieldtype": "Link",
            "options": "Material Request",
            "width": 180
        },
        {
            "label": "Request Date",
            "fieldname": "transaction_date",
            "fieldtype": "Date",
            "width": 120
        },
        {
            "label": "Requested By",
            "fieldname": "owner",
            "fieldtype": "Link",
            "options": "User",
            "width": 160
        },
        {
            "label": "Status",
            "fieldname": "workflow_state",
            "fieldtype": "Data",
            "width": 120
        },
        {
            "label": "Request Type",
            "fieldname": "material_request_type",
            "fieldtype": "Data",
            "width": 160
        },
        {
            "label": "Company",
            "fieldname": "company",
            "fieldtype": "Link",
            "options": "Company",
            "width": 180
        },
        {
            "label": "Preferred Vendor",
            "fieldname": "custom_preferred_vendor",
            "fieldtype": "Link",
            "options": "Supplier",
            "width": 180
        },
        {
            "label": "Approved Date & Time",
            "fieldname": "custom_approved_date__time",
            "fieldtype": "Datetime",
            "width": 180
        }
    ]


def get_data():
    return frappe.db.sql("""
        SELECT
            name,
            transaction_date,
            owner,
            workflow_state,
            material_request_type,
            company,
            custom_preferred_vendor,
            custom_approved_date__time
        FROM `tabMaterial Request`
        WHERE docstatus < 2
        ORDER BY transaction_date DESC
    """, as_dict=True)
