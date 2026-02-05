# Copyright (c) 2025, Mayank and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document


class GoodsReceiveNote(Document):
	def validate(self):
		if not self.purchase_order:
			frappe.throw("Purchase Order is mandatory")

		po = frappe.get_doc("Purchase Order", self.purchase_order)
		
		if po.docstatus != 1:
			frappe.throw("Purchase Order must be submitted")
		
		for item in self.items:

			item.amount = (item.qty or 0) * (item.rate or 0)

			if not item.conversion_factor:
				item.conversion_factor = 1

			if not item.base_rate:
				item.base_rate = item.rate

			if item.qty <= 0:
				frappe.throw("Received Qty must be greater than zero")

			# 🔴 CRITICAL PART — total received so far
			already_received = frappe.db.sql("""
					SELECT SUM(qty)
					FROM `tabPurchase Receipt Item`
					WHERE purchase_order_item = %s
					AND parenttype = 'Goods Receive Note'
					AND docstatus = 1
					AND parent != %s
				""", (item.purchase_order_item, self.name))[0][0] or 0


			accepted_qty = item.qty
			rejected_qty = item.rejected_qty or 0
			received_qty = accepted_qty  # explicitly equals qty

			po_item = next(
				(i for i in po.items if i.name == item.purchase_order_item),
				None
			)

			if not po_item:
				frappe.throw("Invalid PO Item reference")

			if already_received + accepted_qty + rejected_qty > po_item.qty:
				frappe.throw(
					f"""
					Cannot receive Item {item.item_name}.
					PO Qty: {po_item.qty}
					Already Received: {already_received}
					Accepted Now: {accepted_qty}
					Rejected Now: {rejected_qty}
					"""
				)
	
	def on_submit(self):
		se = None

		for item in self.items:
			is_stock_item = frappe.db.get_value(
				"Item", item.item_code, "is_stock_item"
			)

			# ❌ Skip non-stock items (Assets / Services)
			if not is_stock_item:
				continue

			if not se:
				se = frappe.new_doc("Stock Entry")
				se.stock_entry_type = "Material Receipt"
				se.posting_date = self.grn_date

			se.append("items", {
				"item_code": item.item_code,
				"qty": item.qty,
				"uom": item.uom,
				"t_warehouse": item.warehouse,
				"basic_rate": item.rate
			})

		# ✅ Submit only if stock items exist
		if se and se.items:
			se.insert()
			se.submit()
			self.db_set("stock_entry", se.name)

	def on_cancel(self):
		if self.stock_entry:
			frappe.get_doc("Stock Entry", self.stock_entry).cancel()



@frappe.whitelist()
def get_po_items(purchase_order):
    po = frappe.get_doc("Purchase Order", purchase_order)

    if po.docstatus != 1:
        frappe.throw("Purchase Order must be submitted")

    items = []

    for row in po.items:
        received = frappe.db.sql("""
            SELECT SUM(qty)
            FROM `tabPurchase Receipt Item`
            WHERE purchase_order_item = %s
              AND parenttype = 'Goods Receive Note'
              AND docstatus = 1
        """, row.name)[0][0] or 0

        pending_qty = row.qty - received
        if pending_qty <= 0:
            continue

        items.append({
            "item_code": row.item_code,
            "item_name": row.item_name,
            "po_item": row.name,
            "pending_qty": pending_qty,
            "uom": row.uom,
            "conversion_factor": 1,
            "rate": row.rate,
            "base_rate": row.base_rate or row.rate,
            "warehouse": row.warehouse,
			"is_fixed_asset": row.is_fixed_asset
        })


    return {
        "supplier": po.supplier,
        "items": items
    }
