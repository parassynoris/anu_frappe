import frappe
import json
import requests
from frappe.utils import now_datetime

GUPSHUP_API_URL = "https://api.gupshup.io/wa/api/v1/msg"


def send_template_message(
	to_number: str,
	template_name: str,
	parameters: list,
	reference_doctype: str = None,
	reference_name: str = None
):
	"""
	Send WhatsApp template message using Gupshup
	"""

	settings = frappe.get_single("WhatsApp Settings")

	# Safety checks
	if not settings.enable_whatsapp:
		return

	if settings.provider != "Gupshup":
		frappe.throw("Unsupported WhatsApp provider")

	if not settings.api_key or not settings.sender_number:
		frappe.throw("WhatsApp Settings incomplete")

	# Create log entry first (Pending)
	log = frappe.new_doc("WhatsApp Log")
	log.reference_doctype = reference_doctype
	log.reference_name = reference_name
	log.recipient = to_number
	log.template_name = template_name
	log.message_parameters = json.dumps(parameters)
	log.status = "Pending"
	log.insert(ignore_permissions=True)

	headers = {
		"Content-Type": "application/x-www-form-urlencoded",
		"apikey": settings.api_key
	}

	payload = {
		"channel": "whatsapp",
		"source": settings.sender_number,
		"destination": to_number,
		"message": json.dumps({
			"type": "template",
			"template": {
				"name": template_name,
				"language": {"code": "en"},
				"components": [
					{
						"type": "body",
						"parameters": [
							{"type": "text", "text": str(p)} for p in parameters
						]
					}
				]
			}
		})
	}

	try:
		response = requests.post(
			GUPSHUP_API_URL,
			headers=headers,
			data=payload,
			timeout=15
		)

		result = response.json()

		if result.get("status") == "submitted":
			log.status = "Sent"
			log.sent_on = now_datetime()
		else:
			log.status = "Failed"
			log.error = json.dumps(result)

	except Exception as e:
		log.status = "Failed"
		log.error = str(e)

	log.save(ignore_permissions=True)


def send_test_text_message(
	to_number: str,
	message_text: str
):
	"""
	TEST ONLY:
	Send session-based WhatsApp text message (no template)
	"""

	settings = frappe.get_single("WhatsApp Settings")

	if not settings.enable_whatsapp:
		frappe.throw("WhatsApp is disabled in settings")

	headers = {
		"Content-Type": "application/x-www-form-urlencoded",
		"apikey": settings.get_password("api_key")
	}

	payload = {
		"channel": "whatsapp",
		"source": 916357467707,
		"destination": to_number,
		"message": json.dumps({
			"type": "text",
			"text": message_text
		})
	}
	print("sender number", settings.sender_number)
	print("api key", settings.get_password("api_key"))

	response = requests.post(
		GUPSHUP_API_URL,
		headers=headers,
		data=payload,
		timeout=15
	)

	return response.json()
