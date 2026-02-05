import frappe
from frappe import _
from frappe.model.workflow import apply_workflow


@frappe.whitelist()
def apply_pr_workflow_action(docname, action):
    """
    Apply workflow action on Material Request
    Used by mobile app
    """

    doc = frappe.get_doc("Material Request", docname)

    # Security: ensure user has permission
    doc.check_permission("write")

    apply_workflow(doc, action)

    return {
        "status": "success",
        "docstatus": doc.docstatus,
        "workflow_state": doc.workflow_state
    }


@frappe.whitelist()
def reject_material_request(docname, remark):
    if not docname or not remark:
        frappe.throw(_("Document name and rejection remark are required"))

    # Load document
    doc = frappe.get_doc("Material Request", docname)

    # Permission check
    if not doc.has_permission("submit"):
        frappe.throw(_("You do not have permission to reject this document"))

    # Save rejection remark
    doc.custom_rejection_remark = remark
    doc.save(ignore_permissions=True)

    try:
        # Apply workflow action
        apply_workflow(doc, "Reject")

    except Exception as e:
        frappe.throw(_("Workflow Reject failed: {0}").format(str(e)))

    return {
        "status": "success",
        "message": "Material Request rejected successfully",
        "docname": doc.name,
        "workflow_state": doc.workflow_state,
        "remark": remark
    }
