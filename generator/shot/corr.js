const puppeteer=require('puppeteer-core');
(async()=>{
 const [url,prefix]=process.argv.slice(2);
 const b=await puppeteer.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox','--disable-dev-shm-usage']});
 const p=await b.newPage();
 await p.setViewport({width:390,height:844,deviceScaleFactor:2,isMobile:true,hasTouch:true});
 await p.goto(url,{waitUntil:'load'}); await new Promise(r=>setTimeout(r,1500));
 await p.click('#cover'); await new Promise(r=>setTimeout(r,1800));
 await p.screenshot({path:`/downloads/${prefix}-corridor.png`});
 await p.screenshot({path:`/downloads/${prefix}-corridor-full.png`,fullPage:true});
 await b.close();
})();
