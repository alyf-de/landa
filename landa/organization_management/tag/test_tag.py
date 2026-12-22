from unittest.mock import patch

import frappe
from frappe.tests.utils import FrappeTestCase

from landa.organization_management.tag import tag


class TestTag(FrappeTestCase):
	def test_list_query_with_quote_in_organization(self):
		with patch.object(tag, "get_permitted_documents", return_value=["O'Neill"]):
			condition = tag.get_permission_query_conditions("Guest")

		frappe.db.sql(f"select name from `tabTag` where {condition}")
