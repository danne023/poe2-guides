import os;ROOT=os.environ.get('PROJECT') or os.path.abspath(os.path.dirname(os.path.abspath(__file__))+'/../..');ROOT=ROOT.rstrip('/')+'/';HERE=ROOT+'tests/windows/'
exec(open(HERE+'main_test.py').read().split("sh('wineserver -k');time.sleep(1);shutil")[0])
sh('wineserver -k');time.sleep(2);shutil.rmtree(A,ignore_errors=True);Z=C+'/FromZip';shutil.rmtree(Z,ignore_errors=True);shutil.copytree('/tmp/zt/PoE2 Guide Overlay',Z);small();gw=game();run(secs=40,d=Z);r=ready();click(X+202,Y+29);T('the file from the zip itself starts and works',r and g('lv')==2)
