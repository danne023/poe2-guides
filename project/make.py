#!/usr/bin/env python3
"""One command for everything.

  python3 make.py guides    build the four guide pages        -> build/site/*.html
  python3 make.py parts     + the update files for the exe    -> build/site/app/
  python3 make.py windows   + the Windows program and its zip -> build/PoE2 Guide Overlay.zip
  python3 make.py test      run the tests that need no Windows
"""
import os,sys,subprocess,shutil
ROOT=os.path.dirname(os.path.abspath(__file__));os.environ['PROJECT']=ROOT;E={**os.environ,'PYTHONDONTWRITEBYTECODE':'1'};E.pop('NODE_OPTIONS',None)
run=lambda d,*c:subprocess.run(c,cwd=os.path.join(ROOT,d),env=E,check=True,stdout=subprocess.DEVNULL)
def guides():
    for d in('guides','site'):os.makedirs(f'{ROOT}/build/{d}',exist_ok=True)
    for f in('step1_page','step2_tree','step3_home','step4_skills'):run('guides/duelist','python3',f+'.py')   # the shared page is the Duelist page
    for c in('shadow','dagger','witch'):run(f'guides/{c}','python3','build.py')                                # the other builds start from it
    for c in('shadow','dagger','witch','duelist'):
        run('guides/shared','python3','finish.py',f'{ROOT}/build/guides/{c}.html',c)
        run('tools','python3','new_look.py',f'{ROOT}/build/guides/{c}.html')
        run('tools','python3','add_fonts.py',f'{ROOT}/build/guides/{c}.html',f'{ROOT}/build/site/{c}.html')
    for f in os.listdir(f'{ROOT}/website-src'):shutil.copy(f'{ROOT}/website-src/{f}',f'{ROOT}/build/site/{f}')
    print('guides: build/site')
def parts():
    guides();shutil.rmtree(f'{ROOT}/build/program',ignore_errors=True);shutil.copytree(f'{ROOT}/overlay/program',f'{ROOT}/build/program');run('tools','python3','make_parts.py');run('tools','node','make_test_pages.js');run('tools','node','make_web_window.js');print('update files: build/site/app')
def windows():
    parts()
    if not os.path.isdir(f'{ROOT}/overlay/node_modules'):run('overlay','npm','ci')
    shutil.rmtree(f'{ROOT}/build/windows',ignore_errors=True);run('overlay','node','pack.mjs');run('tools','python3','make_zip.py');print('program: build/PoE2 Guide Overlay.zip')
def test():
    parts();subprocess.run(['bash','tests/program/run.sh'],cwd=ROOT,env=E);[subprocess.run(['python3',f'tests/screens/{f}.py'],cwd=ROOT,env=E) for f in('every_point_code','map_by_mouse','every_card')]
{'guides':guides,'parts':parts,'windows':windows,'test':test}.get(sys.argv[1] if len(sys.argv)>1 else '',lambda:print(__doc__))()
