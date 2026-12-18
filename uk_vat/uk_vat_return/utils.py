# For license information, please see license.txt

from __future__ import unicode_literals
import frappe


# don't remove this function it is used in tests
def test_method():
	"""test function"""
	return "overridden"


def check_app_permission():
	"""Show UK VAT on the v16 apps screen only to users who can read VAT returns.

	Frappe v16 requires permission hooks to return an explicit boolean.
	"""
	return bool(frappe.has_permission("UK VAT Return", "read"))
