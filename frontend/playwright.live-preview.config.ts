import { defineConfig } from '@playwright/test';

export default defineConfig({
  testDir: './e2e',
  testMatch: 'live-preview.spec.ts',
  outputDir: 'D:/SCD_Work/tmp/frontend-design-preview/browser-results',
  use: {
    baseURL: 'http://127.0.0.1:25373',
    browserName: 'chromium',
    launchOptions: { executablePath: 'C:/Program Files/Google/Chrome/Application/chrome.exe' },
  },
});
