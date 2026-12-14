// Render the report HTML to an A4 PDF. Usage: node pdf.mjs <in.html> <out.pdf>
import { createRequire } from 'module';
const require = createRequire(import.meta.url);
const { chromium } = require('playwright');
const [, , input, output] = process.argv;
const browser = await chromium.launch();
const page = await browser.newPage();
await page.goto('file://' + input);
await page.pdf({ path: output, format: 'A4', margin: { top: '14mm', bottom: '14mm', left: '12mm', right: '12mm' },
  displayHeaderFooter: true, headerTemplate: '<span></span>',
  footerTemplate: '<div style="font-size:8px;width:100%;text-align:center;color:#666">cl-1.pa@dinis &middot; page <span class="pageNumber"></span> of <span class="totalPages"></span></div>' });
await browser.close();
