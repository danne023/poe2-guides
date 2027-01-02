/* make the Windows program */
import {packager} from '@electron/packager';import {flipFuses,FuseVersion,FuseV1Options as O} from '@electron/fuses';import path from 'path';import fs from 'fs';
const [d]=await packager({dir:'../build/program',out:'../build/windows',platform:'win32',arch:'x64',electronVersion:'45.8.3',icon:'icon.ico',overwrite:true,asar:true,name:'PoE2 Guide Overlay',win32metadata:{FileDescription:'PoE2 Guide Overlay',ProductName:'PoE2 Guide Overlay',CompanyName:'Fan-made guide','requested-execution-level':'asInvoker'}});
/* these two only make programs for the graphics card (WebGPU). This window never uses them. 10 MB less to download */
for(const f of['dxcompiler.dll','dxil.dll'])fs.rmSync(path.join(d,f),{force:true});
await flipFuses(path.join(d,'PoE2 Guide Overlay.exe'),{version:FuseVersion.V1,[O.RunAsNode]:false,[O.EnableNodeOptionsEnvironmentVariable]:false,[O.EnableNodeCliInspectArguments]:false,[O.EnableEmbeddedAsarIntegrityValidation]:true,[O.OnlyLoadAppFromAsar]:true,[O.GrantFileProtocolExtraPrivileges]:false});console.log(d);
