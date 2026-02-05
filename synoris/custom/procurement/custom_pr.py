from erpnext.stock.doctype.material_request.material_request import MaterialRequest
import frappe
from frappe.utils import nowdate, now_datetime, money_in_words

class CustomMaterialRequest(MaterialRequest):

	def autoname(self):
		year = frappe.utils.getdate(nowdate()).year
		next_year = year + 1
		fy = f"{str(year)[-2:]}-{str(next_year)[-2:]}"

		last = frappe.db.sql("""
			SELECT name FROM `tabMaterial Request`
			WHERE name LIKE %s
			ORDER BY name DESC LIMIT 1
		""", (f"PR/{fy}/%",))

		if last:
			num = int(last[0][0].split("/")[-1]) + 1
		else:
			num = 1

		self.name = f"PR/{fy}/{num:06d}"

	def validate(self):
		# IMPORTANT: always call parent validate
		super().validate()

		# APPROVED DATE & TIME

		approved_field = "custom_approved_date__time"

		if (
			getattr(self, "workflow_state", None) == "Approved"
			and not getattr(self, approved_field, None)
		):
			setattr(self, approved_field, now_datetime())

		# TOTAL AMOUNT + AMOUNT IN WORDS (NEW)
		total = 0

		for row in self.items:
			row.amount = (row.qty or 0) * (row.rate or 0)
			total += row.amount

		self.custom_total_amount = total
		self.custom_total_amount_in_words = (
			money_in_words(total) if total else ""
		)
