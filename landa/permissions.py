import frappe


def report_query(user: str | None) -> str:
	"""Users can see their own reports and standard reports.

	Users with role "System Manager" (and Administrator) can see all reports.
	"""
	if not user:
		user = frappe.session.user

	if "System Manager" in frappe.get_roles(frappe.session.user):
		return ""

	# todos that belong to user or assigned by user
	return f"(`tabReport`.owner = {frappe.db.escape(user)} or `tabReport`.is_standard = 'Yes')"


def check_member_permission(member: str) -> None:
	"""Check that the user can read a LANDA Member before a record is created for this member.

	The organization of the record is fetched from the member after the permission check on the record.
	"""
	frappe.has_permission("LANDA Member", "read", doc=member, throw=True)
