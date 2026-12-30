const T=process.argv[3]=='tel';T?await p.tap('#start').catch(()=>p.click('#start')):await p.click('#start');await p.waitForTimeout(1200);
await p.evaluate(()=>{__o.nomi('Mahtumquli ko‘chasi','Yashnobod tumani')});await p.waitForTimeout(900);await shot(T?'g_t0.jpg':'g_p0.jpg');
if(T)await p.evaluate(()=>{const b=document.querySelector('.xr');for(const t of['pointerdown','pointerup'])b.dispatchEvent(new PointerEvent(t,{bubbles:true,pointerId:5}))});else await p.keyboard.press('KeyM');
await p.waitForTimeout(1500);console.log('ochiq',await p.evaluate(()=>!!__o.W.map));await shot(T?'g_t1.jpg':'g_p1.jpg');
T?await p.tap('#xx'):await p.click('#xx');await p.waitForTimeout(400);console.log('yopildi',await p.evaluate(()=>!__o.W.map&&document.querySelector('#xarita').hidden));
