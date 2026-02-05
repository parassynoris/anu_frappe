// Copyright (c) 2025, Mayank and contributors
// For license information, please see license.txt

// frappe.ui.form.on("Goods Receive Note", {
// 	refresh(frm) {

// 	},
// });

frappe.ui.form.on('Goods Receive Note', {
  onload(frm) {
    if (frm.is_new() && !frm.doc.grn_date) {
      frm.set_value('grn_date', frappe.datetime.get_today());
    }
  },

  refresh(frm) {
    if (!frm.doc.received_by) {
      frm.set_value('received_by', frappe.session.user_fullname);
    }

    if (frm.doc.docstatus !== 1) return;

    frm.add_custom_button(
      __('Delivery Note'),
      () => {
        frappe.new_doc('Delivery Note', {
          custom_grn: frm.doc.name  
        });
      },
      __('Create')
    );

  },
  
  purchase_order(frm) {
    if (!frm.doc.purchase_order) return;

    frappe.call({
        method: "synoris.synoris.doctype.goods_receive_note.goods_receive_note.get_po_items",
        args: {
            purchase_order: frm.doc.purchase_order
        },
        callback(r) {
            if (!r.message) return;

            frm.set_value("supplier", r.message.supplier);
            frm.clear_table("items");

            r.message.items.forEach(d => {
                let row = frm.add_child("items");

                row.item_code = d.item_code;
                row.item_name = d.item_name;
                row.qty = d.pending_qty;
                row.uom = d.uom;

                row.conversion_factor = d.conversion_factor || 1;
                row.rate = d.rate;
                row.base_rate = d.base_rate || d.rate;

                row.amount = flt(row.qty) * flt(row.rate);

                row.purchase_order_item = d.po_item;
                row.warehouse = d.warehouse;
            });

            frm.refresh_field("items");
            toggle_item_dates(frm);
        },

        // 🔴 HANDLE ERROR PROPERLY
        error() {
            frm.set_value("purchase_order", "");
            frm.set_value("supplier", "");
            frm.clear_table("items");
            frm.refresh_field("items");

            frappe.msgprint({
                title: __("Error"),
                message: __("Failed to fetch Purchase Order data."),
                indicator: "red"
            });
        }
    });
  },
  before_save(frm) {
      (frm.doc.items || []).forEach(row => {
          let qty = flt(row.qty);
          let rejected_qty = flt(row.rejected_qty);

          // 🔴 CORE RULE
          row.received_qty = qty + rejected_qty;
      });

      frm.refresh_field("items");
  },
  refresh(frm) {
        toggle_item_dates(frm);
    },

    items_add(frm) {
       toggle_item_dates(frm);
    },

    items_remove(frm) {
        toggle_item_dates(frm);
    }

});

function calculate_amount(row) {
    let qty = flt(row.qty);
    let rate = flt(row.rate);
    row.amount = qty * rate;
}

frappe.ui.form.on('Purchase Receipt Item', {
    qty(frm, cdt, cdn) {
        let row = locals[cdt][cdn];
        calculate_amount(row);
        frm.refresh_field("items");
    },

    rate(frm, cdt, cdn) {
        let row = locals[cdt][cdn];
        calculate_amount(row);
        frm.refresh_field("items");
    }
});

function toggle_item_dates(frm) {
    // 🔴 Reset all controlled fields
    frm.set_df_property('warranty_date', 'hidden', 1);
    frm.set_df_property('warranty_date', 'reqd', 0);

    frm.set_df_property('service_date', 'hidden', 1);
    frm.set_df_property('service_date', 'reqd', 0);

    if (!frm.doc.items || frm.doc.items.length === 0) return;

    const first_item = frm.doc.items[0];
    if (!first_item.item_code) return;

    frappe.db.get_value(
        'Item',
        first_item.item_code,
        ['is_fixed_asset', 'custom_is_service']
    ).then(r => {
        if (!r.message) return;

        // ✅ FIXED ASSET
        if (r.message.is_fixed_asset) {
            frm.set_df_property('warranty_date', 'hidden', 0);
            frm.set_df_property('warranty_date', 'reqd', 1);
            return;
        }

        // ✅ SERVICE
        if (r.message.custom_is_service) {
            frm.set_df_property('service_date', 'hidden', 0);
            frm.set_df_property('service_date', 'reqd', 1);
            return;
        }

        // ✅ STOCK → nothing required
    });
}
