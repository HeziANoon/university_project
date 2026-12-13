import os
import socket
import threading
import time
from pathlib import Path
import uvicorn
from playwright.sync_api import sync_playwright

os.environ['DATABASE_URL']='sqlite+aiosqlite:///:memory:'
from main import app, engine
engine.echo=False
out=Path('evidence')
out.mkdir(exist_ok=True)
sock=socket.socket()
sock.bind(('127.0.0.1',0))
base='http://127.0.0.1:'+str(sock.getsockname()[1])
server=uvicorn.Server(uvicorn.Config(app,log_level='error'))
threading.Thread(target=server.run,kwargs={'sockets':[sock]},daemon=True).start()
for i in range(100):
    if server.started:
        break
    time.sleep(.1)
assert server.started
try:
    with sync_playwright() as pw:
        browser=pw.chromium.launch(channel='chrome',headless=True)
        page=browser.new_page(viewport={'width':1000,'height':750})
        page.set_default_timeout(5000)
        page.route('**/*',lambda route: route.continue_() if route.request.url.startswith(base+'/') else route.abort())
        page.goto(base+'/')
        page.screenshot(path=out/'dashboard.png',full_page=True)
        page.locator('a[href="/permissions"]').first.click()
        page.locator('button[onclick*="issueModal"]').first.click()
        page.fill('[name=hunter_fio]','Тестов Тест')
        page.select_option('select[name=animal_type]',label='Лось')
        page.locator('button[type=submit]').click()
        page.locator('td',has_text='Тестов Тест').wait_for()
        page.screenshot(path=out/'issued.png',full_page=True)
        print('UI-01 PASS')
        page.on('dialog',lambda d:d.accept())
        page.locator('button',has_text='Аннулировать').first.click()
        page.get_by_text('Завершено',exact=True).first.wait_for()
        page.screenshot(path=out/'revoked.png',full_page=True)
        print('UI-02 PASS')
        with page.expect_response(base+'/reports') as response:
            page.locator('a[href="/reports"]').first.click()
        page.wait_for_url(base+'/reports')
        page.screenshot(path=out/'reports.png',full_page=True)
        print('UI-03',response.value.status,len(response.value.body()),'bytes')
        assert page.locator('body').inner_text().strip(), 'Empty reports page'
finally:
    server.should_exit=True
