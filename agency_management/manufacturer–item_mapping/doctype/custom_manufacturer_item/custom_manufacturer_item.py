# Copyright (c) 2025, Ziya Fazal and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document


class CustomManufacturerItem(Document):
	def validate(self):
		manufacturer = frappe.db.get_value("Custom Manufacturer", self.manufacturer, "is_blocked")
		if manufacturer and manufacturer == 1:
			frappe.throw(f"Cannot add items for blocked Manufacturer: {self.manufacturer}")

		if not self.part_number:
			self.part_number = self.item_code
			
		exists = frappe.db.exists(
			"Custom Manufacturer Item",
			{
				"manufacturer": self.manufacturer,
				"item_code": self.item_code,
				"name": ["!=", self.name],
			},
		)
		if exists:
			frappe.throw(f"Mapping already exists for Manufacturer {self.manufacturer} and Item {self.item_code}")
	