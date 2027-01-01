import os;ROOT=os.environ.get('PROJECT') or os.path.abspath(os.path.dirname(os.path.abspath(__file__))+'/../..');ROOT=ROOT.rstrip('/')+'/';HERE=ROOT+'tests/windows/'
exec(open(HERE+'main_test.py').read().split("key('ctrl+alt+5');click(X+45")[0])
tab=lambda:(shot('z'),Image.open('/tmp/z.png').convert('RGB').getpixel((X+112,Y+62)))[1]
def probe(n):
    time.sleep(.5);a=tab();click(X+339,Y+29,1.2);b=tab();click(X+339,Y+29,1.2);e=tab();print(n,a,b,e,'| now tab:',(click(X+45,Y+88),g('ov-t'))[1],(click(X+119,Y+88),g('ov-t'))[1],flush=True)
probe('fresh');time.sleep(24);probe('quiet');key('ctrl+alt+5');probe('locked');key('ctrl+alt+5');probe('unlocked');key('ctrl+alt+5');run(secs=30);time.sleep(6);probe('second start');time.sleep(8);probe('later');print(act())
def drag(x1,y1,x2,y2):sh(f'xdotool mousemove {x1} {y1} sleep 0.2 mousedown 1 sleep 0.2');[sh(f'xdotool mousemove {x1+(x2-x1)*k//8} {y1+(y2-y1)*k//8} sleep 0.05') for k in range(1,9)];sh('xdotool mouseup 1');time.sleep(1.2)
pos=lambda:json.load(open(A+'/window.json'))['b']
drag(X+248,Y+29,700,120);b=pos();T('move it by the top bar',abs(b['x']-452)<12 and abs(b['y']-91)<12,b);drag(b['x']+248,b['y']+29,-300,-200);c=pos();T('it cannot be moved off the screen',c['x']>=0 and c['y']>=0,c)
T('moving keeps the size',(c['width'],c['height'])==(460,740));T('still the game in front','Notepad' in act(),act())
