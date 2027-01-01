from pob import L
L.execute(open('/home/claude/pob2/lib.lua').read())
L.execute('''
local function s(x) print(x,build.calcsTab and build.calcsTab.mainEnv~=nil,tostring(__mainObject__.promptMsg):sub(1,600)) end
newBuild() s("new") frame() s("frame")
print(build.spec.tree.classNameMap.Duelist)
for id,c in pairs(build.spec.tree.classes) do if c.name=="Duelist" then for i,a in pairs(c.classes) do print(id,i,a.name) end end end
build.spec:SelectClass(build.spec.tree.classNameMap.Duelist) s("cls") frame() s("f")
''')
