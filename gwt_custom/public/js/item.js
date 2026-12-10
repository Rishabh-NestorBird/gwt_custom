frappe.ui.form.on("Item", {
    refresh(frm) {
        if (frm.is_new() || !frm.doc.is_stock_item) return;
        if (!flt(frm.doc.custom_minimum_stock_level)) return;

        frappe.call({
            method: "gwt_custom.wholesale_distribution.api.get_stock_status",
            args: { item_code: frm.doc.name },
            callback(r) {
                const d = r.message;
                if (d && d.status === "Low Stock") {
                    frm.dashboard.set_headline_alert(
                        __("Low stock: {0} available, minimum level is {1}", [d.current_stock, d.minimum_stock_level]),
                        "red"
                    );
                    frappe.msgprint({
                        title: __("Low Stock Warning"),
                        message: __("Stock ({0}) is below the minimum level ({1}). Shortage: {2}",
                            [d.current_stock, d.minimum_stock_level, d.shortage]),
                        indicator: "orange",
                    });
                }
            },
        });
    },
});