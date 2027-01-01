import os;ROOT=os.environ.get('PROJECT') or os.path.abspath(os.path.dirname(os.path.abspath(__file__))+'/../..');ROOT=ROOT.rstrip('/')+'/';HERE=ROOT+'tests/windows/'
exec(open(HERE+'main_test.py').read().split("sh('wineserver -k');time.sleep(1);shutil")[0])
sh('wineserver -k');time.sleep(2);shutil.rmtree(A,ignore_errors=True);O=C+'/Old';shutil.rmtree(O,ignore_errors=True);sh(f"mkdir -p {O}; cd {O}; unzip -q '{ROOT}releases/old/Nightfall Guide Overlay 0.2.zip'");OD=O+'/Nightfall Guide Overlay'
X,Y=1180,60
gw=game();p=sp.Popen(['timeout','-s','KILL','60','wine','Nightfall Guide Overlay.exe'],cwd=OD,env=env,stdin=sp.DEVNULL,stdout=sp.DEVNULL,stderr=sp.DEVNULL);time.sleep(14)
for c in((255,25),(255,25),(255,25),(200,202),(200,480),(200,480)):click(X+c[0],Y+c[1],1)
o=json.load(open(A+'/progress.json'))['k'];print('old version:',o['lv'][0],o['tr'][0])
run(secs=15);time.sleep(9);T('old and new at the same time: only one runs',not SVF());click(X+375,Y+25,4)
run(secs=150);time.sleep(14);i=shot('u0');i.save('/tmp/U0.png');key('ctrl+alt+6',2);w=json.load(open(A+'/window.json'));print('small now at',w['b'],w['m']);X,Y=w['b']['x'],w['b']['y'];r=ready();click(X+202,Y+29,1.5);T('update from 0.2: level and tree came along',r and g('lv')==5 and g('tr')==o['tr'][0],[g('lv'),g('tr')]);click(X+29,Y+29,2.5);shot('h1')
click(X+417,Y+163,1);click(X+110,Y+255,1.2);shot('h2');sh("xdotool key ctrl+a; xdotool type --delay 60 'Danne 1'");time.sleep(.5);shot('h3');key('Return',2);shot('h4');T('rename by typing',json.load(open(SVF()))['n']=='Danne 1',json.load(open(SVF()))['n'])
sh(f'xdotool mousemove {X-600} {Y+300} click 1');time.sleep(1);T('the game gets the keyboard back','Notepad' in act(),act())
o=Image.new('RGB',(1230,640));[o.paste(Image.open(f'/tmp/{n}.png').convert('RGB').crop((X,Y,X+400,Y+640)),(k*410,0)) for k,n in enumerate(('h1','h3','h4'))];o.save('/tmp/H.png');kill();print('failed',bad)
