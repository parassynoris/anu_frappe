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
            "label": "Item Code",
            "fieldname": "item_code",
            "fieldtype": "Link",
            "options": "Item",
            "width": 180
        },
        {
            "label": "Item Name",
            "fieldname": "item_name",
            "fieldtype": "Data",
            "width": 220
        },
        {
            "label": "Standard Price",
            "fieldname": "standard_price",
            "fieldtype": "Currency",
            "width": 150
        }
    ]


def get_data():
    return frappe.db.sql("""
        SELECT
            i.item_code,
            i.item_name,
            ip.price_list_rate AS standard_price
        FROM `tabItem` i
        LEFT JOIN `tabItem Price` ip
            ON ip.item_code = i.item_code
            AND ip.price_list = 'Standard Buying'
        WHERE i.disabled = 0
        ORDER BY i.item_code
    """, as_dict=True)
