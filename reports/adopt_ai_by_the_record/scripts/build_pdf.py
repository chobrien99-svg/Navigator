"""Build the PDF edition: cover + contents + editorial + report + method + About.
Run after build.py:  python3 scripts/build_pdf.py
Two passes: the first finds the page each part starts on, the second prints those page numbers in the contents.
Page numbers count from the contents page (the cover is unnumbered)."""
import json, os, re, subprocess, sys
import logging
import pdfplumber
logging.getLogger('pdfminer').setLevel(logging.ERROR)
from pypdf import PdfReader, PdfWriter

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
BUILD = os.path.join(ROOT, 'build'); PDFDIR = os.path.join(ROOT, 'pdf')
page_html = os.path.join(BUILD, 'adopt_ai_by_the_record.html')
body = os.path.join(BUILD, 'body.pdf'); cover = os.path.join(BUILD, 'cover.pdf')
out = os.path.join(BUILD, 'adopt_ai_by_the_record.pdf')
pages_json = os.path.join(BUILD, 'toc_pages.json')

def render():
    subprocess.run(['node', os.path.join(HERE, 'pdf_render.js'), page_html, PDFDIR, body, pages_json], check=True)

def find_pages():
    found = {}
    with pdfplumber.open(body) as pdf:
        for i, pg in enumerate(pdf.pages, 1):
            for m in re.findall(r'@@toc-(\d+)@@', (pg.extract_text() or '').replace(' ', '')):
                found.setdefault(int(m), i)
    return found

if os.path.exists(pages_json): os.remove(pages_json)
render()
p1 = find_pages()
json.dump(p1, open(pages_json, 'w'))
render()
p2 = find_pages()
if p1 != p2:
    json.dump(p2, open(pages_json, 'w')); render(); p2 = find_pages()
n_parts = len(json.load(open(body + '.toc.json')))
missing = [i for i in range(n_parts) if i not in p2]
if missing: sys.exit(f'markers not found for parts {missing}')
# cover
subprocess.run(['node', '-e', f"""
const {{chromium}}=require('playwright');(async()=>{{const b=await chromium.launch();const p=await b.newPage();
await p.goto('file://{os.path.join(PDFDIR, 'cover.html')}',{{waitUntil:'networkidle'}});
await p.pdf({{path:'{cover}',printBackground:true,preferCSSPageSize:true}});await b.close()}})();"""], check=True)
w = PdfWriter()
for f in (cover, body):
    for pg in PdfReader(f).pages: w.add_page(pg)
w.add_metadata({'/Title': 'Adopt AI? The Gap Between Corporate France’s Words and Deeds', '/Author': 'French Tech Journal'})
w.write(out)
print('wrote', out, len(PdfReader(out).pages), 'pages; contents pages:', p2)
