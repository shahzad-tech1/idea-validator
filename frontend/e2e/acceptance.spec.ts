import { test, expect, type Page } from '@playwright/test';

async function register(page: Page, name: string) {
  await page.goto('/');
  await page.getByRole('button', { name: /need an account/i }).click();
  await page.getByLabel('Email').fill(name + '-' + Date.now() + '@example.test');
  await page.getByLabel('Password').fill('test-password-123');
  await page.getByRole('button', { name: 'Sign up', exact: true }).click();
  await expect(page.getByRole('button', { name: 'Profile', exact: true })).toBeVisible();
}

async function finish(page: Page) {
  let answered = false;
  for (let i = 0; i < 60; i++) {
    if (await page.getByText('Run status: completed', { exact: true }).isVisible()) return;
    const questions = page.getByRole('form', { name: 'Clarifying questions' });
    if (!answered && await questions.isVisible()) {
      for (const input of await questions.locator('input').all()) {
        await input.fill('for users');
      }
      await page.getByRole('button', { name: 'Continue validation' }).click();
      answered = true;
    }
    if (await page.getByRole('button', { name: 'Decline', exact: true }).isVisible()) {
      await page.getByRole('button', { name: 'Decline', exact: true }).click();
    }
    await expect(page.getByText('Run status: failed', { exact: true })).toHaveCount(0);
    await page.waitForTimeout(500);
  }
  await expect(page.getByText('Run status: completed', { exact: true })).toBeVisible();
}

test('account, profile, Discover, Validate, saved ideas, compare, what-if and challenge', async ({ page }, info) => {
  await register(page, info.project.name);
  await page.getByRole('button', { name: 'Profile', exact: true }).click();
  await page.getByLabel('Hours/week').fill('12');
  await page.getByRole('button', { name: 'Save profile' }).click();
  await expect(page.getByText(/Saved profile v/)).toBeVisible();
  await page.reload();
  await page.getByRole('button', { name: 'Profile', exact: true }).click();
  await expect(page.getByLabel('Hours/week')).toHaveValue('12');
  await page.getByRole('button', { name: 'Discover / Validate', exact: true }).click();
  await page.getByLabel('What niche should we explore?').fill('data visualization');
  await page.getByRole('button', { name: 'Start discover' }).click();
  await finish(page);
  await expect(page.getByLabel('Workflow results')).toBeVisible();
  await page.getByRole('button', { name: 'Validate', exact: true }).click();
  await page.getByLabel('What idea should we validate?').fill('data visualization dashboard');
  await page.getByRole('button', { name: 'Start validate' }).click();
  await expect(page.getByRole('form', { name: 'Clarifying questions' })).toBeVisible();
  await finish(page);
  await page.getByRole('button', { name: 'View saved ideas' }).click();
  const checks = page.getByRole('checkbox', { name: /^Compare / });
  await expect.poll(() => checks.count()).toBeGreaterThanOrEqual(2);
  await checks.nth(0).check();
  await checks.nth(1).check();
  await expect(page.getByRole('heading', { name: 'Compare ideas' })).toBeVisible();
  await page.locator('.idea-list .link-button').first().click();
  await expect(page.getByRole('heading', { name: 'Version history' })).toBeVisible();
  await page.getByLabel(/Hypothetical score/).fill('3');
  await page.getByRole('button', { name: 'Save What-If version' }).click();
  await expect(page.getByText('Create a version from v2')).toBeVisible();
  await page.getByLabel('Change type').selectOption('challenge');
  const quote = await page.locator('section.card blockquote').first().textContent();
  expect(quote).toBeTruthy();
  await page.getByLabel('Objection').fill(quote!.trim().slice(0, 40));
  await page.getByRole('button', { name: 'Save Challenge version' }).click();
  await expect(page.getByText('Create a version from v3')).toBeVisible();
  await page.reload();
  await page.getByRole('button', { name: 'History', exact: true }).click();
  await page.locator('.idea-list .link-button').first().click();
  await expect(page.getByText('Create a version from v3')).toBeVisible();
  await page.screenshot({ path: info.outputPath('completed.png'), fullPage: true });
});

test('budget gate declines scouting without reporting a workflow failure', async ({ page }, info) => {
  await register(page, 'budget-' + info.project.name);
  await page.getByLabel('What niche should we explore?').fill('zxqv underwater teleportation');
  await page.getByRole('button', { name: 'Start discover' }).click();
  await expect(page.getByRole('button', { name: 'Decline', exact: true })).toBeVisible();
  await page.getByRole('button', { name: 'Decline', exact: true }).click();
  await expect(page.getByText('Run status: declined', { exact: true })).toBeVisible();
  await expect(page.getByRole('alert')).toHaveCount(0);
});
