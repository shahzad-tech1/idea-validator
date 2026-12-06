import { expect, test } from '@playwright/test';

test('education searches show provisional results without a false blocker', async ({ page }) => {
  test.setTimeout(120_000);
  await page.goto('/');
  await page.getByRole('button', { name: /need an account/i }).click();
  await page.getByLabel('Email').fill(`education-${Date.now()}@example.test`);
  await page.getByLabel('Password').fill('test-password-123');
  await page.getByRole('button', { name: 'Sign up', exact: true }).click();
  await page.getByLabel('What niche should we explore?').fill('education tools for university students');
  await page.getByRole('button', { name: 'Start discover' }).click();
  await expect(page.getByText('Run status: completed')).toBeVisible({ timeout: 60_000 });
  await expect(page.getByRole('heading', { name: /Learning resource navigator/ })).toBeVisible();
  await expect(page.getByText('Legal or safety blocker detected')).toHaveCount(0);
  await expect(page.getByText('Scores are provisional', { exact: false }).first()).toBeVisible();
  await expect(page.getByText('Not assessed').first()).toBeVisible();
  await page.getByRole('button', { name: 'Validate', exact: true }).click();
  await expect(page.getByLabel('What idea should we validate?')).toHaveValue('');
  await page.getByLabel('What idea should we validate?').fill('A study planner for university students');
  await page.getByRole('button', { name: 'Start validate' }).click();
  await expect(page.getByText('Run status: completed')).toBeVisible({ timeout: 60_000 });
  await expect(page.getByRole('heading', { name: 'A study planner for university students' })).toBeVisible();
  await expect(page.getByText('Legal or safety blocker detected')).toHaveCount(0);
});
