frappe.ui.form.on("Procurement Requisition", {
    refresh(frm) {
        if (!frm.doc.name) return;

        load_comparative(frm);

        frappe.call({
            method: "synoris.api.api_utils.has_selected_quotation",
            args: {
                pr_name: frm.doc.name
            },
            callback(r) {
                if (r.message) {
                    frm.add_custom_button(
                        __("Create Purchase Order"),
                        function () {
                            create_po(frm);
                        },
                        __("Create")
                    );
                }
            }
        });
    }
});

function load_comparative(frm) {
    frappe.call({
        method: "synoris.api.api_utils.get_comparative_statement",
        args: {
            pr_name: frm.doc.name
        },
        callback(r) {
            if (r.message) {
                frm.fields_dict.comparative_statement.$wrapper.html(r.message);

                frm.fields_dict.comparative_statement.$wrapper
                    .find("input[name='selected_quotation']")
                    .on("change", function () {
                        set_selected_quotation(frm, this.value);
                    });
            }
        }
    });
}

function set_selected_quotation(frm, quotation) {
    frappe.call({
        method: "synoris.api.api_utils.select_quotation",
        args: {
            quotation: quotation,
            pr_name: frm.doc.name
        },
        callback() {
            frappe.show_alert({
                message: __("Quotation selected successfully"),
                indicator: "green"
            });
            load_comparative(frm);
        }
    });
}

function create_po(frm) {
    frappe.call({
        method: "synoris.api.api_utils.create_po_from_selected_quotation",
        args: {
            pr_name: frm.doc.name
        },
        callback(r) {
            if (r.message) {
                frappe.set_route("Form", "Purchase Order", r.message);
            }
        }
    });
}
