# Copyright (c) 2025, Mayank and contributors
# For license information, please see license.txt

# import frappe

import frappe


def execute(filters=None):
    columns = get_columns()
    data = get_data()

    return columns, data


def get_columns():
    return [
        {
            "label": "PO Number",
            "fieldname": "po_number",
            "fieldtype": "Link",
            "options": "Purchase Order",
            "width": 160
        },
        {
            "label": "Supplier",
            "fieldname": "supplier",
            "fieldtype": "Link",
            "options": "Supplier",
            "width": 180
        },
        {
            "label": "PO Date",
            "fieldname": "transaction_date",
            "fieldtype": "Date",
            "width": 120
        },
        {
            "label": "Status",
            "fieldname": "workflow_state",
            "fieldtype": "Data",
            "width": 120
        },
		{
            "label": "Required By",
            "fieldname": "schedule_date",
            "fieldtype": "Date",
            "width": 120
        },
        {
            "label": "Delivery Date",
            "fieldname": "custom_delivery_date",
            "fieldtype": "Date",
            "width": 120
        },
        {
            "label": "Ship / Pay Method",
            "fieldname": "custom_ship_pay_method",
            "fieldtype": "Data",
            "width": 160
        },
        {
            "label": "Procurement Requisition",
            "fieldname": "custom_procurement_requisition",
            "fieldtype": "Link",
            "options": "Material Request",
            "width": 180
        },
        {
            "label": "Total Qty",
            "fieldname": "total_qty",
            "fieldtype": "Float",
            "width": 120
        },
        {
            "label": "Total",
            "fieldname": "total",
            "fieldtype": "Currency",
            "width": 120
        },
        {
            "label": "Total Taxes & Charges",
            "fieldname": "total_taxes_and_charges",
            "fieldtype": "Currency",
            "width": 160
        },
        {
            "label": "Grand Total",
            "fieldname": "grand_total",
            "fieldtype": "Currency",
            "width": 120
        }
    ]


def get_data():
    return frappe.db.sql("""
        SELECT
            po.name AS po_number,
            po.supplier,
            po.transaction_date,
            po.workflow_state,
			po.schedule_date,
            po.custom_delivery_date,
            po.custom_ship_pay_method,
            po.custom_procurement_requisition,
            po.total_qty,
            po.total,
            po.total_taxes_and_charges,
            po.grand_total
        FROM `tabPurchase Order` po
        WHERE po.docstatus = 1
        ORDER BY po.transaction_date DESC
    """, as_dict=True)


