# Copyright (c) 2026, Mayank and contributors
# For license information, please see license.txt

import frappe


def execute(filters=None):
    columns = get_columns()
    data = get_raw_data(filters)
    final_data = []

    current_sq = None
    total_qty = 0
    total_tax = 0

    net_total = 0
    tax_total = 0
    grand_total = 0

    for row in data:
        if row["supplier_quotation"] != current_sq:
            # Close previous quotation
            if current_sq:
                final_data.append({
                    "supplier_quotation": "TOTAL",
                    "supplier": "",
                    "item_code": "",
                    "qty": total_qty,
                    "rate": "",
                    "tax": total_tax,
                    "amount": grand_total,
                })

            # Reset counters
            current_sq = row["supplier_quotation"]
            total_qty = 0
            total_tax = 0

            net_total = row["net_total"] or 0
            tax_total = row["total_taxes_and_charges"] or 0
            grand_total = row["grand_total"] or 0

            # First row → keep supplier & quotation
            final_data.append(row)
        else:
            # Repeated quotation → hide values
            row["supplier_quotation"] = ""
            row["supplier"] = ""
            final_data.append(row)

        # Per-item tax calculation
        item_tax = 0
        if net_total and tax_total:
            item_tax = (row["amount"] / net_total) * tax_total

        row["tax"] = round(item_tax, 2)

        total_qty += row["qty"]
        total_tax += item_tax

    # Final quotation TOTAL
    if current_sq:
        final_data.append({
            "supplier_quotation": "TOTAL",
            "supplier": "",
            "item_code": "",
            "qty": total_qty,
            "rate": "",
            "tax": round(total_tax, 2),
            "amount": grand_total,
        })

    return columns, final_data


def get_columns():
    return [
        {
            "label": "Supplier Quotation",
            "fieldname": "supplier_quotation",
            "fieldtype": "Link",
            "options": "Supplier Quotation",
            "width": 180,
        },
        {
            "label": "Supplier",
            "fieldname": "supplier",
            "fieldtype": "Link",
            "options": "Supplier",
            "width": 180,
        },
        {
            "label": "Item Code",
            "fieldname": "item_code",
            "fieldtype": "Link",
            "options": "Item",
            "width": 120,
        },
        {
            "label": "Qty",
            "fieldname": "qty",
            "fieldtype": "Float",
            "width": 90,
        },
        {
            "label": "Rate",
            "fieldname": "rate",
            "fieldtype": "Currency",
            "width": 120,
        },
        {
            "label": "Tax",
            "fieldname": "tax",
            "fieldtype": "Currency",
            "width": 120,
        },
        {
            "label": "Amount",
            "fieldname": "amount",
            "fieldtype": "Currency",
            "width": 120,
        },
    ]


def get_raw_data(filters):
    if not filters or not filters.get("material_request"):
        return []

    return frappe.db.sql(
        """
       SELECT
            sq.name AS supplier_quotation,
            sq.supplier,
            sq.net_total,
            sq.total_taxes_and_charges,
            sq.grand_total,
            sqi.item_code,
            sqi.qty,
            sqi.rate,
            sqi.amount
        FROM `tabSupplier Quotation Item` sqi
        JOIN `tabSupplier Quotation` sq
            ON sq.name = sqi.parent
        WHERE
            sqi.material_request = %s
        ORDER BY sq.name, sqi.idx

        """,
        filters.get("material_request"),
        as_dict=True,
    )
