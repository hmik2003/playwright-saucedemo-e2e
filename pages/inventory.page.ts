import { expect, Page } from '@playwright/test';
import { BasePage } from './base.page';
import { ROUTES } from '../fixtures/test-data';

export class InventoryPage extends BasePage {
  private readonly title = this.page.locator('.title');
  private readonly inventoryItems = this.page.locator('.inventory_item');
  private readonly sortDropdown = this.page.locator('[data-test="product-sort-container"]');
  private readonly cartBadge = this.page.locator('.shopping_cart_badge');
  private readonly cartLink = this.page.locator('.shopping_cart_link');

  async expectLoaded() {
    await expect(this.page).toHaveURL(new RegExp(ROUTES.inventory.replace('.', '\\.')));
    await expect(this.title).toHaveText('Products');
  }

  async addProductToCart(productName: string) {
    const item = this.inventoryItems.filter({ hasText: productName });
    await item.locator('button').click();
  }

  async removeProductFromCart(productName: string) {
    const item = this.inventoryItems.filter({ hasText: productName });
    await item.locator('button').click();
  }

  async sortBy(value: string) {
    await this.sortDropdown.selectOption(value);
  }

  async getProductNames(): Promise<string[]> {
    return this.page.locator('.inventory_item_name').allTextContents();
  }

  async getProductPrices(): Promise<number[]> {
    const prices = await this.page.locator('.inventory_item_price').allTextContents();
    return prices.map((p) => parseFloat(p.replace('$', '')));
  }

  async expectCartBadgeCount(count: number) {
    if (count === 0) {
      await expect(this.cartBadge).toHaveCount(0);
    } else {
      await expect(this.cartBadge).toHaveText(String(count));
    }
  }

  async openCart() {
    await this.cartLink.click();
  }
}
