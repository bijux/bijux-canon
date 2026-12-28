const { test, expect } = require('@playwright/test');
const canonical = 'https://bijux.io/bijux-canon/';
const article = '01-bijux-canon/foundation/platform-overview/';
for (const width of [390, 768]) {
  test.describe(`Canon reader ${width}px`, () => {
    test.beforeEach(async ({ page, browser }, info) => {
      info.annotations.push({ type: 'browser-version', description: browser.version() });
      await page.setViewportSize({ width, height: 900 });
      await page.route('**/*', route => {
        const url = new URL(route.request().url());
        return url.hostname === '127.0.0.1' || url.protocol === 'data:' ? route.continue() : route.abort();
      });
    });
    test('drawer keyboard opens, dismisses and restores focus', async ({ page }) => {
      await page.goto('./');
      const trigger = page.locator('[data-bijux-header-control="drawer-toggle"]');
      await expect(trigger).toBeVisible();
      await trigger.focus();
      await page.keyboard.press('Space');
      await expect(page.locator('#__drawer')).toBeChecked();
      await page.keyboard.press('Escape');
      await expect(page.locator('#__drawer')).not.toBeChecked();
      await expect(trigger).toBeFocused();
    });
    test('search returns actual Canon destinations', async ({ page }) => {
      await page.goto('./');
      const input = page.locator('input[data-md-component="search-query"]');
      await page.locator('label[for="__search"]').first().click();
      await input.fill('runtime');
      const results = page.locator('.md-search-result__link');
      await expect(results.first()).toBeVisible();
      const links = await results.evaluateAll(nodes => nodes.map(node => node.href));
      expect(links.length).toBeGreaterThan(0);
      for (const link of links) expect(new URL(link).pathname.startsWith('/bijux-canon/')).toBeTruthy();
    });
    test('trusted article navigation survives Back and Forward', async ({ page }) => {
      await page.goto(article);
      const original = page.url();
      const link = page.locator('.md-content a[href]').filter({ hasText: 'Package map' }).first();
      await expect(link).toBeVisible();
      await link.click();
      await expect(page).not.toHaveURL(original);
      const destination = page.url();
      await page.goBack(); await expect(page).toHaveURL(original);
      await expect(page.locator('main h1')).toBeVisible();
      await page.goForward(); await expect(page).toHaveURL(destination);
      await expect(page.locator('main h1')).toBeVisible();
    });
    test('canonical URLs and sitemap retain the configured public prefix', async ({ page, request }) => {
      await page.goto('bijux-canon/platform-overview/');
      await expect(page).toHaveURL(new RegExp('/bijux-canon/' + article + '$'));
      await expect(page.locator('link[rel="canonical"]')).toHaveAttribute('href', canonical + article);
      const response = await request.get('sitemap.xml');
      expect(response.status()).toBe(200);
      const urls = [...(await response.text()).matchAll(/<loc>(.*?)<\/loc>/g)].map(row => row[1]);
      expect(urls.length).toBeGreaterThan(1);
      for (const url of urls) expect(url.startsWith(canonical)).toBeTruthy();
    });
    test('actual authored diagrams render with accessible alternatives', async ({ page }) => {
      await page.goto(article);
      const diagrams = page.locator('.bijux-diagram');
      await expect(diagrams.first()).toBeVisible();
      await expect(diagrams.first().locator('svg')).toBeVisible();
      await expect(diagrams.first().locator('code')).toHaveCount(1);
      expect(await page.locator('body').evaluate(node => node.scrollWidth <= innerWidth + 1)).toBeTruthy();
    });
    test('reload preserves article identity without uncaught reader errors', async ({ page }) => {
      const errors = []; page.on('pageerror', error => errors.push(error.message));
      await page.goto(article); await page.reload();
      await expect(page.locator('main h1')).toBeVisible();
      await expect(page.locator('link[rel="canonical"]')).toHaveAttribute('href', canonical + article);
      expect(errors).toEqual([]);
    });
  });
}
