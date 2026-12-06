/* global process, console */
import { spawn } from 'node:child_process';
import { existsSync, mkdirSync } from 'node:fs';
import path from 'node:path';
import os from 'node:os';
import { fileURLToPath } from 'node:url';

const frontend = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const root = path.dirname(frontend);
const artifacts = process.platform === 'win32' ? 'D:/SCD_Work/tmp/frontend-design-preview' : path.join(os.tmpdir(), 'frontend-design-preview');
mkdirSync(artifacts, { recursive: true });
const services = [
  ['m4-scouts', 25403], ['m6-knowledge-base', 25405], ['m7-analyst', 25407],
  ['m5-tool-layer', 25404], ['m6i-ingestion', 25406],
  ['m8-idea-gen', 25408], ['m9-scorers', 25409],
  ['m11_verdict', 25411], ['m12-guardrails', 25412],
  ['m13-agenticops', 25413], ['m3-orchestrator', 25402], ['m1_gateway', 25393],
];
// Refuse occupied ports: preview processes must own every listener they use.
const net = await import('node:net');
for (const port of [...services.map(([, p]) => p), 25373]) {
  await new Promise((resolve, reject) => {
    const server = net.createServer();
    server.once('error', () => reject(new Error('Preview port ' + port + ' is occupied. Stop that listener before previewing.')));
    server.listen(port, '127.0.0.1', () => server.close(resolve));
  });
}
const run = process.env.PREVIEW_RUN_ID || 'workspace';
if (!/^(workspace|[0-9]+)$/.test(run)) throw new Error('PREVIEW_RUN_ID must be workspace or a numeric run ID.');
const existingDatabase = path.join(artifacts, 'app-' + run + '.sqlite');
if (run !== 'workspace' && !existsSync(existingDatabase)) throw new Error('No preview database exists for that run ID.');
const env = {
  ...process.env, KB_CARDS_PATH: path.join(root, 'data/kb/cards.jsonl'),
  VITE_GATEWAY_URL: 'http://127.0.0.1:25393',
  KB_DYNAMIC_DB: artifacts + '/cards-' + run + '.sqlite', KB_EMBEDDING_PATH: '', M6_INGESTION_URL: '',
  DATABASE_URL: 'sqlite:///' + existingDatabase.replaceAll('\\', '/'),
  M13_TRACE_DB_PATH: artifacts + '/traces-' + run + '.sqlite',
  M3_URL: 'http://127.0.0.1:25402', M4_URL: 'http://127.0.0.1:25403',
  M6I_URL: 'http://127.0.0.1:25406',
  M5_URL: 'http://127.0.0.1:25404',
  M5_ALLOWED_DOMAINS: 'hn.algolia.com,api.stackexchange.com,api.github.com,api.crossref.org',
  M6_URL: 'http://127.0.0.1:25405', M7_URL: 'http://127.0.0.1:25407',
  M8_URL: 'http://127.0.0.1:25408', M9_URL: 'http://127.0.0.1:25409',
  M11_URL: 'http://127.0.0.1:25411', M12_URL: 'http://127.0.0.1:25412',
  M13_URL: 'http://127.0.0.1:25413', CORS_ALLOW_ORIGINS: 'http://127.0.0.1:25373',
};
const children = [];
let closing = false;
function stop(code = 0) {
  if (closing) return;
  closing = true;
  for (const child of children) if (child.exitCode === null) child.kill();
  process.exitCode = code;
}
process.on('SIGINT', () => stop());
process.on('SIGTERM', () => stop());
function launch(executable, args, cwd) {
  const child = spawn(executable, args, { cwd, env, stdio: 'inherit', windowsHide: true });
  children.push(child);
  child.on('error', error => { console.error(error.message); stop(1); });
  child.on('exit', code => { if (!closing) stop(code || 1); });
}
for (const [service, port] of services) {
  launch('python', ['-m', 'uvicorn', 'main:app', '--app-dir', 'services/' + service,
    '--host', '127.0.0.1', '--port', String(port)], root);
}
launch(process.execPath, [path.join(frontend, 'node_modules/vite/bin/vite.js'),
  '--host', '127.0.0.1', '--port', '25373', '--strictPort'], frontend);
console.log('Preview: http://127.0.0.1:25373 — Ctrl+C stops preview processes.');
