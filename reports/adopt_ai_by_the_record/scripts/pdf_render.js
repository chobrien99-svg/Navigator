// Render the PDF edition's body (contents to About) from the built web page.
// Usage: node pdf_render.js <build.html> <pdf dir> <out.pdf> [toc_pages.json]
// The body PDF carries invisible markers (@@toc-N@@) so build_pdf.py can find each part's page.
const {chromium} = require('playwright');
const fs = require('fs'), path = require('path');
const [,, buildHtml, pdfDir, out, pagesJson] = process.argv;
const pages = pagesJson && fs.existsSync(pagesJson) ? JSON.parse(fs.readFileSync(pagesJson)) : {};
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({viewport: {width: 900, height: 1200}, colorScheme: 'light'});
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
    tmp.innerHTML = edito; const ed = tmp.firstElementChild; wrap.insertBefore(ed, hero);
    tmp.innerHTML = about; wrap.appendChild(tmp.firstElementChild);
    // parts listed in the contents, in page order
    const parts = [{id: 'edito', n: '', t: 'Editorial', s: 'The corporate question'},
                   {id: 'intro', n: '', t: 'Introduction', s: 'What we checked, and the key facts'}];
    document.querySelectorAll('section .sec-head').forEach(h => {
      const k = h.querySelector('.kicker').textContent.split('·');
      parts.push({id: h.parentElement.id, n: k[0].trim(), t: k.slice(1).join('·').trim(), s: h.querySelector('h2').textContent.trim()});
    });
    parts.push({id: 'method', n: '', t: 'Method', s: 'How we did this, and what still needs checking'});
    parts.push({id: 'about', n: '', t: 'About', s: 'French Tech Journal and France Navigator'});
    parts.forEach((x, i) => {
      const m = document.createElement('span'); m.textContent = `@@toc-${i}@@`;
      m.style.cssText = 'position:absolute;top:0;right:0;font-size:2px;line-height:2px;color:#fff;white-space:nowrap';
      document.getElementById(x.id).prepend(m);
    });
    const t = document.createElement('section'); t.className = 'pdf-toc pdf-page'; t.id = 'contents';
    t.innerHTML = '<div class="kicker">Adopt AI by the Record</div><h2>Contents</h2><ol>' + parts.map((x, i) =>
      `<li><a href="#${x.id}"><span class="n">${x.n}</span><span class="t">${x.t}<span class="s">${x.s}</span></span><span class="dots"></span><span class="p">${pages[i] ?? '00'}</span></a></li>`).join('') + '</ol>';
    wrap.insertBefore(t, ed);
    t.style.breakBefore = 'avoid';
    return parts;
  }, {edito, about, pages});
  await p.emulateMedia({media: 'print'});
  await p.waitForTimeout(500);
  await p.pdf({path: out, format: 'A4', printBackground: true, preferCSSPageSize: true, scale: 0.86,
    displayHeaderFooter: true, headerTemplate: '<span></span>',
    footerTemplate: `<div style="width:100%;font:8px 'IBM Plex Mono',monospace;color:#5E6469;padding:0 15mm;display:flex;justify-content:space-between"><span>Adopt AI by the Record · French Tech Journal · Draft</span><span class="pageNumber"></span></div>`});
  fs.writeFileSync(out + '.toc.json', JSON.stringify(toc));
  console.log('rendered', out, 'parts', toc.length, 'errors', errs.length);
  await b.close();
})();
