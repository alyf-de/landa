# Copyright (c) 2021, Real Experts GmbH and Contributors
# See license.txt

import frappe
from frappe.permissions import add_user_permission
from frappe.tests.utils import FrappeTestCase

test_dependencies = ["Organization"]


class TestMemberDataImport(FrappeTestCase):
	def test_updates_address_of_permitted_member_only(self):
		own_member, own_address = insert_member_with_address("REG-001")
		other_member, other_address = insert_member_with_address("REG-002-01")
		manager = insert_manager("member-import-manager@example.com", "REG-001")

		with self.set_user(manager):
			import_address_line(own_member, own_address, "New Street 1")
			self.assertEqual(get_address_line(own_address), "New Street 1")

			with self.assertRaises(frappe.PermissionError):
				import_address_line(other_member, other_address, "New Street 1")
			self.assertEqual(get_address_line(other_address), "Old Street 1")


def insert_member_with_address(organization: str) -> tuple[str, str]:
	member = frappe.new_doc("LANDA Member")
	member.organization = organization
	member.last_name = "Member Import"
	member.insert()

	address = frappe.new_doc("Address")
	address.address_type = "Personal"
	address.address_line1 = "Old Street 1"
	address.pincode = "01067"
	address.city = "Dresden"
	address.country = "Germany"
	address.append("links", {"link_doctype": "LANDA Member", "link_name": member.name})
	address.insert()

	return member.name, address.name


def insert_manager(email: str, organization: str) -> str:
	user = frappe.new_doc("User")
	user.email = email
	user.first_name = "Member Import"
	user.send_welcome_email = 0
	user.append("roles", {"role": "LANDA Local Organization Management"})
	user.insert()
	add_user_permission("Organization", organization, user.name)
	return user.name


def import_address_line(member: str, address: str, address_line1: str) -> None:
	member_data_import = frappe.new_doc("Member Data Import")
	member_data_import.organization = "REG-001"
	member_data_import.member = member
	member_data_import.address_name = address
	member_data_import.address_line1 = address_line1
	member_data_import.insert()


def get_address_line(address: str) -> str:
	return frappe.db.get_value("Address", address, "address_line1")
