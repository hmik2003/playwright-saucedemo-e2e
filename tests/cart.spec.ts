import { test, expect } from '../fixtures/test-fixtures';
import { PRODUCTS } from '../fixtures/test-data';

test.describe('Shopping Cart', () => {
  test('should add a single product to cart', async ({ authenticatedInventory, cartPage }) => {
    await authenticatedInventory.addProductToCart(PRODUCTS.backpack);
    await authenticatedInventory.expectCartBadgeCount(1);
    await authenticatedInventory.openCart();
    await cartPage.expectLoaded();
    await cartPage.expectProductInCart(PRODUCTS.backpack);
  });

  test('should add multiple products to cart', async ({ authenticatedInventory, cartPage }) => {
    await authenticatedInventory.addProductToCart(PRODUCTS.backpack);
    await authenticatedInventory.addProductToCart(PRODUCTS.bikeLight);
    await authenticatedInventory.addProductToCart(PRODUCTS.boltTshirt);
    await authenticatedInventory.expectCartBadgeCount(3);
    await authenticatedInventory.openCart();
    await cartPage.expectItemCount(3);
  });

  test('should remove product from cart', async ({ authenticatedInventory, cartPage }) => {
    await authenticatedInventory.addProductToCart(PRODUCTS.backpack);
    await authenticatedInventory.addProductToCart(PRODUCTS.bikeLight);
    await authenticatedInventory.openCart();
    await cartPage.removeProduct(PRODUCTS.backpack);
    await cartPage.expectItemCount(1);
    await cartPage.expectProductInCart(PRODUCTS.bikeLight);
  });

  test('should continue shopping from cart', async ({ authenticatedInventory, cartPage, inventoryPage }) => {
    await authenticatedInventory.addProductToCart(PRODUCTS.fleeceJacket);
    await authenticatedInventory.openCart();
    await cartPage.continueShopping();
    await inventoryPage.expectLoaded();
  });
});
