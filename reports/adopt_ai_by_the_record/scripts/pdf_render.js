// Render the PDF edition's body (contents to About) from the built web page.
// Usage: node pdf_render.js <build.html> <pdf dir> <out.pdf> [toc_pages.json]
// The body PDF carries invisible markers (@@toc-N@@) so build_pdf.py can find each part's page.
const {chromium} = require('playwright');
const fs = require('fs'), path = require('path');
const [,, buildHtml, pdfDir, out, pagesJson] = process.argv;
const pages = pagesJson && fs.existsSync(pagesJson) ? JSON.parse(fs.readFileSync(pagesJson)) : {};
(async () => {
  const b = await chromium.launch();
  // lay out at the printed width: 180 mm of A4 at 96 dpi, divided by the 0.86 print scale
  const W = Math.round(180 * 96 / 25.4 / 0.86), H = Math.round(263 * 96 / 25.4 / 0.86);
  const p = await b.newPage({viewport: {width: W, height: H}, colorScheme: 'light'});
  const errs = []; p.on('pageerror', e => errs.push(e.message));
  await p.goto('file://' + path.resolve(buildHtml), {waitUntil: 'networkidle'});
  await p.waitForTimeout(800);
  const edito = fs.readFileSync(path.join(pdfDir, 'edito.html'), 'utf8');
  const about = fs.readFileSync(path.join(pdfDir, 'about.html'), 'utf8');
  await p.addStyleTag({content: fs.readFileSync(path.join(pdfDir, 'print.css'), 'utf8')});
  const toc = await p.evaluate(({edito, about, pages}) => {
    document.documentElement.setAttribute('data-theme', 'light');
    document.querySelectorAll('details').forEach(d => d.open = true);
    const wrap = document.querySelector('.wrap');
    const hero = document.querySelector('.hero'); hero.id = 'intro';
    const tmp = document.createElement('div');
    const webEd = document.getElementById('edito'); if (webEd) webEd.remove();  // web version (collapsible) is replaced by the PDF page
    const webLink = document.querySelector('nav.toc a[href="#edito"]'); if (webLink) webLink.remove();
    tmp.innerHTML = edito; const ed = tmp.firstElementChild; wrap.insertBefore(ed, hero);
    tmp.innerHTML = about; wrap.appendChild(tmp.firstElementChild);
    // parts listed in the contents, in page order
    const parts = [{id: 'edito', n: '', t: 'Editorial', s: 'The corporate question'},
                   {id: 'intro', n: '', t: 'Introduction', s: 'What we checked, and the key facts'}];
    document.querySelectorAll('section .sec-head').forEach(h => {
      const k = h.querySelector('.kicker').textContent.split('·');
      parts.push({id: h.parentElement.id, n: k[0].trim(), t: k.slice(1).join('·').trim(), s: h.querySelector('h2').textContent.trim()});
    });
    parts.push({id: 'method', n: '', t: 'Method', s: 'How we did this'});
    parts.push({id: 'about', n: '', t: 'About', s: 'The French Tech Journal'});
    parts.forEach((x, i) => {
      const m = document.createElement('span'); m.textContent = `@@toc-${i}@@`;
      m.style.cssText = 'position:absolute;top:0;right:0;font-size:2px;line-height:2px;color:#fff;white-space:nowrap';
      document.getElementById(x.id).prepend(m);
    });
    const t = document.createElement('section'); t.className = 'pdf-toc pdf-page'; t.id = 'contents';
    t.innerHTML = '<div class="kicker">Adopt AI? The Gap Between Corporate France’s Words and Deeds</div><h2>Contents</h2><ol>' + parts.map((x, i) =>
      `<li><a href="#${x.id}"><span class="row"><span class="n">${x.n}</span><span class="t">${x.t}</span><span class="dots"></span><span class="p">${pages[i] ?? '00'}</span></span><span class="s">${x.s}</span></a></li>`).join('') + '</ol>';
    wrap.insertBefore(t, ed);
    t.style.breakBefore = 'avoid';
    return parts;
  }, {edito, about, pages});
  await p.emulateMedia({media: 'print'});
  await p.waitForTimeout(500);
  // Fit tables on one page where a slightly smaller type size allows it (12.5px down to 10.5px).
  const fit = await p.evaluate((H) => {
    const res = [];
    document.querySelectorAll('.tbl').forEach(t => {
      const tb = t.querySelector('table'), name = tb.id || t.closest('section').id;
      const steps = [[12.5, 7], [12, 6], [11.5, 5], [11, 5], [10.5, 4]];
      let ok = false;
      for (const [fs, pad] of steps) {
        tb.style.fontSize = fs + 'px';
        tb.querySelectorAll('th,td').forEach(c => c.style.padding = pad + 'px 8px');
        if (t.getBoundingClientRect().height <= H * 0.97) { ok = true; t.classList.add('fits'); const d = t.closest('details'); if (d && d.getBoundingClientRect().height <= H * 0.97) d.style.breakInside = 'avoid'; res.push([name, fs]); break; }
      }
      if (!ok) { tb.style.fontSize = '11px'; tb.querySelectorAll('th,td').forEach(c => c.style.padding = '5px 8px'); res.push([name, 'spans pages']); }
    });
    return res;
  }, H);
  console.log('tables', JSON.stringify(fit));
  await p.pdf({path: out, format: 'A4', printBackground: true, preferCSSPageSize: true, scale: 0.86,
    displayHeaderFooter: true, headerTemplate: '<span></span>',
    footerTemplate: `<div style="width:100%;font:8px 'IBM Plex Mono',monospace;color:#5E6469;padding:0 15mm;display:flex;justify-content:space-between"><span>Adopt AI? · French Tech Journal · December 2026</span><span class="pageNumber"></span></div>`});
  fs.writeFileSync(out + '.toc.json', JSON.stringify(toc));
  console.log('rendered', out, 'parts', toc.length, 'errors', errs.length);
  await b.close();
})();
