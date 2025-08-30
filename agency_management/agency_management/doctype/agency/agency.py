# Copyright (c) 2025, Ziya Fazal and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document

class Agency(Document):
    def validate(self):
        if self.is_active == 0 and self.items:
            frappe.throw("Cannot deactivate Agency while items are linked.")

    
@frappe.whitelist()
def create_supplier_from_agency(agency_name, territory):
	"""Create Supplier from Agency"""
	if frappe.db.exists("Supplier", {"supplier_name": agency_name}):
		frappe.throw(f"Supplier already exists for {agency_name}")

	supplier = frappe.new_doc("Supplier")
	supplier.supplier_name = agency_name
	supplier.supplier_group = "Pharmaceutical"
	supplier.territory = territory
	supplier.insert(ignore_permissions=True)
	frappe.msgprint(f"Supplier {supplier.name} created successfully")
	return supplier.name	
