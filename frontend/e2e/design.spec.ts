import { test, expect } from '@playwright/test';

test('themes, responsive routes, keyboard focus and honest empty/error states', async ({ page }, info) => {
  await page.goto('/');
  await page.waitForTimeout(500); // Let the documented entrance motion settle for visual capture.
  await page.screenshot({ path: info.outputPath('01-sign-in.png'), fullPage: true });
  await page.keyboard.press('Tab');
  await expect(page.getByRole('link', { name: 'Skip to content' })).toBeFocused();
  await page.getByRole('button', { name: 'Switch to dark theme' }).click();
  await expect(page.locator('html')).toHaveAttribute('data-theme', 'dark');
  await page.screenshot({ path: info.outputPath('02-dark-sign-in.png'), fullPage: true });
  await page.getByRole('button', { name: 'Switch to light theme' }).click();
  await page.getByRole('button', { name: /need an account/i }).click();
  await page.getByLabel('Email').fill('design-' + info.project.name + '-' + Date.now() + '@example.test');
  await page.getByLabel('Password').fill('test-password-123');
  await page.getByRole('button', { name: 'Sign up', exact: true }).click();
  await expect(page.getByRole('heading', { name: 'Research', exact: true })).toBeVisible();
  for (const route of ['Discover / Validate', 'Profile', 'History', 'AgenticOps']) {
    await page.getByRole('button', { name: route, exact: true }).click();
    if (route === 'History') await expect(page.getByText('No saved ideas yet.')).toBeVisible();
    if (route === 'AgenticOps') await expect(page.getByRole('heading', { name: 'Operational dashboard' })).toBeVisible();
    await expect.poll(() => page.evaluate(() => document.documentElement.scrollWidth <= innerWidth)).toBe(true);
    await page.waitForTimeout(400);
    await page.screenshot({ path: info.outputPath(route.replaceAll(/[^a-z]/gi, '-') + '.png'), fullPage: true });
  }
  if (info.project.name !== 'mobile') {
    await page.getByRole('button', { name: 'Collapse sidebar' }).click();
    await expect(page.getByRole('button', { name: 'Expand sidebar' })).toHaveAttribute('aria-expanded', 'false');
    await page.getByRole('button', { name: 'Expand sidebar' }).click();
  }
  await page.getByRole('button', { name: 'Switch to dark theme' }).click();
  await page.reload();
  await expect(page.locator('html')).toHaveAttribute('data-theme', 'dark');
  await page.getByRole('button', { name: 'History', exact: true }).click();
  await expect(page.getByText('No saved ideas yet.')).toBeVisible();
  await page.waitForTimeout(400);
  await page.screenshot({ path: info.outputPath('dark-workspace.png'), fullPage: true });
  await page.emulateMedia({ reducedMotion: 'reduce' });
  await expect.poll(() => page.locator('.page-content').evaluate(el => getComputedStyle(el).animationName)).toBe('none');
  await page.evaluate(() => sessionStorage.setItem('idea-validator-token', 'invalid'));
  await page.reload();
  await expect(page.getByRole('alert')).toBeVisible();
  await page.screenshot({ path: info.outputPath('error-state.png'), fullPage: true });
});
