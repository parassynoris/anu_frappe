import frappe
from frappe import _

@frappe.whitelist()
def get_comparative_statement(pr_name):
	if not pr_name:
		return {"valid": False}

	quotations = frappe.get_all(
		"Supplier Quotation",
		filters={
			"custom_procurement_requisition": pr_name,
			"docstatus": ["<", 2],
		},
		fields=["name", "supplier"],
		order_by="creation asc",
		ignore_permissions=True
	)

	if len(quotations) < 2:
		return {
			"valid": False,
			"message": "At least two Supplier Quotations are required to generate the Comparative Statement"
		}

	suppliers = []
	quotation_items = {}

	for sq in quotations:
		tax = frappe.get_all(
			"Purchase Taxes and Charges",
			filters={
				"parenttype": "Supplier Quotation",
				"parent": sq.name,
				"rate": [">", 0]
			},
			fields=["rate"],
			limit=1,
			ignore_permissions=True
		)

		gst = tax[0].rate if tax else 0

		suppliers.append({
			"name": sq.name,
			"supplier": sq.supplier,
			"gst_percent": gst
		})

		quotation_items[sq.name] = frappe.get_all(
			"Supplier Quotation Item",
			filters={"parent": sq.name},
			fields=[
				"item_code",
				"item_name",
				"uom",
				"qty",
				"rate",
				"amount",
				"custom_supplier_brand"
			],
			order_by="idx asc",
			ignore_permissions=True
		)

	pr_items = frappe.get_all(
		"Material Request Item",
		filters={"parent": pr_name},
		fields=["item_code", "item_name", "uom", "qty"],
		order_by="idx asc",
		ignore_permissions=True
	)

	mr = frappe.get_doc("Material Request", pr_name)

	return {
		"valid": True,
		"items": pr_items,
		"suppliers": suppliers,
		"quotation_items": quotation_items,
		"preferred_vendor": mr.custom_preferred_vendor
	}
