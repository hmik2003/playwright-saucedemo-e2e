from fixtures.test_data import SORT_OPTIONS
from utils.helpers import (
    is_sorted_alphabetically,
    is_sorted_ascending,
    is_sorted_descending,
)


class TestSorting:
    def test_sort_name_a_to_z(self, authenticated_inventory):
        authenticated_inventory.sort_by(SORT_OPTIONS["name_asc"])
        names = authenticated_inventory.get_product_names()
        assert is_sorted_alphabetically(names, "asc")

    def test_sort_name_z_to_a(self, authenticated_inventory):
        authenticated_inventory.sort_by(SORT_OPTIONS["name_desc"])
        names = authenticated_inventory.get_product_names()
        assert is_sorted_alphabetically(names, "desc")

    def test_sort_price_low_to_high(self, authenticated_inventory):
        authenticated_inventory.sort_by(SORT_OPTIONS["price_low_high"])
        prices = authenticated_inventory.get_product_prices()
        assert is_sorted_ascending(prices)

    def test_sort_price_high_to_low(self, authenticated_inventory):
        authenticated_inventory.sort_by(SORT_OPTIONS["price_high_low"])
        prices = authenticated_inventory.get_product_prices()
        assert is_sorted_descending(prices)
