import os,re,json
import lupa.luajit21 as lj
os.chdir('/home/claude/pob2/r/src');os.environ['CI']=''
os.environ.pop('CI')
L=lj.LuaRuntime(unpack_returned_tuples=True)
L.execute('''package.path="../runtime/lua/?.lua;../runtime/lua/?/init.lua;"..package.path
package.preload["lua-utf8"]=function() local u={} for k,v in pairs(string) do u[k]=v end u.char=string.char u.next=function(s,i,o) return (i or 1)+(o or 1) end return u end
arg={}
local _df=dofile
function dofile(p) local f=assert(io.open(p,"rb")) local s=f:read("*a") f:close() s=s:gsub("^#[^\\n]*","") return assert(loadstring(s,"@"..p))() end
local _lf=loadfile
function loadfile(p) local f=io.open(p,"rb") if not f then return nil,"no file "..p end local s=f:read("*a") f:close() s=s:gsub("^#[^\\n]*","") return loadstring(s,"@"..p) end''')
L.execute(open('HeadlessWrapper.lua').read().replace('#@','--',1))
