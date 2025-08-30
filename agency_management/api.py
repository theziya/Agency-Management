import frappe
from frappe import _

@frappe.whitelist()
def get_manufacturer_mappings(item_code: str):
    """Return all manufacturer mappings for a given item_code"""
    mappings = frappe.get_all(
        "Custom Manufacturer Item",
        filters={"item_code": item_code},
        fields=["manufacturer", "item_code", "part_number", "gtin"],
    )
    return mappings
