import json,html
from PIL import Image
from yig import panel
I={'cover':1330,'0':30,'1':300,'2':385,'3':468,'4':548,'5':640,'6':700,'7':790,'8':905,'9':960,'10':1100}
for k,n in I.items():
    im=Image.open(f'F/{n:05d}.jpg').convert('RGBA');h=panel(n)
    if h:im.alpha_composite(h)
    im.convert('RGB').save(f'pdf/{k}.jpg',quality=86)
P=[('Boshlanish','Avval shu oddiy sahnani yarating. Qolgan 10 ta prompt shuning ustiga qo‘shiladi.','Create a Three.js racing game scene, vertical 9:16: a simple red car made of boxes on an empty gray ground with a grid. The camera looks at it from behind.','62%'),
('High-poly model','Quti sport mashinaga aylanadi. Model faylini promptga qo‘shib yuboring.','Replace the box car with the attached high-poly GLB sports car. Reveal it with a glowing scan plane moving from back to front. Spin the wheels with speed.','64%'),
('Car paint','Kuzov yaltiraydi, chiroqlar ustida sirg‘aladi.','Give the body car paint: deep red metallic base, glossy clearcoat, and live reflections of the surroundings from an environment map.','60%'),
('Procedural city','Yo‘l atrofida tungi shahar ko‘tariladi.','Generate a procedural city along a straight avenue: buildings of varied height rise from the ground, night falls and random windows light up. Loop it endlessly.','55%'),
('Neon emission','Yozuvlar va ko‘cha chiroqlari yonadi.','Add neon emission: vertical glowing signs with Uzbek words (CHOYXONA, KINO, GULLAR) that flicker on one by one, warm street lamps and bloom.','50%'),
('Wet reflections','Neon va chiroqlar ho‘l yo‘lda aks etadi.','Add wet reflections: dark wet asphalt with puddles, a mirrored-camera reflection of the neon and the car, sharp in puddles and blurry on rough asphalt.','78%'),
('Rain particles','Yomg‘ir yog‘adi, kuzovda tomchilar paydo bo‘ladi.','Add rain particles: thousands of thin streaks, small splashes and ripples on the road, water drops on the car body and spray behind the tires.','62%'),
('Volumetric light','Faralar nuri tumanda ko‘rinadi.','Turn on the headlights with volumetric light: soft visible beams in the fog, bright glow and a light pool on the wet road.','62%'),
('Chase camera','Kamera aylanib, mashinaning orqasiga o‘tadi.','Switch to a game chase camera: swing around the car, then follow from behind and above with slight lag and shake. Add rival cars ahead to overtake.','62%'),
('Motion blur','Yo‘l va shahar xiralashadi, tezlik seziladi.','Speed up to about 215 km/h and add motion blur with a 180-degree shutter. Blur the road and city, keep all cars sharp, widen the field of view.','66%'),
('Game HUD','Spidometr, xarita, nitro va o‘rin chiqadi.','Add a game HUD: round speedometer with gear, minimap with route, nitro bar, race position, lap and timer. Animate them with the car speed.','80%')]
D=['attached GLB sports car, glowing scan reveal, wheels spin with speed','deep red metallic, clearcoat, live environment reflections','endless avenue, buildings rise, night falls, windows light up','vertical signs in Uzbek, flicker on one by one, street lamps, bloom','wet asphalt, puddles, mirrored-camera reflection, blurry on rough parts','thin streaks, splashes, ripples, drops on car, tire spray','headlight beams in fog, glow, light pool on road','swing around, follow from behind, lag and shake, rival cars','215 km/h, 180-degree shutter, blur road and city, keep cars sharp, wider FOV','speedometer, gear, minimap, nitro, position, lap, timer']
head={"project":"Night city racing game look","engine":"Three.js","format":"9:16, 1080x1920, 24 fps","base":"simple red box car, empty gray ground with grid, camera from behind"}
J='{\n'+''.join(f'  {json.dumps(k)}: {json.dumps(v)},\n' for k,v in head.items())+'  "steps": [\n'+',\n'.join('    '+json.dumps({"id":i+1,"term":P[i+1][0],"do":d}) for i,d in enumerate(D))+'\n  ],\n  "rule": "Apply one step at a time. Keep everything from the previous steps."\n}'
json.loads(J)
u='<a href="https://www.instagram.com/doston.visuals/">@doston.visuals</a>'
pg=[f'<section class="full" style="background-position:50% 50%;background-image:url(cover.jpg)"><div class="top"><h1>Mashina</h1><p>Videodagi 10 ta prompt</p></div><div class="ig">{u}</div></section>',
f'''<section class="how"><h2>Qanday ishlatiladi</h2><ol><li>Avval <b>boshlanish</b> promptini yuboring.</li><li>Keyin 10 ta promptni <b>bittalab, tartib bilan</b> yuboring. Har biri oldingisining ustiga qo‘shiladi.</li><li>Natija yoqmasa, keyingisiga o‘tmang. Nima noto‘g‘riligini yozib, shu bosqichni to‘g‘rilating.</li></ol><p><b>Mashina modeli:</b> 1-bosqichga bepul GLB model kerak. Videodagisi: <a class="l" href="https://github.com/KhronosGroup/glTF-Sample-Assets/tree/main/Models/CarConcept">Car Concept, Khronos Group</a>, CC BY 4.0. Ishlatsangiz, muallifini yozing.</p><p>Promptlar ingliz tilida, chunki bu atamalar shu tilda aniq tushuniladi. Hammasi bitta JSON ko‘rinishida faylning oxirida turibdi.</p><p>Natija har kimda biroz boshqacha chiqadi.</p><footer>{u}</footer></section>''']
for i,(t,s,p,pos) in enumerate(P):pg.append(f'<section><div class="im" style="background-image:url({i}.jpg);background-position:50% {pos}"></div><div class="tx"><h2>{f"<i>{i}</i>" if i else ""}{t}</h2><p>{s}</p><div class="pr">{html.escape(p)}</div></div><footer>{u}</footer></section>')
pg.append(f'<section class="js"><h2>Hammasi bitta JSON</h2><p>Nusxalab, bir yo‘la yuborishingiz mumkin.</p><pre>{html.escape(J)}</pre><footer>{u}</footer></section>')
pg.append(f'<section class="end"><div class="ba"><div style="background-image:url(0.jpg)"><b>1-natija</b></div><div style="background-image:url(cover.jpg)"><b>Oxirgi natija</b></div></div><h2>O‘zingiz ham sinab ko‘ring</h2><p>Natijangizni Instagramda belgilang:</p><div class="big">{u}</div></section>')
open('pdf/p.html','w').write('''<!doctype html><html lang="uz"><meta charset="utf-8"><title>Mashina: 10 ta prompt, @doston.visuals</title><style>
@font-face{font-family:I;src:url(../../pop/i5.ttf);font-weight:500}@font-face{font-family:I;src:url(../../pop/i8.ttf);font-weight:800}
@page{size:540px 960px;margin:0}*{box-sizing:border-box;margin:0}body{font:500 21px/1.42 I;color:#f1f2f6;-webkit-print-color-adjust:exact}
section{width:540px;height:960px;position:relative;overflow:hidden;background:#10131c;break-after:page}section:last-child{break-after:auto}
h1,h2,b{font-weight:800}h1{font-size:98px;line-height:1;letter-spacing:-.04em}h2{font-size:37px;line-height:1.12;letter-spacing:-.02em}a{color:inherit;text-decoration:none}
.full{background-size:cover;background-position:center}.top{padding:54px 40px 120px;background:linear-gradient(#10131ce6,#10131c99 60%,#10131c00)}.top p{font-size:28px;margin-top:10px}.ig{position:absolute;inset:auto 0 0;padding:110px 40px 40px;font:800 32px I;background:linear-gradient(#10131c00,#10131ce6)}
.im{height:500px;background-size:cover}section:not(:nth-of-type(3)) .im{height:556px}.tx{padding:28px 36px 0}.tx h2 i{font-style:normal;color:#ff4a5e;margin-right:14px}.tx p{margin:8px 0 18px;color:#c3c8d4}
.pr{background:#f1f2f6;color:#141824;border-radius:14px;padding:18px 20px;font-size:20px;line-height:1.42}footer{position:absolute;left:36px;bottom:24px;font:800 18px I;color:#ff4a5e}
.how{padding:64px 40px}.how ol{padding-left:30px;margin:34px 0 36px;font-size:24px}.how li{margin-bottom:24px;padding-left:8px}.how li::marker{color:#ff4a5e;font-weight:800}.how p{color:#c3c8d4;margin-bottom:18px}.how footer{left:40px}
.js{padding:40px 30px}.js p{color:#c3c8d4;margin:6px 0 16px}pre{white-space:pre-wrap;overflow-wrap:normal;font:12.6px/1.4 "DejaVu Sans Mono",monospace;background:#f1f2f6;color:#141824;border-radius:14px;padding:16px}.js footer{left:30px}
.end{padding:0 0;text-align:left}.ba{display:flex;height:560px;gap:4px}.ba div{flex:1;background-size:cover;background-position:50% 50%;position:relative}.ba b{position:absolute;left:18px;bottom:14px;font-size:21px;text-shadow:0 1px 8px #000b}.end h2{padding:40px 36px 12px}.end p{padding:0 36px;color:#c3c8d4}.big{padding:10px 36px;font:800 44px/1.2 I;letter-spacing:-.02em;color:#ff4a5e}
.l{color:#ff4a5e;text-decoration:underline}.how{padding-top:54px}</style>'''+''.join(pg)+'</html>')
