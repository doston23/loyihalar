// politsiya quvg'ini va qochish; katta xarita; kamera; tabiiy halqa
await p.click('#start');await p.waitForTimeout(2500);console.log('halqa fps',await ev('__o.W.fps'),'peds',await ev('__o.W.peds.length'));
await p.keyboard.press('KeyM');await p.waitForTimeout(300);await shot();await p.mouse.click(700,200);await p.waitForTimeout(200);console.log('gps',await ev('JSON.stringify([__o.GPS.on,__o.GPS.x|0,__o.GPS.z|0,__o.W.map])'));
await ev('__o.W.play=false;__o.enter(__o.W.own);__o.crime(3)');for(let i=0;i<9;i++){await ev('sim(1.2)');await p.waitForTimeout(60)}
await ev('(()=>{const o=__o,c=o.W.cars.filter(c=>c.ai=="pol").sort((a,b)=>Math.hypot(a.x-o.me.car.x,a.z-o.me.car.z)-Math.hypot(b.x-o.me.car.x,b.z-o.me.car.z))[0];console.log("politsiya",o.W.cars.filter(c=>c.ai=="pol").length,c&&Math.hypot(c.x-o.me.car.x,c.z-o.me.car.z).toFixed(1),"bust",o.W.bust.toFixed(2),o.W.stars);if(c){o.G.yaw=Math.atan2(o.me.car.x-c.x,o.me.car.z-c.z);o.G.free=9}shot()})()');await shot();
await ev('sim(8);shot();console.log("keyin yulduz",__o.W.stars,"pul",document.querySelector("#pul").textContent)');await p.waitForTimeout(1800);await ev('sim(.2);__o.K.KeyW=false;shot();console.log("uyda",__o.me.x|0,__o.me.z|0,!!__o.me.car)');await shot();
await ev('__o.K.KeyW=true;__o.K.ShiftLeft=true;sim(1.2);shot();console.log("yugurish",__o.me.sp.toFixed(1))');await shot();
