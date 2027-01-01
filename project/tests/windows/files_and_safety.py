import os;ROOT=os.environ.get('PROJECT') or os.path.abspath(os.path.dirname(os.path.abspath(__file__))+'/../..');ROOT=ROOT.rstrip('/')+'/';HERE=ROOT+'tests/windows/'
exec(open(HERE+'main_test.py').read().split("gw=game();run()")[0])
import zipfile,re,socket
t=open('/tmp/str.txt',errors='replace').read();inet=[l for l in t.split('\n') if re.search(r'(connect|sendto)\(.*AF_INET',l)];P={m for l in inet for m in re.findall(r'htons\((\d+)\)',l)};T('internet: only name lookup and https, nothing else',P<={'53','443','0'},sorted(P))
W=set(re.findall(r'openat\([^,]+, "([^"]+)", [^)]*(?:O_WRONLY|O_RDWR|O_CREAT)[^)]*\)\s+= \d',t));W|={m for m in re.findall(r'(?:unlink|rename)\w*\((?:AT_FDCWD, )?"([^"]+)"',t)}
norm=lambda p:p.replace('/tmp/wp12/dosdevices/c:',C);out=sorted({norm(p) for p in W if not re.search(r'^/dev|^/proc|^/tmp/\.wine|^/run|^/memfd|anon|pulse|fontconfig|\.X11|/server-|system\.reg|user\.reg|userdef',p)});bad2=[p for p in out if 'Nightfall Guide Overlay' not in p or '/AppData/' not in p]
T('it writes only in its own folder',not [p for p in bad2 if '/Temp/' not in p and '/temp/' not in p.lower() and not re.search(r'update-timestamp|^lock$|reg[0-9a-f]+\.tmp|^socket$',p)],[p for p in bad2][:4] or f'{len(out)} files, all in its own AppData folder')
T('the log file is opened for reading only',not any('Client.txt' in p for p in W) and 'Client.txt' in t)
# 2 every file is the official one
z=zipfile.ZipFile(glob.glob('/root/.cache/electron/*/electron-v45.8.3-win32-x64.zip')[0]);hz=hashlib.sha256(open(z.filename,'rb').read()).hexdigest();T('base program is the official Electron 45.8.3 release',hz=='ecd177071a451c969516cc945187ea1c9dcd5c95804c852081e8d36a994c7600',hz[:16])
diff=[];extra=[]
for r,_,f in os.walk(D):
    for x in f:
        p=os.path.join(r,x);n=os.path.relpath(p,D)
        if n in z.namelist():
            if z.read(n)!=open(p,'rb').read():diff.append(n)
        else:extra.append(n)
T('no extra programs or libraries inside',sorted(extra)==['PoE2 Guide Overlay.exe','resources/app.asar'] and not diff,[extra,diff])
import pefile
a=pefile.PE(data=z.read('electron.exe'),fast_load=True);b=pefile.PE(D+'/PoE2 Guide Overlay.exe',fast_load=True);sec=lambda q:{s.Name:hashlib.sha256(s.get_data()).hexdigest() for s in q.sections if s.Name.rstrip(b'\0') not in(b'.rsrc',b'.reloc')}
d=[k.decode().strip('\0') for k in sec(a) if sec(a)[k]!=sec(b).get(k)];T('the exe itself: only icon, name and the locks differ',set(d)<={'.rdata'},d)
x=open(D+'/PoE2 Guide Overlay.exe','rb').read();T('never asks for administrator rights',b'level="asInvoker"' in x and b'requireAdministrator' not in x)
# 3 the guide is complete
import subprocess;F={'shadow':'Trap Infiltrator Shadow','dagger':'Nightfall Assassin Shadow','witch':'Minion Army Witch','duelist':'Explosive bleed Duelist'};s1='\n'.join(open(ROOT+f'build/site/{k}.html').read() for k in F);s2='\n'.join(open(fROOT+'build/test-pages/{k}.html').read() for k in F)
L1=s1.split('\n');S2=set(s2.split('\n'));miss=[l for l in L1 if l not in S2 and not re.match(r"const (KEY|save)=",l)];T('every line of the guide is in the program',not miss,len(L1))
print('failed:',bad)

