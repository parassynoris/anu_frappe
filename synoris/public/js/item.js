frappe.ui.form.on("Item", {
	refresh(frm) {
		if (!frm.is_new()) {
			lock_item_type_fields(frm);
		}

		// Add real-time validation on item_name field
		setup_item_name_validation(frm);
	},

	item_name(frm) {
		validate_item_name_special_characters(frm);
		// Update stored item_name when user manually changes it
		frm._original_item_name = frm.doc.item_name;
	},

	validate(frm) {
		validate_item_name_special_characters(frm);
		validate_item_name_not_only_numeric(frm);
	},

	is_stock_item(frm) {
		if (frm.doc.is_stock_item) {
			frm.doc.is_fixed_asset = 0;
			frm.doc.custom_is_service = 0;

			frm.refresh_field("is_fixed_asset");
			frm.refresh_field("custom_is_service");
		}
	},

	is_fixed_asset(frm) {
		if (frm.doc.is_fixed_asset) {
			frm.doc.is_stock_item = 0;
			frm.doc.custom_is_service = 0;

			frm.refresh_field("is_stock_item");
			frm.refresh_field("custom_is_service");
		}
	},

	custom_is_service(frm) {
		if (frm.doc.custom_is_service) {
			frm.doc.is_stock_item = 0;
			frm.doc.is_fixed_asset = 0;

			frm.refresh_field("is_stock_item");
			frm.refresh_field("is_fixed_asset");
		}
	},
});

function lock_item_type_fields(frm) {
	["is_stock_item", "is_fixed_asset", "custom_is_service"].forEach((field) => {
		frm.set_df_property(field, "read_only", 1);
	});
}

function setup_item_name_validation(frm) {
	// Get the item_name field input element
	const item_name_field = frm.fields_dict.item_name;

	if (item_name_field && item_name_field.$input) {
		// Remove any existing listeners to avoid duplicates
		item_name_field.$input.off("input.item_name_validation");
		item_name_field.$input.off("blur.item_name_validation");

		// Add input event listener for real-time special character validation
		item_name_field.$input.on("input.item_name_validation", function () {
			const value = $(this).val();

			if (!value) {
				return;
			}

			// Check for special characters only
			const pattern = /^[a-zA-Z0-9\s\-_]+$/;

			if (!pattern.test(value)) {
				// Find invalid characters
				const invalid_chars = new Set();
				for (let char of value) {
					if (!/[a-zA-Z0-9\s\-_]/.test(char)) {
						invalid_chars.add(char);
					}
				}

				const invalid_chars_str = Array.from(invalid_chars)
					.sort()
					.map((char) => `'${char}'`)
					.join(", ");

				frappe.show_alert(
					{
						message: __(
							`Invalid characters: ${invalid_chars_str}. Only alphanumeric, spaces, hyphens (-), and underscores (_) allowed.`,
						),
						indicator: "red",
					},
					5,
				);

				// Remove invalid characters automatically
				const cleaned_value = value.replace(/[^a-zA-Z0-9\s\-_]/g, "");
				$(this).val(cleaned_value);
				frm.set_value("item_name", cleaned_value);
			}
		});

		// Add blur event for numeric-only validation (only when user leaves the field)
		item_name_field.$input.on("blur.item_name_validation", function () {
			const value = $(this).val();

			if (!value) {
				return;
			}

			// Check if value contains at least one alphabetic character
			const has_alpha = /[a-zA-Z]/.test(value);

			if (!has_alpha) {
				frappe.show_alert(
					{
						message: __(
							"Item Name must contain at least one alphabetic character. Cannot be only numbers.",
						),
						indicator: "orange",
					},
					5,
				);
			}
		});
	}
}

function validate_item_name_special_characters(frm) {
	if (!frm.doc.item_name) {
		return true;
	}

	// Pattern allows: letters, numbers, spaces, hyphens, and underscores
	const pattern = /^[a-zA-Z0-9\s\-_]+$/;

	if (!pattern.test(frm.doc.item_name)) {
		// Find invalid characters
		const invalid_chars = new Set();
		for (let char of frm.doc.item_name) {
			if (!/[a-zA-Z0-9\s\-_]/.test(char)) {
				invalid_chars.add(char);
			}
		}

		const invalid_chars_str = Array.from(invalid_chars)
			.sort()
			.map((char) => `'${char}'`)
			.join(", ");

		frappe.msgprint({
			title: __("Invalid Characters"),
			indicator: "red",
			message: __(
				`Item Name contains invalid special characters: ${invalid_chars_str}. Only alphanumeric characters, spaces, hyphens (-), and underscores (_) are allowed.`,
			),
		});

		frappe.validated = false;
		return false;
	}
	return true;
}

function validate_item_name_not_only_numeric(frm) {
	if (!frm.doc.item_name) {
		return true;
	}

	// Check if value contains at least one alphabetic character
	const has_alpha = /[a-zA-Z]/.test(frm.doc.item_name);

	if (!has_alpha) {
		frappe.msgprint({
			title: __("Validation Error"),
			indicator: "red",
			message: __(
				"Item Name must contain at least one alphabetic character. Cannot be only numbers.",
			),
		});

		frappe.validated = false;
		return false;
	}
	return true;
}
