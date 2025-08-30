// Copyright (c) 2025, Ziya Fazal and contributors
// For license information, please see license.txt

frappe.query_reports["Agency Lead Times"] = {
	"filters": [
        {
            "fieldname": "agency",
            "label": "Agency",
            "fieldtype": "Link",
            "options": "Agency",
        },
        {
            "fieldname": "item_code",
            "label": "Item",
            "fieldtype": "Link",
            "options": "Item",
        }
    ]
};