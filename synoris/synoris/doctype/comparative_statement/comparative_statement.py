import frappe
from frappe.model.document import Document
from synoris.services.comparative_statement import get_comparative_statement

class ComparativeStatement(Document):
	pass


def get_print_context(doc, data):
	"""
	Inject CS data into Print Format safely
	"""
	resp = get_comparative_statement(doc.procurement_requisition)
	data["cs_data"] = resp
	return data
