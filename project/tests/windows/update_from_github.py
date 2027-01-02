import os;ROOT=os.environ.get('PROJECT') or os.path.abspath(os.path.dirname(os.path.abspath(__file__))+'/../..');ROOT=ROOT.rstrip('/')+'/';HERE=ROOT+'tests/windows/'
exec(open(HERE+'main_test.py').read().split("sh('wineserver -k');time.sleep(1);shutil")[0])
import gzip
sh('wineserver -k');time.sleep(2);shutil.rmtree(A,ignore_errors=True);Z=C+'/Upd';shutil.rmtree(Z,ignore_errors=True)
# the same program, only the address in where.json points to this PC
VT='/tmp/vt';shutil.rmtree(VT,ignore_errors=True);shutil.copytree(os.environ.get('OLD_PROGRAM',ROOT+'build/program'),VT+'/build/program');os.makedirs(VT+'/overlay');[os.symlink(ROOT+'overlay/'+x,VT+'/overlay/'+x) for x in('node_modules','icon.ico')];shutil.copy(ROOT+'overlay/pack.mjs',VT+'/overlay/')
json.dump(dict(host='localhost',port=45900,dir='/poe2-guides/app/',ca=open('/tmp/srvkey/c.pem').read()),open(VT+'/build/program/where.json','w'));e={**os.environ};e.pop('NODE_OPTIONS',None);sp.run(['node','pack.mjs'],cwd=VT+'/overlay',env=e,capture_output=True);shutil.copytree(VT+'/build/windows/PoE2 Guide Overlay-win32-x64',Z)
srv=sp.Popen(['node',HERE+('todays-files.js' if os.environ.get('OLD_PROGRAM') else 'pretend-github.js')],env=e);time.sleep(2);small();gw=game();run(secs=400,d=Z);r=ready();click(X+202,Y+29);click(X+202,Y+29);click(X+230,Y+386);click(X+230,Y+557);lv0=(g('lv'),g('tr'));time.sleep(4);click(X+29,Y+29,3);i=shot('q0');g9=[x for x in range(X+120,X+330) if abs(i.getpixel((x,Y+14))[1]-220)<9];T('a green button in the top bar',len(g9)>50,len(g9));click(g9[len(g9)//2],Y+29,1.5);i=shot('q1')
ys=[y for y in range(Y+60,Y+600) if (lambda c:abs(c[0]-127)<9 and abs(c[1]-220)<9 and abs(c[2]-154)<9)(i.getpixel((X+60,y)))];T('Windows: finds the update by itself',len(ys)>20,len(ys))
click(X+230,ys[len(ys)//2],1);shot('q2')
for _ in range(170):
    time.sleep(1)
    try:
        if 'dagger' in json.load(open(A+'/updates/state.json'))['have']:break
    except Exception:pass
time.sleep(3);shot('q3');st=json.load(open(A+'/updates/state.json'));T('Windows: both parts installed',st['have'].get('dagger',{}).get('v')>1 and st['have'].get('app',{}).get('v')>500,st['have']);T('the game stays in front','Notepad' in act(),act())
sh("pkill -9 -f 'PoE2 Guide Overlay.exe'");time.sleep(2);srv.kill();run(secs=60,d=Z);time.sleep(25);r=near(shot('r').getpixel((X+100,Y+10)),(27,24,21)) or ready();time.sleep(1);T('after a new start, without internet: your character is the same',r and (g('lv'),g('tr'))==lv0,lv0);shot('q4')
o=Image.new('RGB',(1880,740));[o.paste(Image.open(f'/tmp/{n}.png').convert('RGB').crop((X,Y,X+460,Y+740)),(k*470,0)) for k,n in enumerate(('q1','q2','q3','q4'))];o.save('/tmp/Q.png');kill();print('failed',bad)
