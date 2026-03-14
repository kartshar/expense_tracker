# Copyright (c) 2026, kartik and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document


class income(Document):
	def after_insert(self):
		wallet = frappe.get_doc("Wallet", self.wallet)
		wallet.current_balance =wallet.current_balance +self.amount
		wallet.save()
	
