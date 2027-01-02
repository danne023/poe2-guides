"""gives a guide page the same look as the program (colors, font, lines) -> changes the file"""
import os,re,sys
ROOT=os.environ['PROJECT']+'/';f=sys.argv[1];s=open(f).read()
m=re.search(r':root\{--red:(#\w{6});--deep:#\w+;--mid:#\w+;--up:#\w+;--bone:#\w+;--soft:#\w+;--ice:#\w+;--ink:#\w+;--steel:#\w+\}',s);cl=m[1]
mix=lambda a,b,k:'#'+''.join('%02x'%round(int(a[i:i+2],16)*k+int(b[i:i+2],16)*(1-k)) for i in(1,3,5))
s=s.replace(m[0],f':root{{--cl:{cl};--red:{mix(cl,"#57504a",.55)};--deep:#0b0a09;--mid:#161311;--up:#26211c;--bone:#e6dccb;--soft:#a89e8f;--ice:#d3b06c;--ink:#17120a;--steel:#57493a}}',1)
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a);s=s.replace(a,b)
r('--b2:var(--bone);--b2t:var(--ink)','--b2:#2a241d;--b2t:#f2e8d5');r('--warm:#5a4526;--wink:#ffdcae','--warm:#2a2119;--wink:#e3c68b');r('--go:color-mix(in srgb,var(--red) 86%,white)','--go:color-mix(in srgb,var(--cl) 52%,#2a241d)')
r('--line:rgba(255,255,255,.16)','--line:#3a3229');r('--fd:"Grenze Gotisch",Georgia,serif;--fb:"Alegreya Sans",system-ui,sans-serif','--fd:"Source Sans 3","Segoe UI",sans-serif;--fb:"Source Sans 3","Segoe UI",sans-serif')
def css(m):   # calmer corners and letters, in the styles only
    t=m[2];t=re.sub(r'border-radius:(1[0-8]|[7-9]|99)px',"border-radius:4px",t);t=re.sub(r'font-weight:(800|700)',"font-weight:600",t);t=re.sub(r'font:(800|700) ',"font:600 ",t);return m[1]+t+'</style>'
s=re.sub(r'(<style[^>]*>)(.*?)</style>',css,s,flags=re.S)
i=s.rindex('<script>');i=s.index('<script>',s.index('</header>')) if '</header>' in s else i
k=s.rindex('</body>') if '</body>' in s else len(s);s=s[:k]+'<style id="look">'+open(ROOT+'guides/shared/look.css').read()+'</style>\n'+s[k:]
for a,b in(('#ffe14d','#e0bd73'),('#ffc593','#d3b06c'),('#ffe08a','#d3b06c')):s=s.replace(a,b)
open(f,'w').write(s)
