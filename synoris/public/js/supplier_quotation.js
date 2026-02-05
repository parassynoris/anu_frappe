frappe.ui.form.on("Supplier Quotation", {
	custom_procurement_requisition(frm) {
		if (!frm.doc.custom_procurement_requisition) return;

		frappe.call({
			method: "erpnext.stock.doctype.material_request.material_request.make_supplier_quotation",
			args: {
				source_name: frm.doc.custom_procurement_requisition,
			},
			callback: function (r) {
				if (!r.message) return;

				frm.clear_table("items");

				r.message.items.forEach((row) => {
					let item = frm.add_child("items");
					Object.assign(item, row);
				});

				frm.refresh_field("items");
			},
		});
	},
});
