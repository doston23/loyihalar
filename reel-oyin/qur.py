"""vaqt.json (so'zlar vaqti) -> index.html. Ovoz bo'lsa: assets/ovoz.wav"""
import json,os
t=json.load(open('vaqt.json'));A2=t['sizga']-.12;A3=t['ozingizning']-.18;A4=t['unda']-.15;END=round(t['tugadi']+1.7,2)
def sar(id,lines):  # sarlavha: qator = [(so'z, vaqt kaliti, klass)]
    h=f'<div class="sar" id="{id}">'
    for ln,cls in lines:
        h+=f'<div class="q {cls}">'+' '.join(f'<span class="sz {c}" data-t="{t[k]}">{w}</span>' for w,k,c in ln)+'</div>'
    return h+'</div>'
vid=lambda id,src,s,d,ms=0:f'<video id="{id}" class="clip" src="assets/{src}.mp4" muted playsinline data-start="{s:.3f}" data-duration="{d:.3f}" data-media-start="{ms}" data-track-index="1"></video>'
aud=[]
def au(src,s,v,d=None,tr=5,ms=0):
    if s<0:ms-=s;s=0
    aud.append(f'<audio id="au{len(aud)}" src="assets/{src}" data-start="{s:.3f}" '+(f'data-duration="{d:.3f}" ' if d else '')+f'data-media-start="{ms}" data-volume="{v}" data-track-index="{tr}"></audio>')
au('s_haydash.wav',0,.09,min(3,A2),6);au('s_politsiya.wav',A2,.10,min(2.4,A3-A2),6);au('s_past.wav',A3,.4,min(7,A4-A3),6);au('s_uzun.wav',A4,.05,END-A4,6)
au('impact-bass-1.mp3',t['tayyorladim'],.16,tr=5);au('whoosh-short.mp3',A2-.1,.4,tr=7);au('impact-bass-1.mp3',t['qiziqmi'],.14,tr=8)
au('whoosh.mp3',A3-.1,.4,tr=7);au('whoosh-cinematic.mp3',t['tayyorlamoqchimisiz']-.1,.4,1.6,tr=8);au('whoosh-short.mp3',A4-.05,.35,tr=9)
SEND=t['yozing']+.35
au('typing.mp3',t['oyin'],.5,.55,tr=5);au('click-soft.mp3',SEND,.7,tr=7);au('pop.mp3',SEND+.1,.5,tr=8)
au('notification.mp3',t['faylni']-.05,.4,tr=7)
au('musiqa.wav',0,1,tr=3)
if os.path.exists('assets/ovoz.wav'):au('ovoz.wav',0,1,tr=2)
btn=lambda x,y,w,h,s,c='':f'<i class="{c}" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px">{s}</i>'
hud=btn(24,358,98,98,'◀')+btn(142,358,98,98,'▶')+btn(84,262,80,80,'SIGNAL')+btn(868,358,98,98,'TORMOZ','sq')+btn(980,328,112,128,'GAZ','sq gaz')+btn(868,246,98,98,'DRIFT')+btn(996,214,96,96,'CHIQISH')+btn(832,152,78,78,'XARITA')+btn(922,152,78,78,'KAMERA')+btn(1014,152,78,78,'TAKSI')
html=f'''<!doctype html><html lang="uz"><head><meta charset="UTF-8"><meta name="viewport" content="width=1080, height=1920">
<script src="assets/gsap.min.js"></script><style>
@font-face{{font-family:Unb;src:url('assets/fonts/unb.ttf');font-weight:200 900}}
:root{{--fon:#17111d;--qizil:#ff4b33;--krem:#ffe3b3;--oq:#fff8ee}}
*{{margin:0;padding:0;box-sizing:border-box}}html,body{{width:1080px;height:1920px;overflow:hidden;background:var(--fon)}}
#root{{position:relative;width:1080px;height:1920px;overflow:hidden;font-family:Unb,sans-serif;color:var(--oq);background:var(--fon)}}
.sah{{position:absolute;inset:0;overflow:hidden}}.sah video,.sah img{{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}}
.sar{{position:absolute;left:84px;top:296px;width:900px;z-index:5}}.q{{white-space:nowrap;font-weight:900;line-height:1.12;letter-spacing:-.035em}}
.sz{{display:inline-block;opacity:0}}.qz{{color:var(--qizil)}}.kr{{color:var(--krem)}}
.k1{{font-size:112px}}.k2{{font-size:96px}}.k3{{font-size:66px}}.k4{{font-size:150px;line-height:1.05}}
.karta{{position:absolute;left:0;top:704px;width:1080px;height:1286px;overflow:hidden;border-radius:64px 64px 0 0}}
#chiroq1,#chiroq2{{position:absolute;inset:0;opacity:0}}#chiroq1{{background:#e0212f}}#chiroq2{{background:#1f3fe0}}
#yul{{position:absolute;left:88px;top:566px;display:flex;gap:16px;z-index:6}}#yul svg{{width:78px;height:78px;fill:var(--krem);opacity:0}}
#fonx{{position:absolute;inset:-60px;opacity:.2;-webkit-mask-image:linear-gradient(180deg,transparent 28%,#000 62%);mask-image:linear-gradient(180deg,transparent 28%,#000 62%)}}#d3{{position:absolute;left:0;top:700px;width:1080px;height:1000px;perspective:2200px}}
#tosh{{position:absolute;left:-18px;top:270px;width:1116px;height:486px;transform-style:preserve-3d}}
.qat{{position:absolute;inset:0;border-radius:44px;overflow:hidden}}#qx,#qs{{box-shadow:0 0 0 5px rgba(255,227,179,.9)}}
#qh i{{position:absolute;display:flex;align-items:center;justify-content:center;font:800 15px Unb;color:#fff;border:3px solid rgba(255,255,255,.75);border-radius:50%;background:rgba(30,22,38,.72)}}#qh i.sq{{border-radius:24px}}#qh i.gaz{{background:var(--qizil)}}
#ram{{position:absolute;inset:-20px;border:20px solid #050407;border-radius:62px;box-shadow:0 0 0 3px #6b6072,0 60px 120px rgba(0,0,0,.6);opacity:0}}
.yorl{{position:absolute;left:84px;font-weight:800;font-size:38px;color:var(--fon);background:var(--krem);padding:10px 26px 12px;border-radius:40px;opacity:0;z-index:6}}
#izoh{{position:absolute;left:84px;top:716px;width:800px;z-index:6}}
.pf{{background:#fff8ee;color:#1a1420;border-radius:44px;padding:28px 34px;position:relative}}
.kim{{font-weight:600;font-size:28px;color:#7c6f82}}.mat{{font-weight:800;font-size:54px;line-height:1.25}}
#maydon{{height:124px;border-radius:62px;background:#fff8ee;color:#1a1420;display:flex;align-items:center;padding:0 16px 0 44px;font-weight:800;font-size:50px;position:relative}}
#maydon .ph{{position:absolute;left:62px;color:#94889a;font-weight:500;font-size:38px}}#yub{{position:absolute;right:14px;top:14px;width:96px;height:96px;border-radius:50%;background:var(--qizil);display:flex;align-items:center;justify-content:center}}
.hr{{opacity:0}}#kur{{width:5px;height:58px;background:var(--qizil);margin-left:6px}}
#s_iz{{position:absolute;left:0;top:0;width:480px;opacity:0}}#jav{{position:absolute;left:60px;top:192px;width:740px;opacity:0;background:var(--qizil);color:#fff}}#jav .kim{{color:#fff;font-weight:800}}#jav{{background:#d93620!important}}
#fayl{{display:flex;align-items:center;gap:26px;margin-top:18px}}#fayl svg{{width:120px;height:120px;flex:none}}#fayl b{{font-weight:800;font-size:38px;line-height:1.25}}
#yuk{{height:14px;border-radius:7px;background:rgba(0,0,0,.25);margin-top:24px;overflow:hidden}}#yuk div{{height:100%;width:100%;background:var(--krem);border-radius:7px;transform-origin:0 50%}}
#s4k{{top:760px;height:1160px}}#soya{{position:absolute;inset:0;background:linear-gradient(180deg,var(--fon) 0%,rgba(23,17,29,.75) 30%,rgba(23,17,29,0) 62%)}}
</style></head><body><div id="root" data-composition-id="main" data-start="0" data-duration="{END}" data-width="1080" data-height="1920">
<div class="sah" id="s1"><div class="karta" id="k1">{vid('v1','haydash',0,A2)}</div>
{sar('h1',[([('Man','man',''),('shu','shu','')],'k1'),([('o‘yinni','oyinni','qz')],'k1'),([('tayyorladim','tayyorladim','')],'k1 ')])}</div>
<div class="sah" id="s2"><div id="chiroq1"></div><div id="chiroq2"></div>{sar('h2',[([('Sizga','sizga',''),('ham','ham','')],'k1'),([('qiziqmi?','qiziqmi','kr')],'k1')])}
<div id="yul">{'<svg viewBox="0 0 24 24"><path d="M12 1.8l3.1 6.6 7.2.9-5.3 5 1.4 7.1L12 17.9l-6.4 3.5L7 14.3l-5.3-5 7.200-.9z"/></svg>'*5}</div>
<div class="karta" id="k2" style="top:690px">{vid('v2','politsiya',A2,A3-A2,.1)}</div></div>
<div class="sah" id="s3"><div id="fonx"><img id="v7" src="assets/xarita.jpg"></div>{sar('h3',[([('O‘zingizning','ozingizning','')],'k2'),([('shaxsiy','shaxsiy','kr')],'k2'),([('o‘yiningizni','oyiningizni','qz')],'k2'),([('tayyorlamoqchimisiz?','tayyorlamoqchimisiz','')],'k3')])}
<div id="d3"><div id="tosh"><div class="qat" id="qx"><img id="v3" src="assets/xarita.jpg"></div><div class="qat" id="qs">{vid('v4','shahar',A3,A4-A3)}</div><div class="qat" id="qh">{hud}</div><div id="ram"></div></div></div>
<div class="yorl" id="y1" style="top:1500px">1. Xarita</div><div class="yorl" id="y2" style="top:1130px">2. Shahar</div><div class="yorl" id="y3" style="top:830px">3. Boshqaruv</div></div>
<div class="sah" id="s4"><div class="karta" id="s4k">{vid('v5','uzun',A4,END-A4)}<div id="soya"></div></div>
{sar('h4',[([('Komentga','komentga','')],'k2'),([('«o‘yin»','oyin','qz')],'k4'),([('deb','deb',''),('yozing','yozing','')],'k2')])}
<div id="izoh"><div id="maydon"><span class="ph">Izoh qoldiring…</span>{''.join(f'<span class="hr">{c}</span>' for c in ('o‘','y','i','n'))}<div id="kur"></div><div id="yub"><svg width="46" height="46" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round"><path d="M12 20V4M5 11l7-7 7 7"/></svg></div></div>
<div class="pf" id="s_iz"><div class="kim">siz</div><div class="mat">o‘yin</div></div>
<div class="pf" id="jav"><div class="kim">doston.visuals</div><div id="fayl"><svg viewBox="0 0 24 24"><path d="M2 5a2 2 0 0 1 2-2h5l2.500 3H20a2 2 0 0 1 2 2v11a2 2 0 0 1-2 2H4a2 2 0 0 1-2-2z" fill="#ffe3b3"/><path d="M12 10v6m-2.600-2.400L12 16.200l2.600-2.600" stroke="#ff4b33" stroke-width="1.800" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg><b>To‘liq ma’lumot<br>+ yig‘ilgan fayl</b></div><div id="yuk"><div></div></div></div></div></div>
{chr(10).join(aud)}
</div><script>
const T={json.dumps(t)},A2={A2:.3f},A3={A3:.3f},A4={A4:.3f},END={END},SEND={SEND:.3f};
window.__timelines=window.__timelines||{{}};const tl=gsap.timeline({{paused:true}}),$=s=>document.querySelector(s);
[['#s1',0,A2],['#s2',A2,A3],['#s3',A3,A4],['#s4',A4,END+1]].forEach(([s,a,b])=>{{tl.set(s,{{autoAlpha:a?0:1}},0);if(a)tl.set(s,{{autoAlpha:1}},a);if(b<END)tl.set(s,{{autoAlpha:0}},b)}});
document.querySelectorAll('.sz').forEach(e=>{{const a=Math.max(0,+e.dataset.t-.06);tl.fromTo(e,{{y:70,rotation:5,scale:.8}},{{y:0,rotation:0,scale:1,duration:.34,ease:'back.out(2)'}},a);tl.fromTo(e,{{opacity:0}},{{opacity:1,duration:.08}},a)}});
// 1: to'liq ekrandan kartaga
tl.set('#h1 .q:first-child .sz:first-child',{{opacity:1}},0);
tl.fromTo('#k1',{{scale:1.55,y:-330}},{{scale:1,y:0,duration:.6,ease:'power4.out'}},0);
tl.fromTo('#v1',{{scale:1}},{{scale:1.14,duration:A2,ease:'none'}},0);
tl.fromTo('#k1',{{x:0}},{{x:14,duration:.05,repeat:5,yoyo:true,ease:'none'}},T.tayyorladim+.02);
// 2: politsiya
tl.fromTo('#k2',{{y:1300}},{{y:0,duration:.4,ease:'power4.out'}},A2);
tl.fromTo('#v2',{{scale:1.25}},{{scale:1.02,duration:A3-A2,ease:'power2.out'}},A2);
for(let i=0,a=A2;a<A3;a+=.2,i++){{tl.set(i%2?'#chiroq1':'#chiroq2',{{opacity:.75}},a);tl.to(i%2?'#chiroq1':'#chiroq2',{{opacity:0,duration:.19,ease:'power1.in'}},a+.005)}}
document.querySelectorAll('#yul svg').forEach((e,i)=>tl.fromTo(e,{{scale:2.6,opacity:0,rotation:-50}},{{scale:1,opacity:1,rotation:0,duration:.24,ease:'power3.out'}},A2+.3+i*.11));
// 3: qatlamlar yig'iladi
tl.fromTo('#fonx',{{scale:1}},{{scale:1.2,duration:A4-A3,ease:'none'}},A3);
const M=T.tayyorlamoqchimisiz;
tl.fromTo('#tosh',{{rotationX:62,rotationZ:-24,scale:.66,y:90}},{{rotationX:56,rotationZ:-34,scale:.86,y:120,duration:M-A3,ease:'power2.out'}},A3);
[['#qx',-330,A3],['#qs',0,T.shaxsiy-.1],['#qh',330,T.oyiningizni-.1]].forEach(([s,z,a],i)=>{{tl.fromTo(s,{{z:z+700,opacity:0}},{{z:z,opacity:1,duration:.5,ease:'power3.out'}},a);
 tl.fromTo('#y'+(i+1),{{x:-80,opacity:0}},{{x:0,opacity:1,duration:.3,ease:'power3.out'}},a+.2);tl.to('#y'+(i+1),{{opacity:0,x:-60,duration:.18}},M-.05);tl.to(s,{{z:i*2,duration:.5,ease:'power4.in'}},M)}});
tl.to('#tosh',{{rotationX:0,rotationZ:-4,scale:.86,y:0,duration:.75,ease:'power3.inOut'}},M);
tl.fromTo('#ram',{{opacity:0}},{{opacity:1,duration:.15}},M+.5);
tl.fromTo('#d3',{{scale:1}},{{scale:1.06,duration:.12,yoyo:true,repeat:1,ease:'power2.out'}},M+.55);
tl.to('#tosh',{{rotationZ:0,scale:.92,duration:Math.max(.3,A4-M-.8),ease:'none'}},M+.78);
// 4: izoh
tl.fromTo('#s4k',{{y:500}},{{y:0,duration:.5,ease:'power4.out'}},A4);
tl.fromTo('#maydon',{{y:420,opacity:0}},{{y:0,opacity:1,duration:.45,ease:'back.out(1.4)'}},T.komentga-.15);
tl.set('.ph',{{opacity:0}},T.oyin);document.querySelectorAll('.hr').forEach((e,i)=>tl.set(e,{{opacity:1}},T.oyin+i*.12));
tl.set('.hr',{{display:'none'}},0);document.querySelectorAll('.hr').forEach((e,i)=>tl.set(e,{{display:'inline'}},T.oyin+i*.12));
tl.fromTo('#yub',{{scale:1}},{{scale:.8,duration:.08,yoyo:true,repeat:1}},SEND-.05);
tl.to('#maydon',{{y:-60,scale:.6,opacity:0,duration:.18,ease:'power2.in'}},SEND+.1);
tl.fromTo('#s_iz',{{scale:.4,opacity:0,transformOrigin:'0% 100%'}},{{scale:1,opacity:1,duration:.4,ease:'back.out(2)'}},SEND+.2);
tl.fromTo('#jav',{{y:160,scale:.7,opacity:0,transformOrigin:'50% 0%'}},{{y:0,scale:1,opacity:1,duration:.45,ease:'back.out(1.7)'}},T.toliq);
tl.fromTo('#yuk div',{{scaleX:0}},{{scaleX:1,duration:T.faylni-T.toliq-.3,ease:'power1.inOut'}},T.toliq+.3);
tl.fromTo('#jav',{{rotation:0}},{{rotation:-1.5,duration:.1,yoyo:true,repeat:3}},T.faylni);
tl.to('#h4 .qz',{{scale:1.09,transformOrigin:'0% 50%',duration:.28,yoyo:true,repeat:Math.max(1,2*Math.floor((END-T.tashlab)/.56)-1),ease:'sine.inOut'}},T.tashlab);
window.__timelines.main=tl;
</script></body></html>'''
open('index.html','w').write(html);print(END,A2,A3,A4,SEND)
