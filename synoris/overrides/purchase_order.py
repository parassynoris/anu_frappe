def set_purchase_order(doc, method):
    # If already set manually, do nothing
    if doc.custom_procurement_requisition:
        return

    # Pick PR from any item row
    for item in doc.items or []:
        if item.material_request:
            doc.custom_procurement_requisition = item.material_request
            break
