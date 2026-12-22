import frappe
from frappe.model.document import Document


def check_stored_document(doc: Document, event: str | None = None) -> None:
	"""Check write permission on the document as it is stored in the database.

	Frappe checks the document with the new values. The organization in these values comes from the
	client and is only corrected afterwards.
	"""
	stored_doc = doc.get_doc_before_save()
	if stored_doc and not doc.flags.ignore_permissions:
		stored_doc.check_permission("write")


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
