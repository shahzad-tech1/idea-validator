import { test, expect } from '@playwright/test';
import { spawn, type ChildProcess } from 'node:child_process';
import path from 'node:path';
import os from 'node:os';

test('saved idea survives an actual gateway process restart', async ({ page }, info) => {
  test.setTimeout(120_000);
  const db = path.join(os.tmpdir(), `idea-restart-${process.pid}-${Date.now()}.sqlite`).replaceAll('\\', '/');
  const port = 25493;
  let gateway: ChildProcess | undefined;
  async function start() {
    gateway = spawn('python', ['-m', 'uvicorn', 'services.m1_gateway.main:app', '--host', '127.0.0.1', '--port', String(port)], {
      cwd: path.resolve('..'), env: { ...process.env, DATABASE_URL: `sqlite:///${db}`, M3_URL: 'http://127.0.0.1:25402', M11_URL: 'http://127.0.0.1:25411', CORS_ALLOW_ORIGINS: 'http://127.0.0.1:25373' },
      stdio: 'ignore',
    });
    await expect.poll(async () => { try { return (await fetch(`http://127.0.0.1:${port}/health`)).ok; } catch { return false; } }, { timeout: 30000 }).toBe(true);
  }
  async function stop() {
    const processToStop = gateway;
    if (!processToStop || processToStop.exitCode !== null) return;
    const exited = new Promise<void>(resolve => processToStop.once('exit', () => resolve()));
    processToStop.kill();
    await exited;
    gateway = undefined;
  }
  try {
    // Refuse to connect to an existing service before starting our own process.
    let portInUse = false;
    try { await fetch(`http://127.0.0.1:${port}/health`); portInUse = true; } catch { /* free */ }
    expect(portInUse).toBe(false);
    await start();
    await page.route('**/config.js', route => route.fulfill({ contentType: 'application/javascript', body: `window.__APP_CONFIG__ = { M1_API_BASE_URL: "http://127.0.0.1:${port}" };` }));
    await page.goto('/');
    await page.getByRole('button', { name: /need an account/i }).click();
    await page.getByLabel('Email').fill(`restart-${info.project.name}-${Date.now()}@example.test`);
    await page.getByLabel('Password').fill('test-password-123');
    await page.getByRole('button', { name: 'Sign up', exact: true }).click();
    await page.getByLabel('What niche should we explore?').fill('electronics manufacturing');
    await page.getByRole('button', { name: 'Start discover' }).click();
    await expect(page.getByText('Run status: completed')).toBeVisible({ timeout: 60000 });
    await page.getByRole('button', { name: 'View saved ideas' }).click();
    await page.locator('.idea-list .link-button').first().click();
    await page.getByLabel(/Hypothetical score/).fill('3');
    await page.getByRole('button', { name: 'Save What-If version' }).click();
    await expect(page.getByText('Create a version from v2')).toBeVisible();
    await stop();
    await start();
    await page.reload();
    await page.getByRole('button', { name: 'History', exact: true }).click();
    await page.locator('.idea-list .link-button').first().click();
    await expect(page.getByText('Create a version from v2')).toBeVisible();
  } finally { await stop(); }
});
