frappe.ui.form.on('Delivery Note', {
  custom_grn(frm) {
        if (!frm.doc.custom_grn) return;

        frappe.call({
            method: "synoris.api.delivery_note.check_grn_already_used",
            args: {
                grn: frm.doc.custom_grn,
                current_dn: frm.doc.name
            },
            callback(r) {
                if (r.message && r.message.exists) {
                    frappe.msgprint({
                        title: "Duplicate GRN",
                        message: __("Delivery Note <b>{0}</b> already exists for the selected GRN.", [r.message.delivery_note]),
                        indicator: "red"
                    });

                    frm.set_value("custom_grn", "");
                    frm.clear_table("items");
                    frm.refresh_field("items");
                    frm.set_value("custom_vendor_name", "");
                    frm.set_value("custom_po_number", "");
                    return;
                }

                frm.trigger("fetch_grn_details");
            }
        });
    },
  refresh(frm) {
        toggle_put_to_use(frm);
    },

  items_add(frm) {
      toggle_put_to_use(frm);
    },

  items_remove(frm) {
      toggle_put_to_use(frm);
    },

  fetch_grn_details(frm) {
    frappe.call({
      method: "synoris.api.delivery_note.get_grn_details",
      args: { grn: frm.doc.custom_grn },
      callback(r) {
        if (!r.message) return;

        frm.clear_table("items");

        r.message.items.forEach(d => {
          let row = frm.add_child("items");
          row.item_code = d.item_code;
          row.item_name = d.item_name;
          row.qty = d.qty;
          row.uom = d.uom;
          row.rate = d.rate;
          row.warehouse = frm.doc.warehouse;
        });

        frm.refresh_field("items");
         }
      
    });

    frappe.call({
            method: "frappe.client.get_value",
            args: {
                doctype: "Goods Receive Note",
                filters: { name: frm.doc.custom_grn },
                fieldname: "docstatus"
            },
            callback(r) {
                if (r.message && r.message.docstatus !== 1) {
                    frappe.msgprint("Selected GRN is not submitted");
                    frm.set_value("custom_grn", "");
                    frm.clear_table("items");
                    frm.refresh_field("items");
                }
      }
    });

    setTimeout(() => {
                    toggle_put_to_use(frm);
                }, 100);
            
  },

  custom_stock_item(frm) {
    frm.trigger("fetch_custom_current_stock");
  },

  custom_warehouse(frm) {
    frm.trigger("fetch_custom_current_stock");
  },

  fetch_custom_current_stock(frm) {
    if (!frm.doc.custom_stock_item || !frm.doc.custom_warehouse) {
      frm.set_value("custom_current_stock", 0);
      return;
    }

    frappe.call({
      method: "erpnext.stock.utils.get_latest_stock_qty",
      args: {
        item_code: frm.doc.custom_stock_item,
        warehouse: frm.doc.custom_warehouse
      },
      callback(r) {
        frm.set_value("custom_current_stock", r.message || 0);
      }
    });
  },
});

function toggle_put_to_use(frm) {

    // 🔴 Default state
    frm.set_df_property('custom_put_to_use', 'hidden', 1);
    frm.set_df_property('custom_put_to_use', 'reqd', 0);

    if (!frm.doc.items || frm.doc.items.length === 0) return;

    // ✅ Only FIRST item
    const first_item = frm.doc.items[0];

    frappe.db.get_value(
        'Item',
        first_item.item_code,
        'is_fixed_asset'
    ).then(r => {

        if (r.message && r.message.is_fixed_asset) {
            // ✅ Asset → show & mandatory
            frm.set_df_property('custom_put_to_use', 'hidden', 0);
            frm.set_df_property('custom_put_to_use', 'reqd', 1);
        }
    });
}
