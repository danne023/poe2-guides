/* The only kinds of lines this program uses. Chat lines start with #, @, $, %, & or a name and never match.
   2026/12/31 10:00:00 123 abc [INFO Client 99] : Name (Shadow) is now level 18
   2026/12/31 10:00:00 123 abc [DEBUG Client 99] Generating level 18 area "G2_4_1" with seed 1234
   2026/12/31 10:00:00 123 abc [INFO Client 99] [SCENE] Set Source [Clearfell]
   2026/12/31 10:00:00 123 abc [INFO Client 99] Successfully allocated passive skill id: evasion12, name: Evasion   (also: unallocated)
   2026/12/31 10:00:00 123 abc [INFO Client 99] : Your passive skills have been refunded.
   2026/12/31 10:00:00 123 abc [INFO Client 99] : Name has been slain.                                            */
const HEAD='^\\d{4}/\\d\\d/\\d\\d \\d\\d:\\d\\d:\\d\\d \\d+ [0-9a-f]+ \\[INFO Client \\d+\\] ',R=x=>new RegExp(HEAD+x);
const LEVEL=R(': ([^\\s:]{1,40}) \\(([^()]{1,30})\\) is now level (\\d{1,3})$'),AREA=R('\\[SCENE\\] Set Source \\[([^\\[\\]]{2,60})\\]$'),POINT=R('Successfully (un)?allocated passive skill id: (\\w{1,80}), name: '),REFUND=R(': Your passive skills have been refunded\\.$'),DEAD=R(': ([^\\s:]{1,40}) has been slain\\.$');
const GEN=/^\d{4}\/\d\d\/\d\d \d\d:\d\d:\d\d \d+ [0-9a-f]+ \[(?:DEBUG|INFO) Client \d+\] Generating level (\d{1,3}) area "(\w{1,80})"/;
const KEY=['Generating level','is now level','[SCENE]','passive skill','has been slain'];
exports.parse=s=>{if(s.length>400||!KEY.some(k=>s.includes(k)))return null;let m=s.match(LEVEL);if(m){const l=+m[3];return l>0&&l<=100?{t:'level',who:m[1],cls:m[2],l}:null}
 if(m=s.match(POINT))return{t:'point',id:m[2],un:!!m[1]};if(REFUND.test(s))return{t:'refund'};if(m=s.match(DEAD))return{t:'dead',who:m[1]};
 if(m=s.match(GEN))return{t:'gen',l:+m[1],c:m[2]};m=s.match(AREA);return m&&!/^\(/.test(m[1])?{t:'area',n:m[1]}:null};
