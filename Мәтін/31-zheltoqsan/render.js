// node render.js <басы> <соңы> <шығыс.mp4>
const {chromium}=require('playwright'),p=require('path'),{spawn}=require('child_process'),{once}=require('events');
(async()=>{const[,,a,z,o]=process.argv,b=await chromium.launch(),g=await b.newPage({viewport:{width:1080,height:1920}});
let bad=0;g.on('pageerror',e=>{bad=1;console.log('ERR',e.message)});await g.goto('file://'+p.join(__dirname,'page.html'));await g.evaluate('boot()');
const f=spawn('ffmpeg',['-v','error','-y','-f','image2pipe','-framerate','30','-c:v','mjpeg','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-preset','medium','-crf','16','-threads','2','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',o],{stdio:['pipe','inherit','inherit']});
for(let i=+a;i<+z;i++){await g.evaluate(`draw(${i})`);if(!f.stdin.write(await g.screenshot({type:'jpeg',quality:96})))await once(f.stdin,'drain')}
f.stdin.end();const[c]=await once(f,'close');await b.close();console.log(o,'код',c,'қате',bad);process.exit(c||bad)})();
