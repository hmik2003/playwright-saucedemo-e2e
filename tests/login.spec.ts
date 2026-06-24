import { test, expect } from '../fixtures/test-fixtures';
import { USERS } from '../fixtures/test-data';

test.describe('Login', () => {
  test.beforeEach(async ({ loginPage }) => {
    await loginPage.goto();
  });

  test('should login successfully with valid credentials', async ({ loginPage, inventoryPage }) => {
    await loginPage.login(USERS.standard.username, USERS.standard.password);
    await inventoryPage.expectLoaded();
  });

  test('should show error for locked out user', async ({ loginPage }) => {
    await loginPage.login(USERS.lockedOut.username, USERS.lockedOut.password);
    await loginPage.expectErrorMessage('Sorry, this user has been locked out');
  });

  test('should show error for invalid credentials', async ({ loginPage }) => {
    await loginPage.login('invalid_user', 'wrong_password');
    await loginPage.expectErrorMessage('Username and password do not match');
  });

  test('should show error when password is empty', async ({ loginPage }) => {
    await loginPage.login(USERS.standard.username, '');
    await loginPage.expectErrorMessage('Password is required');
  });

  test('should show error when username is empty', async ({ loginPage }) => {
    await loginPage.login('', USERS.standard.password);
    await loginPage.expectErrorMessage('Username is required');
  });
});
