frappe.ui.form.on("Comparative Statement", {
	refresh(frm) {
		if (!frm.doc.procurement_requisition) return;

		const field = frm.get_field("comparison_table");
		if (!field) return;

		field.html("<p class='text-muted'>Loading comparison…</p>");

		frappe.call({
			method: "synoris.services.comparative_statement.get_comparative_statement",
			args: {
				pr_name: frm.doc.procurement_requisition,
			},
			callback(r) {
				if (!r.message || !r.message.valid) {
					field.html(
						`<p class="text-muted">
			${r.message?.message || "No Supplier Quotations added yet"}
		</p>`,
					);
					return;
				}

				field.html(build_comparative_table(r.message));
			},
		});
	},
});

/* BUILD COMPARATIVE TABLE*/
function build_comparative_table(data) {
	const suppliers = data.suppliers || [];
	const items = data.items || [];
	const quotationItems = data.quotation_items || {};
	const preferredVendor = data.preferred_vendor;

	const format = (v) => frappe.format(v || 0, { fieldtype: "Currency" });

	// Find preferred supplier index
	const preferredIndex = suppliers.findIndex((s) => s.supplier === preferredVendor);

	// Map quotation items → supplier → item_code
	const quoteMap = {};
	suppliers.forEach((s) => {
		quoteMap[s.name] = {};
		(quotationItems[s.name] || []).forEach((q) => {
			quoteMap[s.name][q.item_code] = q;
		});
	});

	let html = `
<style>
	.comparison-wrapper {
		width: 100%;
		margin-top: 10px;
	}

	.comparison-scroll {
		width: 100%;
		overflow-x: auto;
	}

	.comparison-table {
		min-width: 1200px;
		border-collapse: collapse;
		border: 2px solid #000;
	}

	.comparison-table th,
	.comparison-table td {
		border: 1px solid #000;
		padding: 6px 8px;
		font-size: 13px;
		white-space: nowrap;
	}

	.comparison-table thead th {
		background: #f7f7f7;
		text-align: center;
		font-weight: 600;
	}

	.preferred {
		background-color: #e6f4ea !important;
		border-color: #4caf50 !important;
	}

	.preferred-header {
		background-color: #c8e6c9 !important;
		font-weight: 700;
	}

	.grand-total {
		background: #f1f1f1;
		font-weight: 700;
	}

	.text-right { text-align: right; }
	.text-center { text-align: center; }
</style>

<div class="comparison-wrapper">
<div class="comparison-scroll">
<table class="comparison-table">
<thead>
<tr>
	<th rowspan="2">Sr</th>
	<th rowspan="2">Description</th>
	<th rowspan="2">Qty</th>
	<th rowspan="2">Unit</th>
`;

	// Supplier headers
	suppliers.forEach((s, idx) => {
		const cls = idx === preferredIndex ? "preferred-header" : "";
		html += `<th colspan="4" class="${cls}">
			${frappe.utils.escape_html(s.supplier)}
			${idx === preferredIndex ? " " : ""}
		</th>`;
	});

	html += `</tr><tr>`;

	suppliers.forEach((_, idx) => {
		const cls = idx === preferredIndex ? "preferred" : "";
		html += `
			<th class="${cls}">Make</th>
			<th class="${cls}">Rate</th>
			<th class="${cls}">GST %</th>
			<th class="${cls}">Amount</th>
		`;
	});

	html += `</tr></thead><tbody>`;

	const totals = {};
	suppliers.forEach((s) => (totals[s.name] = 0));

	items.forEach((item, rowIdx) => {
		html += `
	<tr>
		<td class="text-center">${rowIdx + 1}</td>
		<td>${item.item_name}</td>
		<td class="text-center">${item.qty}</td>
		<td class="text-center">${item.uom}</td>
	`;

		suppliers.forEach((s, idx) => {
			const q = quoteMap[s.name][item.item_code];
			const gst = s.gst_percent || 0;
			const cls = idx === preferredIndex ? "preferred" : "";

			let finalAmount = 0;
			if (q) {
				finalAmount = q.amount + (q.amount * gst) / 100;
				totals[s.name] += finalAmount;
			}

			html += `
				<td class="${cls}">${q?.custom_supplier_brand || ""}</td>
				<td class="text-right ${cls}">${q ? format(q.rate) : ""}</td>
				<td class="text-center ${cls}">${gst}%</td>
				<td class="text-right ${cls}">${q ? format(finalAmount) : ""}</td>
			`;
		});

		html += `</tr>`;
	});

	// Total row
	html += `<tr class="grand-total"><td colspan="4">Total</td>`;

	suppliers.forEach((s, idx) => {
		const cls = idx === preferredIndex ? "preferred-header" : "";
		html += `<td colspan="4" class="text-right ${cls}">
			${format(totals[s.name])}
		</td>`;
	});

	html += `</tr></tbody></table></div></div>`;

	return html;
}
