# Copyright (c) 2021, Real Experts GmbH and Contributors
# See license.txt

import json
import re
from unittest.mock import patch

import frappe
from frappe import _
from frappe.tests.utils import FrappeTestCase

from landa.water_body_management.doctype.stocking_measure.test_stocking_measure import (
	make_stocking_site,
	make_water_body,
)

MARKER = {
	"type": "FeatureCollection",
	"features": [
		{"type": "Feature", "properties": {}, "geometry": {"type": "Point", "coordinates": [13.95, 50.99]}}
	],
}
EMPTY_MARKER = {"type": "FeatureCollection", "features": []}


class TestWaterBody(FrappeTestCase):
	def test_water_body_of_other_region_cannot_be_moved(self):
		state_organization = frappe.db.get_value("Organization", {"parent_organization": ("is", "not set")})
		regions = []
		for number in (1, 2):
			region = frappe.new_doc("Organization")
			region.organization_name = region.short_code = f"TWB{number}"
			region.parent_organization = state_organization
			region.is_group = 1
			region.insert()
			fishing_area = frappe.new_doc("Fishing Area")
			fishing_area.area_code = fishing_area.area_name = region.name
			fishing_area.organization = region.name
			regions.append((region.name, fishing_area.insert().name))

		(own_region, own_area), (other_region, other_area) = regions
		water_body = frappe.get_doc("Water Body", make_water_body(other_area, "1"))
		water_body.fishing_area = own_area

		member_data = frappe._dict(regional_organization=own_region)
		module = "landa.water_body_management.doctype.water_body.water_body"
		with patch(f"{module}.get_current_member_data", return_value=member_data):
			message = _("You can only edit a Water Body if it belongs to your regional Organization.")
			with self.assertRaisesRegex(frappe.ValidationError, re.escape(message)):
				water_body.save()

			own_water_body = frappe.get_doc("Water Body", make_water_body(own_area, "2"))
			for outdated_organization in (None, other_region):
				own_water_body.db_set("organization", outdated_organization)
				own_water_body.reload()
				own_water_body.save()
				self.assertEqual(own_water_body.organization, own_region)

	def test_has_stocking_site_map(self):
		state_organizations = frappe.get_all(
			"Organization", filters={"parent_organization": ("is", "not set")}, pluck="name"
		)
		organization = frappe.db.get_value(
			"Organization", {"parent_organization": ("in", state_organizations)}
		)
		fishing_area = frappe.get_doc(
			{
				"doctype": "Fishing Area",
				"area_code": "TEST-WB",
				"area_name": "Test Water Body",
				"organization": organization,
			}
		).insert()
		water_body = frappe.get_doc("Water Body", make_water_body(fishing_area.name, "1"))
		self.assertFalse(water_body.has_stocking_site_map())

		site = make_stocking_site(water_body.name, "Meadow")
		self.assertFalse(water_body.has_stocking_site_map(), "Site without marker")

		# This remains after deleting the marker in the form
		frappe.db.set_value("Stocking Site", site, "location", json.dumps(EMPTY_MARKER))
		self.assertFalse(water_body.has_stocking_site_map(), "Site with deleted marker")

		# Set the marker directly: the test Water Body has no boundary to validate against.
		frappe.db.set_value(
			"Stocking Site",
			site,
			{"location": frappe.as_json(MARKER), "longitude": 13.95, "latitude": 50.99},
		)
		self.assertTrue(water_body.has_stocking_site_map())

		with self.set_user("Guest"):
			self.assertFalse(water_body.has_stocking_site_map(), "No read permission")
