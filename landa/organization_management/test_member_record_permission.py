import frappe
from frappe.tests.utils import FrappeTestCase
from frappe.utils import getdate, today

from landa.organization_management.user.test_user import (
	insert_category,
	insert_member,
	insert_member_function,
	insert_user,
)

test_dependencies = ["Organization"]


class TestMemberRecordPermission(FrappeTestCase):
	@classmethod
	def setUpClass(cls):
		super().setUpClass()
		manager = insert_member("REG-001")
		insert_member_function(manager, insert_category())
		cls.manager = insert_user("member-record-manager@example.com", manager).name
		cls.own_member = insert_member("REG-001")
		cls.other_member = insert_member("REG-002-01")

	def test_records_can_only_be_created_for_permitted_member(self):
		common = {"organization": "REG-001", "year": getdate().year, "date": today()}
		work_assignment = {"doctype": "Work Assignment", "title": "Test", "planned_duration": 1}

		def get_records(member):
			return [
				{
					"doctype": "Yearly Fishing Permit Gewaesserfonds",
					"member": member,
					"association_or_state": "Berlin",
				},
				{"doctype": "Work Ledger Entry", "member": member, "hours_change": 1},
				{**work_assignment, "members": [{"member": member, "duration": 1}]},
				{"doctype": "Supporting Membership", "member": member},
			]

		with self.set_user(self.manager):
			for record in get_records(self.own_member):
				frappe.get_doc({**common, **record}).insert()

			for record in get_records(self.other_member):
				with self.subTest(record["doctype"]), self.assertRaises(frappe.PermissionError):
					frappe.get_doc({**common, **record}).insert()

			with self.assertRaises(frappe.PermissionError):
				frappe.get_doc(
					{**common, "doctype": "Yearly Fishing Permit", "member": self.other_member}
				).insert()
