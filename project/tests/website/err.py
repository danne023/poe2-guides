import os;ROOT=os.environ.get('PROJECT') or os.path.abspath(os.path.dirname(os.path.abspath(__file__))+'/../..');ROOT=ROOT.rstrip('/')+'/'
from playwright.sync_api import sync_playwright
import re
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for n in('shadow','dagger','witch','duelist'):
        g=b.new_page();g.on('pageerror',lambda e:print(n,str(e),(e.stack or '')[:400]));g.goto(f'file://{ROOT}build/guides/{n}.html');g.wait_for_timeout(200)
