# Load OAuth monkey patch on app load
# import synoris.patches.google_oauth_patch

app_name = "synoris"
app_title = "synoris"
app_publisher = "Mayank"
app_description = "Custom changes"
app_email = "mayank.nandwani@synoris.co.in"
app_license = "mit"
extend_bootinfo = "synoris.boot.extend_bootinfo"

# website_context = {
#     "favicon": "/assets/synoris/images/favicon.ico",
#     "splash_image": "/assets/synoris/images/image_5.png",
#     "login_logo": "/assets/synoris/images/image_5.png",
# }
app_logo = "/assets/synoris/images/app_logo.png"

override_doctype_class = {
    "Material Request": "synoris.custom.procurement.custom_pr.CustomMaterialRequest",
    # "Purchase Order": "synoris.custom.procurement.custom_po.CustomPurchaseOrder",
    "Item": "synoris.custom.item.customize_item.CustomizeItem",
    "Supplier": "synoris.custom.supplier.custom_suppliers.CustomSupplier"
}

doctype_js = {
    "Item": "public/js/item.js",
    "Material Request": "public/js/material_request.js",
    "Delivery Note": "public/js/delivery_note.js",
    "Procurement Requisition": "public/js/procurement_requisition.js",
    "Purchase Order": "public/js/purchase_order.js",
    "Supplier": "public/js/custom_supplier.js",
    "Supplier Quotation": "public/js/supplier_quotation.js",
}

doc_events = {
	"Purchase Order": {
		"validate": [
			"synoris.validations.purchase_order.validate_pr_amount",
			"synoris.overrides.purchase_order.set_purchase_order",
		],
       "on_update": "synoris.api.po_util.po_on_update",
        "on_submit": "synoris.api.po_util.po_on_submit",
	},
	"Supplier Quotation": {
		"before_validate": [
			"synoris.overrides.supplier_quotation.set_material_request",
		],
		"on_update": "synoris.events.supplier_quotation.on_update",
		"on_submit": "synoris.events.supplier_quotation.on_update",
	},

	"Material Request": {
		"before_insert": "synoris.api.pr_validation.validate_pr_item_types",
		"on_submit": "synoris.services.whatsapp_triggers.pr_created",
		"on_update": "synoris.events.material_request.on_update",
	},
	"Item": {
		"after_insert": "synoris.api.item_events.update_buying_price",
		"on_update": "synoris.api.item_events.update_buying_price"
	}
}
override_whitelisted_methods = {
    "frappe.core.doctype.user.user.reset_password": "synoris.overrides.password_reset.custom_reset_password",
}


app_include_js = [
    "/assets/synoris/js/quick_entry_item.js",
    "/assets/synoris/js/workspace_dashboard_permissions.js",
]
app_include_css = "/assets/synoris/css/workspace_dashboard_permissions.css"


# Apps
# ------------------

# required_apps = []

# Each item in the list will be shown as an app in the apps page
# add_to_apps_screen = [
# 	{
# 		"name": "synoris",
# 		"logo": "/assets/synoris/logo.png",
# 		"title": "ANU",
# 		"route": "/synoris",
# 		"has_permission": "synoris.api.permission.has_app_permission"
# 	}
# ]

# Includes in <head>
# ------------------

# include js, css files in header of desk.html
# app_include_js = "/assets/synoris/js/synoris.js"

# include js, css files in header of web template
# web_include_css = "/assets/synoris/css/synoris.css"
# web_include_js = "/assets/synoris/js/synoris.js"

# include custom scss in every website theme (without file extension ".scss")
# website_theme_scss = "synoris/public/scss/website"

# include js, css files in header of web form
# webform_include_js = {"doctype": "public/js/doctype.js"}
# webform_include_css = {"doctype": "public/css/doctype.css"}

# include js in page
# page_js = {"page" : "public/js/file.js"}

# include js in doctype views
# doctype_js = {"doctype" : "public/js/doctype.js"}
# doctype_list_js = {"doctype" : "public/js/doctype_list.js"}
# doctype_tree_js = {"doctype" : "public/js/doctype_tree.js"}
# doctype_calendar_js = {"doctype" : "public/js/doctype_calendar.js"}

# Svg Icons
# ------------------
# include app icons in desk
# app_include_icons = "synoris/public/icons.svg"

# Home Pages
# ----------

# application home page (will override Website Settings)
# home_page = "login"

# website user home page (by Role)
# role_home_page = {
# 	"Role": "home_page"
# }

# Generators
# ----------

# automatically create page for each record of this doctype
# website_generators = ["Web Page"]

# Jinja
# ----------

# add methods and filters to jinja environment
# jinja = {
# 	"methods": "synoris.utils.jinja_methods",
# 	"filters": "synoris.utils.jinja_filters"
# }

# Installation
# ------------

# before_install = "synoris.install.before_install"
# after_install = "synoris.install.after_install"

# Uninstallation
# ------------

# before_uninstall = "synoris.uninstall.before_uninstall"
# after_uninstall = "synoris.uninstall.after_uninstall"

# Integration Setup
# ------------------
# To set up dependencies/integrations with other apps
# Name of the app being installed is passed as an argument

# before_app_install = "synoris.utils.before_app_install"
# after_app_install = "synoris.utils.after_app_install"

# Integration Cleanup
# -------------------
# To clean up dependencies/integrations with other apps
# Name of the app being uninstalled is passed as an argument

# before_app_uninstall = "synoris.utils.before_app_uninstall"
# after_app_uninstall = "synoris.utils.after_app_uninstall"

# Desk Notifications
# ------------------
# See frappe.core.notifications.get_notification_config

# notification_config = "synoris.notifications.get_notification_config"

# Permissions
# -----------
# Permissions evaluated in scripted ways

# permission_query_conditions = {
# 	"Event": "frappe.desk.doctype.event.event.get_permission_query_conditions",
# }
#
# has_permission = {
# 	"Event": "frappe.desk.doctype.event.event.has_permission",
# }

# DocType Class
# ---------------
# Override standard doctype classes

# override_doctype_class = {
# 	"ToDo": "custom_app.overrides.CustomToDo"
# }

# Document Events
# ---------------
# Hook on document methods and events

# doc_events = {
# 	"*": {
# 		"on_update": "method",
# 		"on_cancel": "method",
# 		"on_trash": "method"
# 	}
# }

# Scheduled Tasks
# ---------------

# scheduler_events = {
# 	"all": [
# 		"synoris.tasks.all"
# 	],
# 	"daily": [
# 		"synoris.tasks.daily"
# 	],
# 	"hourly": [
# 		"synoris.tasks.hourly"
# 	],
# 	"weekly": [
# 		"synoris.tasks.weekly"
# 	],
# 	"monthly": [
# 		"synoris.tasks.monthly"
# 	],
# }

# Testing
# -------

# before_tests = "synoris.install.before_tests"

# Overriding Methods
# ------------------------------
#
# override_whitelisted_methods = {
# 	"frappe.desk.doctype.event.event.get_events": "synoris.event.get_events"
# }
#
# each overriding function accepts a `data` argument;
# generated from the base implementation of the doctype dashboard,
# along with any modifications made in other Frappe apps
# override_doctype_dashboards = {
# 	"Task": "synoris.task.get_dashboard_data"
# }

# exempt linked doctypes from being automatically cancelled
#
# auto_cancel_exempted_doctypes = ["Auto Repeat"]

# Ignore links to specified DocTypes when deleting documents
# -----------------------------------------------------------

# ignore_links_on_delete = ["Communication", "ToDo"]

# Request Events
# ----------------
# before_request = ["synoris.utils.before_request"]
# after_request = ["synoris.utils.after_request"]

# Job Events
# ----------
# before_job = ["synoris.utils.before_job"]
# after_job = ["synoris.utils.after_job"]

# User Data Protection
# --------------------

# user_data_fields = [
# 	{
# 		"doctype": "{doctype_1}",
# 		"filter_by": "{filter_by}",
# 		"redact_fields": ["{field_1}", "{field_2}"],
# 		"partial": 1,
# 	},
# 	{
# 		"doctype": "{doctype_2}",
# 		"filter_by": "{filter_by}",
# 		"partial": 1,
# 	},
# 	{
# 		"doctype": "{doctype_3}",
# 		"strict": False,
# 	},
# 	{
# 		"doctype": "{doctype_4}"
# 	}
# ]

# Authentication and authorization
# --------------------------------

# auth_hooks = [
# 	"synoris.auth.validate"
# ]

# Automatically update python controller files with type annotations for this app.
# export_python_type_annotations = True

# default_log_clearing_doctypes = {
# 	"Logging DocType Name": 30  # days to retain logs
# }

# Translation
# ------------
# List of apps whose translatable strings should be excluded from this app's translations.
# ignore_translatable_strings_from = []
fixtures = [
    # 1️⃣ ROLES (FIRST)
    {
        "doctype": "Role",
        "filters": [
            ["name", "in", [
                "New",
                "Procurement",
                "HOD",
                "CFAO",
                "Provost",
                "Super Admin",
                "Admin",
                "Project Head",
                "Committee Member",
                "Inventory Manager",
                "PR Creator",
            ]]
        ]
    },

    # 2️⃣ WORKFLOW STATES (SECOND – ALL STATES)
    {
        "doctype": "Workflow State",
        "filters": [
            ["name", "in", [
                "Draft",
                "Processing",
                "PO Submitted",
                "Pending",
                "Pending Procurement",
                "Pending HOD Approval",
                "Pending CFAO Approval",
                "Pending Provost Approval",
                "CFAO Approved",
                "Provost Approved",
                "Approved",
                "Returned",
                "Rejected",
                "Rejected by HOD",
                "Rejected by CFAO",
                "Rejected by Provost",
                "Completed",
                "Cancelled",
                "Rejected by Admin",
                "Pending Admin Approval"
            ]]
        ]
    },

    # 3️⃣ WORKFLOW ACTION MASTER (ONLY ONE)
    {
        "doctype": "Workflow Action Master",
        "filters": [
            ["name", "=", "Workflow Action Master"]
        ]
    },

    # 4️⃣ WORKFLOW ACTIONS
    {
        "doctype": "Workflow Action"
    },

    # 5️⃣ WORKFLOWS (LAST)
    {
        "doctype": "Workflow",
        "filters": [
            ["name", "in", [
                "Procurement Requisition Approval",
                "Supplier Quotation Approval",
                "PO Workflow",
                "DO workflow",
                "Comparative Statement Approval"
            ]]
        ]
    },
    {
        "doctype": "Custom Field",
        "filters": {
            "dt": ["in", [
                "Item",
                "Supplier",
                "Material Request",
                "Material Request Item",
                "Purchase Order",
                "Supplier Quotation",
                "Supplier Quotation Item",
                "Purchase Receipt Item",
                "Material Request",
                "Delivery Note"
            ]]
        }
    },
    {
    "doctype": "Workflow Action Master",
    "filters": {
        "name": ["in", [
            "Approve",
            "Reject",
            "Send for Approval",
            "Send for CFAO Approval",
            "Forward to Provost",
            "Resubmit",
            "Review",
            "Cancel",
            "Submit"
            ]]
        }
    },
    {
        "doctype": "Document Naming Rule",
        "filters": {
            "document_type": ["in", [
            "Purchase Order", 
            "Delivery Note",
            "Material Request",
            "Item"
            ]]
        }
    },
    {
        "doctype": "Number Card",
        "filters": {
            "label": ["in", [
                "PR Pending Approvals",
                "Rejected PRs"
            ]]
        }
    },
    {
        "doctype": "Workspace",
        "filters": [
            [
                "name",
                "in",
                [
                    "Home",  
                    "Buying",
                    "Stock",
                    "Users",
                ]
            ]
        ]
    },
    {
        "doctype": "Desktop Icon",
        "filters": {
            "module_name": "Buying",
            "label": ["in", ["Quotation"]]
        }
    },
    {
        "doctype": "UOM",
        "filters": {
            "uom_name": ["in", ["JOB"]]
        }
    },
    {
        "doctype": "Translation",
        "filters": {
            "source_text": ["=", "Material Request"]
        }
    },
    {
        "doctype": "Property Setter",
        "filters": [
            ["doc_type", "in", [
                "Material Request",
                "Material Request Item",
                "Purchase Order",
                "Delivery Note",
                "Item",
                "Supplier",
                "Supplier Quotation",
                "Delivery Note",
                "Purchase Order Item",
                "Material Request Item",
                "Supplier Quotation Item",
                "Purchase Receipt Item",
                "Delivery Note Item"
            ]]
        ]
    },
    {
        "dt": "Print Format",
        "filters": [
            ["doc_type", "=", "Material Request"],
        ]
    },
    {
        "dt": "Print Format",
        "filters": [
            ["name", "in", [
                "PR Print Format",
            ]]
        ]
    },
    {
        "doctype": "Website Settings"
    },
    {
        "doctype": "Email Template",
        "filters": [
            ["name", "in", [
                "Account Activation Email", 
                "Password Reset Template"
            ]]
        ]
    },
    {
        "doctype": "Client Script",
        "filters": [
            ["module", "=", "synoris"]
        ]
    },
    {
        "dt": "Buying Settings"
    },
    {
        "doctype": "Custom DocPerm",
        "filters": {
            "parent": ["in", [
                "Item",
                "Supplier",
                "Material Request",
                "Supplier Quotation",
                "Purchase Order",
                "Delivery Note",
                "Goods Receive Note",
                "Payment Entry",
                "Warehouse",
                "Report",
                "Company",
                "Purchase Taxes and Charges Template",
                "Tax Category",
                "Tax Rule",
                "Item Tax Template",
                "Bank",
                "Address",
                "Currency",
                "Account",
            ]]
        }
    }
]
