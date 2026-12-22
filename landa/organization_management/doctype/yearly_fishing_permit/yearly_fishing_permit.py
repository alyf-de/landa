# Copyright (c) 2021, Real Experts GmbH and contributors
# For license information, please see license.txt

import json
from datetime import datetime

import frappe
from frappe import _
from frappe.model.document import Document

from landa.organization_management.membership_permit_validation import (
	validate_no_active_supporting_membership,
)
from landa.permissions import check_member_permission


class YearlyFishingPermit(Document):
	# begin: auto-generated types
	# This code is auto-generated. Do not modify anything in this block.

	from typing import TYPE_CHECKING

	if TYPE_CHECKING:
		from frappe.types import DF

		amended_from: DF.Link | None
		date_of_issue: DF.Date | None
		first_name: DF.Data | None
		last_name: DF.Data | None
		member: DF.Link | None
		number: DF.Data | None
		organization: DF.Link | None
		organization_name: DF.Data | None
		type: DF.Link | None
		type_name: DF.Data | None
		year: DF.Int

	# end: auto-generated types
	def before_insert(self):
		if not self.member:
			frappe.throw(_("Please set the corresponding LANDA Member"))

		self.number = f"{self.member}-{self.year}"

	def validate(self):
		if self.member and not self.flags.ignore_permissions:
			check_member_permission(self.member)

		if self.member:
			self.first_name, self.last_name, self.organization = frappe.db.get_value(
				"LANDA Member", self.member, ["first_name", "last_name", "organization"]
			)

		duplicate_types = {"SALMO", "ALLG", "KOMBI"}
		if self.type == "SALMO":
			duplicate_types.remove("ALLG")
		elif self.type == "ALLG":
			duplicate_types.remove("SALMO")

		if frappe.db.exists(
			"Yearly Fishing Permit",
			{
				"name": ("!=", self.name),
				"member": self.member,
				"year": self.year,
				"docstatus": ("!=", 2),
				"type": ("in", duplicate_types),
			},
		):
			frappe.throw(
				_(
					"Yearly Fishing Permit already exists for member {0} and year {1}. Please delete or cancel the existing permit before creating a new one."
				).format(self.member, self.year),
				exc=frappe.DuplicateEntryError,
			)

		current_year = datetime.now().year
		if int(self.year) not in [current_year, current_year + 1]:
			frappe.throw(_("Year must be either the current year or the next year."))

		if self.member and self.docstatus != 2:
			validate_no_active_supporting_membership(self.member, int(self.year))

	def on_update(self):
		if self.has_permission("submit") and self.docstatus == 0:
			self.submit()


@frappe.whitelist(methods=["POST"])
def bulk_create(permit_type: str, year: str, members: str) -> dict[str, int]:
	parsed_members = json.loads(members)

	if not isinstance(parsed_members, list) or not all(isinstance(m, str) for m in parsed_members):
		frappe.throw(_("Members must be a list of strings"))

	frappe.publish_progress(
		percent=0,
		title=_("Creating Yearly Fishing Permits..."),
		doctype="LANDA Member",
	)

	num_members = len(parsed_members)
	num_skipped = 0
	for i, member in enumerate(parsed_members):
		frappe.publish_progress(
			percent=i * 100 / num_members,
			title=_("Creating Yearly Fishing Permits..."),
			doctype="LANDA Member",
			description=member,
		)
		yfp = frappe.new_doc("Yearly Fishing Permit")
		yfp.member = member
		yfp.organization = frappe.db.get_value("LANDA Member", member, "organization")
		yfp.year = year
		yfp.type = permit_type
		try:
			yfp.insert()
		except frappe.DuplicateEntryError:
			frappe.clear_messages()
			num_skipped += 1
			continue

	frappe.publish_progress(
		percent=100,
		title=_("Creating Yearly Fishing Permits..."),
		doctype="LANDA Member",
		description=_("Done"),
	)

	return {"num_created": num_members - num_skipped, "num_skipped": num_skipped}
