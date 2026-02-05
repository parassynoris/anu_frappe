import frappe

def on_update(doc, method):
	# Only when MR is Approved
	if doc.workflow_state != "Approved":
		return

	# Prevent duplicate CS
	exists = frappe.db.exists(
		"Comparative Statement",
		{"procurement_requisition": doc.name}
	)
	if exists:
		return

	# Create Comparative Statement
	cs = frappe.new_doc("Comparative Statement")
	cs.procurement_requisition = doc.name
	cs.insert(ignore_permissions=True)
