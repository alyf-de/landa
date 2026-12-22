# Copyright (c) 2021, Real Experts GmbH and contributors
# For license information, please see license.txt
from collections import defaultdict
from json import loads

import frappe
from frappe import _
from frappe.model.document import Document
from frappe.utils.data import get_url, getdate

from landa.utils import get_current_member_data


class WaterBody(Document):
	# begin: auto-generated types
	# This code is auto-generated. Do not modify anything in this block.

	from typing import TYPE_CHECKING

	if TYPE_CHECKING:
		from frappe.types import DF

		from landa.water_body_management.doctype.blacklisted_fish_species_table.blacklisted_fish_species_table import (
			BlacklistedFishSpeciesTable,
		)
		from landa.water_body_management.doctype.fish_species_table.fish_species_table import FishSpeciesTable
		from landa.water_body_management.doctype.landa_event.landa_event import LANDAEvent
		from landa.water_body_management.doctype.water_body_special_provision_table.water_body_special_provision_table import (
			WaterBodySpecialProvisionTable,
		)

		blacklisted_fish_species: DF.TableMultiSelect[BlacklistedFishSpeciesTable]
		current_information_expires_on: DF.Date | None
		current_public_information: DF.SmallText | None
		display_in_fishing_guide: DF.Check
		draw_restricted_area: DF.Check
		events: DF.Table[LANDAEvent]
		fish_species: DF.Table[FishSpeciesTable]
		fishing_area: DF.Link
		fishing_area_name: DF.Data | None
		general_public_information: DF.SmallText | None
		guest_passes_available: DF.Check
		has_master_key_system: DF.Check
		icon: DF.Link | None
		icon_path: DF.AttachImage | None
		is_active: DF.Check
		is_property_water_body: DF.Check
		marker_tooltip: DF.Data | None
		number: DF.Data
		organization: DF.Link | None
		organization_name: DF.Data | None
		status: DF.Literal[
			"Allgemeines Angelgew\u00e4sser",
			"Verbandsvertragsgew\u00e4sser",
			"Salmonidenstrecke gelb",
			"Salmonidenstrecke gr\u00fcn",
			"Jugendgew\u00e4sser",
		]
		title: DF.Data
		water_body_size: DF.Float
		water_body_size_unit: DF.Literal["ha", "km"]
		water_body_special_provisions: DF.Table[WaterBodySpecialProvisionTable]

	# end: auto-generated types
	def onload(self):
		self.set_onload(
			"water_body_management_local_organizations", self.get_water_body_management_local_organizations()
		)
		self.set_onload("has_stocking_site_map", self.has_stocking_site_map())

	def has_stocking_site_map(self) -> bool:
		"""Return whether the user can read at least one Stocking Site of this Water Body with a marker."""
		if not frappe.has_permission("Stocking Site", "read"):
			return False

		return bool(
			frappe.get_list(
				"Stocking Site",
				# A deleted marker leaves an empty `location`, but no coordinates
				filters={"water_body": self.name, "latitude": ["!=", 0]},
				limit=1,
			)
		)

	def get_water_body_management_local_organizations(self):
		return frappe.get_all(
			"Water Body Management Local Organization",
			filters={"water_body": self.name, "disabled": 0},
			fields=["organization", "organization_name", "note"],
		)

	def on_update(self):
		if not self.flags.skip_cache_rebuild:
			rebuild_water_body_cache()

	def after_delete(self):
		if not self.flags.skip_cache_rebuild:
			rebuild_water_body_cache()

	def validate(self):
		self.validate_edit_access()
		self.validate_blacklisted_fish_species()

	def validate_edit_access(self):
		regional_organization = get_current_member_data().regional_organization
		if not regional_organization:
			return

		# The organization changes with the Fishing Area, so check the previous Fishing Area, too.
		# The stored organization can be empty or outdated.
		organizations = {self.organization}
		doc_before_save = self.get_doc_before_save()
		if doc_before_save and doc_before_save.fishing_area:
			previous_area = doc_before_save.fishing_area
			organizations.add(frappe.db.get_value("Fishing Area", previous_area, "organization"))

		if organizations != {regional_organization}:
			frappe.throw(_("You can only edit a Water Body if it belongs to your regional Organization."))

	def validate_blacklisted_fish_species(self):
		allowed_fish = [row.get("fish_species") for row in self.fish_species]

		for row in self.blacklisted_fish_species:
			fish_species = row.get("fish_species")
			if fish_species in allowed_fish:
				frappe.throw(
					_("Blacklisted Fish Species {0} cannot also be a Main Fish Species.").format(
						frappe.bold(fish_species)
					),
					title=_("Invalid Species"),
				)

	def before_save(self):
		# Remove any selected icon in order to avoid relinking of the attachment
		# and not store any unnecessary data.
		self.icon = None
		self.icon_path = None
		self.icon_preview = None
		self.draw_restricted_area = 0
		self.marker_tooltip = None


def rebuild_water_body_cache(enqueued: bool = False):
	"""Rebuild cache for all Water Bodies."""
	# Invalidate Cache
	if enqueued:
		frappe.cache().set_value("water_body_data_in_progress", 1)

	frappe.cache().set_value("water_body_data", build_water_body_data())

	if enqueued:
		frappe.cache().set_value("water_body_data_in_progress", 0)


def remove_outdated_information():
	cutoff_date = getdate()

	remove_outdated_public_information(cutoff_date)
	remove_past_events(cutoff_date)

	frappe.enqueue(
		rebuild_water_body_cache,
		queue="long",
		enqueue_after_commit=True,
	)


def remove_outdated_public_information(cutoff_date):
	"""Remove expired public information from all Water Bodies."""
	for name in frappe.get_all(
		"Water Body",
		filters=[
			["current_information_expires_on", "is", "set"],
			["current_information_expires_on", "<=", cutoff_date],
		],
		pluck="name",
	):
		water_body = frappe.get_doc("Water Body", name)
		water_body.current_public_information = None
		water_body.current_information_expires_on = None
		water_body.flags.skip_cache_rebuild = True
		try:
			water_body.save()
		except Exception:
			frappe.log_error(
				title=f"Failed to remove outdated information for Water Body {name}",
			)


def remove_past_events(cutoff_date):
	"""Remove past events from all Water Bodies."""
	for name in frappe.get_all(
		"Water Body",
		filters=[
			["LANDA Event", "date", "<", cutoff_date],
			["LANDA Event", "date", "is", "set"],
		],
		pluck="name",
	):
		water_body = frappe.get_doc("Water Body", name)
		water_body.flags.skip_cache_rebuild = True
		for event in water_body.events:
			if event.date <= cutoff_date:
				water_body.remove(event)
		try:
			water_body.save()
		except Exception:
			frappe.log_error(
				title=f"Failed to remove outdated information for Water Body {name}",
			)


def build_water_body_cache():
	"""
	Build the water body cache for all water bodies **OR** fishing area wise.
	"""
	frappe.cache().set_value("water_body_data", build_water_body_data())


def build_water_body_data(id: str = None) -> list[dict]:
	"""
	Return a list of water bodies with fish species and special provisions
	"""
	result = query_water_body_data(id=id)
	return consolidate_water_body_data(water_body_data=result)


def query_water_body_data(id: str = None) -> list[dict]:
	water_body = frappe.qb.DocType("Water Body")
	fish_species_table = frappe.qb.DocType("Fish Species Table")
	wb_provision_table = frappe.qb.DocType("Water Body Special Provision Table")
	wb_local_org_table = frappe.qb.DocType("Water Body Management Local Organization")
	wb_events_table = frappe.qb.DocType("LANDA Event")

	query = (
		frappe.qb.from_(water_body)
		.left_join(fish_species_table)
		.on(fish_species_table.parent == water_body.name)
		.left_join(wb_provision_table)
		.on(wb_provision_table.parent == water_body.name)
		.left_join(wb_local_org_table)
		.on(wb_local_org_table.water_body == water_body.name)
		.left_join(wb_events_table)
		.on(wb_events_table.parent == water_body.name)
		.select(
			water_body.name.as_("id"),
			water_body.title,
			water_body.fishing_area,
			water_body.fishing_area_name,
			water_body.organization,
			water_body.organization_name,
			water_body.has_master_key_system,
			water_body.guest_passes_available,
			water_body.general_public_information,
			water_body.current_public_information,
			water_body.water_body_size.as_("size"),
			water_body.water_body_size_unit.as_("size_unit"),
			water_body.location,
			water_body.status,
			fish_species_table.fish_species,
			wb_provision_table.water_body_special_provision,
			wb_provision_table.short_code,
			wb_local_org_table.organization.as_("local_organization"),
			wb_local_org_table.organization_name.as_("local_organization_name"),
			wb_events_table.name.as_("event_id"),
			wb_events_table.date.as_("event_date"),
			wb_events_table.description.as_("event_description"),
		)
		.where(water_body.is_active == 1)
		.where(water_body.display_in_fishing_guide == 1)
	)

	if id and isinstance(id, str):
		query = query.where(water_body.name == id)

	return query.run(as_dict=True)


def consolidate_water_body_data(water_body_data: list[dict]) -> list[dict]:
	"""
	Deduplicate the water body data such that each water body has a list of unique
	fish species, special provisions and local organizations.
	"""
	water_body_map = {}  # {water_body_name: water_body_data}
	fish_species_map, provision_map, local_org_map, event_map = (
		defaultdict(list),
		defaultdict(list),
		defaultdict(list),
		defaultdict(list),
	)

	for entry in water_body_data:
		water_body_name = entry.get("id")
		if water_body_name not in water_body_map:
			# Add entry to map if it does not exist
			water_body_map[water_body_name] = init_row(water_body_row=entry)

		result_entry = water_body_map[water_body_name]

		# Add unique child table and Water Body Management Local Organization data
		fish_species = entry.get("fish_species")
		add_to_map(fish_species, "fish_species", entry, fish_species_map, result_entry)

		provision = entry.get("water_body_special_provision")
		add_to_map(provision, "special_provisions", entry, provision_map, result_entry)

		org = entry.get("local_organization")
		add_to_map(org, "organizations", entry, local_org_map, result_entry)

		event_id = entry.get("event_id")
		add_to_map(event_id, "events", entry, event_map, result_entry)

	return [water_body_map.get(key) for key in water_body_map]


def init_row(water_body_row: dict) -> dict:
	# Prepare row to have Water Body data (excluding child tables)
	water_body_copy = water_body_row.copy()
	location = water_body_copy.pop("location", None)

	if location and isinstance(location, str):
		water_body_copy["geojson"] = loads(location)

	for field in (
		"fish_species",
		"water_body_special_provision",
		"short_code",
		"local_organization",
		"local_organization_name",
		"event_id",
		"event_date",
		"event_description",
	):
		water_body_copy.pop(field)  # Remove child table fields

	for field in ("fish_species", "special_provisions", "organizations", "events"):
		# Re-insert child table fields as lists
		water_body_copy[field] = []

	water_body_copy["files"] = get_water_body_files(water_body_row.get("id"))
	return water_body_copy


def add_to_map(value, field, water_body, checking_map, result_map):
	"""
	Add the value to the `result_map` if it does not exist in the `checking_map`.
	Also update the `checking_map` with the value.
	"""
	water_body_name = water_body.get("id")
	checking_result_map = checking_map[water_body_name]

	if not value or (value in checking_result_map):
		return

	checking_result_map.append(value)

	if field == "fish_species":
		result_map[field].append(value)
	elif field == "special_provisions":
		result_map[field].append({"id": value, "short_code": water_body.get("short_code")})
	elif field == "organizations":
		result_map[field].append(
			{"id": value, "organization_name": water_body.get("local_organization_name")}
		)
	elif field == "events":
		result_map[field].append(
			{
				"id": value,
				"description": water_body.get("event_description"),
				"date": water_body.get("event_date"),
			}
		)


def get_water_body_files(water_body_id: str):
	file = frappe.qb.DocType("File")
	files = (
		frappe.qb.from_(file)
		.select(file.file_url)
		.where(file.attached_to_doctype == "Water Body")
		.where(file.attached_to_name == water_body_id)
		.where(file.is_private == 0)
	).run()

	return [get_url(file[0]) for file in files] if files else []


def rebuild_cache_on_attachment(doc, method):
	"""Called via hooks.py when a file is attached to/removed from a Water Body."""
	if doc.attached_to_doctype != "Water Body":
		return

	if method == "on_update" and not doc.flags.in_insert:  # update
		if doc.get_doc_before_save().file_url == doc.file_url:
			# switching from public to private or vice versa, changes the URL
			# File URL has not changed, so no need to rebuild cache
			return
	elif doc.is_private:
		# Private files don't impact cache on insert/delete
		return

	water_body_data = frappe.db.get_value(
		"Water Body",
		doc.attached_to_name,
		["is_active", "display_in_fishing_guide"],
		as_dict=True,
	)
	if not water_body_data:
		# Water Body has been deleted, cache rebuild is handled by water body
		return

	if not water_body_data.is_active or not water_body_data.display_in_fishing_guide:
		return

	if method == "after_delete":
		# NOTE:Enqueue gets uncommitted data (new thread). Files appear even if deleted
		# Still no clue why
		rebuild_water_body_cache()
	elif not frappe.cache().get_value("water_body_data_in_progress"):
		frappe.enqueue(
			rebuild_water_body_cache,
			enqueued=True,
		)
