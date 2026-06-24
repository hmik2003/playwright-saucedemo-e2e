import { test, expect } from '../fixtures/test-fixtures';
import { CHECKOUT, PRODUCTS } from '../fixtures/test-data';

test.describe('Checkout', () => {
  test.beforeEach(async ({ authenticatedInventory, cartPage, checkoutPage }) => {
    await authenticatedInventory.addProductToCart(PRODUCTS.backpack);
    await authenticatedInventory.openCart();
    await cartPage.proceedToCheckout();
    await checkoutPage.expectOnStepOne();
  });

  test('should complete checkout with valid customer info', async ({ checkoutPage }) => {
    await checkoutPage.fillCustomerInfo(
      CHECKOUT.firstName,
      CHECKOUT.lastName,
      CHECKOUT.postalCode,
    );
    await checkoutPage.continueToOverview();
    await checkoutPage.expectOnStepTwo();
    await checkoutPage.expectSummaryItemCount(1);
    await checkoutPage.finishOrder();
    await checkoutPage.expectOrderComplete();
  });

  test('should show validation error when fields are empty', async ({ checkoutPage }) => {
    await checkoutPage.continueToOverview();
    await checkoutPage.expectValidationError();
  });

  test('should cancel checkout and return to cart', async ({ checkoutPage, cartPage }) => {
    await checkoutPage.cancelCheckout();
    await cartPage.expectLoaded();
  });

  test('should display correct subtotal on overview', async ({ checkoutPage }) => {
    await checkoutPage.fillCustomerInfo(
      CHECKOUT.firstName,
      CHECKOUT.lastName,
      CHECKOUT.postalCode,
    );
    await checkoutPage.continueToOverview();
    const subtotal = await checkoutPage.getSubtotal();
    expect(subtotal).toBeGreaterThan(0);
  });
});
