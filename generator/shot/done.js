const puppeteer=require('puppeteer-core');
(async()=>{
 const [url,prefix]=process.argv.slice(2);
 const b=await puppeteer.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox','--disable-dev-shm-usage']});
 const p=await b.newPage();
 await p.setViewport({width:390,height:844,deviceScaleFactor:2,isMobile:true,hasTouch:true});
 await p.goto(url,{waitUntil:'load'}); await new Promise(r=>setTimeout(r,1500));
 await p.click('#cover'); await new Promise(r=>setTimeout(r,1700));
 const doors=await p.$$('.door'); await doors[0].click(); await new Promise(r=>setTimeout(r,2200));
 await p.click('.dates .date:nth-child(3)'); await new Promise(r=>setTimeout(r,200));
 const slots=await p.$$('.slots .slot:not([disabled])');
 await slots[Math.min(2,slots.length-1)].click(); await new Promise(r=>setTimeout(r,200));
 await p.click('#confirm'); await new Promise(r=>setTimeout(r,500));
 await p.evaluate(()=>document.querySelector('#done').scrollIntoView({block:'center'}));
 await new Promise(r=>setTimeout(r,400));
 await p.screenshot({path:`/downloads/${prefix}-confirm.png`});
 await b.close();
})();
