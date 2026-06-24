import { expect, Page } from '@playwright/test';
import { BasePage } from './base.page';
import { ROUTES } from '../fixtures/test-data';

export class CheckoutPage extends BasePage {
  private readonly firstNameInput = this.page.locator('[data-test="firstName"]');
  private readonly lastNameInput = this.page.locator('[data-test="lastName"]');
  private readonly postalCodeInput = this.page.locator('[data-test="postalCode"]');
  private readonly continueButton = this.page.locator('[data-test="continue"]');
  private readonly finishButton = this.page.locator('[data-test="finish"]');
  private readonly cancelButton = this.page.locator('[data-test="cancel"]');
  private readonly errorMessage = this.page.locator('[data-test="error"]');
  private readonly summaryItems = this.page.locator('.cart_item');
  private readonly subtotalLabel = this.page.locator('.summary_subtotal_label');
  private readonly completeHeader = this.page.locator('.complete-header');

  async fillCustomerInfo(firstName: string, lastName: string, postalCode: string) {
    await this.firstNameInput.fill(firstName);
    await this.lastNameInput.fill(lastName);
    await this.postalCodeInput.fill(postalCode);
  }

  async continueToOverview() {
    await this.continueButton.click();
  }

  async finishOrder() {
    await this.finishButton.click();
  }

  async cancelCheckout() {
    await this.cancelButton.click();
  }

  async expectOnStepOne() {
    await expect(this.page).toHaveURL(new RegExp(ROUTES.checkoutStepOne.replace('.', '\\.')));
  }

  async expectOnStepTwo() {
    await expect(this.page).toHaveURL(new RegExp(ROUTES.checkoutStepTwo.replace('.', '\\.')));
  }

  async expectValidationError() {
    await expect(this.errorMessage).toBeVisible();
  }

  async expectOrderComplete() {
    await expect(this.page).toHaveURL(new RegExp(ROUTES.checkoutComplete.replace('.', '\\.')));
    await expect(this.completeHeader).toHaveText('Thank you for your order!');
  }

  async expectSummaryItemCount(count: number) {
    await expect(this.summaryItems).toHaveCount(count);
  }

  async getSubtotal(): Promise<number> {
    const text = await this.subtotalLabel.textContent();
    const match = text?.match(/[\d.]+/);
    return match ? parseFloat(match[0]) : 0;
  }
}
