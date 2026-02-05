import frappe
from synoris.services.whatsapp import send_test_text_message


def pr_created(doc, method=None):
	"""
	Triggered when Material Request is submitted
	TEST ONLY: sends WhatsApp message to hardcoded number
	"""

	# 🔧 TEST NUMBER (replace with your number)
	print("The pr_create is triggered", doc)
	TEST_NUMBER = "917878910554"

	message = (
		f"PR Created\n\n"
		f"PR No: {doc.name}\n"
		f"Type: {doc.material_request_type}\n"
		f"Status: {doc.status}"
	)
	print("messate", message)

	response = send_test_text_message(
		to_number=TEST_NUMBER,
		message_text=message
	)

	print("response", response)
