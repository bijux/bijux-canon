const { defineConfig } = require('@playwright/test');
const path = require('node:path');
const root = path.resolve(__dirname, '../../../..');
module.exports = defineConfig({
  testDir: __dirname,
  testMatch: 'publication.spec.cjs',
  retries: 0,
  workers: 1,
  timeout: 30000,
  outputDir: path.join(root, 'artifacts/website-security/reader-results'),
  reporter: [['list'], ['json', { outputFile: path.join(root, 'artifacts/website-security/reader.json') }],
    ['junit', { outputFile: path.join(root, 'artifacts/website-security/reader.xml') }]],
  projects: ['chromium', 'firefox', 'webkit'].map(browserName => ({ name: browserName, use: { browserName } })),
  use: { baseURL: 'http://127.0.0.1:8765/bijux-canon/', trace: 'retain-on-failure' },
  webServer: {
    command: `python3 "${__dirname}/server.py" "${root}/artifacts/root/docs/build-site"`,
    url: 'http://127.0.0.1:8765/bijux-canon/', reuseExistingServer: false,
  },
});
