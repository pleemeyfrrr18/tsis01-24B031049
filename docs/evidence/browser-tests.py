"""Run from repository root. Requires playwright and installed Microsoft Edge."""
import csv
from merge_test_results import save_results
import threading
from functools import partial
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from pathlib import Path
from datetime import datetime, timezone, timedelta
from playwright.sync_api import sync_playwright

class QuietHandler(SimpleHTTPRequestHandler):
    def log_message(self, *args): pass

server = ThreadingHTTPServer(('127.0.0.1', 0), partial(QuietHandler, directory='src'))
threading.Thread(target=server.serve_forever, daemon=True).start()
url = f'http://127.0.0.1:{server.server_port}'
results = []
today = datetime.now(timezone(timedelta(hours=5))).date().isoformat()
evidence = Path('docs/evidence/browser')
evidence.mkdir(exist_ok=True)
def require(condition, message):
    assert condition, message
def test(ac, category, steps, expected, fn):
    ident = f'T-{len(results)+1:02}'
    try:
        fn()
        actual, result = expected, 'PASS'
    except Exception as error:
        actual, result = str(error), 'FAIL'
    results.append([ident, ac, category, steps, expected, actual, result, today, 'docs/evidence/browser/results.txt', ''])
    print(ident, result, category)

try:
 with sync_playwright() as pw:
    browser = pw.chromium.launch(channel='msedge', headless=True)
    page = browser.new_page(viewport={'width':1440,'height':1000}, reduced_motion='reduce')
    errors = []
    page.on('pageerror', lambda error: errors.append(str(error)))
    page.goto(url)
    test('AC-01','language','Select each locale and inspect document/text/metadata','All dictionary bindings and metadata match selected locale',lambda: [
        (page.get_by_test_id('lang-'+lang).click(), require(page.evaluate('''lang => document.documentElement.lang === lang && document.title === CONTENT[lang].title && document.querySelector('meta[name="description"]').content === CONTENT[lang].description && [...document.querySelectorAll('[data-text]')].every(e=>e.textContent === CONTENT[lang][e.dataset.text])''',lang),lang)) for lang in ['kk','ru','en']])
    test('AC-02','content','Read introduction and education','Name university major and school visible',lambda: require(all(page.locator('main [data-text="'+k+'"]').is_visible() and page.locator('main [data-text="'+k+'"]').inner_text() for k in ['name','university','major','school']), 'Education missing'))
    test('AC-03','content','Read subjects list','Six completed subjects visible',lambda: require(page.locator('.courses li').count()==6,'Subject count'))
    test('AC-04','content','Read hobbies','Three hobbies visible',lambda: require(page.locator('.hobbies li').count()==3,'Hobby count'))
    test('AC-05','content','Read both project descriptions','Extella and email project with integrations displayed',lambda: require(page.locator('[data-project]').count()==2 and all(x in page.locator('#projects').inner_text() for x in ['Extella','Telegram','Gmail','Outlook']),'Projects missing'))
    test('AC-06','content','Read plans','Internship direction and study destinations displayed',lambda: require(all(x in page.locator('#plans').inner_text() for x in ['DevOps','Germany','South Korea']),'Plans missing'))
    test('AC-07','links','Inspect contact destinations','Correct mailto and HTTPS GitHub destinations',lambda: require(page.locator('a[href="mailto:karamurzanovarsen@gmail.com"]').count()==2 and page.locator('a[href="https://github.com/pleemeyfrrr18"]').count()==1,'Contact mismatch'))
    def sections():
        for section in ['intro','education','subjects','activities','projects','plans','contact','privacy']:
            page.locator('#'+section).scroll_into_view_if_needed()
            require(page.locator('#'+section).is_visible(), section)
        for link in page.locator('a[href^="#"]').all():
            require(page.locator(link.get_attribute('href')).count()==1,'Broken anchor')
    test('AC-08','navigation','Scroll all sections and resolve internal anchors','Eight sections and all anchor destinations exist',sections)
    def responsive():
        for width in [375,768,1440]:
            page.set_viewport_size({'width':width,'height':900})
            for lang in ['kk','ru','en']:
                page.get_by_test_id('lang-'+lang).click()
                require(page.evaluate('document.documentElement.scrollWidth <= innerWidth'),f'Overflow {width}/{lang}')
        page.set_viewport_size({'width':375,'height':900})
        page.get_by_test_id('lang-ru').click()
        page.screenshot(path=str(evidence/'mobile.png'),full_page=True)
        page.set_viewport_size({'width':1440,'height':1000})
        page.screenshot(path=str(evidence/'desktop.png'),full_page=True)
    test('','responsive','Test 375/768/1440 widths in every language','No horizontal overflow in nine combinations',responsive)
    def keyboard():
        page.goto(url)
        page.keyboard.press('Tab')
        require(page.locator('.skip').evaluate('(e)=>e===document.activeElement'),'Skip not first')
        require(page.locator('.skip').evaluate('(e)=>e.getBoundingClientRect().top>=0'),'Skip hidden')
        page.keyboard.press('Enter')
        require(page.evaluate('location.hash')=='#main','Skip destination')
        button=page.get_by_test_id('lang-en');button.focus();page.keyboard.press('Enter')
        require(page.locator('html').get_attribute('lang')=='en','Keyboard language')
    test('','accessibility','Tab to skip; Enter; focus language and Enter','Skip link and language control work with keyboard',keyboard)
    test('','images','Inspect loaded portrait','Portrait decoded with nonempty alt and dimensions',lambda: require(page.locator('.portrait img').evaluate('(e)=>e.complete && e.naturalWidth>0 && !!e.alt && e.width>0'),'Portrait failed'))
    def persistence():
        page.get_by_test_id('lang-kk').click();page.reload()
        require(page.locator('html').get_attribute('lang')=='kk','Language not retained')
    test('AC-01','storage','Select KK and reload','Kazakh selection retained',persistence)
    def invalid():
        page.evaluate("localStorage.setItem('portfolio-language','invalid')");page.reload()
        require(page.locator('html').get_attribute('lang')=='ru','Invalid locale fallback')
    test('','failure','Set invalid stored language and reload','Falls back to Russian without crash',invalid)
    def blocked():
        isolated=browser.new_context()
        isolated.add_init_script("Object.defineProperty(window,'localStorage',{get(){throw new Error('blocked')}})")
        p=isolated.new_page();p.goto(url);p.get_by_test_id('lang-en').click()
        require(p.locator('html').get_attribute('lang')=='en','Storage denial breaks switching');isolated.close()
    test('','failure','Deny storage and select EN','Switching works without storage',blocked)
    def assets():
        for asset in ['index.html','styles.css','content.js','app.js','assets/arsen.webp']:
            require(page.request.get(url+'/'+asset).status==200,asset)
        require(not page.locator('[src^="http://"],[href^="http://"]').count(),'Insecure remote assets')
    test('','assets','Fetch local assets and inspect resource URLs','All assets HTTP 200; no insecure external resource URLs',assets)
    test('','runtime','Collect browser page errors during checks','No uncaught JavaScript errors',lambda: require(not errors,str(errors)))
    def reordered_navigation():
        page.evaluate("const nav=document.querySelector('nav');nav.prepend(nav.lastElementChild)")
        page.get_by_test_id('lang-en').click()
        first = page.locator('nav a').first
        require(first.get_attribute('href') == '#contact' and first.inner_text() == 'Contact', 'Reordered link changed meaning')
        page.reload()
    test('AC-08','regression','Move contact link first and switch language','Contact destination and translation remain paired',reordered_navigation)
    def no_javascript():
        context = browser.new_context(java_script_enabled=False)
        p = context.new_page(); p.goto(url)
        require(p.locator('noscript').is_visible(), 'No fallback notice')
        require(p.locator('[data-locale]:disabled').count()==3, 'Inactive language buttons misleading')
        require(p.locator('#education').is_visible(), 'Missing fallback content')
        context.close()
    test('','failure','Open with JavaScript disabled','Russian fallback and notice visible; unavailable language controls disabled',no_javascript)
    def preserve_manual():
        import tempfile
        from merge_test_results import FIELDS
        with tempfile.TemporaryDirectory(dir='docs/evidence') as directory:
            path=Path(directory)/'tests.csv'
            manual=['M-01','AC-01','manual','step','expected','observed','PASS',today,'human-session.md','']
            with path.open('w',encoding='utf-8',newline='') as f:
                w=csv.writer(f);w.writerow(FIELDS);w.writerow(manual)
            save_results(path, results[:1])
            with path.open(encoding='utf-8',newline='') as f:
                rows=list(csv.reader(f))
            require(manual in rows and results[0] in rows, 'Manual row not preserved')
            try:
                save_results(path,[['M-01']+results[0][1:]])
            except ValueError:
                pass
            else:
                raise AssertionError('Foreign test ID collision not rejected')
    test('','evidence','Merge automated results with a temporary synthetic manual row','Manual row preserved; foreign ID collision rejected',preserve_manual)
    browser.close()
finally:
 server.shutdown();server.server_close()
save_results(Path('docs/tests.csv'), results)
(evidence/'results.txt').write_text('Local Microsoft Edge (Chromium), headless. Not human testing, independent browser-engine compatibility or production HTTPS validation.\n'+'\n'.join(f'{r[0]} {r[6]} {r[2]}: {r[5]}' for r in results),encoding='utf-8')
if any(r[6]=='FAIL' for r in results): raise SystemExit(1)
