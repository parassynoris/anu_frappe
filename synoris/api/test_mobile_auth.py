# Copyright (c) 2025, Mayank and Contributors
# See license.txt

import frappe
from frappe.tests.utils import FrappeTestCase
from synoris.api.mobile_auth import mobile_login, verify_otp, _issue_token


class TestMobileAuth(FrappeTestCase):
	"""Test cases for mobile authentication API"""

	def setUp(self):
		"""Create test user before each test"""
		# Create a test user if it doesn't exist
		if not frappe.db.exists("User", "test.mobile@example.com"):
			user = frappe.get_doc({
				"doctype": "User",
				"email": "test.mobile@example.com",
				"first_name": "Test",
				"last_name": "Mobile User",
				"enabled": 1,
				"send_welcome_email": 0
			})
			user.insert(ignore_permissions=True)
			user.new_password = "TestPassword123"
			user.save(ignore_permissions=True)
		
		frappe.db.commit()

	def tearDown(self):
		"""Cleanup after each test"""
		frappe.db.rollback()

	def test_mobile_login_missing_username(self):
		"""Test that login fails when username is missing"""
		with self.assertRaises(frappe.exceptions.ValidationError):
			mobile_login(username=None, password="test123")

	def test_mobile_login_missing_password(self):
		"""Test that login fails when password is missing"""
		with self.assertRaises(frappe.exceptions.ValidationError):
			mobile_login(username="test@example.com", password=None)

	def test_issue_token_generates_api_key_when_missing(self):
		"""Test that _issue_token generates API key if user doesn't have one"""
		# Ensure user has no API key
		user = frappe.get_doc("User", "test.mobile@example.com")
		user.api_key = None
		user.save(ignore_permissions=True)
		frappe.db.commit()

		# Issue token
		result = _issue_token("test.mobile@example.com")

		# Verify API key was generated
		user.reload()
		self.assertIsNotNone(user.api_key)
		self.assertEqual(len(user.api_key), 15)
		self.assertEqual(result["api_key"], user.api_key)

	def test_issue_token_generates_new_api_secret(self):
		"""Test that _issue_token always generates a new API secret"""
		# First token
		result1 = _issue_token("test.mobile@example.com")
		
		# Second token
		result2 = _issue_token("test.mobile@example.com")

		# Verify different secrets
		self.assertNotEqual(result1["api_secret"], result2["api_secret"])

	def test_issue_token_returns_correct_structure(self):
		"""Test that _issue_token returns all required fields"""
		result = _issue_token("test.mobile@example.com")

		# Verify structure
		self.assertIn("status", result)
		self.assertIn("user", result)
		self.assertIn("api_key", result)
		self.assertIn("api_secret", result)

		# Verify values
		self.assertEqual(result["status"], "success")
		self.assertEqual(result["user"], "test.mobile@example.com")
		self.assertIsNotNone(result["api_key"])
		self.assertIsNotNone(result["api_secret"])

	def test_api_secret_length(self):
		"""Test that API secret has correct length"""
		result = _issue_token("test.mobile@example.com")
		
		self.assertEqual(len(result["api_secret"]), 20)

	def test_verify_otp_missing_username(self):
		"""Test that OTP verification fails without username"""
		with self.assertRaises(frappe.exceptions.ValidationError):
			verify_otp(username=None, verification_code="123456")

	def test_verify_otp_missing_code(self):
		"""Test that OTP verification fails without verification code"""
		with self.assertRaises(frappe.exceptions.ValidationError):
			verify_otp(username="test@example.com", verification_code=None)
