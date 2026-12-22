import frappe
from frappe.core.doctype.data_import.data_import import get_preview_from_template
from frappe.tests.utils import FrappeTestCase

from landa.organization_management.user.test_user import (
	insert_category,
	insert_member,
	insert_member_function,
	insert_user,
)

test_dependencies = ["Organization"]


class TestDataImport(FrappeTestCase):
	def test_import_file_must_be_permitted(self):
		manager = insert_member("REG-001")
		insert_member_function(manager, insert_category())
		user = insert_user("data-import-manager@example.com", manager).name
		other_file = self.insert_file("other-members.csv")

		with self.set_user(user):
			data_import = frappe.new_doc("Data Import")
			data_import.reference_doctype = "Member Data Import"
			data_import.import_type = "Insert New Records"
			data_import.insert()

			own_file = self.insert_file("own-members.csv")
			self.assertTrue(get_preview_from_template(data_import.name, import_file=own_file))

			for file_url in (other_file, "/private/files/missing.csv"):
				with self.assertRaises(frappe.PermissionError):
					get_preview_from_template(data_import.name, import_file=file_url)

			with self.assertRaisesRegex(frappe.ValidationError, "Google Sheets"):
				get_preview_from_template(
					data_import.name, import_file=own_file, google_sheets_url=other_file
				)

			data_import.import_file = other_file
			with self.assertRaises(frappe.PermissionError):
				data_import.save()

	def insert_file(self, file_name: str) -> str:
		file = frappe.new_doc("File")
		file.file_name = file_name
		file.content = f"Last Name,First Name\n{file_name},Test\n"
		file.is_private = 1
		file.insert()
		self.addCleanup(frappe.delete_doc, "File", file.name, ignore_permissions=True, force=True)
		return file.file_url
