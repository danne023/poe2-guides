import os;ROOT=os.environ.get('PROJECT') or os.path.abspath(os.path.dirname(os.path.abspath(__file__))+'/../..');ROOT=ROOT.rstrip('/')+'/';HERE=ROOT+'tests/windows/'
exec(open(HERE+'main_test.py').read().split("sh('wineserver -k');time.sleep(1);shutil")[0])
import re
sh('wineserver -k');time.sleep(2);shutil.rmtree(A,ignore_errors=True)
sp.Popen(['timeout','-s','KILL','110','strace','-f','-qq','-s','300','-e','trace=connect,sendto,open,openat,unlink,unlinkat,rename,renameat,renameat2,mkdir','-o','/tmp/ws.txt','wineserver','-f','-p20'],env=env,stdin=sp.DEVNULL,stdout=sp.DEVNULL,stderr=sp.DEVNULL);time.sleep(2)
small();gw=game();run(secs=80);ready()
for c in((202,29),(202,29),(230,386),(230,557),(45,88),(193,88),(415,88),(339,29),(126,338)):click(X+c[0],Y+c[1],1)
add(': Danne (Shadow) is now level 7');T('works while recorded',g('lv')==7);kill();sh('wineserver -k');time.sleep(2)
W={};R=set()
for l in open('/tmp/ws.txt',errors='replace'):
    m=re.search(r'open(?:at)?\((?:AT_FDCWD, )?"((?:[^"\\]|\\.)+)", ([A-Z_|]+).*= \d',l)
    if m:
        p=m[1].encode().decode('unicode_escape').encode('latin1').decode('utf8','replace')
        if 'Client.txt' in p:R.add(m[2])
        if re.search('O_WRONLY|O_RDWR|O_CREAT',m[2]):W[p]=m[2]
    m=re.search(r'(?:unlink|rename|mkdir)\w*\((?:AT_FDCWD, )?"([^"]+)"(?:, (?:AT_FDCWD, )?"([^"]+)")?.*= 0',l)
    if m:
        for x in m.groups():
            if x:W[x]='change'
own=[p for p in W if 'Roaming/Nightfall Guide Overlay' in p];oth=[p for p in W if p not in own and not p.startswith('/dev') and not re.search(r'/(system|user|userdef)\.reg|reg[0-9a-f]+\.tmp|/server-|\.wine-|anonymous|tmpmap|/notepad',p)]
print(len(own),'files in its own folder; others:');[print('  ',W[p],p[:170]) for p in sorted(oth)[:20]]
T('Client.txt: opened for reading only by the guide',R!=set(),R)
