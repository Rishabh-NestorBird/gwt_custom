import frappe


def run():
    create_workflow()
    create_notification()
    frappe.db.commit()


def create_workflow():
    if frappe.db.exists("Workflow", "Purchase Order Approval"):
        return

    for state in ("Draft", "Pending Approval", "Approved", "Rejected"):
        if not frappe.db.exists("Workflow State", state):
            frappe.get_doc({"doctype": "Workflow State", "workflow_state_name": state}).insert()

    for action in ("Submit for Approval", "Approve", "Reject"):
        if not frappe.db.exists("Workflow Action Master", action):
            frappe.get_doc({"doctype": "Workflow Action Master", "workflow_action_name": action}).insert()

    frappe.get_doc(
        {
            "doctype": "Workflow",
            "workflow_name": "Purchase Order Approval",
            "document_type": "Purchase Order",
            "workflow_state_field": "workflow_state",
            "is_active": 1,
            "send_email_alert": 0,
            "states": [
                {"state": "Draft", "doc_status": "0", "allow_edit": "Purchase User"},
                {"state": "Pending Approval", "doc_status": "0", "allow_edit": "Purchase Manager"},
                {"state": "Approved", "doc_status": "1", "allow_edit": "Purchase Manager"},
                {"state": "Rejected", "doc_status": "0", "allow_edit": "Purchase Manager"},
            ],
            "transitions": [
                {"state": "Draft", "action": "Submit for Approval", "next_state": "Pending Approval", "allowed": "Purchase User"},
                {"state": "Pending Approval", "action": "Approve", "next_state": "Approved", "allowed": "Purchase Manager"},
                {"state": "Pending Approval", "action": "Reject", "next_state": "Rejected", "allowed": "Purchase Manager"},
            ],
        }
    ).insert()


def create_notification():
    if frappe.db.exists("Notification", "Sales Invoice Submitted"):
        return

    frappe.get_doc(
        {
            "doctype": "Notification",
            "name": "Sales Invoice Submitted",
            "subject": "Sales Invoice {{ doc.name }} submitted",
            "document_type": "Sales Invoice",
            "event": "Submit",
            "channel": "System Notification",
            "enabled": 1,
            "message": "Invoice {{ doc.name }} for {{ doc.customer }}, total {{ doc.grand_total }}",
            "recipients": [{"receiver_by_role": "Accounts Manager"}],
        }
    ).insert()