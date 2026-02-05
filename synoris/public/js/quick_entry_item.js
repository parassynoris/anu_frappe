frappe.ui.form.ItemQuickEntryForm = class ItemQuickEntryForm extends (
	frappe.ui.form.QuickEntryForm
) {
	render_dialog() {
		super.render_dialog();

		const mutually_exclusive = ["is_stock_item", "is_fixed_asset", "custom_is_service"];

		mutually_exclusive.forEach((field) => {
			const df = this.dialog.fields_dict[field];
			if (!df) return;

			df.df.onchange = () => {
				if (!df.get_value()) return;

				mutually_exclusive.forEach((other) => {
					if (other !== field) {
						this.dialog.set_value(other, 0);
					}
				});
			};
		});

		// Add real-time validation for item_name field
		this.setup_item_name_validation();
	}

	setup_item_name_validation() {
		const item_name_field = this.dialog.fields_dict["item_name"];

		if (item_name_field && item_name_field.$input) {
			// Add input event listener for real-time special character validation
			item_name_field.$input.on("input", () => {
				const value = item_name_field.$input.val();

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
					item_name_field.$input.val(cleaned_value);
					this.dialog.set_value("item_name", cleaned_value);
				}
			});

			// Add blur event for numeric-only validation (only when user leaves the field)
			item_name_field.$input.on("blur", () => {
				const value = item_name_field.$input.val();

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
};
