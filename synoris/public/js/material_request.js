// MATERIAL REQUEST – COMPARATIVE STATEMENT
frappe.ui.form.on("Material Request", {
	refresh(frm) {
		console.log("Material Request JS Loaded");
		if (!frm.doc.name) return;

		// add_items_print_share_buttons(frm);

		setTimeout(() => {
			const grid = frm.fields_dict.items?.grid;
			if (!grid || !grid.wrapper) return;

			const footer = grid.wrapper.find(".grid-footer");
			if (!footer.length) return;

			// Remove old buttons
			footer.find(".custom-mr-print").remove();
			footer.find(".custom-mr-share").remove();

			// Find Download button
			const download_btn = footer.find("button:contains('Download')").last();
			if (!download_btn.length) return;

			// PRINT button
			const print_btn = $(`
				<button class="btn btn-default btn-sm custom-mr-print">
					Print
				</button>
			`);

			print_btn.on("click", () => {
				download_mr_items_pdf(frm);
			});

			// SHARE button
			const share_btn = $(`
				<button class="btn btn-default btn-sm custom-mr-share">
					Share
				</button>
			`);

			share_btn.on("click", () => {
				share_mr_items(frm);
			});

			// Insert buttons
			download_btn.before(share_btn);
			download_btn.before(print_btn);
		}, 300);
	},
	schedule_date(frm) {
		if (!frm.doc.schedule_date || !frm.doc.items) return;

		frm.doc.items.forEach((row) => {
			frappe.model.set_value(row.doctype, row.name, "schedule_date", frm.doc.schedule_date);
		});

		frm.fields_dict.items.grid.refresh();
	},
});

function download_mr_items_pdf(frm) {
	const print_format = "PR Print Format"; // 👈 change if MR has different format

	const url =
		`/printview` +
		`?doctype=${encodeURIComponent(frm.doctype)}` +
		`&name=${encodeURIComponent(frm.doc.name)}` +
		`&format=${encodeURIComponent(print_format)}` +
		`&no_letterhead=1` +
		`&trigger_print=1`;

	// Browser print → Save as PDF
	window.open(url);
}

function share_mr_items(frm) {
	const print_format = "PR Print Format";

	const pdf_url =
		`/api/method/frappe.utils.print_format.download_pdf` +
		`?doctype=${encodeURIComponent(frm.doctype)}` +
		`&name=${encodeURIComponent(frm.doc.name)}` +
		`&format=${encodeURIComponent(print_format)}` +
		`&no_letterhead=${encodeURIComponent(1)}`;

	const full_url = window.location.origin + pdf_url;

	fetch(full_url)
		.then((res) => {
			if (!res.ok) {
				throw new Error("PDF generation failed");
			}
			return res.blob();
		})
		.then((blob) => {
			const file = new File([blob], `${frm.doc.name}.pdf`, {
				type: "application/pdf",
			});

			if (navigator.canShare && navigator.canShare({ files: [file] })) {
				navigator.share({
					title: "Procurement Requisition PDF",
					text: "Please find attached PDF",
					files: [file],
				});
			} else {
				window.open(full_url);
			}
		})
		.catch((err) => {
			frappe.msgprint({
				title: __("Error"),
				message: __("Unable to generate PDF. Please try again."),
				indicator: "red",
			});
			console.error(err);
		});
}

// function download_mr_items_pdf(frm) {
// 	const grid = frm.fields_dict.items.grid;

// 	if (!grid || !grid.grid_rows.length) {
// 		frappe.msgprint("No items to print");
// 		return;
// 	}

// 	let columns_obj = grid.grid_rows[0].columns;
// 	let columns_arr = Object.values(columns_obj);

// 	let visible_columns = columns_arr
// 		.filter((col) => col.df && col.df.fieldname)
// 		.map((col) => ({
// 			label: col.df.label,
// 			fieldname: col.df.fieldname,
// 		}));

// 	let rows = frm.doc.items.map((row) => {
// 		return visible_columns.map((col) => row[col.fieldname] || "");
// 	});

// 	let html = `
// 		<h3>Procurement Requisition Items</h3>
// 		<table border="1" cellspacing="0" cellpadding="5" width="100%">
// 			<thead>
// 				<tr>
// 					${visible_columns.map((c) => `<th>${c.label}</th>`).join("")}
// 				</tr>
// 			</thead>
// 			<tbody>
// 				${rows
// 					.map(
// 						(r) => `
// 					<tr>
// 						${r.map((v) => `<td>${v}</td>`).join("")}
// 					</tr>
// 				`,
// 					)
// 					.join("")}
// 			</tbody>
// 		</table>
// 	`;

// 	frappe.call({
// 		method: "synoris.api.print_pdf.generate_items_pdf",
// 		args: {
// 			html: html,
// 			po_name: frm.doc.name, // reuse same api
// 		},
// 		callback(r) {
// 			if (r.message) {
// 				window.open(r.message);
// 			}
// 		},
// 	});
// }

// function share_mr_items(frm) {
// 	generate_pdf_and_get_url(frm, async (pdf_url) => {
// 		let full_url = window.location.origin + pdf_url;

// 		// Fetch file as blob
// 		const response = await fetch(full_url);
// 		const blob = await response.blob();

// 		const file = new File([blob], `${frm.doc.name}.pdf`, { type: "application/pdf" });

// 		// Check if browser supports file sharing
// 		if (navigator.canShare && navigator.canShare({ files: [file] })) {
// 			await navigator.share({
// 				title: "Procurement Requesition PDF",
// 				text: "Please find attached PDF",
// 				files: [file],
// 			});
// 		} else {
// 			frappe.msgprint("Your browser does not support file sharing. Downloading instead.");

// 			window.open(full_url);
// 		}
// 	});
// }

function generate_pdf_and_get_url(frm, callback) {
	// Reuse same logic as print
	const grid = frm.fields_dict.items.grid;

	let columns_obj = grid.grid_rows[0].columns;
	let columns_arr = Object.values(columns_obj);

	let visible_columns = columns_arr
		.filter((col) => col.df && col.df.fieldname)
		.map((col) => ({
			label: col.df.label,
			fieldname: col.df.fieldname,
		}));

	let rows = frm.doc.items.map((row) => {
		return visible_columns.map((col) => row[col.fieldname] || "");
	});

	let html = `
		<h3>Material Request Items</h3>
		<table border="1" cellspacing="0" cellpadding="5" width="100%">
			<thead>
				<tr>
					${visible_columns.map((c) => `<th>${c.label}</th>`).join("")}
				</tr>
			</thead>
			<tbody>
				${rows
					.map(
						(r) => `
					<tr>
						${r.map((v) => `<td>${v}</td>`).join("")}
					</tr>
				`,
					)
					.join("")}
			</tbody>
		</table>
	`;

	frappe.call({
		method: "synoris.api.print_pdf.generate_items_pdf",
		args: {
			html: html,
			po_name: frm.doc.name,
		},
		callback(r) {
			if (r.message) {
				callback(r.message);
			}
		},
	});
}

// CHILD TABLE EVENTS (TOTAL CALCULATION)
frappe.ui.form.on("Material Request Item", {
	qty(frm, cdt, cdn) {
		update_row_amount_and_total(frm, cdt, cdn);
	},
	rate(frm, cdt, cdn) {
		update_row_amount_and_total(frm, cdt, cdn);
	},
	items_remove(frm) {
		calculate_pr_total(frm);
	},
	items_add(frm, cdt, cdn) {
		if (frm.doc.schedule_date) {
			frappe.model.set_value(cdt, cdn, "schedule_date", frm.doc.schedule_date);
		}
	},
});

// TOTAL CALCULATION
function update_row_amount_and_total(frm, cdt, cdn) {
	const row = locals[cdt][cdn];
	row.amount = (row.qty || 0) * (row.rate || 0);
	frm.refresh_field("items");
	calculate_pr_total(frm);
}

function calculate_pr_total(frm) {
	let total = 0;
	(frm.doc.items || []).forEach((row) => {
		total += row.amount || 0;
	});

	frm.set_value("custom_total_amount", total);
	frm.set_value("custom_total_amount_in_words", total ? frappe.utils.money_in_words(total) : "");
}
