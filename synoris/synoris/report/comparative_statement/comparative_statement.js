// Copyright (c) 2026, Mayank and contributors
// For license information, please see license.txt

frappe.query_reports["Comparative Statement"] = {
    filters: [
        {
            fieldname: "material_request",
            label: __("Material Request"),
            fieldtype: "Link",
            options: "Material Request",
            reqd: 1
        }
    ]
};

