/* global document, innerWidth, sessionStorage, process */
import { test, expect } from '@playwright/test';

test.beforeEach(async ({ page }) => {
  await page.route('**/config.js', route => route.fulfill({
    contentType: 'application/javascript',
    body: 'window.__APP_CONFIG__ = { M1_API_BASE_URL: "http://127.0.0.1:25393" };',
  }));
});

test('registration, navigation, profile persistence and sign out', async ({ page }, testInfo) => {
  const errors = [];
  page.on('pageerror', error => errors.push(error.message));
  await page.goto('/');
  await page.getByRole('button', { name: /need an account/i }).click();
  await page.getByLabel('Email').fill(`audit-${testInfo.project.name}-${Date.now()}@example.test`);
  await page.getByLabel('Password').fill('test-password-123');
  const registration = page.waitForResponse(response => response.url().endsWith('/auth/register'));
  await page.getByRole('button', { name: 'Sign up', exact: true }).click();
  expect((await registration).status()).toBe(201);
  await page.getByRole('button', { name: 'Profile', exact: true }).click();
  await page.getByLabel('Hours/week').fill('12');
  await page.getByRole('button', { name: 'Save profile' }).click();
  await expect(page.getByText(/Saved profile v/)).toBeVisible();
  await page.reload();
  await page.getByRole('button', { name: 'Profile', exact: true }).click();
  await expect(page.getByLabel('Hours/week')).toHaveValue('12');
  await page.getByRole('button', { name: 'History', exact: true }).click();
  await expect(page.getByRole('button', { name: 'History', exact: true })).toHaveAttribute('aria-current', 'page');
  await page.getByRole('button', { name: 'Sign out' }).click();
  await expect(page.getByRole('button', { name: 'Sign in', exact: true })).toBeVisible();
  expect(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth)).toBe(true);
  expect(errors).toEqual([]);
});

test('invalid stored token offers recovery', async ({ page }) => {
  await page.addInitScript(() => sessionStorage.setItem('idea-validator-token', 'invalid'));
  await page.goto('/');
  await expect(page.getByRole('alert')).toBeVisible();
  await page.getByRole('button', { name: 'Sign out' }).click();
  await expect(page.getByRole('button', { name: 'Sign in', exact: true })).toBeVisible();
});

test('keyboard and native form validation work', async ({ page }) => {
  await page.goto('/');
  await page.keyboard.press('Tab');
  await expect(page.getByLabel('Email')).toBeFocused();
  await page.getByRole('button', { name: 'Sign in', exact: true }).click();
  await expect(page.getByLabel('Email')).toBeFocused();
  expect(await page.getByLabel('Email').evaluate(input => input.validity.valueMissing)).toBe(true);
});

test('profile save displays a failed response', async ({ page }, testInfo) => {
  await page.goto('/');
  await page.getByRole('button', { name: /need an account/i }).click();
  await page.getByLabel('Email').fill(`failure-${testInfo.project.name}-${Date.now()}@example.test`);
  await page.getByLabel('Password').fill('test-password-123');
  await page.getByRole('button', { name: 'Sign up', exact: true }).click();
  await page.getByRole('button', { name: 'Profile', exact: true }).click();
  await page.route('**/profile', route => route.request().method() === 'PUT'
    ? route.fulfill({ status: 503, json: { detail: { message: 'Profile service unavailable' } } })
    : route.continue());
  await page.getByRole('button', { name: 'Save profile' }).click();
  await expect(page.getByRole('alert')).toHaveText('Profile service unavailable');
});

test('unavailable orchestrator displays a workflow failure', async ({ page }, testInfo) => {
  test.skip(process.env.PLAYWRIGHT_M3_UNAVAILABLE !== '1', 'Run separately with PLAYWRIGHT_M3_UNAVAILABLE=1');
  await page.goto('/');
  await page.getByRole('button', { name: /need an account/i }).click();
  await page.getByLabel('Email').fill(`unavailable-${testInfo.project.name}-${Date.now()}@example.test`);
  await page.getByLabel('Password').fill('test-password-123');
  await page.getByRole('button', { name: 'Sign up', exact: true }).click();
  await page.getByLabel('What niche should we explore?').fill('Research tools');
  await page.getByRole('button', { name: 'Start discover' }).click();
  await expect(page.getByRole('alert')).toContainText('Workflow could not complete', { timeout: 20000 });
});
