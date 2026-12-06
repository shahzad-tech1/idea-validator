// Real browser captures only. No DOM replacement, request mocking or result injection.
const { chromium } = require('D:/SCD_Project/frontend/node_modules/@playwright/test');
const fs = require('node:fs');
const path = require('node:path');
const crypto = require('node:crypto');
const out = path.resolve('docs/submission/final/screenshots');
fs.mkdirSync(out, { recursive: true });
const records = [];
async function capture(page, name, caption, requirement) {
  const file = path.join(out, name + '.png');
  await page.screenshot({ path: file, fullPage: false });
  records.push({ file: name + '.png', caption, requirement, url: page.url(), captured_at: new Date().toISOString(), sha256: crypto.createHash('sha256').update(fs.readFileSync(file)).digest('hex') });
  fs.writeFileSync(path.join(out, 'evidence-index.json'), JSON.stringify(records, null, 2));
}
(async () => {
  const browser = await chromium.launch({ headless: true, executablePath: 'C:/Program Files/Google/Chrome/Application/chrome.exe' });
  const page = await browser.newPage({ viewport: { width: 1366, height: 900 } });
  try {
    await page.goto('http://127.0.0.1:3001/');
    await capture(page, '01-authentication', 'Actual local website authentication screen.', 'U1');
    await page.getByRole('button', { name: /need an account/i }).click();
    await page.getByLabel('Email').fill(`submission-evidence-${Date.now()}@example.test`);
    await page.getByLabel('Password').fill(crypto.randomBytes(24).toString('base64url'));
    await page.getByRole('button', { name: 'Sign up', exact: true }).click();
    await page.getByRole('button', { name: 'Profile', exact: true }).click();
    for (const [label, value] of [['Skills', 'python, research, react'], ['Hours/week', '10'], ['Weeks available', '12'], ['Team size', '2']]) await page.getByLabel(label, {exact:true}).fill(value);
    await page.locator('select').nth(0).selectOption('laptop');
    await page.locator('select').nth(1).selectOption('course_project');
    await page.getByRole('button', {name:'Save profile',exact:true}).click();
    await page.getByText(/Saved profile v/).waitFor();
    await capture(page, '02-saved-profile', 'Profile persisted through the live API for a disposable demonstration account.', 'U1');
    await page.getByRole('button', { name: 'Discover / Validate', exact: true }).click();
    await page.getByLabel('What niche should we explore?', {exact:true}).fill(process.env.RETRIEVAL_DEMO_QUERY || 'What opportunities exist for helping university students find compatible teammates for course projects?');
    await capture(page, '03-discover-intake', 'Discover intake on the actual website.', 'U2');
    await page.getByRole('button', { name: 'Start discover', exact:true }).click();
    let completed = false;
    try { await page.getByText('Run status: completed', {exact:true}).waitFor({timeout:100000}); completed = true; } catch { }
    await capture(page, completed ? '04-discover-result' : '04-discover-observed-state', completed ? 'Live Discover completed; evidence and abstention are shown as returned.' : 'Actual Discover state after waiting 100 seconds; completion was not established.', 'U2,U3,U6,U10');
    if (completed) {
      await page.getByLabel('Workflow results').scrollIntoViewIfNeeded();
      await capture(page, '04b-discover-verdict', 'Actual Discover verdict and dimensional output; no values were changed.', 'U6,U10');
      const evidence = page.getByRole('heading', {name:'Evidence',exact:true});
      if(await evidence.count()) { await evidence.scrollIntoViewIfNeeded(); await capture(page,'04c-discover-citations','Actual retrieved source citations shown by the website.','M6,U6'); }
    }
    const links = await page.locator('a').evaluateAll(xs => xs.map(x=>x.href).filter(x=>/^https?:/.test(x)));
    fs.writeFileSync(path.join(out, 'website-observation.json'), JSON.stringify({completed, links, domains:[...new Set(links.map(x=>new URL(x).hostname))], captured_at:new Date().toISOString()},null,2));
    if (completed) {
      await page.getByRole('button',{name:'Validate',exact:true}).click();
      await page.getByLabel('What idea should we validate?',{exact:true}).fill('A self hosted password manager for small business teams');
      await page.getByRole('button',{name:'Start validate',exact:true}).click();
      try {await page.getByText('Run status: completed',{exact:true}).waitFor({timeout:100000});} catch { }
      await capture(page,'05-validate-observed-state','Actual Validate response/state; interpretation is recorded separately.','U5,U6,U10');
    }
    await page.getByRole('button', { name: 'History', exact:true }).click();
    await capture(page,'06-history','Saved idea history for the live demonstration account.','U9');
    await page.getByRole('button', { name: 'AgenticOps', exact:true }).click();
    await page.waitForTimeout(1500);
    await capture(page,'07-agenticops','Actual AgenticOps screen; any error or empty state is retained.','M13');
    await page.goto('http://127.0.0.1:18000/docs');
    await page.getByText('OpenAPI').first().waitFor({timeout:10000}).catch(()=>{});
    await capture(page,'08-api-documentation','Swagger documentation served by the running gateway.','M1,G2');
    console.log(JSON.stringify({capture_count:records.length,output:out}));
  } finally { await browser.close(); }
})().catch(e=>{console.error(e.message);process.exitCode=1;});
