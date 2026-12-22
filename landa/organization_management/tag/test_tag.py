from unittest.mock import patch

import frappe
from frappe.tests.utils import FrappeTestCase

from landa.organization_management.tag import tag


class TestTag(FrappeTestCase):
	def test_list_query_with_special_characters_in_organization(self):
		with patch.object(tag, "get_permitted_documents", return_value=["O'Neill", "Club 50%"]):
			condition = tag.get_permission_query_conditions("Guest")

		self.assertIn("'Club 50%'", condition)
		frappe.db.sql(f"select name from `tabTag` where {condition}")
