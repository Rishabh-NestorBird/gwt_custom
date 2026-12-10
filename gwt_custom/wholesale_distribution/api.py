import frappe
from frappe import _
from frappe.utils import flt


@frappe.whitelist()
def get_stock_status(item_code):
    """Total stock vs minimum level."""
    if not item_code:
        frappe.throw(_("Item Code required"))
    if not frappe.has_permission("Item", "read", item_code):
        frappe.throw(_("Not permitted"), frappe.PermissionError)

    min_level = flt(frappe.db.get_value("Item", item_code, "custom_minimum_stock_level"))
    total_qty = flt(
        frappe.db.sql("SELECT COALESCE(SUM(actual_qty), 0) FROM `tabBin` WHERE item_code = %s", item_code)[0][0]
    )
    return {
        "item_code": item_code,
        "current_stock": total_qty,
        "minimum_stock_level": min_level,
        "shortage": max(min_level - total_qty, 0),
        "status": "Low Stock" if (min_level and total_qty < min_level) else "OK",
    }


@frappe.whitelist()
def get_low_stock_items():
    """Items whose stock is below minimum level."""
    items = frappe.get_all(
        "Item",
        filters={"disabled": 0, "custom_minimum_stock_level": [">", 0]},
        fields=["name", "item_name", "custom_minimum_stock_level"],
    )
    result = []
    for item in items:
        qty = flt(
            frappe.db.sql("SELECT COALESCE(SUM(actual_qty), 0) FROM `tabBin` WHERE item_code = %s", item.name)[0][0]
        )
        if qty < flt(item.custom_minimum_stock_level):
            result.append(
                {
                    "item_code": item.name,
                    "item_name": item.item_name,
                    "current_stock": qty,
                    "minimum_stock_level": item.custom_minimum_stock_level,
                }
            )
    return result


@frappe.whitelist()
def get_item_stock_by_warehouse(item_code):
    """Warehouse-wise stock availability for an item."""
    if not frappe.has_permission("Item", "read", item_code):
        frappe.throw(_("Not permitted"), frappe.PermissionError)

    return frappe.get_all(
        "Bin",
        filters={"item_code": item_code},
        fields=["warehouse", "actual_qty", "reserved_qty", "projected_qty"],
        order_by="warehouse",
    )