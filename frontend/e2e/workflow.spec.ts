import { test, expect } from '@playwright/test';

test('register, update profile, reload and sign in with persisted account', async ({ page }) => {
  const email = `browser-${Date.now()}@example.test`;
  const password = 'test-password-123';
  await page.goto('/');
  await page.getByRole('button', { name: 'Need an account? Sign up' }).click();
  await page.getByLabel('Email').fill(email);
  await page.getByLabel('Password').fill(password);
  await page.getByRole('button', { name: 'Sign up', exact: true }).click();
  await expect(page.getByRole('button', { name: 'Profile', exact: true })).toBeVisible();
  await page.getByRole('button', { name: 'Profile', exact: true }).click();
  await page.getByLabel('Hours/week').fill('12');
  await page.getByRole('button', { name: 'Save profile' }).click();
  await expect(page.getByText(/Saved profile v/)).toBeVisible();
  await page.reload();
  await page.getByRole('button', { name: 'Profile', exact: true }).click();
  await expect(page.getByLabel('Hours/week')).toHaveValue('12');
  await page.evaluate(() => sessionStorage.removeItem('idea-validator-token'));
  await page.reload();
  await page.getByLabel('Email').fill(email);
  await page.getByLabel('Password').fill(password);
  await page.getByRole('button', { name: 'Sign in', exact: true }).click();
  await expect(page.getByRole('button', { name: 'Profile', exact: true })).toBeVisible();
  await page.getByRole('button', { name: 'History', exact: true }).click();
  await expect(page.getByText('No saved ideas yet.')).toBeVisible();
});
