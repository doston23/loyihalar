s=open('scene.js').read()
def r(o,n,c=None):
    global s
    assert s.count(o)>=1,o[:70];s=s.replace(o,n)
r("const cx=z=>","const SC=await(await fetch('sched.json')).json(),SG={value:Array(11).fill(1)},sg=i=>SG.value[i];\nconst cx=z=>")
# tuman: osmondan oldin kulrang, 9-bosqichda quyosh shu'lasi
r("const HZ=`vec3 haze","const HZ=`uniform float uS[11];vec3 haze")
r("+vec3(1.0,.30,.05)*pow(m,26.)*.5;return","+vec3(1.0,.30,.05)*pow(m,26.)*.5*uS[9];h=mix(vec3(.46,.50,.54),h,uS[4]);f*=mix(.75,1.,uS[9]);return")
# standart materiallarga uS
r("const scene=new T.Scene(),cam=","T.UniformsLib.fog.uS=SG;for(const k in T.ShaderLib)if(T.ShaderLib[k].uniforms.fogColor)T.ShaderLib[k].uniforms.uS=SG;const hook=m=>{const f=m.onBeforeCompile;m.onBeforeCompile=(q,x)=>{f.call(m,q,x);q.uniforms.uS=SG};return m};\nconst scene=new T.Scene(),cam=")
r("uniforms:{tS:{value:sky}}","uniforms:{tS:{value:sky},uS:SG}");r("uniform sampler2D tS;varying vec3 d;","uniform sampler2D tS;uniform float uS[11];varying vec3 d;")
r("gl_FragColor=vec4(c,1.);}'}));skyM","c=mix(mix(vec3(.46,.50,.54),vec3(.36,.44,.54),smoothstep(0.,.6,n.y)),c,uS[4]);gl_FragColor=vec4(c,1.);}'}));skyM")
# tog': balandlik
r("const e=new T.Mesh(g,cm(0xffffff,{vertexColors:true,roughness:1}));","const e=new T.Mesh(g,cm(0xffffff,{vertexColors:true,roughness:1}));window.MT=e;")
r("varying vec3 vW;').replace('#include <begin_vertex>','#include <begin_vertex>\\nvW=position;')","varying vec3 vW;uniform float uS[11];').replace('#include <begin_vertex>','#include <begin_vertex>\\ntransformed.y=mix(min(position.y,.5+.02*position.y),position.y,uS[2]);vW=transformed;')")
r("diffuseColor.rgb=mix(G,P,kP);","diffuseColor.rgb=mix(vec3(.20,.21,.20),mix(G,P,kP),uS[2]);")
# archa: o'sish
r("uniform float uTm;').replace('#include <begin_vertex>',`#include <begin_vertex>\\n{","uniform float uTm;uniform float uS[11];').replace('#include <begin_vertex>',`#include <begin_vertex>\\n{float gk=clamp(uS[3]*2.2-fract(sin(instanceMatrix[3].x*12.9+instanceMatrix[3].z*78.2)*437.5)*1.2,0.,1.);gk=gk*gk*(3.-2.*gk);transformed*=gk;")
# suv
r("float wh(vec2 p){float t=uT;","uniform float uS[11];float wh(vec2 p){float t=uT;");r("+.010*sin(p.x*2.3+p.y*2.6-t*2.9);return h+wk(p);","+.010*sin(p.x*2.3+p.y*2.6-t*2.9);return h*uS[1]+wk(p)*mix(step(abs(p.x-px(p.y)),.63)*step(p.y-uB.z,1.8),1.,uS[6]);")
r("const HZ=`uniform float uS[11];","const HZ0=`");r("fragmentShader:WV+HZ+`","fragmentShader:WV+HZ0+`")
r("T.ShaderChunk.fog_pars_fragment=`","const HZ='uniform float uS[11];'+HZ0;T.ShaderChunk.fog_pars_fragment=`")
r("g2*=(.17+.35*tb)","tb*=uS[6];g2*=uS[1]*(.17+.35*tb)")
r("R=min(R/3.,vec3(6.));","R=min(R/3.,vec3(6.));R=mix(mix(vec3(.30,.36,.42),vec3(.62,.38,.26),uS[4]),R,uS[5]);B=vec3(0.);")
s=s.replace("B=vec3(0.);\n","\n").replace("B=vec3(0.);","")
r("vec3 c=mix(B,R,F)+vec3(8.,3.3,.9)*","B=mix(vec3(.05,.16,.24),B,uS[5]);vec3 c=mix(B,R,F)+mix(vec3(0.),vec3(8.,3.3,.9),uS[4]*mix(.35,1.,uS[5]))*")
r("fo=max(fo,smoothstep(-.35","fo*=uS[6];fo=max(fo,uS[1]*smoothstep(-.35")
r("c=mix(c,vec3(1.05,.74,.56)*lt","c=mix(c,mix(vec3(.8,.84,.88),vec3(1.05,.74,.56),uS[4])*lt")
r("uR:{value:new T.Vector2(W,H)}}","uR:{value:new T.Vector2(W,H)},uS:SG}")
r("const spM=new T.ShaderMaterial({transparent:true,depthWrite:false,uniforms:{","const spM=new T.ShaderMaterial({transparent:true,depthWrite:false,uniforms:{uS:SG,")
r("varying float o;void main(){vec2 q=gl_PointCoord-.5;","varying float o;uniform float uS[11];void main(){vec2 q=gl_PointCoord-.5;");r("gl_FragColor=vec4(vec3(1.35,.92,.66),d*o);","gl_FragColor=vec4(mix(vec3(1.),vec3(1.35,.92,.66),uS[4]),d*o*uS[7]);")
# post
r("uEx:{value:1}}","uEx:{value:1},uS:SG}");r("uniform float uFo,uAp,uTi,uFa,uEx;","uniform float uFo,uAp,uTi,uFa,uEx,uS[11];")
r("*.36*k;float l","*.42*k*uS[8];float l")
r("vec3(1.,.58,.28)*.28;c=ac(c*uEx)","vec3(1.,.58,.28)*.34*uS[9];vec3 g0=pow(clamp(c*.80,0.,1.),vec3(1./2.2));c=ac(c*uEx)")
r("gl_FragColor=vec4(c*uFa,1.);","g0=mix(vec3(dot(g0,vec3(.3,.59,.11))),g0,.82)*.90+.05;c=mix(g0,c,uS[10]);gl_FragColor=vec4(c*uFa,1.);")
# vaqt va kameralar
r("const bz=t=>-9*t,","const bz=t=>100-9*t,")
i=s.index("const SH=[\n");j=s.index("const ST=[0]")
s=s[:i]+"""const K=SC.st,SH=[
 [K[1]-.35,(b,u)=>({p:F(b,mx(-3.4,-2.6,u),mx(2.9,2.4,u),mx(-6.6,-5.4,u)),l:F(b,.1,.75,mx(1.2,1.6,u)),f:50,a:0,sh:.02,e:.85})],
 [K[2]-.15,(b,u)=>({p:F(b,mx(3.4,2.7,u),mx(.75,.9,u),mx(-5.8,-4.6,u)),l:F(b,0,.75,2),f:50,a:.2,sh:.025,e:.85})],
 [K[4]-.2,(b,u)=>({p:F(b,mx(-1.8,-1.2,u),mx(4.4,6.2,u),mx(-11,-14.5,u)),l:m3(F(b,0,1.4,16),far(b,26),.05),f:52,a:0,sh:.02,e:.82})],
 [K[5]-.15,(b,u)=>({p:F(b,mx(1.5,1.1,u),mx(1.9,1.7,u),mx(-4.6,-3.9,u)),l:m3(F(b,.2,1.0,5),far(b,30),.03),f:52,a:.3,sh:.016,e:.80})],
 [K[6]-.15,(b,u)=>({p:F(b,mx(-8.4,-7.6,u),.85,mx(-2.4,1.0,u)),l:F(b,0,mx(1.55,1.75,u),mx(-.15,.05,u)),f:52,a:.6,sh:.02,e:1.45})],
 [K[7]-.15,(b,u)=>({p:F(b,mx(.5,-1.5,u),mx(9.5,8,u),mx(-10,-9,u)),l:F(b,0,.2,mx(-1.2,2.5,u)),f:52,a:0,sh:.02,e:.84})],
 [K[8]-.15,(b,u)=>({p:F(b,mx(1.95,2.6,u),mx(.5,.72,u),mx(-5.2,-4.0,u)),l:F(b,mx(.1,-.1,u),1.05,2.5),f:47,a:.5,sh:.03,e:.92})],
 [K[9]-.15,(b,u)=>({p:F(b,mx(-1.25,-.7,u),mx(1.15,1.3,u),mx(2.6,2.2,u)),l:F(b,mx(.35,.42,u),mx(1.0,1.05,u),-1.1),f:mx(46,41,u),a:.8,sh:.02,k:1,e:1.25})],
 [K[10]-.15,(b,u)=>({p:F(b,mx(1.25,1.05,u),mx(1.62,1.72,u),mx(-3.5,-3.0,u)),l:m3(F(b,.45,1.15,3),far(b,30),.012),f:50,a:.45,sh:.016,e:.80})],
 [SC.cta-.1,(b,u)=>({p:F(b,mx(-2.6,-1.4,ez(u)),mx(3.2,5.2,ez(u)),mx(-9,-12,ez(u))),l:m3(F(b,0,1,16),far(b,10),.03),f:51,a:0,sh:.02,e:.80})],
 [SC.end,(b,u,t,b0)=>({p:F(b,mx(-1.4,1.6,ez(u)),mx(5.2,13,ez(u)),mx(-12,-24,ez(u))),l:m3(F(b,0,1,16),far(b,12),mx(.03,.05,ez(u))),f:51,a:0,sh:.015,e:.79})]];
"""+s[j:]
r("const ST=[0];for(const s of SH)ST.push(ST.at(-1)+s[0]);","const ST=[0,...SH.map(s=>s[0])];")
r("(t-ST[i])/SH[i][0]","(t-ST[i])/(ST[i+1]-ST[i])")
r("[.80,.92,1.5,1.25,.80,.78][q.i]","q.e");r("q.i==0||q.i==5?","![1,4,6,7,8].includes(q.i)?")
r("ss(0,.5,t)*","ss(0,.25,t)*")
r("TM.value=t;const b=poseBoat(t);","TM.value=t;for(let i=1;i<=10;i++)SG.value[i]=ss(K[i],K[i]+[0,.6,1.0,1.3,.8,.7,.6,.4,.4,.7,.6][i],t);MT.scale.y=Math.max(.012,sg(2));const w4=sg(4);sun.color.setRGB(1,mx(.96,.40,w4),mx(.90,.12,w4));sun.intensity=mx(2.2,6.5,w4);hemi.intensity=mx(2.2,1.25,w4);hemi.color.setRGB(mx(.62,.35,w4),mx(.66,.43,w4),mx(.72,.72,w4));scene.environmentIntensity=.75*w4;const b=poseBoat(t);")
r("setBirds(t,b);","setBirds(t,b);bird.forEach(e=>e.visible=w4>.5);TB.forEach(e=>e.visible=sg(3)>.55);")
# hamma yoritilgan materialga uS
r("window.ok=1;","scene.traverse(o=>{if(o.material&&o.material.isMeshStandardMaterial&&!o.material.__h){o.material.__h=1;const k=o.material.customProgramCacheKey();hook(o.material);o.material.customProgramCacheKey=()=>'u'+k}});window.ok=1;")
s=s.replace("varying vec3 vW;uniform float uS[11];')","varying vec3 vW;uniform float uS[11];')")
open('scene10.js','w').write(s)
r("vec3 normal=normalize(vNormal);vec3 nonPerturbedNormal=normal;","vec3 normal=normalize(vNormal+normalize(vViewPosition)*'+(sway=='.004'?'1.5':'.35')+');vec3 nonPerturbedNormal=normal;")
open('scene10.js','w').write(s)
r("tex('br.png',1,0)","tex('br2.png',1,0)");r("wh=30;","wh=40;");r("const k=f>.85?4:6","const k=f>.85?4:6") if "const k=f>.85?4:6" in s else r("k=f>.85?4:6,","k=f>.85?5:7,")
r("wd=l*1.15","wd=l*.95")
r("384,768,{","896,1792,{");r("d<48&&a[v]<260","d<62&&a[v]<420");r("leafM,260,true","leafM,420,true");r("barkM,260,true","barkM,420,true")
# mip'da yupqa igna yo'qolmasin + silliq chet
r("map:br,alphaTest:.42,vertexColors:true,roughness:.9","map:br,alphaTest:.40,alphaToCoverage:true,vertexColors:true,roughness:.8")
r("q.fragmentShader=q.fragmentShader.replace('#include <normal_fragment_begin>'","q.fragmentShader=q.fragmentShader.replace('#include <map_fragment>','#include <map_fragment>\\n{vec2 tz=vec2(textureSize(map,0));vec2 ex=dFdx(vMapUv*tz),ey=dFdy(vMapUv*tz);float ml=max(0.,.5*log2(max(dot(ex,ex),dot(ey,ey))));diffuseColor.a*=1.+ml*.22;}').replace('#include <normal_fragment_begin>'")
open('scene10.js','w').write(s)
