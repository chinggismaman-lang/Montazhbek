// node shot.js <outdir> t1 t2 ... | cover
const {chromium}=require('playwright'),http=require('http'),fs=require('fs'),path=require('path');
(async()=>{const root=path.resolve(__dirname,'../..'),[out,...ts]=process.argv.slice(2);fs.mkdirSync(out,{recursive:true});
const srv=http.createServer((q,r)=>{const f=path.join(root,decodeURIComponent(q.url.split('?')[0]));fs.readFile(f,(e,d)=>{r.writeHead(e?404:200,{'content-type':f.endsWith('.html')?'text/html':f.endsWith('.js')?'text/javascript':'application/octet-stream'});r.end(d||'')})}).listen(0);
const b=await chromium.launch(),p=await b.newPage();p.on('pageerror',e=>console.log('ERR',e.message));p.on('console',m=>console.log(m.text()));
await p.goto(`http://localhost:${srv.address().port}/${encodeURIComponent('Мәтін')}/tungi-sagat-ush/index.html`);await p.evaluate('init()');
for(const t of ts){const d=await p.evaluate(`${t=='cover'?'cover()':`draw(${+t})`};C.toDataURL('image/jpeg',.92)`);fs.writeFileSync(`${out}/${t}.jpg`,Buffer.from(d.split(',')[1],'base64'))}
await b.close();srv.close()})()
