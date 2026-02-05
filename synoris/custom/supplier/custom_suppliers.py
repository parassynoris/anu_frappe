from erpnext.buying.doctype.supplier.supplier import Supplier
import frappe
import re
import requests
import time

PAN_REGEX = re.compile(r"^[A-Z]{5}[0-9]{4}[A-Z]{1}$")
GSTIN_REGEX = re.compile(
    r"^[0-9]{2}[A-Z]{5}[0-9]{4}[A-Z]{1}[1-9A-Z]{1}[A-Z]{1}[0-9A-Z]{1}$"
)

GST_API_URL = "http://103.182.210.78:9999/ulipGST"


class CustomSupplier(Supplier):

    def validate(self):
        super().validate()
        self.validate_duplicate_supplier()

        # Only one checkbox allowed
        if self.custom_verified_gstin and self.custom_unverified_gstin:
            frappe.throw(
                "Please select either Verified GSTIN or Unverified GSTIN, not both."
            )

        # VERIFIED GSTIN FLOW
        if self.custom_verified_gstin:
            if not self.custom_gstin_number:
                frappe.throw("GSTIN Number is mandatory for Verified GSTIN suppliers.")

            if not self.custom_pan_number:
                frappe.throw("PAN Number is mandatory for Verified GSTIN suppliers.")

            self.extract_pan_from_gstin()
            self.validate_pan_gstin()

        # UNVERIFIED GSTIN FLOW
        elif self.custom_unverified_gstin:
            self.validate_pan_only()


    def validate_duplicate_supplier(self):
        if frappe.db.exists(
            "Supplier",
            {
                "supplier_name": self.supplier_name,
                "name": ["!=", self.name],
            },
        ):
            frappe.throw("Supplier with this name already exists.")


    def extract_pan_from_gstin(self):
        """
        Extract PAN from GSTIN ONLY for verified GSTIN.
        """
        if not self.custom_verified_gstin:
            return

        if self.custom_gstin_number:
            gstin = self.custom_gstin_number.upper().strip()

            if len(gstin) == 15:
                pan_from_gstin = gstin[2:12]

                if PAN_REGEX.match(pan_from_gstin):
                    self.custom_pan_number = pan_from_gstin
        else:
            self.custom_pan_number = ""


    def validate_pan_gstin(self):
        """
        Full PAN + GSTIN validation with API verification
        (Verified GSTIN only)
        """
        if not self.custom_verified_gstin:
            return

        errors = []

        # PAN validation
        self.custom_pan_number = self.custom_pan_number.upper()
        if not PAN_REGEX.match(self.custom_pan_number):
            errors.append("Invalid PAN Number format. Example: ABCDE1234F")

        # GSTIN validation
        self.custom_gstin_number = self.custom_gstin_number.upper()

        invalid_chars = {
            ch for ch in self.custom_gstin_number
            if not re.match(r"[A-Z0-9]", ch)
        }

        if invalid_chars:
            errors.append(
                f"GSTIN contains invalid characters: {', '.join(sorted(invalid_chars))}. "
                "Only letters and numbers are allowed."
            )

        elif not GSTIN_REGEX.match(self.custom_gstin_number):
            errors.append(
                "Invalid GSTIN format. Example: 27ABCDE1234F1Z5"
            )

        else:
            # GST API Verification
            try:
                max_retries = 3
                retry_delay = 2

                for attempt in range(max_retries):
                    try:
                        response = requests.post(
                            GST_API_URL,
                            json={"gstIN": self.custom_gstin_number},
                            timeout=30,
                        )
                        break
                    except requests.exceptions.Timeout:
                        if attempt == max_retries - 1:
                            raise
                        time.sleep(retry_delay)

                if response.status_code == 200:
                    data = response.json()

                    if data.get("error") == "false" and data.get("code") == "200":
                        response_data = data.get("response", [])
                        if response_data:
                            gst_data = response_data[0]
                            if gst_data.get("responseStatus") == "SUCCESS":
                                taxpayer_info = gst_data.get("response")
                                if not (
                                    taxpayer_info
                                    and taxpayer_info.get("gstnStatus") == "Active"
                                ):
                                    errors.append(
                                        "GSTIN verification failed. GSTIN is not Active."
                                    )
                            else:
                                errors.append(
                                    gst_data.get("message")
                                    or "GSTIN verification failed."
                                )
                        else:
                            errors.append("GSTIN verification failed.")
                    else:
                        errors.append(
                            data.get("message")
                            or "GSTIN verification failed."
                        )
                else:
                    errors.append("Unable to verify GSTIN. Please try again later.")

            except requests.exceptions.Timeout:
                errors.append("GSTIN verification timeout. Please try again later.")
            except requests.exceptions.RequestException:
                errors.append(
                    "Unable to verify GSTIN. Please check your internet connection."
                )
            except Exception:
                errors.append("Unable to verify GSTIN. Please try again later.")

        if errors:
            frappe.throw("\n".join(errors))

    def validate_pan_only(self):
        """
        PAN-only validation (Unverified GSTIN)
        """
        if not self.custom_pan_number:
            frappe.throw("PAN Number is mandatory for Unverified GSTIN suppliers.")

        self.custom_pan_number = self.custom_pan_number.upper()

        if not PAN_REGEX.match(self.custom_pan_number):
            frappe.throw("Invalid PAN Number format. Example: ABCDE1234F")
