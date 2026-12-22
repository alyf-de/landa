app_name = "landa"
app_title = "LANDA"
app_publisher = "ALYF GmbH"
app_description = "Datenmanagementsystem des Landesverband Sächsischer Angler e. V."
app_icon = "octicon octicon-file-directory"
app_color = "grey"
app_email = "hallo@alyf.de"
app_license = "GPLv3"

add_to_apps_screen = [
	{
		"name": "landa",
		"logo": "/assets/landa/image/icon.png",
		"title": "LANDA",
		"route": "/app",
	}
]

fixtures = [
	"Navbar Settings",
	"Website Settings",
	"Contact Us Settings",
	"About Us Settings",
	"Global Search Settings",
	"Module Profile",
	{"dt": "Role", "filters": [["name", "like", "%LANDA%"]]},
	"Fishing Area",
	"Item Variant Settings",
	"Translation",
	{
		"doctype": "Letter Head",
		"filters": {"name": ["in", "Extended Information in Footer"]},
	},
	"Salutation",
	"Gender",
	{"dt": "Note", "filters": {"name": "Datenschutz Hinweise"}},
	"Workflow State",
	"Workflow Action Master",
	"Workflow",
	{"dt": "UOM", "filters": {"name": "Anzahl"}},
]

boot_session = "landa.startup.boot.boot_session"

# DocTypes to be created once, after installation of this app
#
# Used for records that cannot be a fixture because they will be modified later.
# (Being fixtures would overwrite the data on every migrate.)
#
# ATTENTION: Below records cannot contain a "name" attribute as this will cause
# a validation error in frappe.
#
# Used in `landa.install.create_records_from_hooks`
landa_create_after_install = [
	{
		# Cannot be a fixture because it would overwrite Item Attribute Values
		# on every migrate
		"doctype": "Item Attribute",
		"attribute_name": "Erlaubnisscheinart",
	},
	{
		# Cannot be a fixture because it would accounts on every migrate
		"doctype": "Mode of Payment",
		"enabled": 1,
		"mode_of_payment": "Bar",
		"type": "Cash",
	},
	{
		# Cannot be a fixture because it would accounts on every migrate
		"doctype": "Mode of Payment",
		"enabled": 1,
		"mode_of_payment": "Bank\u00fcberweisung",
		"type": "Bank",
	},
	{
		"attribute_name": "G\u00fcltigkeitsjahr",
		"doctype": "Item Attribute",
		"from_range": 2021.0,
		"increment": 1.0,
		"numeric_values": 1,
		"to_range": 2030.0,
	},
	{
		"attribute_name": "Beitragsart",
		"doctype": "Item Attribute",
		"item_attribute_values": [
			{
				"abbr": "V",
				"attribute_value": "Vollzahler",
			},
			{
				"abbr": "F",
				"attribute_value": "F\u00f6rdermitglied",
			},
			{
				"abbr": "J",
				"attribute_value": "Jugend",
			},
			{
				"abbr": "A",
				"attribute_value": "Austauschmarke",
			},
		],
		"numeric_values": 0,
	},
	{
		"attribute_name": "Bundesland",
		"doctype": "Item Attribute",
		"item_attribute_values": [
			{
				"abbr": "SNA",
				"attribute_value": "Sachsen-Anhalt",
			},
			{
				"abbr": "BB",
				"attribute_value": "Brandenburg",
			},
			{
				"abbr": "TH",
				"attribute_value": "Th\u00fcringen",
			},
			{
				"abbr": "BE",
				"attribute_value": "Berlin",
			},
			{
				"abbr": "MV",
				"attribute_value": "Mecklenburg-Vorpommern",
			},
		],
		"numeric_values": 0,
	},
]

# Used in `landa.install.disable_modes_of_payment`
disable_modes_of_payment = [
	"Wire Transfer",
	"Cash",
	"Bank Draft",
	"Credit Card",
	"Cheque",
]

landa_add_to_session_defaults = ["Organization", "Customer", "Price List"]

on_session_creation = "landa.overrides.set_user_defaults"

welcome_email = "landa.utils.welcome_email"

# treeviews = "Organization"

# Includes in <head>
# ------------------

# include js, css files in header of desk.html
app_include_js = "landa.bundle.js"
app_include_css = "landa.bundle.css"


# include js, css files in header of web template
# web_include_css = "/assets/landa/css/landa.css"
# web_include_js = "/assets/landa/js/landa.js"

# include custom scss in every website theme (without file extension ".scss")
# website_theme_scss = "landa/public/scss/website"

# include js, css files in header of web form
# webform_include_js = {"doctype": "public/js/doctype.js"}
# webform_include_css = {"doctype": "public/css/doctype.css"}

# include js in page
# page_js = {"page" : "public/js/file.js"}

# include js in doctype views
doctype_js = {
	"Delivery Note": "landa_stock/delivery_note/delivery_note.js",
	"Sales Order": "landa_sales/sales_order/sales_order.js",
	"Sales Invoice": "landa_sales/sales_invoice/sales_invoice.js",
	"Item": "landa_stock/item/item.js",
	"Payment Entry": "landa_sales/payment_entry/payment_entry.js",
	"Address": "address_and_contact.js",
	"Contact": "address_and_contact.js",
	"User": "organization_management/user/user.js",
	"Customer": "landa_sales/customer/customer.js",
	"Payment Reconciliation": "landa_sales/payment_reconciliation/payment_reconciliation.js",
	"Data Import": "scripts/data_import.js",
}
doctype_list_js = {
	"Report": "scripts/report_list.js",
	"User": "organization_management/user/user_list.js",
	"Sales Invoice": "landa_sales/sales_invoice/sales_invoice_list.js",
	"Sales Order": "landa_sales/sales_order/sales_order_list.js",
	"Delivery Note": "landa_stock/delivery_note/delivery_note_list.js",
}
# doctype_tree_js = {"doctype" : "public/js/doctype_tree.js"}
# doctype_calendar_js = {"doctype" : "public/js/doctype_calendar.js"}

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

# Installation
# ------------

# before_install = "landa.install.before_install"
after_install = "landa.install.after_install"
before_uninstall = "landa.uninstall.before_uninstall"
after_migrate = "landa.migrate.after_migrate"

# Desk Notifications
# ------------------
# See frappe.core.notifications.get_notification_config

# notification_config = "landa.notifications.get_notification_config"

# Permissions
# -----------
# Permissions evaluated in scripted ways

permission_query_conditions = {
	"Report": "landa.permissions.report_query",
	"Tag": "landa.organization_management.tag.tag.get_permission_query_conditions",
}

has_permission = {
	"Tag": "landa.organization_management.tag.tag.has_permission",
}

# DocType Class
# ---------------
# Override standard doctype classes

override_doctype_class = {
	"Data Import": "landa.overrides.data_import.LandaDataImport",
	"E Invoice Import": "landa.overrides.eu_einvoice.e_invoice_import.LandaEInvoiceImport",
}

# Document Events
# ---------------
# Hook on document methods and events

doc_events = {
	"Delivery Note": {
		"on_submit": "landa.landa_stock.delivery_note.delivery_note.on_submit",
		"before_validate": "landa.landa_stock.delivery_note.delivery_note.before_validate",
		"validate": "landa.landa_stock.delivery_note.delivery_note.validate",
		"autoname": "landa.landa_stock.delivery_note.delivery_note.autoname",
	},
	"Dunning": {
		"autoname": "landa.landa_sales.dunning.dunning.autoname",
	},
	"Item": {
		"before_validate": "landa.landa_stock.item.item.before_validate",
		"before_insert": "landa.landa_stock.item.item.before_insert",
		"autoname": "landa.landa_stock.item.item.autoname",
	},
	"Item Price": {
		"before_validate": "landa.landa_sales.item_price.item_price.before_validate",
		"validate": "landa.landa_sales.item_price.item_price.validate",
	},
	"Sales Order": {
		"before_validate": [
			"landa.permissions.check_stored_document",
			"landa.landa_sales.sales_order.sales_order.before_validate",
		],
		"validate": "landa.landa_sales.sales_order.sales_order.validate",
		"autoname": "landa.landa_sales.sales_order.sales_order.autoname",
	},
	"Sales Invoice": {
		"before_validate": "landa.landa_sales.sales_invoice.sales_invoice.before_validate",
		"validate": "landa.landa_sales.sales_invoice.sales_invoice.validate",
		"autoname": "landa.landa_sales.sales_invoice.sales_invoice.autoname",
		"on_submit": "landa.landa_sales.sales_invoice.sales_invoice.on_submit",
	},
	"Payment Entry": {
		"before_validate": "landa.landa_sales.payment_entry.pament_entry.before_validate",
		"validate": "landa.landa_sales.payment_entry.pament_entry.validate",
		"autoname": "landa.landa_sales.payment_entry.pament_entry.autoname",
	},
	"Address": {
		"before_validate": [
			"landa.permissions.check_stored_document",
			"landa.address_and_contact.before_validate",
		],
		"validate": "landa.address_and_contact.validate",
		"autoname": "landa.organization_management.address.address.autoname",
		"on_trash": "landa.address_and_contact.on_trash",
	},
	"Contact": {
		"before_validate": [
			"landa.permissions.check_stored_document",
			"landa.address_and_contact.before_validate",
		],
		"validate": [
			"landa.organization_management.contact.contact.validate",
			"landa.address_and_contact.validate",
		],
		"on_trash": "landa.address_and_contact.on_trash",
	},
	"Customer": {
		"onload": "landa.landa_sales.customer.customer.onload",
	},
	"User": {
		"before_validate": [
			"landa.permissions.check_stored_document",
			"landa.organization_management.user.user.before_validate",
		],
		"validate": "landa.organization_management.user.user.validate",
		"after_insert": "landa.organization_management.user.user.after_insert",
		"on_update": "landa.organization_management.user.user.on_update",
		"on_trash": "landa.organization_management.user.user.on_trash",
	},
	"Member Function": {
		"before_validate": "landa.permissions.check_stored_document",
	},
	"Catch Log Entry": {
		"before_validate": "landa.permissions.check_stored_document",
	},
	"Workspace": {
		"validate": "landa.workspace.validate",
	},
	"File": {
		"after_insert": "landa.water_body_management.utils.create_version_log",
		"on_update": "landa.water_body_management.doctype.water_body.water_body.rebuild_cache_on_attachment",
		"after_delete": "landa.water_body_management.doctype.water_body.water_body.rebuild_cache_on_attachment",
	},
	"Water Body": {
		"after_insert": "landa.water_body_management.utils.create_version_log",
	},
	"Fish Species": {
		"after_insert": "landa.water_body_management.utils.create_version_log",
	},
	"Water Body Management Local Organization": {
		"after_insert": "landa.water_body_management.utils.create_version_log",
	},
	"Tag": {
		"before_insert": "landa.organization_management.tag.tag.before_insert",
	},
	"Version": {
		"after_insert": "landa.water_body_management.utils.create_firebase_notification",
	},
	"Deleted Document": {
		"after_insert": "landa.water_body_management.utils.create_firebase_notification",
	},
	"Payment Reconciliation": {
		"onload": "landa.landa_sales.payment_reconciliation.payment_reconciliation.onload",
	},
}

# Scheduled Tasks
# ---------------

scheduler_events = {
	# 	"all": [
	# 		"landa.tasks.all"
	# 	],
	"daily": ["landa.tasks.daily"],
	"cron": {
		"0 0 1 10 *": [  # every 1st october at 00:00
			"landa.water_body_management.doctype.stocking_target.stocking_target.copy_to_next_year",
		],
		"0 0 1 1 *": [  # every 1st january at 00:00
			"landa.organization_management.doctype.work_ledger_entry.work_ledger_entry.create_yearly_negative_entries",
			"landa.organization_management.doctype.supporting_membership.supporting_membership.update_supporting_membership_statuses",
			"landa.organization_management.doctype.yearly_fishing_permit_gewaesserfonds.yearly_fishing_permit_gewaesserfonds.update_status",
		],
	},
	# "all": ["landa.tasks.all"],
	# 	, "hourly": [
	# 		"landa.tasks.hourly"
	# 	],
	# 	"weekly": [
	# 		"landa.tasks.weekly"
	# 	]
	# 	"monthly": [
	# 		"landa.tasks.monthly"
	# 	]
}

# Testing
# -------

before_tests = "landa.install.before_tests"

# Overriding Methods
# ------------------------------
#

override_whitelisted_methods = {
	# Use frappe's send message so that the website contact form doesn't create a Lead and Opportunity
	"erpnext.templates.utils.send_message": "frappe.www.contact.send_message",
	"erpnext.accounts.party.get_party_details": "landa.landa_sales.party.get_landa_party_details",
	"erpnext.selling.doctype.sales_order.sales_order.make_delivery_note": "landa.landa_sales.sales_order.sales_order.make_landa_delivery_note",
	"erpnext.selling.doctype.sales_order.sales_order.make_sales_invoice": "landa.landa_sales.sales_order.sales_order.make_landa_sales_invoice",
	"erpnext.accounts.doctype.sales_invoice.sales_invoice.make_delivery_note": "landa.landa_sales.sales_invoice.sales_invoice.make_landa_delivery_note",
	"erpnext.stock.doctype.delivery_note.delivery_note.make_sales_invoice": "landa.landa_stock.delivery_note.delivery_note.make_landa_sales_invoice",
	"frappe.desk.like.toggle_like": "landa.utils.no_liked_by",
	"frappe.contacts.doctype.address.address.get_address_display": "landa.organization_management.address.address.get_address_display",
	"frappe.desk.doctype.tag.tag.add_tag": "landa.organization_management.tag.tag.add_tag",
}

#
# each overriding function accepts a `data` argument;
# generated from the base implementation of the doctype dashboard,
# along with any modifications made in other Frappe apps
override_doctype_dashboards = {
	"Sales Order": "landa.landa_sales.sales_order.sales_order.get_dashboard_data",
	"Item": "landa.landa_stock.item.item.get_dashboard_data",
}

# exempt linked doctypes from being automatically cancelled
#
# auto_cancel_exempted_doctypes = ["Auto Repeat"]
# jenv = {
# 	"methods": []
# }

# Automatically update python controller files with type annotations for this app.
export_python_type_annotations = True

# Translation
# ------------
# List of apps whose translatable strings should be excluded from this app's translations.
ignore_translatable_strings_from = ["frappe", "erpnext"]

landa_custom_fields = {
	# "doctype": [ { ... }, ... ],
}

landa_property_setters = {
	# "doctype": [ (fieldname, property, value, fieldtype), ... ],
}
