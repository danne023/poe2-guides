import os,sys
import lupa.luajit21 as lj
os.chdir('/home/claude/pob2/r/src')
L=lj.LuaRuntime(unpack_returned_tuples=True)
L.execute('''package.path="../runtime/lua/?.lua;../runtime/lua/?/init.lua;"..package.path
package.preload["lua-utf8"]=package.preload["lua-utf8"] or function() local u={} for k,v in pairs(string) do u[k]=v end u.char=string.char u.next=function(s,i,o) return (i or 1)+(o or 1) end return u end
arg={}''')
L.execute(open('HeadlessWrapper.lua').read().replace('#@ SimpleGraphic','-- SG'))
