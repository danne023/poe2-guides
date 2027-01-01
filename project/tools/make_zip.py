"""make the zip for friends"""
import zipfile,os,shutil,hashlib
os.chdir(os.environ['PROJECT']+'/build')
N='PoE2 Guide Overlay'
t=open('../overlay/START HERE.txt').read()
shutil.rmtree(N,ignore_errors=True)
if os.path.exists(N+'.zip'):os.remove(N+'.zip')
shutil.copytree(f'windows/{N}-win32-x64',N);open(N+'/START HERE.txt','w',newline='').write(t.replace('\n','\r\n'));os.makedirs(N+'/code to read')
for f in('main.js','log.js','preload.js','update.js','modules.js','where.json'):shutil.copy('program/'+f,N+'/code to read/'+f)
for f in os.listdir(N+'/locales'):
    if f!='en-US.pak':os.remove(N+'/locales/'+f)
z=zipfile.ZipFile(N+'.zip','w',zipfile.ZIP_DEFLATED,compresslevel=9)
for r,d,f in os.walk(N):
    for x in f:z.write(os.path.join(r,x))
z.close();print(round(os.path.getsize(N+'.zip')/1e6),'MB',zipfile.ZipFile(N+'.zip').testzip(),hashlib.sha256(open(N+'.zip','rb').read()).hexdigest())
