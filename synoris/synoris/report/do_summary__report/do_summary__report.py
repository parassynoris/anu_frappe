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
            "label": "DO No",
            "fieldname": "do_no",
            "fieldtype": "Link",
            "options": "Delivery Note",
            "width": 180
        },
        {
            "label": "DO Date",
            "fieldname": "posting_date",
            "fieldtype": "Date",
            "width": 120
        },
        {
            "label": "GRN No",
            "fieldname": "custom_grn",
            "fieldtype": "Link",
            "options": "Goods Receive Note",
            "width": 180
        },
        {
            "label": "Purchase Order",
            "fieldname": "custom_po_number",
            "fieldtype": "Link",
            "options": "Purchase Order",
            "width": 180
        },
        {
            "label": "Vendor Name",
            "fieldname": "custom_vendor_name",
            "fieldtype": "Data",
            "width": 180
        },
        {
            "label": "Status",
            "fieldname": "status",
            "fieldtype": "Data",
            "width": 120
        },
        {
            "label": "Total Qty",
            "fieldname": "total_qty",
            "fieldtype": "Float",
            "width": 120
        },
        {
            "label": "Total Amount",
            "fieldname": "total",
            "fieldtype": "Currency",
            "width": 120
        }
    ]


def get_data():
    return frappe.db.sql("""
        SELECT
            dn.name AS do_no,
            dn.posting_date,
            dn.custom_grn,
            dn.custom_po_number,
            dn.custom_vendor_name,
            CASE dn.docstatus
                WHEN 0 THEN 'Draft'
                WHEN 1 THEN 'Submitted'
                WHEN 2 THEN 'Cancelled'
            END AS status,
            dn.total_qty,
            dn.total
        FROM `tabDelivery Note` dn
        WHERE dn.docstatus < 2
        ORDER BY dn.posting_date DESC
    """, as_dict=True)

