const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1900,height:1500},deviceScaleFactor:1});
const names=['concept1_night','concept2_ikat','concept3_majolica'];
const html=`<html><body style="margin:0;background:#cfcfcf;display:flex;gap:60px;padding:50px;justify-content:center;font-family:Inter">${names.map((n,i)=>`<figure style="margin:0;text-align:center"><img src="${n}.svg" style="height:1300px;width:552px;box-shadow:0 20px 40px rgba(0,0,0,.35)"><figcaption style="font-size:28px;margin-top:14px">${i+1}</figcaption></figure>`).join('')}</body></html>`;
fs.writeFileSync('overview.html',html);await p.goto('file://'+process.cwd()+'/overview.html');await p.waitForTimeout(500);
await p.screenshot({path:'overview.png',fullPage:true});
for(const n of names){const q=await b.newPage({viewport:{width:850,height:2000}});await q.goto('file://'+process.cwd()+'/'+n+'.svg');await q.screenshot({path:n+'.png'});}
await b.close();})();
