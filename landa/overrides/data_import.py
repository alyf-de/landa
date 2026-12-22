import frappe
from frappe import _
from frappe.core.doctype.data_import.data_import import DataImport
from frappe.core.doctype.file.utils import find_file_by_url


class LandaDataImport(DataImport):
	def get_importer(self):
		"""Read the import file only if the user can download it.

		Local organizations can use the Data Import, but must not see each other's files.
		"""
		# Same order as in the Importer, which also looks for a File with the Google Sheets URL.
		source = self.google_sheets_url or self.import_file
		if frappe.db.exists("File", {"file_url": source}) and not find_file_by_url(source):
			frappe.throw(_("You are not permitted to access this file."), frappe.PermissionError)

		return super().get_importer()
