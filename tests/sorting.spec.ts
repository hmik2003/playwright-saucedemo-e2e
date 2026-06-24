import { test, expect } from '../fixtures/test-fixtures';
import { SORT_OPTIONS } from '../fixtures/test-data';
import {
  isSortedAlphabetically,
  isSortedAscending,
  isSortedDescending,
} from '../utils/helpers';

test.describe('Product Sorting', () => {
  test.beforeEach(async ({ authenticatedInventory }) => {
    await authenticatedInventory.expectLoaded();
  });

  test('should sort products by name A to Z', async ({ authenticatedInventory }) => {
    await authenticatedInventory.sortBy(SORT_OPTIONS.nameAsc);
    const names = await authenticatedInventory.getProductNames();
    expect(isSortedAlphabetically(names, 'asc')).toBe(true);
  });

  test('should sort products by name Z to A', async ({ authenticatedInventory }) => {
    await authenticatedInventory.sortBy(SORT_OPTIONS.nameDesc);
    const names = await authenticatedInventory.getProductNames();
    expect(isSortedAlphabetically(names, 'desc')).toBe(true);
  });

  test('should sort products by price low to high', async ({ authenticatedInventory }) => {
    await authenticatedInventory.sortBy(SORT_OPTIONS.priceLowHigh);
    const prices = await authenticatedInventory.getProductPrices();
    expect(isSortedAscending(prices)).toBe(true);
  });

  test('should sort products by price high to low', async ({ authenticatedInventory }) => {
    await authenticatedInventory.sortBy(SORT_OPTIONS.priceHighLow);
    const prices = await authenticatedInventory.getProductPrices();
    expect(isSortedDescending(prices)).toBe(true);
  });
});
