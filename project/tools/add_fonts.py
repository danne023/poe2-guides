"""put the letters inside the page, so that it works without internet"""
import os;ROOT=os.environ['PROJECT']+'/'
import base64,re,sys
src,out=sys.argv[1:3];s=open(src).read();css=''
for pkg,fam,ws in (('grenze-gotisch','Grenze Gotisch',(600,700)),('alegreya-sans','Alegreya Sans',(400,500,700,800))):
    for w in ws:
        p=ROOT+f'guides/fonts/{pkg}-latin-{w}-normal.woff2'
        css+=f"@font-face{{font-family:'{fam}';font-weight:{w};font-display:swap;src:url(data:font/woff2;base64,{base64.b64encode(open(p,'rb').read()).decode()}) format('woff2')}}\n"
for w in(400,700):
    css+=f"@font-face{{font-family:'Atkinson Hyperlegible';font-weight:{w};font-display:swap;src:url(data:font/woff2;base64,{base64.b64encode(open(ROOT+f'guides/fonts/atkinson-hyperlegible-latin-{w}-normal.woff2','rb').read()).decode()}) format('woff2')}}\n"
s,n=re.subn(r'<link rel="stylesheet" href="https://fonts\.googleapis[^>]*>',lambda m:'<style>\n'+css+'</style>',s);assert n==1 and 'claude.ai/artifact' not in s
open(out,'w').write(s);print(len(s)//1024,'KB')
