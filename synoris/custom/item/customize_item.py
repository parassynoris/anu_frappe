from erpnext.stock.doctype.item.item import Item
import frappe
import re

class CustomizeItem(Item):

    def autoname(self):
        # Generate item_code BEFORE validation
        self.set_custom_item_code()
        self.name = self.item_code   # IMPORTANT when autoname = item_code

    def validate(self):
        super().validate()
        self.validate_mandatory_fields()
        self.validate_not_only_numeric()
        self.validate_special_characters()
        self.validate_unique_item_name()

    #  VALIDATIONS  #

    def validate_not_only_numeric(self):
        if self.item_name and not any(ch.isalpha() for ch in self.item_name.strip()):
            frappe.throw("Item Name must be alphanumeric and cannot be only numbers.")

    def validate_special_characters(self):
        if not self.item_name:
            return

        pattern = r'^[a-zA-Z0-9\s\-_]+$'
        if not re.match(pattern, self.item_name):
            invalid_chars = {
                ch for ch in self.item_name
                if not re.match(r'[a-zA-Z0-9\s\-_]', ch)
            }
            frappe.throw(
                f"Item Name contains invalid characters: "
                f"{', '.join(sorted(invalid_chars))}. "
                "Only letters, numbers, space, - and _ are allowed."
            )

    def validate_mandatory_fields(self):
        if not self.item_name:
            frappe.throw("Item Name is mandatory.")

        if not self.stock_uom:
            frappe.throw("Default Unit of Measure (UOM) is mandatory.")

        selected = [
            self.is_stock_item,
            self.is_fixed_asset,
            self.custom_is_service,
        ]

        count = sum(1 for x in selected if x)

        if count == 0:
            frappe.throw(
                "Select exactly one: Maintain Stock, Is Fixed Asset, or Is Service."
            )

        if count > 1:
            frappe.throw(
                "Only one of Maintain Stock, Is Fixed Asset, or Is Service can be selected."
            )

    def validate_unique_item_name(self):
        if frappe.db.exists(
            "Item",
            {"item_name": self.item_name, "name": ["!=", self.name]},
        ):
            frappe.throw("Item already exists.")

    #  ITEM CODE GENERATION  #

    def set_custom_item_code(self):
        if self.item_code:
            return

        if self.is_stock_item:
            prefix = "INV/"
        elif self.is_fixed_asset:
            prefix = "FA/"
        elif self.custom_is_service:
            prefix = "SR/"
        else:
            prefix = "OTH/"

        last = frappe.db.sql(
            """
            SELECT item_code
            FROM `tabItem`
            WHERE item_code LIKE %s
            ORDER BY item_code DESC
            LIMIT 1
            """,
            (f"{prefix}%",),
        )

        last_num = int(last[0][0].split("/")[-1]) + 1 if last else 1
        self.item_code = f"{prefix}{last_num:06d}"
