"""Load the model through serve.py in headless Chromium, click every view button and toggle, and print page errors.
Usage: python tools/smoke.py [url] [outdir]   (start `python serve.py` first). Saves a screenshot per view."""
import sys, os
from playwright.sync_api import sync_playwright
url = sys.argv[1] if len(sys.argv) > 1 else 'http://localhost:8000/'
out = sys.argv[2] if len(sys.argv) > 2 else '.'
errs = []
with sync_playwright() as p:
    b = p.chromium.launch(args=['--use-gl=swiftshader', '--enable-unsafe-swiftshader'])
    pg = b.new_page(viewport={'width': 1300, 'height': 850})
    pg.on('pageerror', lambda e: errs.append('pageerror: ' + str(e)))
    pg.on('console', lambda m: m.type == 'error' and errs.append('console: ' + m.text))
    pg.goto(url); pg.wait_for_timeout(2500)
    for cb in pg.query_selector_all('input[type=checkbox]'):
        try:
            if cb.is_visible(): cb.click(); pg.wait_for_timeout(80); cb.click(); pg.wait_for_timeout(80)
        except Exception as e: errs.append('toggle: ' + str(e))
    night = pg.query_selector('#t-night')
    for state in ([False, True] if night else [False]):
        if night and night.is_checked() != state: night.click(); pg.wait_for_timeout(300)
        for v in pg.query_selector_all('.views button'):
            vid = v.get_attribute('id'); v.click(); pg.wait_for_timeout(2600)
            pg.screenshot(path=os.path.join(out, f"{vid}{'-night' if state else ''}.png"))
    print('checks:', pg.eval_on_selector_all('#warn li, .warn li', 'els=>els.length'))
    b.close()
print('ERRS', len(errs)); [print(e) for e in errs[:20]]
