"""What a customer should see in the shop. The site publishes the users and the password on its login page."""

from decimal import Decimal

PASSWORD = "secret_sauce"

PRICES = {
    "Sauce Labs Backpack": Decimal("29.99"),
    "Sauce Labs Bike Light": Decimal("9.99"),
    "Sauce Labs Bolt T-Shirt": Decimal("15.99"),
    "Sauce Labs Fleece Jacket": Decimal("49.99"),
    "Sauce Labs Onesie": Decimal("7.99"),
    "Test.allTheThings() T-Shirt (Red)": Decimal("15.99"),
}
TAX_RATE = Decimal("0.08")
