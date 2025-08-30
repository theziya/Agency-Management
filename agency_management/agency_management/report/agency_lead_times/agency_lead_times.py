# Copyright (c) 2025, Ziya Fazal and contributors
# For license information, please see license.txt

import frappe

def execute(filters=None):
    filters = filters or {}

    columns = [
        {"label": "Agency", "fieldname": "agency", "fieldtype": "Link", "options": "Agency", "width": 240},
        {"label": "Item", "fieldname": "item_code", "fieldtype": "Link", "options": "Item", "width": 240},
        {"label": "Min Order Qty", "fieldname": "min_order_qty", "fieldtype": "Float", "width": 240},
        {"label": "Lead Time (Days)", "fieldname": "lead_time_days", "fieldtype": "Int", "width": 240},
        {"label": "Agency Active?", "fieldname": "is_active", "fieldtype": "Check", "width": 250},
    ]

    conditions = []
    values = {}

    if filters.get("agency"):
        conditions.append("a.name = %(agency)s")
        values["agency"] = filters.get("agency")

    if filters.get("item_code"):
        conditions.append("ai.item_code = %(item_code)s")
        values["item_code"] = filters.get("item_code")

    condition_str = " AND ".join(conditions)
    if condition_str:
        condition_str = "WHERE " + condition_str

    data = frappe.db.sql(
        f"""
        SELECT
            a.name AS agency,
            ai.item_code,
            ai.min_order_qty,
            ai.lead_time_days,
            a.is_active
        FROM `tabAgency` a
        INNER JOIN `tabAgency Item` ai ON ai.parent = a.name
        {condition_str}
        ORDER BY a.name, ai.item_code
        """,
        values,
        as_dict=True,
    )

    return columns, data