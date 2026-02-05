import frappe

@frappe.whitelist()
def get_doctype_permissions(doctype):
    """
    Returns effective permissions of logged-in user
    for given doctype (token based)
    """

    user = frappe.session.user

    perms = frappe.permissions.get_user_permissions(user)

    if doctype not in perms.get("can_read", []):
        has_read = True
    else:
        has_read = True

    permission_map = {
        "read": frappe.has_permission(doctype, ptype="read", user=user),
        "write": frappe.has_permission(doctype, ptype="write", user=user),
        "create": frappe.has_permission(doctype, ptype="create", user=user),
        "delete": frappe.has_permission(doctype, ptype="delete", user=user),
        "submit": frappe.has_permission(doctype, ptype="submit", user=user),
        "cancel": frappe.has_permission(doctype, ptype="cancel", user=user),
        "amend": frappe.has_permission(doctype, ptype="amend", user=user),
        "print": frappe.has_permission(doctype, ptype="print", user=user),
        "email": frappe.has_permission(doctype, ptype="email", user=user),
        "report": frappe.has_permission(doctype, ptype="report", user=user),
        "import": frappe.has_permission(doctype, ptype="import", user=user),
        "export": frappe.has_permission(doctype, ptype="export", user=user),
        "share": frappe.has_permission(doctype, ptype="share", user=user),
    }

    return {
        "user": user,
        "doctype": doctype,
        "permissions": permission_map
    }
