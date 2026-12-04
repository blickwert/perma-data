// Logo der Website als PNG für WordPress (Website-Logo und Website-Icon).
// Quelle: wordpress/themes/perma-mind/assets/images/logo.svg  ->  wordpress/content/branding/*.png
// Aufruf: node scripts/build_branding.js   (braucht Playwright mit Chromium)
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');

const root = path.resolve(__dirname, '..');
const svg = fs.readFileSync(path.join(root, 'wordpress/themes/perma-mind/assets/images/logo.svg'), 'utf8').replace(/<\?xml[^>]*>/, '');
const out = path.join(root, 'wordpress/content/branding');

(async () => {
  const browser = await chromium.launch();
  async function shot(viewBox, w, h, file) {
    const page = await browser.newPage({ viewport: { width: w, height: h } });
    await page.setContent(`<html><body style="margin:0;background:transparent">${svg.replace(/viewBox="[^"]*"/, `viewBox="${viewBox}" width="${w}" height="${h}"`)}</body></html>`);
    await page.screenshot({ path: path.join(out, file), omitBackground: true });
    await page.close();
    console.log(file, `${w}×${h}`);
  }
  fs.mkdirSync(out, { recursive: true });
  // Bildmarke (fünf Bögen) quadratisch mit etwas Rand: Website-Icon (WordPress verlangt mindestens 512 × 512)
  await shot('-4 -4 127.81 127.81', 512, 512, 'perma-mind-icon.png');
  // Ganzes Logo: Website-Logo
  await shot('0 0 376.54 119.81', 1200, 382, 'perma-mind-logo.png');
  await browser.close();
})();
