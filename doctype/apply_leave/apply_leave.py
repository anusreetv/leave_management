# Copyright (c) 2025, Frappe Technologies and contributors
# For license information, please see license.txt

# import frappe
from frappe.model.document import Document


class ApplyLeave(Document):
	# begin: auto-generated types
	# This code is auto-generated. Do not modify anything in this block.

	from typing import TYPE_CHECKING

	if TYPE_CHECKING:
		from frappe.types import DF

		department: DF.Data | None
		end_date: DF.Date | None
		leave_type: DF.Literal["Casual Leave", "Medical Leave"]
		name1: DF.Data | None
		start_date: DF.Date | None
	# end: auto-generated types

	pass
