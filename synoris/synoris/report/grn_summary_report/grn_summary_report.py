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
            "label": "GRN No",
            "fieldname": "grn",
            "fieldtype": "Link",
            "options": "Goods Receive Note",
            "width": 180
        },
        {
            "label": "GRN Date",
            "fieldname": "grn_date",
            "fieldtype": "Date",
            "width": 120
        },
        {
            "label": "Purchase Order",
            "fieldname": "purchase_order",
            "fieldtype": "Link",
            "options": "Purchase Order",
            "width": 180
        },
        {
            "label": "Supplier",
            "fieldname": "supplier",
            "fieldtype": "Link",
            "options": "Supplier",
            "width": 160
        },
        {
            "label": "Warehouse",
            "fieldname": "warehouse",
            "fieldtype": "Link",
            "options": "Warehouse",
            "width": 160
        },
        {
            "label": "Received By",
            "fieldname": "received_by",
            "fieldtype": "Link",
            "options": "User",
            "width": 150
        },
        {
            "label": "Stock Entry",
            "fieldname": "stock_entry",
            "fieldtype": "Link",
            "options": "Stock Entry",
            "width": 180
        },
        {
            "label": "Status",
            "fieldname": "status",
            "fieldtype": "Data",
            "width": 120
        },
        {
            "label": "Total Accepted Qty",
            "fieldname": "accepted_qty",
            "fieldtype": "Float",
            "width": 150
        },
        {
            "label": "Total Rejected Qty",
            "fieldname": "rejected_qty",
            "fieldtype": "Float",
            "width": 150
        }
    ]


def get_data():
    return frappe.db.sql("""
        SELECT
            grn.name AS grn,
            grn.grn_date,
            grn.purchase_order,
            grn.supplier,
            grn.warehouse,
            grn.received_by,
            grn.stock_entry,
            CASE grn.docstatus
                WHEN 0 THEN 'Draft'
                WHEN 1 THEN 'Submitted'
                WHEN 2 THEN 'Cancelled'
            END AS status,
            SUM(pri.qty) AS accepted_qty,
            SUM(IFNULL(pri.rejected_qty, 0)) AS rejected_qty
        FROM `tabGoods Receive Note` grn
        LEFT JOIN `tabPurchase Receipt Item` pri
            ON pri.parent = grn.name
            AND pri.parenttype = 'Goods Receive Note'
        WHERE grn.docstatus < 2
        GROUP BY grn.name
        ORDER BY grn.grn_date DESC
    """, as_dict=True)
