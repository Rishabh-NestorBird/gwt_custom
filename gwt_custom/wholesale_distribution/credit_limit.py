import frappe
from frappe import _
from frappe.utils import flt
from erpnext.selling.doctype.customer.customer import (
    get_credit_limit,
    get_customer_outstanding,
)


def check_credit_limit(doc, method=None):
    """Block Sales Order submit if customer exceeds credit limit."""
    limit = flt(get_credit_limit(doc.customer, doc.company))
    if not limit:
        return

    outstanding = flt(get_customer_outstanding(doc.customer, doc.company))
    total = outstanding + flt(doc.base_grand_total)

    if total > limit:
        frappe.throw(
            _("Credit limit exceeded for {0}. Limit: {1}, Outstanding + this order: {2}").format(
                doc.customer,
                frappe.format_value(limit, {"fieldtype": "Currency"}),
                frappe.format_value(total, {"fieldtype": "Currency"}),
            ),
            title=_("Credit Limit Exceeded"),
        )