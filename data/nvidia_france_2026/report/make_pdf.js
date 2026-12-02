// Print the NVIDIA in France long-read to a formatted, multi-page A4 PDF.
// Usage: node make_pdf.js <input.html> <output.pdf>
const { chromium } = require('playwright');
const path = require('path');

const [, , input, output] = process.argv;

const PRINT_CSS = `
@page { size: A4; margin: 18mm 16mm 20mm 16mm; }
html, body { background: #fff !important; }
body::before { display: none !important; }
.wrap { max-width: none !important; padding: 0 !important; gap: 26px !important; }
nav.toc, .filters, .mapdetail, .maplist { display: none !important; }
/* page structure: cover page, then each section on a new page */
.hero { padding-top: 30mm !important; break-after: page; }
/* Chromium misplaces content after a page break inside CSS grid: use block and flex for print */
.wrap, .hero, section, footer#method, .card, .note { display: block !important; }
.wrap > *, .hero > *, section > *, footer#method > * { margin-top: 0; margin-bottom: 14px; }
.hero > * { margin-bottom: 18px; }
.lede p { margin-bottom: 12px; }
.card > * + * { margin-top: 8px; }
details .body, .prose { display: block !important; }
.prose > * + * { margin-top: 12px; }
details .body > * + * { margin-top: 12px; }
.grid2, .grid3 { display: flex !important; flex-wrap: wrap; gap: 12px !important; align-items: stretch; }
.grid2 > * { flex: 1 1 calc(50% - 12px); min-width: 0; }
.grid3 > * { flex: 1 1 calc(33.3% - 12px); min-width: 0; }
.facts { display: flex !important; flex-wrap: nowrap; }
.facts .fact { flex: 1 1 0; display: block !important; }
.facts .fact b { display: block; margin-bottom: 4px; font-size: 26px !important; }
.hero h1 { font-size: 64px !important; }
.lede { font-size: 15.5px !important; }
section, footer#method { break-before: page; }
section#footprint { break-before: auto; }
/* keep units together */
.card, .fact, .alert, .note, .tbl tr, ol.tl li, .legend, .sec-head, figure, .placecard, h3, h4 { break-inside: avoid; }
.sec-head, h3, h4 { break-after: avoid; }
p { orphans: 3; widows: 3; }
details { break-inside: auto; }
details > summary { list-style: none; }
details > summary::-webkit-details-marker { display: none; }
/* map: full width, then the place descriptions */
.mapwrap { display: block !important; }
.map svg { height: 108mm; width: 100%; }
.legend { margin-top: 4px; }
.places-print { columns: 2; column-gap: 16px; margin-top: 8px; }
.placecard { display: block; margin-bottom: 7px; }
.placecard { border-top: 1px solid var(--rule); padding-top: 4px; font-size: 11px; line-height: 1.45; }
.placecard b { font-family: var(--display); font-size: 12.5px; display: block; }
.placecard .k { font-family: var(--mono); font-size: 9.5px; letter-spacing: .06em; text-transform: uppercase; color: var(--muted); }
/* tables: fit the A4 text column */
.tbl { overflow: visible !important; }
table { min-width: 0 !important; width: 100% !important; font-size: 10.5px !important; }
th, td { word-break: normal; overflow-wrap: break-word; hyphens: auto; }
td:first-child, th:first-child { white-space: nowrap; }
td:nth-child(2) b, td:nth-child(2) strong { white-space: nowrap; }
thead { display: table-header-group; }
/* links: keep them clickable but quiet */
a { color: inherit !important; text-decoration-color: var(--rule) !important; }
*, *::before, *::after { -webkit-print-color-adjust: exact; print-color-adjust: exact; animation: none !important; transition: none !important; }
`;

(async () => {
  const browser = await chromium.launch();
  const page = await browser.newPage({ colorScheme: 'light', viewport: { width: 1100, height: 1400 } });
  await page.goto('file://' + path.resolve(input), { waitUntil: 'networkidle' });
  await page.evaluate(() => document.fonts.ready);

  await page.evaluate((css) => {
    // 1. every place on the map, written out (on screen they only appear on click)
    const list = document.getElementById('maplist');
    const out = document.createElement('div');
    out.className = 'places-print';
    list.querySelectorAll('button').forEach((b) => {
      b.click();
      const card = document.createElement('div');
      card.className = 'placecard';
      card.innerHTML = '<span class="k"></span><b></b><span class="tx"></span>';
      card.querySelector('.k').textContent = document.getElementById('md-cat').textContent;
      card.querySelector('b').textContent = document.getElementById('md-name').textContent;
      card.querySelector('.tx').textContent = document.getElementById('md-text').textContent;
      out.appendChild(card);
    });
    document.querySelectorAll('#pins .pin').forEach((p) => p.classList.remove('on'));
    document.querySelector('.mapwrap').after(out);
    const intro = document.querySelector('#footprint .intro');
    intro.innerHTML = intro.innerHTML.replace('Select a place to see what happens there.', 'Each place is described below the map.');
    // 2. all expandable boxes open
    document.querySelectorAll('details').forEach((d) => (d.open = true));
    // 3. the whole timeline
    const all = document.querySelector('.filters button[data-f="all"]');
    if (all) all.click();
    // 4. print styles
    const s = document.createElement('style');
    s.textContent = css;
    document.head.appendChild(s);
  }, PRINT_CSS);

  // 5. fit every table on one page: lay the page out at A4 text width, then shrink each table
  //    (zoom, in small steps) until it is no taller than one page, and keep it in one piece.
  await page.emulateMedia({ media: 'print', colorScheme: 'light' });
  await page.setViewportSize({ width: 673, height: 979 });   // 178 mm x 259 mm: the A4 text area
  const fitted = await page.evaluate(() => {
    const MAX = 940;   // px; one page of text area, less a little room
    const report = [];
    document.querySelectorAll('.tbl').forEach((t, i) => {
      let z = 1;
      t.style.zoom = 1;
      const h0 = t.getBoundingClientRect().height;
      const box = t.closest('details');
      // aim for the whole box (heading, intro, table) on one page, shrinking to no less than 80%;
      // if that is not enough, settle for the table alone on one page
      const tall = () => (box ? box.getBoundingClientRect().height : t.getBoundingClientRect().height);
      while (tall() > MAX && z > 0.8) { z = Math.round((z - 0.02) * 100) / 100; t.style.zoom = z; }
      while (t.getBoundingClientRect().height > MAX && z > 0.62) { z = Math.round((z - 0.02) * 100) / 100; t.style.zoom = z; }
      t.style.breakInside = 'avoid';
      // keep the box heading and intro with the table when the whole box fits on a page
      if (box && box.getBoundingClientRect().height <= MAX) box.style.breakInside = 'avoid';
      const cap = t.closest('details')?.querySelector('summary')?.textContent.trim().slice(0, 50) || `table ${i + 1}`;
      report.push(`${cap}: ${Math.round(h0)}px -> ${Math.round(t.getBoundingClientRect().height)}px at ${Math.round(z * 100)}%`);
    });
    return report;
  });
  console.log(fitted.join('\n'));

  const foot = `<div style="font-family:'IBM Plex Mono',monospace;font-size:7.5px;color:#777;width:100%;padding:0 16mm;display:flex;justify-content:space-between">
    <span>NVIDIA in France · French Tech Journal · France Navigator</span>
    <span><span class="pageNumber"></span> / <span class="totalPages"></span></span></div>`;
  await page.pdf({
    path: output, format: 'A4', printBackground: true, preferCSSPageSize: true,
    displayHeaderFooter: true, headerTemplate: '<span></span>', footerTemplate: foot,
  });
  await browser.close();
})();
