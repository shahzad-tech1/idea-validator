import { defineConfig } from '@playwright/test';
import path from 'node:path';

const root = path.resolve('..');
const artifactRoot = 'D:/SCD_Work/tmp/frontend-design';
const runId = Date.now();
const env = {
  M13_TRACE_DB_PATH: artifactRoot + '/traces-' + runId + '.sqlite',
  KB_CARDS_PATH: path.join(root, 'data/kb/cards.jsonl'),
  KB_DYNAMIC_DB: '',
  M6_INGESTION_URL: '',
  M4_URL: 'http://127.0.0.1:25403',
  M6_URL: 'http://127.0.0.1:25405',
  M7_URL: 'http://127.0.0.1:25407',
  M8_URL: 'http://127.0.0.1:25408',
  M9_URL: 'http://127.0.0.1:25409',
  M11_URL: 'http://127.0.0.1:25411',
  M12_URL: 'http://127.0.0.1:25412',
  M13_URL: 'http://127.0.0.1:25413',
  DATABASE_URL: 'sqlite:///' + artifactRoot + '/app-' + runId + '.sqlite',
  M3_URL: 'http://127.0.0.1:25402',
  CORS_ALLOW_ORIGINS: 'http://127.0.0.1:25373',
};
export default defineConfig({
  testDir: './e2e',
  testMatch: /(?:acceptance|workflow|restart|design).spec.ts/,
  outputDir: artifactRoot + '/browser-results',
  reporter: [['list'], ['json', { outputFile: artifactRoot + '/results.json' }]],
  timeout: 120000,
  workers: 1,
  projects: [
    { name: 'desktop', use: { viewport: { width: 1280, height: 800 } } },
    { name: 'tablet', use: { viewport: { width: 820, height: 1180 } } },
    { name: 'mobile', use: { viewport: { width: 375, height: 812 } } },
  ],
  use: {
    baseURL: 'http://127.0.0.1:25373',
    browserName: 'chromium',
    launchOptions: { executablePath: 'C:/Program Files/Google/Chrome/Application/chrome.exe' },
    trace: 'retain-on-failure',
    screenshot: 'only-on-failure',
  },
  webServer: [
    ...[
      ['m6-knowledge-base', '25405'], ['m7-analyst', '25407'],
      ['m8-idea-gen', '25408'], ['m9-scorers', '25409'],
      ['m11_verdict', '25411'], ['m12-guardrails', '25412'],
      ['m13-agenticops', '25413'], ['m3-orchestrator', '25402'],
      ['m1_gateway', '25393'],
    ].map(([service, port]) => ({
      command: 'python -m uvicorn main:app --app-dir services/' + service + ' --host 127.0.0.1 --port ' + port,
      cwd: root, env, url: 'http://127.0.0.1:' + port + '/health',
      reuseExistingServer: false, timeout: 30000,
    })),
    {
      command: 'npm.cmd run dev -- --host 127.0.0.1 --port 25373 --strictPort --bypass-lock',
      env: { VITE_GATEWAY_URL: 'http://127.0.0.1:25393' },
      url: 'http://127.0.0.1:25373', reuseExistingServer: false,
    },
  ],
});
