s=open('scene.js').read()
def r(a,b,n=1):
    global s;assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
# umumiy holat
r("const TM={value:0}","const U={uN:{value:1},uC:{value:1},uL:{value:1},uNe:{value:1},uW:{value:1},uRa:{value:1},uHL:{value:1},uDr:{value:1},uS:{value:0},uV:{value:0},uRf:{value:1},uF:{value:new T.Vector4(...FOG,FD)},uCar:{value:new T.Vector2}};const city=new T.Group,det=new T.Group;city.add(det);scene.add(city);const PER=240;const TM={value:0}")
r("const N=`float h1","const N=`uniform vec4 uF;uniform vec2 uCar;uniform float uN,uC,uL,uNe,uW,uRa,uHL,uS,uV,uRf;float h1")
r("vec3 fog(vec3 c,vec3 w){float r=distance(w,cameraPosition);return mix(c,vec3(${FOG})+vec3(.05,.022,.012)*exp(-abs(w.y-3.)*.09),1.-exp(-r*r*${(FD*FD).toFixed(7)}));}","vec3 fog(vec3 c,vec3 w){float r=distance(w,cameraPosition);return mix(c,uF.rgb+vec3(.05,.022,.012)*uL*uN*exp(-abs(w.y-3.)*.09),1.-exp(-r*r*uF.w*uF.w));}")
# binolar
r("new T.ShaderMaterial({uniforms:{},vertexShader:`attribute vec4 aS;varying vec3 vW,vN;","new T.ShaderMaterial({uniforms:{...U},vertexShader:`attribute vec4 aS;uniform float uC;varying vec3 vW,vN,vL;")
r("vec4 w=instanceMatrix*vec4(position,1.);vW=w.xyz;gl_Position","vec4 l=instanceMatrix*vec4(position,1.);vL=l.xyz;vec4 w=modelMatrix*l;float zc=(modelMatrix*instanceMatrix[3]).z,k=clamp(uC*2.2-abs(zc)*.0085-.25*aS.x,0.,1.);k=1.-pow(1.-k,3.);w.y-=(1.-k)*(vD.y+1.);vW=w.xyz;gl_Position")
r("varying vec3 vW,vN,vP,vD;varying vec4 vS;void main(){if(abs(vN.y)>.5)","varying vec3 vW,vN,vP,vD,vL;varying vec4 vS;void main(){if(vW.y<-.05)discard;vec3 clay=vec3(.27,.285,.31)*(.55+.45*abs(vN.x)*.6+.3*abs(vN.y));if(abs(vN.y)>.5&&uN<.5){gl_FragColor=vec4(fog(clay,vW),1.);return;}if(abs(vN.y)>.5)")
i=s.index("vec3 wall=mix(");j=s.index("gl_FragColor=vec4(fog(col,vW),1.);}`});\nconst L0")
b=s[i:j].replace("vW.zy","vL.zy").replace("vW.x)","vL.x)").replace("vec2(vW.z*.06","vec2(vL.z*.06").replace("exp(-y*.13)*.75","exp(-y*.13)*.75*uL").replace("lit+=vec3(.9,.12,.25)*.3","lit+=uNe*vec3(.9,.12,.25)*.3")
b+="col=mix(clay*(1.-.35*win),col,smoothstep(0.,1.,uN*1.6-.6*h1(c+vS.x*13.)));"
s=s[:i]+b+s[j:]
r("let z=60;while(z>L0){const d=rr(10,22)","let z=0;while(z>-PER+1){let d=rr(10,22);if(z-d<-PER+9)d=z+PER;const ")
r("d=z+PER;const ,h=","d=z+PER;const h=")
r("for(let i=0;i<40;i++){const s=i%2?1:-1;B.push([s*rr(40,110),rr(30,70),-i*12+40","for(let i=0;i<20;i++){const s=i%2?1:-1;B.push([s*rr(40,110),rr(30,70),-i*12")
r(" B.push([-7,42,-440,26,84,20],[20,62,-460,24,124,20],[-34,50,-450,22,100,20]);const m="," {const n=B.length;for(const k of[1,-1])for(let i=0;i<n;i++){const b=B[i].slice();b[2]+=k*PER;b.src=i;B.push(b)}}const A0=[];const m=")
r("a.set([rnd(),rnd(),rnd(),rr(.22,.5)],i*4)","A0[i]=b.src!==undefined?A0[b.src]:[rnd(),rnd(),rnd(),rr(.22,.5)];a.set(A0[i],i*4)")
r("m.frustumCulled=false;scene.add(m)}\n/* ---- detal","m.frustumCulled=false;city.add(m)}\n/* ---- detal")
r("const inst=(g,mt,L)=>{const m","const rep=(L)=>[1,0,-1].flatMap(k=>L.map(b=>{const c=b.slice();c[2]+=k*PER;return c}));const inst=(g,mt,L,w)=>{if(!w)L=rep(L);const m")
r("m.frustumCulled=false;scene.add(m);return m};","m.frustumCulled=false;(w||det).add(m);return m};")
s=s.replace("for(let z=40;z>-260;","for(let z=0;z>-PER;").replace("for(let z=38;z>-300;z-=5)","for(let z=0;z>-PER;z-=5)")
# neon
r("uniforms:{t:{value:t},k:{value:k}}","uniforms:{...U,t:{value:t},k:{value:k},ph:{value:rnd()}}")
r("uniform sampler2D t;uniform float k;varying vec2 u;varying vec3 vW;void main(){vec3 c=pow(texture2D(t,u).rgb,vec3(1.));","uniform sampler2D t;uniform float k,ph;varying vec2 u;varying vec3 vW;void main(){if(vW.y<0.)discard;float e=clamp(uNe*2.2-ph*1.2,0.,1.);e*=e<1.?step(.45,h1(vec2(floor(e*9.),ph*50.))):1.;vec3 c=texture2D(t,u).rgb*(.03+.97*e);")
r("exp(-r*r*'+(FD*FD).toFixed(7)+')'","exp(-r*r*uF.w*uF.w)'")
r("c*k*exp(-r*r*uF.w*uF.w)':","c*k*exp(-r*r*uF.w*uF.w)':")if 0 else None
s=s.replace("${add?'c*k*exp(-r*r*uF.w*uF.w)':","${add?'c*k*exp(-r*r*uF.w*uF.w)':")
r("const put=(s,x,y,z,ry)=>{","const put=(s,x,y,z,ry)=>{if(z>0||z<-PER)return;for(const k of[1,0,-1])put1(s,x,y,z+k*PER,ry)},put1=(s,x,y,z,ry)=>{")
i=s.index("put1=(s,x");j=s.index("const PAL=");s=s[:i]+s[i:j].replace("scene.add","det.add")+s[j:]
r("for(let z=22;z>-230;","for(let z=-2;z>-PER+5;");r("for(let z=26;z>-200;","for(let z=-3;z>-PER+4;")
r("const m=new T.Sprite(new T.SpriteMaterial({map:glT,color:C(c).multiplyScalar(k)","const m=new T.Sprite(new T.SpriteMaterial({map:glT,color:C(c).multiplyScalar(k)")
# lampalar
r("for(let z=30;z>-330;z-=24)","for(let z=-6;z>-PER;z-=24)")
r("if(zz>-220)glow(V(s*6.2,8.2,zz),3.4,0xffb066,1.1)","for(const k of[1,0,-1])LG.push(glow(V(s*6.2,8.2,zz+k*PER),3.4,0xffb066,1.1,det))")
r("{const P=[],A=[],Lm=[];","const LG=[],LB=new T.MeshBasicMaterial({color:C(0xffc27a).multiplyScalar(9)});{const P=[],A=[],Lm=[];")
r("new T.MeshBasicMaterial({color:C(0xffc27a).multiplyScalar(9)}),Lm)","LB,Lm)")
# uzoq mashinalar
r("for(let i=7;i<30;i++)","const far=new T.Group;scene.add(far);for(let i=7;i<30;i++)")
r("glow(p,1.1,0xff2010,2.6)}const b=","glow(p,1.1,0xff2010,2.6,far)}const b=");r("b.position.set(x,.78,z+(s>0?-2.2:-2.2));scene.add(b)","b.position.set(x,.78,z-2.2);far.add(b)")
# osmon
r("new T.ShaderMaterial({side:1,depthWrite:false,vertexShader:'varying vec3 d;","new T.ShaderMaterial({uniforms:{...U},side:1,depthWrite:false,vertexShader:'varying vec3 d;")
r("*(.75+.6*c),1.)","*(.75+.6*c),1.);gl_FragColor.rgb=mix(mix(vec3(.30,.33,.37),vec3(.20,.24,.30),smoothstep(0.,.7,n.y)),gl_FragColor.rgb,uN);gl_FragColor=vec4(gl_FragColor.rgb,1.)")
# yo'l
r("uniforms:{tR:{value:RT.texture},MR,T:TM,uHL:{value:1}}","uniforms:{...U,tR:{value:RT.texture},MR,T:TM}");r("uniform float T,uHL;varying vec3 vW;","uniform float T;varying vec3 vW;")
r("void main(){vec2 p=vW.xz;","float grd(vec2 q,float s){vec2 a=abs(fract(q/s-.5)-.5)*s,w=fwidth(q)*1.1+.012;return max(1.-smoothstep(0.,w.x,a.x),1.-smoothstep(0.,w.y,a.y))*exp(-length(vW-cameraPosition)*.02);}\n void main(){vec2 p=vW.xz-vec2(0.,uS);")
r("L+=vec3(1.,.60,.30)*26.*d.y","L+=uL*vec3(1.,.60,.30)*26.*d.y")
r("float zz=30.-24.*floor(float(i)*.5),s=mod(float(i),2.)*2.-1.;","float zz=66.-24.*floor(float(i)*.5)+mod(uS,24.),s=mod(float(i),2.)*2.-1.;")
r("i<16;i++){float zz","i<14;i++){float zz")
r("L+=vec3(.9,.45,.25)*.35","L+=(.4+.6*uNe)*vec3(.9,.45,.25)*.35")
r("vec2 c=p-vec2(0.,0.);","vec2 c=vW.xz-uCar;")
r("smoothstep(-2.2,-3.6,p.y)*exp(-pow(p.x/(1.0+.22*max(0.,-2.4-p.y)),2.))*exp(-max(0.,-2.4-p.y)*.16)","smoothstep(-2.2,-3.6,c.y)*exp(-pow(c.x/(1.0+.22*max(0.,-2.4-c.y)),2.))*exp(-max(0.,-2.4-c.y)*.16)")
r("vec2 g=(vec2(vn","pud*=uW;al*=mix(2.1,1.,uW);vec2 g=(vec2(vn")
r("+rip(p)*.055*pud","+rip(p)*.055*uRa*pud")
r("vec3 col=al*L*mix(1.,.5,pud)+ref*F*","float gsh=mix(.35,1.,smoothstep(0.,1.1,length(max(abs(vW.xz-uCar)-vec2(.6,1.8),0.))));vec3 gr=mix(vec3(.135,.145,.158),vec3(.075,.08,.09),grd(p,4.))*gsh;vec3 col=al*L*mix(1.,.5,pud)+uW*uRf*ref*F*")
r("gl_FragColor=vec4(fog(col,vW),1.);}`}));m.position.set((x0+x1)/2","col=mix(gr,col,uN);gl_FragColor=vec4(fog(col,vW),1.);}`}));m.position.set((x0+x1)/2")
r("m.position.set((x0+x1)/2,y,-200)","m.position.set((x0+x1)/2,y,0)");r("x1-x0,520,1,1","x1-x0,900,1,1")
r("const rd=road(-7,7,0,0);road(-12,-7.2,.16,1);road(7.2,12,.16,1);","const rd=road(-7,7,0,0);const wk=[road(-12,-7.2,.16,1),road(7.2,12,.16,1)],gnd=[road(-260,-7,-.004,0),road(7,260,-.004,0)];")
r("[[-7.1,.08,-200,.22,.17,520],[7.1,.08,-200,.22,.17,520]]);flat.push(c)","[[-7.1,.08,0,.22,.17,900],[7.1,.08,0,.22,.17,900]],scene);flat.push(c);wk.push(c)")
# mashina
r("m.onBeforeCompile=q=>{q.uniforms.T=TM;","m.onBeforeCompile=q=>{q.uniforms.T=TM;q.uniforms.uDr=U.uDr;q.uniforms.uCar=U.uCar;")
r("varying vec3 vO,vON;float hh","uniform float uDr;varying vec3 vO,vON;float hh");r("*fd*.75;","*fd*.75*uDr;")
r("vO=(modelMatrix*vec4(position,1.)).xyz;","vO=(modelMatrix*vec4(position,1.)).xyz-vec3(uCar.x,0.,uCar.y);");r("'#include <common>\\nvarying vec3 vO,vON;'","'#include <common>\\nuniform vec2 uCar;varying vec3 vO,vON;'")
r("glow(V(x,.93,2.02),1.0,0xff1a0c,1.0,car)","CP.tg.push(glow(V(x,.93,2.02),1.0,0xff1a0c,1.0,car))");r("for(const x of[-.5,.5])CP","CP.tg=[];CP.hg=[];for(const x of[-.5,.5])CP")
r("glow(h,1.0,0xcfe4ff,.75,car);glow(h,.32,0xffffff,2.2,car)","CP.hg.push(glow(h,1.0,0xcfe4ff,.75,car),glow(h,.32,0xffffff,2.2,car))")
r("o.material=new T.MeshBasicMaterial({color:C(0xff1408).multiplyScalar(20),fog:false})","o.material=CP.bl=CP.bl||new T.MeshBasicMaterial({color:C(0xff1408).multiplyScalar(20),fog:false})")
r("uniforms:{T:TM},vertexShader:'varying vec3 vL,vW,vN;","uniforms:{...U,T:TM},vertexShader:'varying vec3 vL,vW,vN;");r("vec3(.75,.86,1.)*a*.30","vec3(.75,.86,1.)*a*.30") if 0 else None
r("*a*.16,1.)","*a*.20*uHL,1.)");r("vec2(vW.z,-T*1.2)","vec2(vW.z-uS*.3,-T*1.2)")
# raqiblar
r("G.position.set(x,0,z);","G.position.set(x,0,z);G.visible=false;")
# yorug'lik
i=s.index("scene.add(new T.HemisphereLight");j=s.index("/* ---- yomg'ir")
s=s[:i]+"""const hemi=new T.HemisphereLight(0x51627f,0x1a120c,.55),sun=new T.DirectionalLight(0xffffff,0);sun.position.set(-5,8,6);scene.add(hemi,sun);const pl=(c,k,x,y,z,d=30)=>{const l=new T.PointLight(c,k,d,2);l.position.set(x,y,z);scene.add(l);return l};const PLm=[pl(0xffb070,190,-6.2,8.2,0),pl(0xffb070,190,6.2,8.2,0)],PN=[pl(0xff3355,70,-8.6,5,0),pl(0x35d4ff,75,8.6,5.4,0)];
"""+s[j:]
# yomg'ir
r("uniforms:{T:TM},vertexShader:`attribute vec4 a;uniform float T;varying float A;varying vec2 q;void main(){vec3 B","uniforms:{...U,T:TM},vertexShader:`attribute vec4 a;uniform float T,uS,uV,uRa;varying float A;varying vec2 q;void main(){vec3 B")
r("a.z*B.z);p=mod","a.z*B.z+uS);p=mod");r("vec3(.05,-1.,.10)","vec3(.05,-1.,-.10-uV*.028)".replace("-.10-","-.0-"))
r("(.24+.22*a.w)","(.24+.22*a.w)*(1.+uV*.012)");r("exp(-d*.05)*step(0.,p.y)","exp(-d*.05)*step(0.,p.y)*step(a.w,uRa*1.01)*min(1.,uRa*2.)")
r("uniforms:{T:TM},vertexShader:`attribute vec4 a;uniform float T;varying float A;varying vec2 q;void main(){float t=","uniforms:{...U,T:TM},vertexShader:`attribute vec4 a;uniform float T,uS,uV,uRa;varying float A;varying vec2 q;void main(){float t=")
r("A=(1.-t)*exp","A=uRa*(1.-t)*exp")
# purkalgan suv
r("/* ---- muhit aksi ---- */","""const SP=[];const spray=(par,n,k)=>{const g=new T.InstancedBufferGeometry;g.setAttribute('position',new T.Float32BufferAttribute([-1,-1,0,1,-1,0,1,1,0,-1,1,0],3));g.setIndex([0,1,2,0,2,3]);const a=new Float32Array(n*4);for(let i=0;i<n;i++)a.set([rnd(),rnd(),rnd(),i/n],i*4);g.setAttribute('a',new T.InstancedBufferAttribute(a,4));g.instanceCount=n;const m=new T.Mesh(g,new T.ShaderMaterial({transparent:true,depthWrite:false,uniforms:{...U,T:TM,k:{value:k}},vertexShader:`attribute vec4 a;uniform float T,uV;varying float A;varying vec2 q;varying float R;void main(){float life=.55+.5*a.x,t=fract(T/life+a.w*7.);float s=a.w<.5?-1.:1.;float ang=a.y;float v=min(uV,60.);vec3 c=vec3(s*(.92+.10*(a.z-.5))+s*t*.55*(a.z-.25),.08+(.5+1.3*ang)*t*min(1.,v/22.)*(1.25-.75*t),1.55+t*life*(3.+v*(.10+.10*a.x)));vec4 mv=viewMatrix*modelMatrix*vec4(c,1.);float r=(.05+.55*t)*(.6+.7*a.z);mv.xy+=position.xy*vec2(r,r*.9);q=position.xy;R=exp(-length(c-vec3(0.,.9,2.))*.75);A=pow(1.-t,1.5)*smoothstep(0.,.06,t)*smoothstep(4.,24.,v);gl_Position=projectionMatrix*mv;}`,fragmentShader:'uniform float k,uRa,uHL;varying float A,R;varying vec2 q;void main(){float d=dot(q,q);if(d>1.)discard;float f=(1.-d);vec3 c=mix(vec3(.13,.14,.17),vec3(1.1,.09,.05),R*uHL*.75);gl_FragColor=vec4(c,A*f*f*.17*k*uRa);}'}));m.frustumCulled=false;m.renderOrder=4;par.add(m);noCar.push(m);SP.push(m)};spray(car,340,1);CP.R.forEach(g=>spray(g,130,1.3));
/* ---- kvadrat mashina ---- */
const BX=new T.Group;scene.add(BX);const clA=new T.Plane(V(0,0,1),0),clB=new T.Plane(V(0,0,-1),0);{const bx=(x,y,z,w,h,l,c)=>{const e=new T.Mesh(box,new T.MeshStandardMaterial({color:c,roughness:.8,envMapIntensity:.25,clippingPlanes:[clB]}));e.position.set(x,y,z);e.scale.set(w,h,l);BX.add(e)};
bx(0,.68,0,1.95,.62,4.4,0xc4161c);bx(0,1.27,.25,1.6,.58,2.1,0xa81218);bx(0,1.28,1.31,1.36,.38,.03,0x4a4e53);bx(0,1.28,-.81,1.36,.38,.03,0x4a4e53);for(const q of[-1,1]){bx(q*.81,1.28,.25,.03,.36,1.7,0x4a4e53);bx(q*.72,.78,2.21,.3,.17,.04,0xff8a7a);bx(q*.72,.78,-2.21,.3,.17,.04,0xfff2cc);for(const z of[-1.4,1.4])bx(q*.93,.36,z,.3,.72,.72,0x3a3d41)}}
R.localClippingEnabled=true;const cm=new Set;car.traverse(o=>{if(o.isMesh&&o.material&&!o.material.isShaderMaterial)cm.add(o.material)});const clip=on=>cm.forEach(m=>{const w=on?[clA]:null;if((m.clippingPlanes==null)!=(w==null)){m.clippingPlanes=w;m.needsUpdate=true}});
const scan=new T.Mesh(new T.PlaneGeometry(2.7,1.75),new T.ShaderMaterial({transparent:true,depthWrite:false,side:2,blending:T.AdditiveBlending,uniforms:{a:{value:0}},vertexShader:'varying vec2 u;void main(){u=uv;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',fragmentShader:'uniform float a;varying vec2 u;void main(){vec2 d=min(u,1.-u)*vec2(2.7,1.75);float e=min(d.x,d.y);gl_FragColor=vec4(vec3(.35,.85,1.)*a*(.10+2.2*smoothstep(.028,.012,e)+.5*exp(-e*14.)),1.);}'}));scan.position.y=.87;scene.add(scan);noCar.push(scan);
/* studiya chiroqlari: faqat aksda */
const SB=new T.Group,sbm=new T.MeshBasicMaterial({color:0xffffff,side:2,fog:false});scene.add(SB);SB.visible=false;for(const[x,y,z,w,h,rx,ry]of[[0,6,-3,1.1,9,Math.PI/2,0],[0,6,3.4,5,.8,Math.PI/2,0],[-6,2.6,0,9,1.1,0,Math.PI/2],[6,2.2,-1,7,1.6,0,Math.PI/2],[0,2.5,-8,4,1.1,0,0]]){const m=new T.Mesh(new T.PlaneGeometry(w,h),sbm);m.position.set(x,y,z);m.rotation.set(rx,ry,0);SB.add(m)}
/* ---- muhit aksi ---- */""")
i=s.index("{const cr=new T.WebGLCubeRenderTarget(512");j=s.index("/* ---- post ---- */")
s=s[:i]+"""const cr=new T.WebGLCubeRenderTarget(256,{type:T.HalfFloatType,generateMipmaps:true,minFilter:T.LinearMipmapLinearFilter}),cc=new T.CubeCamera(.2,260,cr),pm=new T.PMREMGenerator(R);let eRT=null;scene.add(cc);
const env=()=>{cc.position.set(car.position.x,1.1,-.6);const vis=[car,BX,...noCar,...CP.R].map(o=>[o,o.visible]);vis.forEach(v=>v[0].visible=false);SB.visible=sbm.color.r>.01;U.uRf.value=0;cc.update(R,scene);U.uRf.value=1;SB.visible=false;vis.forEach(v=>v[0].visible=v[1]);eRT=pm.fromCubemap(cr.texture,eRT);scene.environment=eRT.texture};
"""+s[j:]
# post
r("bool ic(vec3 p){return abs(p.x)<1.3&&p.y>.03&&p.y<1.3&&abs(p.z)<2.5;}","uniform vec3 cr[7];bool ic(vec3 p){if(p.y<.03||p.y>1.3)return false;for(int i=0;i<7;i++){vec3 q=abs(p-cr[i]);if(q.x<1.3&&q.z<2.5)return true;}return false;}")
r("v:{value:0}},`uniform sampler2D t,d;uniform mat4 IV","v:{value:0},cr:{value:[0,1,2,3,4,5,6].map(()=>V(0,0,-999))}},`uniform sampler2D t,d;uniform mat4 IV")
r("ex:{value:1}},`uniform","ex:{value:1},uN:U.uN},`uniform float uN;uniform");r("-.5)*.028;","-.5)*mix(.010,.028,uN);")
# eski kulrang holatni olib tashla
i=s.index("/* birinchi (kulrang)");j=s.index("window.draw=(t,q)=>{");s=s[:i]+s[j:]
i=s.index(" if(q.g){");j=s.index("\n",i);s=s[:i]+s[j+1:]
r("window.draw=(t,q)=>{TM.value=t;","const post=(t,q)=>{TM.value=t;")
r("flat.forEach(o=>o.visible=false);noCar.forEach(o=>o.visible=false);R.setRenderTarget(RT);R.render(scene,vc);flat.forEach(o=>o.visible=true);noCar.forEach(o=>o.visible=true);","const fv=[...flat,...noCar].map(o=>[o,o.visible]);if(U.uW.value>0){fv.forEach(o=>o[0].visible=false);R.setRenderTarget(RT);R.render(scene,vc);fv.forEach(o=>o[0].visible=o[1])}env();")
r("mMb.uniforms.v.value=q.v||0;","mMb.uniforms.v.value=q.v||0;const cu=mMb.uniforms.cr.value;cu[0].copy(car.position);CP.R.forEach((g,i)=>g.visible?cu[i+1].copy(g.position):cu[i+1].set(0,0,-999));")
r("console.log('tayyor');window.ok=1;",open('time.js').read())
open('scene2.js','w').write(s)
s=open('scene2.js').read()
r("float h1(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}","float h1(vec2 p){p=mod(p,2039.);vec3 q=fract(vec3(p.xyx)*.1031);q+=dot(q,q.yzx+33.33);return fract((q.x+q.y)*q.z);}")
s=s.replace("float s=(1.-q.x*q.x)*","float s=max(0.,1.-q.x*q.x)*")
r("*a*.20*uHL,1.)","*a*.42*uHL,1.)")
open('scene2.js','w').write(s)
