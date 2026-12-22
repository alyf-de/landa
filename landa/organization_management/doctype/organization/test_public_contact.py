import frappe
from frappe.tests.utils import FrappeTestCase

from landa.organization_management.user.test_user import (
	insert_category,
	insert_member,
	insert_member_function,
	insert_user,
)

test_dependencies = ["Organization"]


class TestPublicContactPermission(FrappeTestCase):
	@classmethod
	def setUpClass(cls):
		super().setUpClass()
		manager = insert_member("REG-001")
		insert_member_function(manager, insert_category())
		cls.manager = insert_user("public-contact-manager@example.com", manager).name
		cls.own_member = insert_member("REG-001")
		cls.other_member = insert_member("REG-002-01")

	def test_public_contact_must_be_permitted(self):
		own_contact = insert_contact(self.own_member)
		other_contact = insert_contact(self.other_member)

		with self.set_user(self.manager):
			organization = frappe.get_doc("Organization", "REG-001")
			organization.public_contact = other_contact
			with self.assertRaises(frappe.PermissionError):
				organization.save()

			organization.reload()
			organization.public_contact = own_contact
			organization.save()


def insert_contact(member: str) -> str:
	contact = frappe.new_doc("Contact")
	contact.first_name = "Linked Member"
	contact.append("links", {"link_doctype": "LANDA Member", "link_name": member})
	return contact.insert().name
