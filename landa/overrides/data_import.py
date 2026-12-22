import frappe
from frappe import _
from frappe.core.doctype.data_import.data_import import DataImport
from frappe.core.doctype.file.utils import find_file_by_url
from frappe.utils.csvutils import validate_google_sheets_url


class LandaDataImport(DataImport):
	def get_importer(self):
		"""Read the import file only if the user can download it.

		Local organizations can use the Data Import, but must not see each other's files.
		"""
		# Same order as in the Importer, which also looks for a File with the Google Sheets URL.
		if self.google_sheets_url:
			validate_google_sheets_url(self.google_sheets_url)
		elif not find_file_by_url(self.import_file):
			# Same error for missing files, so that it does not tell if a file exists.
			frappe.throw(_("You are not permitted to access this file."), frappe.PermissionError)

		return super().get_importer()
