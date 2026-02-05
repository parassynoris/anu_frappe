# import frappe
# from frappe import _
# from frappe.auth import LoginManager


# @frappe.whitelist(allow_guest=True)
# def mobile_login(username: str, password: str):
#     """
#     Mobile-safe login endpoint.
#     Returns API Key & API Secret for token-based auth.
#     """

#     if not username or not password:
#         frappe.throw(_("Username and password are required"))

#     # Authenticate user (no browser session usage)
#     login_manager = LoginManager()
#     login_manager.authenticate(user=username, pwd=password)

#     user = frappe.get_doc("User", username)

#     # Generate API key if missing
#     if not user.api_key:
#         user.api_key = frappe.generate_hash(length=15)

#     # Always rotate api_secret (mobile best practice)
#     api_secret = frappe.generate_hash(length=20)
#     user.api_secret = api_secret

#     user.save(ignore_permissions=True)

#     return {
#         "status": "success",
#         "user": user.name,
#         "api_key": user.api_key,
#         "api_secret": api_secret
#     }

import frappe
from frappe import _
from frappe.auth import LoginManager
from frappe.exceptions import AuthenticationError


@frappe.whitelist(allow_guest=True)
def mobile_login(username: str, password: str):
    if not username or not password:
        frappe.throw(_("Username and password are required"))

    login_manager = LoginManager()

    try:
        login_manager.authenticate(user=username, pwd=password)
    except AuthenticationError:
        # Verification required
        return {
            "status": "verification_required",
            "message": "Verification code required",
            "user": username
        }

    # If no verification required
    return _issue_token(username)

@frappe.whitelist(allow_guest=True)
def verify_otp(username: str, verification_code: str):
    if not username or not verification_code:
        frappe.throw(_("Username and verification code required"))

    login_manager = LoginManager()

    login_manager.authenticate(
        user=username,
        pwd=None,
        verification_code=verification_code
    )

    return _issue_token(username)


def _issue_token(username):
    user = frappe.get_doc("User", username)

    if not user.api_key:
        user.api_key = frappe.generate_hash(length=15)

    api_secret = frappe.generate_hash(length=20)
    user.api_secret = api_secret

    user.save(ignore_permissions=True)

    return {
        "status": "success",
        "user": user.name,
        "api_key": user.api_key,
        "api_secret": api_secret
    }
