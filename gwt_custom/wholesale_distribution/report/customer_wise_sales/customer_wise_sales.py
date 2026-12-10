import frappe


def execute(filters=None):
    filters = filters or {}
    columns = [
        {"label": "Customer", "fieldname": "customer", "fieldtype": "Link", "options": "Customer", "width": 220},
        {"label": "Invoices", "fieldname": "invoice_count", "fieldtype": "Int", "width": 90},
        {"label": "Net Sales", "fieldname": "net_total", "fieldtype": "Currency", "width": 140},
        {"label": "Grand Total", "fieldname": "grand_total", "fieldtype": "Currency", "width": 140},
        {"label": "Outstanding", "fieldname": "outstanding", "fieldtype": "Currency", "width": 140},
    ]

    conditions = "docstatus = 1"
    if filters.get("company"):
        conditions += " AND company = %(company)s"
    if filters.get("from_date"):
        conditions += " AND posting_date >= %(from_date)s"
    if filters.get("to_date"):
        conditions += " AND posting_date <= %(to_date)s"

    data = frappe.db.sql(
        f"""
        SELECT customer,
               COUNT(name) AS invoice_count,
               SUM(base_net_total) AS net_total,
               SUM(base_grand_total) AS grand_total,
               SUM(outstanding_amount) AS outstanding
        FROM `tabSales Invoice`
        WHERE {conditions}
        GROUP BY customer
        ORDER BY grand_total DESC
        """,
        filters,
        as_dict=True,
    )
    return columns, data