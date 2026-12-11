import frappe
from erpnext.accounts.doctype.sales_invoice.sales_invoice import get_bank_cash_account
from frappe.permissions import add_user_permission
from frappe.tests.utils import FrappeTestCase

test_dependencies = ["Organization"]

MODE_OF_PAYMENT = "Banküberweisung"


class TestModeOfPaymentPermissions(FrappeTestCase):
	def test_user_gets_account_of_own_company_only(self):
		"""A Mode of Payment is shared by all regional organizations, with one account per company."""
		own_company = frappe.db.get_value("Company", {"abbr": "REG"})
		other_company = insert_regional_organization("Other Regional Organization").organization_name
		user = insert_accounts_user("mop-accounts-user@example.com")
		add_user_permission("Company", own_company, user)

		with self.set_user(user):
			own_account = get_bank_cash_account(MODE_OF_PAYMENT, own_company)["account"]
			self.assertEqual(frappe.db.get_value("Account", own_account, "company"), own_company)

			with self.assertRaises(frappe.PermissionError):
				get_bank_cash_account(MODE_OF_PAYMENT, other_company)


def insert_regional_organization(organization_name):
	return frappe.get_doc(
		{
			"doctype": "Organization",
			"organization_name": organization_name,
			"short_code": "OTH",
			"is_group": 1,
			"parent_organization": "ST",
		}
	).insert()


def insert_accounts_user(email):
	user = frappe.new_doc("User")
	user.email = email
	user.first_name = "Accounts User"
	user.send_welcome_email = 0
	user.append("roles", {"role": "Accounts User"})
	return user.insert().name
