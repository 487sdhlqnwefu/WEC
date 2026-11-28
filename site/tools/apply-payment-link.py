#!/usr/bin/env python3
"""Turn on the USD 200 application-fee payment step.

Usage:  python3 site/tools/apply-payment-link.py https://buy.stripe.com/XXXX [site_dir]

Adds, wherever it is not present yet:
  * the "Application fee: USD 200, all tiers - pay here." line (with link) in the
    How to apply -> Apply step on /national-partnerships
  * the plain-language review statement beside it
  * the same link + statement on the form success message and /application-received

The gates wording ("application fee paid") is not touched. Refuses placeholder or
non-https URLs. Run once; re-running with the same URL is a no-op.
"""
import os, re, sys

url = sys.argv[1] if len(sys.argv) > 1 else ''
site = sys.argv[2] if len(sys.argv) > 2 else os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
if not re.match(r'^https://[^\s"<>]+$', url) or any(x in url for x in ('example', 'XXXX', 'placeholder', 'invalid')):
    sys.exit('Refusing: supply a real https payment link.')

STATEMENT = ('Your application enters review once the fee is received. '
             'An unpaid application is never silently dropped — we email you.')


def edit(path, fn):
    t = open(os.path.join(site, path), encoding='utf-8').read()
    n = fn(t)
    open(os.path.join(site, path), 'w', encoding='utf-8').write(n)


def np_page(t):
    assert '<!--np-fee-line-->' in t or url in t, 'marker missing on /national-partnerships'
    line = (f'<br><strong>Application fee: USD 200, all tiers — <a href="{url}">pay here</a>.</strong> {STATEMENT}')
    t = t.replace('<!--np-fee-line-->', line)
    t = re.sub(r"var FEE_URL = '[^']*';", f"var FEE_URL = '{url}';", t, count=1)
    return t


def received(t):
    assert '<!--np-fee-block-->' in t or url in t, 'marker missing on /application-received'
    block = (f'<p class="np-sub" style="margin-top: 1.5rem;"><strong>Application fee: USD 200, all tiers — '
             f'<a class="np-quiet-link" href="{url}">pay here</a>.</strong> {STATEMENT}</p>')
    return t.replace('<!--np-fee-block-->', block)


edit('national-partnerships.html', np_page)
edit('application-received.html', received)
print('Payment step enabled with', url)
