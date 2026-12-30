await p.click('#start');await ev(`__o.W.play=false`);
console.log(await ev(`(()=>{const o=__o,R=[];o.enter(o.W.own);sim(1);o.crime(2,'x');let t=0,seen=0;while(t<30&&!(o.W.cars.some(c=>c.vis))){sim(.5);t+=.5}R.push('topdi '+t+'s politsiya '+o.W.cars.filter(c=>c.ai=='pol').length);
// 1) joyida turib: yo'qolmasligi kerak
let c=o.me.car;const st=o.W.stars;R.push('yulduz '+st);
// 2) uzoqlashish: mashinani 400 m naridagi yo'lga qo'yamiz
const q=o.Y.near(c.x+330,c.z+230,6,5);o.F.put(c.b,c.m,q.x,q.z,Math.atan2(q.dx,q.dz));o.sync(c);t=0;const log=[];while(o.W.stars&&t<60){sim(.5);t+=.5;if(t%3==0)log.push(o.W.qol)}R.push('uzoqda qutulish '+t+'s sanoq '+log.join());sim(3);R.push('pol qoldi '+o.W.cars.filter(c=>c.ai=='pol').length);
return R.join(' | ')})()`));
