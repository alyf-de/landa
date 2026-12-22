import frappe
from frappe import _
from frappe.core.doctype.user.user import STANDARD_USERS, User
from frappe.permissions import add_user_permission

from landa.organization_management.doctype.member_function.member_function import (
	apply_active_member_functions,
)
from landa.utils import delete_records_linked_to, get_default_company, remove_from_table


def before_validate(doc: User, event=None):
	if doc.landa_member and doc.enabled and doc.name not in STANDARD_USERS:
		doc.append_roles("LANDA Member")


def validate(doc: User, event=None):
	validate_member_permission(doc)

	if (not doc.enabled) or (doc.name in STANDARD_USERS):
		return

	if doc.landa_member:
		existing_user = frappe.db.exists(
			"User",
			{"landa_member": doc.landa_member, "name": ("!=", doc.name), "enabled": 1},
		)
		if existing_user:
			frappe.throw(
				_("User {0} is already linked to LANDA Member {1}").format(existing_user, doc.landa_member)
			)

	if not doc.landa_member and not frappe.flags.in_test and not frappe.flags.in_migrate:
		frappe.throw(_("Please link the user to a LANDA Member."))

	if not doc.module_profile and not frappe.flags.in_test:
		doc.module_profile = "LANDA User"


def validate_member_permission(doc: User) -> None:
	"""Linking a User to a LANDA Member should be treated like writing to the member.

	The organization is fetched from the member after the permission check on the User.
	"""
	if doc.flags.ignore_permissions or not doc.landa_member or not doc.has_value_changed("landa_member"):
		return

	frappe.has_permission("LANDA Member", "write", doc=doc.landa_member, throw=True)


def after_insert(doc: User, event=None):
	if (not doc.enabled) or (doc.name in STANDARD_USERS):
		return

	if doc.organization:
		include_company = "LANDA State Organization Employee" not in {row.role for row in doc.roles}
		restrict_to_organization(doc.organization, doc.name, include_company)

	if doc.landa_member:
		restrict_to_member(doc.landa_member, doc.name)


def on_update(doc: User, event=None):
	if (not doc.enabled) or (doc.name in STANDARD_USERS):
		return

	if doc.organization and doc.has_value_changed("organization"):
		include_company = "LANDA State Organization Employee" not in {row.role for row in doc.roles}
		restrict_to_organization(doc.organization, doc.name, include_company)

	if doc.landa_member and doc.has_value_changed("landa_member"):
		restrict_to_member(doc.landa_member, doc.name)


def restrict_to_organization(organization: str, user: str, include_company: bool = True) -> None:
	add_user_permission("Organization", organization, user, ignore_permissions=True)
	if include_company:
		add_user_permission("Company", get_default_company(organization), user, ignore_permissions=True)


def restrict_to_member(member: str, user: str) -> None:
	add_user_permission("LANDA Member", member, user, ignore_permissions=True)
	apply_active_member_functions({"member": member})


def on_trash(user: User, event: str) -> None:
	if user.name == frappe.session.user:
		frappe.throw(_("You cannot delete your own user account."))

	if user.name in STANDARD_USERS:
		frappe.throw(_("You cannot delete standard user."))

	remove_from_table("Note Seen By", "user", user.name)
	delete_activity_logs(user.name)
	delete_records_linked_to("User", user.name)


def delete_activity_logs(user: str):
	for activity_log in frappe.get_all("Activity Log", filters={"owner": user}, pluck="name"):
		frappe.delete_doc("Activity Log", activity_log, ignore_permissions=True, delete_permanently=True)


def delete_or_disable_inactive_users():
	"""Delete or disable all users that have not been active for 18 months."""
	from datetime import datetime

	from frappe.permissions import get_roles
	from frappe.utils.data import add_months, getdate

	cutoff_date = add_months(getdate(), -18)
	users_to_delete = frappe.get_all(
		"User",
		filters=[
			["last_active", "is", "set"],
			["last_active", "<", cutoff_date],
			["name", "not in", STANDARD_USERS],
		],
		pluck="name",
	)

	users_to_delete += frappe.get_all(
		"User",
		filters=[
			["last_active", "is", "not set"],
			["creation", "<", cutoff_date],
			["name", "not in", STANDARD_USERS],
		],
		pluck="name",
	)

	if getdate(cutoff_date).year > datetime.now().year - 1:
		raise ValueError(f"Cutoff date {cutoff_date} is too recent, refusing to delete users.")

	total_users = frappe.db.count("User", filters={"name": ("not in", STANDARD_USERS)})
	if len(users_to_delete) / total_users >= 0.3:
		raise ValueError(
			f"Refusing to delete {len(users_to_delete)} of {total_users} users, that's too many."
		)

	for user in users_to_delete:
		if "System Manager" in get_roles(user):
			continue

		frappe.enqueue(delete_or_disable_user, name=user)


def delete_or_disable_user(name: str):
	"""Delete a user, or disable it if it has linked documents."""
	user = frappe.get_doc("User", name)

	try:
		user.delete()
	except frappe.exceptions.LinkExistsError:
		user.enabled = 0
		user.save()
