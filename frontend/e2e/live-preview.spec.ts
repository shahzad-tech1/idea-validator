import { test, expect } from '@playwright/test';

test('live preview collects approved evidence and records the result', async ({ page }) => {
  test.setTimeout(120_000);
  await page.goto('/');
  await page.getByRole('button', { name: /need an account/i }).click();
  await page.getByLabel('Email').fill('preview-check-' + Date.now() + '@example.test');
  await page.getByLabel('Password').fill('DisposableCheck2026');
  await page.getByRole('button', { name: 'Sign up', exact: true }).click();
  await page.getByLabel('What niche should we explore?').fill('data visualization');
  await page.getByRole('button', { name: 'Start discover' }).click();
  await expect(page.getByText('Run status: completed', { exact: true })).toBeVisible({ timeout: 30_000 });
  await page.getByRole('button', { name: 'Validate', exact: true }).click();
  const idea = 'A web dashboard that helps small businesses track and visualize their sales data.';
  await page.getByLabel('What idea should we validate?').fill(idea);
  await page.getByRole('button', { name: 'Start validate' }).click();
  const approval = page.getByRole('button', { name: 'Approve', exact: true });
  await expect(approval).toBeVisible();
  await approval.click();
  await expect(page.getByText('Run status: completed', { exact: true })).toBeVisible({ timeout: 65_000 });
  await expect(page.getByText(/Scouting completed: [1-9]\d* fetched/)).toBeVisible();
  await page.getByRole('button', { name: 'View saved ideas' }).click();
  await expect(page.getByRole('button', { name: idea, exact: true })).toBeVisible();
  await page.getByRole('button', { name: 'AgenticOps', exact: true }).click();
  await expect(page.getByRole('heading', { name: 'Operational dashboard' })).toBeVisible();
  await expect(page.locator('.ops-dashboard ul li').first()).toBeVisible();
});
