"""Build "Adopt AI by the Record" from template.html and the data folders.

    python scripts/build.py                 # writes build/adopt_ai_by_the_record.html
    python scripts/build.py --check REF     # also compares the output with a reference copy of the page

Data sources:
  D.su    scripts/procurement.py  <- data/procurement/*, data/navigator/navigator_counts.json
  D.lab   scripts/lab.py          <- data/lab/*.json
  D.prog, D.adopt, D.decp, D.he, D.pres   data/page_static.json (frozen: built outside this repo)
  P       scripts/patents.py      <- data/patents/*.csv (copied from ../../data/inpi_ai_patents/)
"""
import argparse
import difflib
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, '..')
sys.path.insert(0, HERE)
from lab import lab_data            # noqa: E402
from patents import patents_data    # noqa: E402
from procurement import page_numbers  # noqa: E402

# The live page's data object: D.su is written compactly, the rest with default spacing.
# Kept that way so a rebuild is byte-identical to the published page.


def dumps_d(su, static, lab):
    rest = dict(static)
    rest['lab'] = lab
    return '{"su":' + json.dumps(su, ensure_ascii=False, separators=(',', ':')) + ',' + json.dumps(rest, ensure_ascii=False)[1:]


def edito_web():
    """The editorial from pdf/edito.html (same text as the PDF), with the body after the standfirst
    wrapped so the web page can show the opening and a 'Continue reading' button."""
    t = open(os.path.join(ROOT, 'pdf', 'edito.html')).read()
    t = re.sub(r'<!--.*?-->', '', t, flags=re.S).strip()
    t = t.replace('<section class="edito" id="edito">', '<section class="edito-web collapsed" id="edito">', 1)
    i = t.index('</p>', t.index('class="standfirst"')) + len('</p>')
    j = t.rindex('</section>')
    body = t[i:j]
    return (t[:i] + '\n  <div class="edito-text">' + body + '</div>\n'
            '  <button type="button" class="edito-toggle" aria-expanded="false" aria-controls="edito">Continue reading the editorial</button>\n'
            + t[j:])


def build():
    su, su_text, nav_text = page_numbers()
    if su_text['top5_since2022'][:3] != ['Swile', 'Moongroup', 'Agorastore']:
        print('WARNING: the page names Swile, Mooncard (Moongroup) and Agorastore as the three largest holders since 2022; '
              'the data now gives', su_text['top5_since2022'], file=sys.stderr)
    static = json.load(open(os.path.join(ROOT, 'data', 'page_static.json')))
    html = open(os.path.join(ROOT, 'template.html')).read()
    html = html.replace('{{DATA_D}}', dumps_d(su, static, lab_data()))
    html = html.replace('{{DATA_P}}', json.dumps(patents_data(), ensure_ascii=False))
    html = html.replace('{{EDITO}}', edito_web())
    for k, v in su_text.items():
        html = html.replace('{{su.%s}}' % k, str(v))
    for k, v in nav_text.items():
        html = html.replace('{{nav.%s}}' % k, str(v))
    left = re.findall(r'\{\{[^}]+\}\}', html)
    if left:
        sys.exit(f'unfilled placeholders: {left}')
    return html


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--out', default=os.path.join(ROOT, 'build', 'adopt_ai_by_the_record.html'))
    ap.add_argument('--check', help='reference HTML to compare with (e.g. a saved copy of the live page)')
    a = ap.parse_args()
    html = build()
    os.makedirs(os.path.dirname(a.out), exist_ok=True)
    open(a.out, 'w').write(html)
    print('wrote', a.out, len(html), 'bytes')
    if a.check:
        ref = open(a.check).read()
        if ref == html:
            print('IDENTICAL to', a.check)
        else:
            d = list(difflib.unified_diff(ref.splitlines(), html.splitlines(), 'reference', 'build', lineterm='', n=0))
            print('\n'.join(x[:400] for x in d[:80]))
            sys.exit(1)
