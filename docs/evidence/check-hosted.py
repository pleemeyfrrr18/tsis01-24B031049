"""Read-only browser check of the published portfolio."""
import json
from pathlib import Path
from playwright.sync_api import sync_playwright

url = 'https://tsis1-karamurzanov-arsen.infinityfree.io/'
out = Path('docs/evidence/hosted')
out.mkdir(exist_ok=True)
report = {'url': url, 'browser': 'Microsoft Edge / Chromium', 'checks': [], 'errors': []}
try:
    with sync_playwright() as pw:
        browser = pw.chromium.launch(channel='msedge', headless=True)
        page = browser.new_page(viewport={'width':1440,'height':1000})
        page.on('pageerror', lambda e: report['errors'].append(str(e)))
        response = page.goto(url, wait_until='networkidle', timeout=60000)
        page.locator('[data-testid="lang-ru"]').wait_for(timeout=30000)
        report['final_url'] = page.url
        report['title'] = page.title()
        assert page.url.startswith('https://')
        for width in [1440,375]:
            page.set_viewport_size({'width':width,'height':1000})
            for lang in ['kk','ru','en']:
                page.get_by_test_id('lang-'+lang).click()
                assert page.locator('html').get_attribute('lang') == lang
                assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
                assert page.locator('.portrait img').evaluate('(e)=>e.complete && e.naturalWidth>0')
                report['checks'].append(f'PASS {width}px {lang}: language, overflow, portrait')
            page.get_by_test_id('lang-ru').click()
            page.screenshot(path=str(out/f'{width}.png'),full_page=True)
        assert page.locator('[data-section]').count()==8
        for link in page.locator('a[href^="#"]').all():
            assert page.locator(link.get_attribute('href')).count()==1
        assert not page.locator('[src^="http://"],[href^="http://"]').count()
        assert not report['errors']
        report['checks'].append('PASS eight sections, internal link targets, no insecure resource attributes or uncaught JS errors')
        report['status'] = 'PASS'
        browser.close()
except Exception as error:
    report['status'] = 'INCOMPLETE'
    report['failure'] = str(error)
finally:
    (out/'results.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps(report,ensure_ascii=True,indent=2))
