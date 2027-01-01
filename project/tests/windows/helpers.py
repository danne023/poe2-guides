import os;ROOT=os.environ.get('PROJECT') or os.path.abspath(os.path.dirname(os.path.abspath(__file__))+'/../..');ROOT=ROOT.rstrip('/')+'/';HERE=ROOT+'tests/windows/'
import subprocess as sp,time,os,json,glob,shutil,sys
from PIL import Image
env=dict(os.environ,WINEPREFIX='/tmp/wp12',WINEDEBUG='-all',DISPLAY=':77',XDG_RUNTIME_DIR='/run/user/0',WINEDLLOVERRIDES='mscoree,mshtml=');[env.pop(k,None) for k in('NODE_OPTIONS','MALLOC_TRIM_THRESHOLD_','MALLOC_MMAP_THRESHOLD_')]
C='/tmp/wp12/drive_c';D=C+'/Spiele \u00dc\u4e2d \u0416/PoE2 Guide Overlay';A=C+'/users/root/AppData/Roaming/Nightfall Guide Overlay';L=C+'/Program Files (x86)/Steam/steamapps/common/Path of Exile 2/logs/Client.txt'
sh=lambda s:sp.run(s,shell=True,env=env,capture_output=True,text=True).stdout.strip()
bad=0
def T(n,ok,x=''):
    global bad;bad+=not ok;print(('PASS ' if ok else 'FAIL ')+n+(f'  [{x}]' if x!='' else ''),flush=True)
def run(args=(),secs=400,ev={},d=None):return sp.Popen(['timeout','-s','KILL',str(secs),'wine','PoE2 Guide Overlay.exe',*args],cwd=d or D,env={**env,**ev},stdin=sp.DEVNULL,stdout=open('/tmp/bb.log','a'),stderr=sp.STDOUT)
def shot(n):sh(f'import -window root /tmp/{n}.png');return Image.open(f'/tmp/{n}.png').convert('RGB')
def click(x,y,w=.7):sh(f'xdotool mousemove {x} {y} sleep 0.1 click 1');time.sleep(w)
def key(k,w=.8):sh(f'xdotool key {k}');time.sleep(w)
def SVF():
    L2=[f for f in glob.glob(A+'/save-*.json')];return max(L2,key=os.path.getmtime) if L2 else ''
def prog():
    try:return json.load(open(SVF()))['k']
    except Exception as e:return {}
g=lambda k:(prog().get(k) or [None])[0]
X,Y=1120,60
blue=lambda i:i.getpixel((X+100,Y+490))
H='2026/12/31 10:00:00 12345 2caa1afc [INFO Client 99] '
def add(s):open(L,'a').write(H+s+'\r\n');time.sleep(2)
