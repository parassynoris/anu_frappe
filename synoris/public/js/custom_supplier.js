frappe.ui.form.on("Supplier", {
	refresh(frm) {
		// Existing button removals
		frm.page.remove_inner_button("Pricing Rule", "Create");
		frm.page.remove_inner_button("Accounting Ledger", "View");
		frm.page.remove_inner_button("Accounts Payable", "View");
		frm.page.remove_inner_button("Get Supplier Group Details", "Actions");

		toggle_gstin_pan_properties(frm);
	},

	custom_verified_gstin(frm) {
		if (frm.doc.custom_verified_gstin) {
			frm.set_value("custom_unverified_gstin", 0);
		}
		toggle_gstin_pan_properties(frm);
	},

	custom_unverified_gstin(frm) {
		if (frm.doc.custom_unverified_gstin) {
			frm.set_value("custom_verified_gstin", 0);
		}
		toggle_gstin_pan_properties(frm);
	},

	custom_pan_number(frm) {
		// Allow manual edit ONLY for unverified GSTIN
		if (frm.doc.custom_unverified_gstin && frm.doc.custom_pan_number) {
			frm.set_value("custom_pan_number", frm.doc.custom_pan_number.toUpperCase());
		}
	},

	custom_gstin_number(frm) {
		if (!frm.doc.custom_verified_gstin) return;

		if (frm.doc.custom_gstin_number) {
			let gstin = frm.doc.custom_gstin_number.toUpperCase();
			frm.set_value("custom_gstin_number", gstin);

			let invalidChars = [];
			for (let ch of gstin) {
				if (!/[A-Z0-9]/.test(ch)) invalidChars.push(ch);
			}

			if (invalidChars.length) {
				frm.set_df_property(
					"custom_gstin_number",
					"description",
					__("Invalid characters: {0}", [invalidChars.join(", ")]),
				);
			} else {
				frm.set_df_property("custom_gstin_number", "description", "");
			}

			// Extract PAN from GSTIN
			if (gstin.length === 15) {
				let pan = gstin.substr(2, 10);
				let panRegex = /^[A-Z]{5}[0-9]{4}[A-Z]{1}$/;

				if (panRegex.test(pan)) {
					frm.set_value("custom_pan_number", pan);
				}
			}
		}
	},
});

function toggle_gstin_pan_properties(frm) {
	if (frm.doc.custom_verified_gstin) {
		// Verified GSTIN
		frm.set_df_property("custom_gstin_number", "reqd", 1);
		frm.set_df_property("custom_pan_number", "reqd", 1);
		frm.set_df_property("custom_pan_number", "read_only", 1);
	} else if (frm.doc.custom_unverified_gstin) {
		// Unverified GSTIN
		frm.set_df_property("custom_gstin_number", "reqd", 0);
		frm.set_df_property("custom_pan_number", "reqd", 1);
		frm.set_df_property("custom_pan_number", "read_only", 0);
	} else {
		// None selected
		frm.set_df_property("custom_gstin_number", "reqd", 0);
		frm.set_df_property("custom_pan_number", "reqd", 0);
		frm.set_df_property("custom_pan_number", "read_only", 0);
	}

	frm.refresh_fields(["custom_gstin_number", "custom_pan_number"]);
}
