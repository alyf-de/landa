import frappe
from frappe.permissions import add_user_permission
from frappe.tests.utils import FrappeTestCase

from landa.landa_stock.report.landa_member_count.landa_member_count import execute, get_columns

test_dependencies = ["Organization"]


class TestLANDAMemberCount(FrappeTestCase):
	def test_shows_permitted_organization_only(self):
		user = frappe.new_doc("User")
		user.email = "member-count-manager@example.com"
		user.first_name = "Member Count"
		user.send_welcome_email = 0
		user.append("roles", {"role": "LANDA Local Organization Management"})
		user.append("roles", {"role": "LANDA Member"})
		user.insert()
		add_user_permission("Organization", "REG-001", user.name)

		with self.set_user(user.name):
			columns, _data = execute({"organization": "REG-001"})
			self.assertEqual(columns, get_columns())

			with self.assertRaises(frappe.PermissionError):
				execute({"organization": "REG-002"})

			with self.assertRaises(frappe.DoesNotExistError):
				execute({"organization": "%"})

	def test_needs_organization(self):
		self.assertEqual(execute({}), ([], []))
		self.assertEqual(execute({"organization": ""}), ([], []))
