import frappe
from frappe.utils.pdf import get_pdf
from frappe.utils.file_manager import save_file

@frappe.whitelist()
def generate_items_pdf(html, po_name):

    pdf = get_pdf(html)

    # FIX: clean filename
    safe_name = po_name.replace("/", "_")

    file_name = f"{safe_name}_Items.pdf"

    file_doc = save_file(
        file_name,
        pdf,
        "Purchase Order",
        po_name,
        is_private=0
    )

    return file_doc.file_url

