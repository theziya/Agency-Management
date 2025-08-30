// Copyright (c) 2025, Ziya Fazal and contributors
// For license information, please see license.txt

frappe.ui.form.on("Agency", {
	refresh(frm) {
        if (!frm.doc.__islocal && frm.doc.is_active) {
			frm.add_custom_button(__("Create Supplier"), () => {
				frappe.call({
                    method: "agency_management.agency_management.doctype.agency.agency.create_supplier_from_agency",
                    args: {
                        agency_name: frm.doc.name,
                        territory: frm.doc.territory
                    },
                    callback: function (r) {
                        if (r.message) {
                            frappe.set_route("Form", "Supplier", r.message);
                        }
                    }
                });                
			});
        }
    },
});

