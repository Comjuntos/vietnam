// Place the script tag where the section should appear, or specify data-target.
(()=>{
 const script=document.currentScript;
 const target=script.dataset.target?document.querySelector(script.dataset.target):script.parentElement;
 if(!target||document.getElementById('viet-assist'))return;
 const frame=document.createElement('iframe');
 frame.id='viet-assist';
 frame.title='Việt Assist — Guia para vietnamitas no Brasil';
 const url=new URL('index.html',script.src);
 url.searchParams.set('embed','1');
 const lang=(script.dataset.lang||document.documentElement.lang||'pt').slice(0,2).toLowerCase();
 if(['vi','pt','es','en'].includes(lang))url.searchParams.set('lang',lang);
 frame.src=url.href;
 frame.allow='microphone self; geolocation self; clipboard-write self; web-share self';
 frame.loading='lazy';
 frame.style.cssText='display:block;width:100%;max-width:1160px;margin:24px auto;border:0;height:88vh;height:88svh;min-height:520px;max-height:980px;scroll-margin-top:100px;border-radius:14px;background:#fff';
 if(script.dataset.target)target.append(frame);else script.before(frame);
})();
