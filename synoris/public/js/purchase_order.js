frappe.ui.form.on("Purchase Order", {
	refresh(frm) {
		setTimeout(() => {
			const grid = frm.fields_dict.items?.grid;
			if (!grid || !grid.wrapper) return;

			const footer = grid.wrapper.find(".grid-footer");
			if (!footer.length) return;

			// 🔥 ALWAYS remove existing custom button first
			footer.find(".custom-po-print").remove();

			const download_btn = footer.find("button:contains('Download')").last();
			if (!download_btn.length) return;

			const print_btn = $(`
				<button class="btn btn-default btn-sm custom-po-print">
					Print
				</button>
			`);

			print_btn.on("click", () => {
				download_items_pdf(frm);
			});

			download_btn.before(print_btn);
		}, 300);

		if (frm.doc.docstatus !== 1) return;

		frm.add_custom_button(
			__('Goods Receive Note'),
			() => {
				frappe.new_doc('Goods Receive Note', {
					purchase_order: frm.doc.name
				});
			},
			__('Create')
		);
	}
});



function download_items_pdf(frm) {
	const url = `/printview` +
		`?doctype=${encodeURIComponent(frm.doctype)}` +
		`&name=${encodeURIComponent(frm.doc.name)}` +
		`&format=${encodeURIComponent("PO Print Format")}` +
		`&no_letterhead=1` +
		`&trigger_print=1`;

	window.open(url);
}



// function download_items_pdf(frm) {

// 	const grid = frm.fields_dict.items.grid;

// 	if (!grid || !grid.grid_rows.length) {
// 		frappe.msgprint("No items found to print");
// 		return;
// 	}

// 	// 🔥 columns is object → convert to array
// 	let columns_obj = grid.grid_rows[0].columns;
// 	let columns_arr = Object.values(columns_obj);

// 	let visible_columns = columns_arr
// 		.filter(col => col.df && col.df.fieldname)
// 		.map(col => ({
// 			label: col.df.label,
// 			fieldname: col.df.fieldname
// 		}));

// 	if (!visible_columns.length) {
// 		frappe.msgprint("No visible columns found");
// 		return;
// 	}

// 	// Prepare rows
// 	let rows = frm.doc.items.map(row => {
// 		return visible_columns.map(col => row[col.fieldname] || "");
// 	});

// 	// Build HTML
// 	let html = `
// 		<h3>Purchase Order Items</h3>
// 		<table border="1" cellspacing="0" cellpadding="5" width="100%">
// 			<thead>
// 				<tr>
// 					${visible_columns.map(c => `<th>${c.label}</th>`).join("")}
// 				</tr>
// 			</thead>
// 			<tbody>
// 				${rows.map(r => `
// 					<tr>
// 						${r.map(v => `<td>${v}</td>`).join("")}
// 					</tr>
// 				`).join("")}
// 			</tbody>
// 		</table>
// 	`;

// 	frappe.call({
// 		method: "synoris.api.print_pdf.generate_items_pdf",
// 		args: {
// 			html: html,
// 			po_name: frm.doc.name
// 		},
// 		callback(r) {
// 			if (r.message) {
// 				window.open(r.message);
// 			}
// 		}
// 	});
// }



