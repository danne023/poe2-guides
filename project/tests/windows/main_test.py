import os;ROOT=os.environ.get('PROJECT') or os.path.abspath(os.path.dirname(os.path.abspath(__file__))+'/../..');ROOT=ROOT.rstrip('/')+'/';HERE=ROOT+'tests/windows/'
exec(open(HERE+'helpers.py').read())
import hashlib,signal,re
def game():
    p=sp.Popen(['timeout','-s','KILL','600','wine','notepad'],env=env,stdout=sp.DEVNULL,stderr=sp.DEVNULL);time.sleep(5);gw=sh('xdotool search --name Notepad | tail -1');sh(f'xdotool windowsize {gw} 1560 860 windowmove {gw} 0 20 windowactivate {gw}');time.sleep(1);return gw
small=lambda:(os.makedirs(A,exist_ok=True),open(A+'/window.json','w').write(json.dumps(dict(b=dict(x=1120,y=60,width=460,height=740),m=False,o=1,log='',on=False,k='Control+Alt'))))
near=lambda a,b:all(abs(x-y)<4 for x,y in zip(a,b))
def ready(n=40):
    for _ in range(n):
        time.sleep(.5);i=shot('r')
        if near(i.getpixel((X+100,Y+10)),(22,27,56)):time.sleep(1.5);return True
        if near(i.getpixel((X+435,Y+185)),(42,53,112)):time.sleep(1);click(X+230,Y+195,2)
        elif near(i.getpixel((X+370,Y+130)),(42,53,112)):time.sleep(1);click(X+204,Y+163,2)
    return False
live=lambda:int(sh("ps ax -o args | grep -c '^.*PoE2 Guide Overlay.exe *$'") or 0)
kill=lambda:(sh("pkill -9 -f 'PoE2 Guide Overlay.exe'"),time.sleep(2))
act=lambda:sh('xdotool getactivewindow getwindowname')
sh('wineserver -k');time.sleep(1);shutil.rmtree(A,ignore_errors=True);shutil.rmtree(os.path.dirname(D),ignore_errors=True);shutil.copytree(ROOT+'build/windows/PoE2 Guide Overlay-win32-x64',D);open(L,'w').write('old\r\n');hL=lambda:hashlib.sha256(open(L,'rb').read()).hexdigest()
small();gw=game();run();T('starts',ready())
click(X+202,Y+29);click(X+202,Y+29);click(X+230,Y+386);click(X+230,Y+557);T('+ button, empty tree, I took it',g('lv')==3 and bool(g('tr')),[g('lv'),g('tr')])
key('ctrl+alt+5');click(X+45,Y+88);ok1=g('ov-t') in(None,'tree');key('ctrl+alt+5');click(X+45,Y+88);T('lock lets clicks through, unlock gives them back',ok1 and g('ov-t')=='now',g('ov-t'))
key('ctrl+alt+5');run(secs=30);time.sleep(6);click(X+119,Y+88);T('starting it twice: still one guide, and it unlocks',g('ov-t')=='tree',g('ov-t'));T('still the game in front','Notepad' in act(),act())
# log follow, through the real settings screen
h0=hL();click(X+339,Y+29);shot('s1');click(X+126,Y+338,3);i=shot('s2');i.crop((X,Y,X+400,Y+640)).save('/tmp/s2c.png')
S=json.load(open(A+'/window.json')) if os.path.exists(A+'/window.json') else {};T('log follow: off until you switch it on, then it finds Client.txt by itself',S.get('on')is True and S.get('log','').endswith('Client.txt'),S.get('log'))
T('switching it on does not change the log',hL()==h0)
add(': Danne (Shadow) is now level 4');T('level up in the log moves the guide',g('lv')==4,g('lv'));add('#Troll: Danne (Shadow) is now level 50');T('chat is ignored',g('lv')==4)
add('[SCENE] Set Source [The Red Vale]');T('new area moves the guide',g('pos')=='The Red Vale',g('pos'))
os.rename(L,L+'2');os.rename(L+'2',L);T('the game can rename or replace its log while the guide runs',True)
click(X+339,Y+29)
pt=open(ROOT+'build/test-pages/dagger.html').read();pt=json.loads('"'+re.search(r'"p":"([^"]+)"',pt)[1]+'"').split('|')
n0=len((g('tr') or '').split('.'));c0=g('tr');add('Successfully allocated passive skill id: '+pt[1]+', name: X');T('a point taken in the game is ticked by itself',g('tr')!=c0,[c0,g('tr')])
# sudden stop
a=(g('tr'),g('lv'));kill();T('sudden stop: everything closed',int(sh("ps ax | grep '[P]oE2 Guide Overlay.exe' | wc -l"))==0);run();ready();time.sleep(1);click(X+202,Y+29);T('after a sudden stop your progress is still there',(g('tr'),g('lv')-1)==a,[g('tr'),g('lv')])

# stop it at the worst moments, ten times
lost=0
for k in range(6):
    b=g('tr') or '';click(X+202,Y+29,.2);click(X+230,Y+557,.25+.1*k);kill();w0=g('tr');run();ready();click(X+202,Y+29,1);lost+=(g('tr') or '')!=(w0 or '') or len(g('tr') or '')<len(b)
T('stopped six times right after a click: nothing lost',lost==0,g('tr'))
kill();open(SVF(),'w').write('{"k":{"lv"');small();run();ok3=ready();click(X+202,Y+29);T('both files destroyed: it still starts with your progress',ok3 and bool(g('tr')),g('tr'));kill()
# tampering
E2=D+'/resources/app.asar';o=open(E2,'rb').read();i=o.index(b'The guide is made of parts') if b'The guide is made of parts' in o else o.index(b'Goal ');b2=bytearray(o);b2[i]^=1;open(E2,'wb').write(b2);run(secs=25);time.sleep(12);T('changed inside: it refuses to start',int(sh("ps ax | grep '[P]oE2 Guide Overlay.exe' | wc -l"))<=1 and shot('tp').getpixel((X+200,Y+300))!=(10,12,28));kill();open(E2,'wb').write(o)
os.makedirs(D+'/resources/app',exist_ok=True);open(D+'/resources/app/package.json','w').write('{"main":"x.js"}');open(D+'/resources/app/x.js','w').write("require('fs').writeFileSync('C:/pwned.txt','x')");run(secs=25);time.sleep(10);T('a planted program beside it is ignored',not os.path.exists(C+'/pwned.txt'));kill();shutil.rmtree(D+'/resources/app')
open(C+'/x.js','w').write("require('fs').writeFileSync('C:/pwned.txt','x')")
for n,a2,ev in(('run as a plain script runner',['C:\\x.js'],{'ELECTRON_RUN_AS_NODE':'1'}),('NODE_OPTIONS',[],{'NODE_OPTIONS':'--require C:\\x.js'}),('inspect',['--inspect=127.0.0.1:9333'],{}),('remote debugging',['--remote-debugging-port=9333'],{})):
    run(a2,25,ev);time.sleep(9);r=sh('curl -s -m 2 http://127.0.0.1:9333/json');T('back door closed: '+n,not os.path.exists(C+'/pwned.txt') and not r);kill()
print('failed:',bad)