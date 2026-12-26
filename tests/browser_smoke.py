"""Run against a locally running AEROS server with Playwright + Chromium."""
import os
from playwright.sync_api import sync_playwright

def main():
    with sync_playwright() as p:
        options={'args':['--no-sandbox']}
        if os.environ.get('CHROMIUM_PATH'):options['executable_path']=os.environ['CHROMIUM_PATH']
        browser=p.chromium.launch(**options); page=browser.new_page(viewport={'width':1440,'height':1000});errors=[]
        page.on('pageerror',lambda e:errors.append(str(e)));page.on('dialog',lambda d:d.accept())
        page.goto(os.environ.get('AEROS_TEST_URL','http://127.0.0.1:8000/'));page.get_by_role('heading',name='Command Centre',exact=True).wait_for(timeout=10000)
        page.screenshot(path='docs/dashboard.png',full_page=True)
        page.get_by_role('button',name='SIMULATE AIRCRAFT GROUNDING').click();page.wait_for_function("document.querySelector('#workspace').innerText.includes('1290 projected delay min')")
        page.get_by_role('button',name='Aircraft Rotations').click();page.get_by_role('heading',name='Aircraft Rotations',exact=True).wait_for()
        page.get_by_role('button',name='Recovery Optimizer',exact=True).click();page.get_by_role('button',name='RUN RECOVERY OPTIMIZATION').click();page.get_by_role('button',name='Apply validated plan').wait_for(timeout=15000)
        page.screenshot(path='docs/recovery.png',full_page=True)
        page.get_by_role('button',name='Apply validated plan').click();page.wait_for_function("!document.querySelector('[data-do=apply]')")
        page.get_by_role('button',name='Audit Log').click();page.get_by_text('Recovery applied',exact=True).wait_for()
        page.get_by_role('button',name='Reset',exact=True).click();page.get_by_text('Scenario created',exact=True).wait_for()
        assert not errors,errors;print('Browser workflow passed; no uncaught page errors');browser.close()
if __name__=='__main__':main()
