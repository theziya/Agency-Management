frappe.listview_settings['Agency'] = {
    get_indicator: function (doc) {
        if (doc.is_active == 0) {
            return [__("Inactive"), "red", "is_active,=,0"];
        } else {
            return [__("Active"), "green", "is_active,=,1"];
        }
    }
};
