import frappe
from frappe import _
from frappe.utils import now_datetime

@frappe.whitelist(allow_guest=True)
def custom_reset_password(user):
    # Call original reset password logic
    from frappe.core.doctype.user.user import reset_password
    reset_password(user)

    # Log Activity in User timeline
    frappe.get_doc({
        "doctype": "Comment",
        "comment_type": "Info",
        "reference_doctype": "User",
        "reference_name": user,
        "content": _("initiated Password Reset"),
        "creation": now_datetime()
    }).insert(ignore_permissions=True)

    frappe.db.commit()

    return _("Password reset link sent")
