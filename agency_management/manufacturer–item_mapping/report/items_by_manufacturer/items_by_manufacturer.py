# Copyright (c) 2025, Ziya Fazal and contributors
# For license information, please see license.txt

# import frappe


import frappe

def execute(filters=None):
    columns = [
        {"label": "Manufacturer", "fieldname": "manufacturer", "fieldtype": "Link", "options": "Custom Manufacturer", "width": 350},
        {"label": "Item Code", "fieldname": "item_code", "fieldtype": "Link", "options": "Item", "width": 350},
        {"label": "Part Number", "fieldname": "part_number", "fieldtype": "Data", "width": 270},
        {"label": "GTIN", "fieldname": "gtin", "fieldtype": "Data", "width": 250}
    ]

    conditions = {}
    if filters and filters.get("manufacturer"):
        conditions["manufacturer"] = filters.get("manufacturer")

    data = frappe.get_all(
        "Custom Manufacturer Item",
        filters=conditions,
        fields=["manufacturer", "item_code", "part_number", "gtin"]
    )

    return columns, data
