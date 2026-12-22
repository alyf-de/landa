import frappe
from frappe.tests.utils import FrappeTestCase
from frappe.utils import today

test_dependencies = ["Organization"]

ROLE = "LANDA Local Organization Management"


class TestLinkedMemberPermission(FrappeTestCase):
	@classmethod
	def setUpClass(cls):
		super().setUpClass()
		cls.category = insert_category()
		manager = insert_member("REG-001")
		insert_member_function(manager, cls.category)
		cls.manager = insert_user("linked-member-manager@example.com", manager).name
		cls.own_member = insert_member("REG-001")
		cls.other_member = insert_member("REG-002-01")

	def test_user_can_only_be_linked_to_permitted_member(self):
		with self.set_user(self.manager):
			user = insert_user("own-member@example.com", self.own_member)
			self.assertEqual(user.organization, "REG-001")

			with self.assertRaises(frappe.PermissionError):
				insert_user("other-member@example.com", self.other_member)

			with self.assertRaises(frappe.PermissionError):
				insert_user("disabled-other-member@example.com", self.other_member, enabled=0)

			user.reload()
			user.landa_member = self.other_member
			with self.assertRaises(frappe.PermissionError):
				user.save()

	def test_function_can_only_be_assigned_to_permitted_member(self):
		with self.set_user(self.manager):
			member_function = insert_member_function(self.own_member, self.category)
			self.assertEqual(member_function.organization, "REG-001")

			with self.assertRaises(frappe.PermissionError):
				insert_member_function(self.other_member, self.category)

	def test_organization_in_new_values_gives_no_access(self):
		user = insert_user("stored-other-member@example.com", self.other_member).name
		contact = frappe.new_doc("Contact")
		contact.first_name = "Linked Member"
		contact.append("links", {"link_doctype": "LANDA Member", "link_name": self.other_member})
		contact.insert()
		own_member = insert_member("REG-001")

		with self.set_user(self.manager):
			for doctype, name in (("User", user), ("Contact", contact.name)):
				doc = frappe.get_doc(doctype, name)
				doc.organization = "REG-001"
				doc.first_name = "Changed"
				with self.assertRaises(frappe.PermissionError):
					doc.save()

			own_user = insert_user("stored-own-member@example.com", own_member)
			own_user.first_name = "Changed"
			own_user.save()


def insert_category() -> str:
	category = frappe.new_doc("Member Function Category")
	category.name = "Linked Member Management"
	category.access_level = "Local Organization"
	category.member_administration = 1
	category.append("roles", {"role": ROLE})
	return category.insert().name


def insert_member(organization: str) -> str:
	member = frappe.new_doc("LANDA Member")
	member.organization = organization
	member.last_name = "Linked Member"
	return member.insert().name


def insert_user(email: str, member: str, enabled: int = 1):
	user = frappe.new_doc("User")
	user.email = email
	user.first_name = "Linked Member"
	user.landa_member = member
	user.organization = "REG-001"
	user.enabled = enabled
	user.send_welcome_email = 0
	return user.insert()


def insert_member_function(member: str, category: str):
	member_function = frappe.new_doc("Member Function")
	member_function.member = member
	member_function.organization = "REG-001"
	member_function.member_function_category = category
	member_function.start_date = today()
	return member_function.insert()
