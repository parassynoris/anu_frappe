import frappe
from frappe.utils import nowdate


@frappe.whitelist()
def get_comparative_statement(pr_name):
    quotations = frappe.get_all(
        "Buying Quotation",
        filters={
            "procurement_requisition": pr_name,
            "workflow_state": "Approved"
        },
        fields=["name", "supplier", "grand_total", "is_selected"]
    )

    if not quotations:
        return "<p><i>No approved quotations available.</i></p>"

    html = "<h4>Comparative Statement</h4>"

    for q in quotations:
        items = frappe.get_all(
            "Buying Quotation Item",
            filters={"parent": q.name},
            fields=["item_code", "qty", "rate", "amount"]
        )

        checked = "checked='checked'" if q.is_selected else ""

        html += f"""
<div style="border:1px solid #ddd; padding:10px; margin-bottom:15px;">
    <label>
        <input type="radio" name="selected_quotation" value="{q.name}" {checked}>
        <b>Supplier:</b> {q.supplier}
    </label><br>
    <b>Quotation:</b> {q.name}<br>
    <b>Total Amount:</b> ₹{q.grand_total}

    <table class="table table-bordered table-sm mt-2">
        <thead>
            <tr>
                <th>Item</th>
                <th>Qty</th>
                <th>Rate</th>
                <th>Amount</th>
            </tr>
        </thead>
        <tbody>
        """

        for i in items:
            html += f"""
            <tr>
                <td>{i.item_code}</td>
                <td>{i.qty}</td>
                <td>{i.rate}</td>
                <td>{i.amount}</td>
            </tr>
            """

        html += """
        </tbody>
    </table>
</div>
        """

    return html


@frappe.whitelist()
def select_quotation(quotation, pr_name):
    doc = frappe.get_doc("Buying Quotation", quotation)

    if doc.procurement_requisition != pr_name:
        frappe.throw("Quotation does not belong to this Procurement Requisition.")

    if doc.workflow_state != "Approved":
        frappe.throw("Only approved quotations can be selected.")

    frappe.db.sql(
        """
        UPDATE `tabBuying Quotation`
        SET is_selected = 0
        WHERE procurement_requisition = %s
        """,
        pr_name,
    )

    frappe.db.set_value(
        "Buying Quotation",
        quotation,
        "is_selected",
        1
    )

    frappe.db.commit()


@frappe.whitelist()
def has_selected_quotation(pr_name):
    return frappe.db.exists(
        "Buying Quotation",
        {
            "procurement_requisition": pr_name,
            "is_selected": 1,
            "workflow_state": "Approved"
        }
    )


@frappe.whitelist()
def create_po_from_selected_quotation(pr_name):
    quotation = frappe.get_all(
        "Buying Quotation",
        filters={
            "procurement_requisition": pr_name,
            "is_selected": 1,
            "workflow_state": "Approved"
        },
        fields=["name", "supplier"]
    )

    if not quotation:
        frappe.throw("No approved and selected quotation found.")

    quotation = quotation[0]
    bq = frappe.get_doc("Buying Quotation", quotation.name)

    po = frappe.new_doc("Purchase Order")
    po.supplier = bq.supplier
    po.schedule_date = nowdate()

    for item in bq.items:
        po.append("items", {
            "item_code": item.item_code,
            "qty": item.qty,
            "rate": item.rate,
            "amount": item.amount,
            "schedule_date": nowdate(),
            "material_request": pr_name
        })

    po.insert(ignore_permissions=True)
    return po.name
